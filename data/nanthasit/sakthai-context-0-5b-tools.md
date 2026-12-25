# Nanthasit/sakthai-context-0.5b-tools

## Resumen

SakThai Context 0.5B Tools es un modelo de lenguaje pequeno (SLM) de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit dentro de la familia SakThai (House of Sak). Se construye como un fine-tuning con LoRA fusionado sobre Qwen/Qwen2.5-0.5B-Instruct, orientado a despliegue en dispositivos con recursos muy limitados (edge, Raspberry Pi, inferencia on-device).

El problema que resuelve es la seleccion e invocacion fiable de herramientas en entornos con presupuesto de memoria cercano a 1 GB, donde modelos de 3B o superiores no caben. Para ello el autor publica un benchmark propio (SakThai Bench v2, 500 filas) con metricas de seleccion de herramienta, exactitud de argumentos y robustez ante consultas sin herramienta elegible.

Su relevancia actual radica en que demuestra que una ventana de contexto ampliada y un SFT especifico permiten alcanzar un 91% de Selection Accuracy con solo 494 millones de parametros, compitiendo en tareas de enrutamiento de herramientas con modelos mucho mayores, aunque con una exactitud estricta de argumentos de solo el 45,7%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning con LoRA fusionado sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere contexto ampliado, sin cifra publicada) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el modelo base Qwen2.5 admite GGUF/4-bit via llama.cpp y Ollama) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1.0 GB); etiquetas indican compatibilidad con Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion de causalidad estandar, y sobre el se aplico un SFT con adaptadores LoRA que posteriormente se fusionaron en los pesos completos (tipo «merged»). No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

Los datasets referenciados por el autor son Nanthasit/sakthai-combined-v7 (mezcla combinada para entrenamiento, sin detalle de composicion en la informacion disponible) y Nanthasit/sakthai-bench-v2 (500 filas, evaluado con el scorer multiset-selection-v2). Las etiquetas del repositorio indican compatibilidad con text-generation-inference y endpoints, y los parametros de inferencia recomendados en la model card son temperature 0.01, top_p 0.9 y max_new_tokens 256, lo que sugiere que el modelo esta calibrado para salidas deterministas de JSON de llamada a herramientas. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ingles con foco en conversacion y agentes.
- Tool calling / function calling: seleccion de herramienta (91% Selection Accuracy en SakThai Bench v2) y generacion de argumentos (45,7% Arguments Accuracy).
- Deteccion de consultas sin herramienta aplicable (Held-Out Tool Accuracy del 87,8%).
- Modo de bajas temperaturas (0.01) para salidas deterministas y sin respuestas degeneradas (0 salidas degeneradas en el benchmark declarado).
- Respuestas directas sin invocar herramientas (ejemplo en la model card: «Who wrote Romeo and Juliet?»).
- Compatible con pipelines de agentes multi-paso a traves de salidas de llamada estructurada, aunque no se documenta razonamiento multi-paso profundo.
- Capacidades multilingues limitadas al ingles (language: en).
- No se declara vision, audio, thinking mode ni razonamiento matematico avanzado.

## Casos de uso

- Agentes locales en Raspberry Pi o dispositivos edge: el modelo ocupa aproximadamente 1 GB en pesos y puede ejecutarse con Ollama o llama.cpp en hardware sin GPU discreta, gestionando la seleccion de herramientas de un asistente domestico o de automatizacion local.
- Enrutamiento de herramientas en backends de bajo coste: con un 91% de Selection Accuracy sirve como primera capa que decide que API o funcion invocar antes de delegar la ejecucion a un modelo mayor, reduciendo coste por peticion.
- Asistentes conversacionales embebidos en aplicaciones moviles o de escritorio: su tamano permite distribuir los pesos junto al cliente y responder consultas como el tiempo o busquedas web mediante function calling sin conexion a un servidor.
- Clasificacion de intenciones y extraccion de parametros: aunque la exactitud de argumentos es del 45,7%, puede usarse como prefiltro para extraer entidades de la consulta y validar posteriormente con reglas o con un modelo superior.
- Prototipado rapido de pipelines de agentes con TGI o Transformers: el autor proporciona parametros de inferencia recomendados y compatibilidad con endpoints, lo que facilita integrarlo en pruebas de integracion continua antes de escalar a modelos de 1.5B o 3B de la misma familia.
- Deteccion de consultas fuera de dominio: con un 87,8% de Held-Out Tool Accuracy, sirve para decidir si una peticion debe responderse directamente o derivarse a una herramienta, evitando llamadas innecesarias.
- Evaluacion comparativa de tecnicas de SFT en modelos de 0,5B: el autor publica resultados versionados y un benchmark propio reproducible (SakThai Bench v2 con scorer multiset-selection-v2), lo que permite usarlo como linea base en experimentos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (SakThai Bench v2, 500 filas, scorer multiset-selection-v2):

| Metrica | Valor | Verificado |
|---|---|---|
| Selection Accuracy | 91,0% | true |
| Arguments Accuracy | 45,7% | true |
| Strict Accuracy | 45,7% | true |
| Held-Out Tool Accuracy | 87,8% | true |
| Degenerate Outputs | 0 | true |

Comparativa declarada por el autor dentro de la familia SakThai (mismas metricas del bench-v2 y BFCL v3 Non-Live AST):

| Modelo | Tamano | BFCL v3 AST | bench-v2 Selection | bench-v2 Strict |
|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B | 86,5% | no ejecutado | no ejecutado |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | 65,6% | 90,6% | 32,3% |
| sakthai-context-0.5b-merged-v8 | 0.5B | 47,6% | 84,4% | 32,0% |
| sakthai-context-0.5b-tools (este) | 0.5B | no disponible | 91,0% | 45,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,0-1,2 GB (494 millones de parametros mas cache de clave-valor y overhead).
- VRAM estimada con cuantizacion de 4 bits (si se convierte a GGUF): en torno a 0,4-0,5 GB; el repositorio no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4090) resulta sobrada; tambien ejecutable en CPU.
- Cabe en GPU consumer y en dispositivos sin GPU como Raspberry Pi (etiqueta explicita del autor), siempre que se emplee una build compatible con 4 bits.
- Opciones de despliegue: Transformers, text-generation-inference (etiqueta en el repo), endpoints compatibles, Ollama (etiqueta explicita) y llama.cpp si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools (este) | 494M | no disponible | 91,0% selection / 45,7% strict (bench-v2) | apache-2.0 | Hugging Face, safetensors |
| Qwen2.5-0.5B-Instruct (base) | ~494M | 32K (segun documentacion de Qwen, no en la informacion proporcionada) | no reportado en la informacion disponible | apache-2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v8 | 0.5B | no disponible | 84,4% selection / 32,0% strict (bench-v2) | apache-2.0 | Hugging Face |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | no disponible | 65,6% BFCL v3 AST / 90,6% selection / 32,3% strict | apache-2.0 | Hugging Face (adaptador LoRA) |

Frente a Qwen2.5-0.5B-Instruct, la ventaja de este modelo es el fine-tuning especifico para seleccion de herramientas y el benchmark propio; frente a los modelos mayores de la misma familia SakThai, sacrifica exactitud estricta de argumentos a cambio de un consumo de memoria inferior a 1 GB.

## Limitaciones y advertencias

- Exactitud de argumentos moderada (45,7%), por lo que no es adecuado para tareas donde los parametros de la llamada deban ser exactos sin validacion adicional.
- Dispone unicamente de ingles como idioma soportado (language: en); no hay garantia de comportamiento en castellano u otros idiomas.
- No se documenta la longitud de contexto real ni la composicion del dataset de entrenamiento, lo que dificulta estimar el riesgo de sobreajuste al dominio del bench-v2.
- Los resultados de benchmarks son declarados por el autor y se refieren a un benchmark propio, no a conjuntos estandar como BFCL; la comparabilidad con otros modelos es limitada.
- Riesgo de alucinacion inherente a un modelo de 0,5B: no se recomienda usar sus respuestas directas sin verificacion en contextos criticos.
- Riesgo de sesgos heredados del modelo base Qwen2.5-0.5B-Instruct; no se documentan analisis de sesgo.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio consta de 1.0 GB con pesos en safetensors; no se ofrecen cuantizaciones GGUF precalculadas pese a la etiqueta de Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo flagship 3B de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo 1.5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B recomendado de la familia: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada

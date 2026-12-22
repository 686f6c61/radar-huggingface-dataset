# Nanthasit/sakthai-context-0.5b-tools-sft-v7

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v7 es un adaptador LoRA (PEFT) de 0,5 mil millones de parámetros construido sobre Qwen/Qwen2.5-0.5B-Instruct y desarrollado por Nanthasit (House of Sak). Su propósito es especializar un modelo pequeño en inglés para la generación de llamadas a herramientas (tool calling / function calling) con un enfoque declarado de "zero-leak" en los datos de entrenamiento. El problema que aborda es el de disponer de un modelo de 0,5B capaz de seleccionar herramientas y emitir argumentos estructurados en entornos con recursos muy limitados (edge, CPU o GPU de gama de entrada).

El modelo se ha entrenado mediante SFT con QLoRA (rango 16, rslora) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con 8.744 pares de entrenamiento y 494 de evaluación, en una única Tesla T4 de Google Colab (fp16, batch 2x8, secuencia 1536, 3 épocas, LR 0,0002). Su relevancia actual radica en que demuestra que un adaptador de bajo coste sobre un modelo de 0,5B puede alcanzar un 84,2 % de selección global de herramientas en el benchmark propio SakThai Bench v2, aunque con una precisión estricta de argumentos mucho más baja (30,7 %).

Se distribuye como adaptador PEFT (no como pesos fusionados), con tokenizer, plantilla de chat y registros de entrenamiento incluidos en el repositorio. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | 0,5B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (secuencia de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | No disponible (entrenamiento en fp16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) + config, tokenizer y plantilla de chat |
| Libreria | PEFT (entrenado con TRL) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Datasets | Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), Nanthasit/sakthai-bench-v2 |
| Estado | Experimental (EXP v7) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros, y aplica un ajuste fino supervisado (SFT) mediante QLoRA con rango 16 y rslora, gestionado con TRL y PEFT. El entrenamiento se realizó en Google Colab sobre una Tesla T4 en fp16, con batch efectivo 2x8, longitud de secuencia 1536, 3 épocas, tasa de aprendizaje 0,0002 y un sobremuestreo paralelo x3 (parallel oversample x3) para reforzar las llamadas a herramientas en paralelo.

Los datos provienen de Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con 8.744 pares de entrenamiento y 494 de evaluación, en inglés y con una política declarada de "zero-leak" (sin filtración de datos de evaluación al entrenamiento). El entrenamiento duró 4.478,4 segundos sin eventos NaN y alcanzó una precisión de token en evaluación del 87,34 % en el checkpoint-702. La evaluación del benchmark se realizó sobre el modelo fusionado en fp16 (500 casos), con 0 salidas degeneradas. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; la aportación principal es la especialización en tool calling de un modelo de 0,5B mediante un adaptador de bajo coste.

## Capacidades

- Generación de texto conversacional en inglés sobre la base Qwen2.5-0.5B-Instruct.
- Tool calling y function calling: selección de herramientas y emisión de argumentos estructurados.
- Soporte de llamadas a herramientas en paralelo (reforzado con sobremuestreo x3 durante el entrenamiento).
- Capacidad de agente en un solo paso de selección de herramienta; el razonamiento multi-paso no está documentado.
- Generalización a herramientas no vistas en entrenamiento: 82,9 % de selección en el conjunto held-out (n=41).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutado de herramientas en asistentes ligeros: el modelo selecciona la función adecuada entre un conjunto de herramientas definidas y emite los argumentos en formato estructurado, adecuado para agentes desplegados en dispositivos con pocos recursos gracias a su tamaño de 0,5B.
- Automatización de flujos de trabajo en edge: al ejecutarse en aproximadamente 1 GB según la familia SakThai, puede integrarse en entornos con CPU o GPU de gama de entrada para decidir qué API invocar en cada turno.
- Clasificación y despacho de intenciones en pipelines de backend: con un 84,2 % de selección global en SakThai Bench v2, sirve como primera etapa de enrutado antes de invocar servicios externos.
- Prototipado rápido de agentes con function calling: al ser un adaptador PEFT sobre Qwen2.5-0.5B-Instruct, permite experimentar con bajo coste de cómputo y de almacenamiento antes de escalar a modelos mayores de la familia (1.5B o 3B).
- Evaluación comparativa de técnicas de SFT para tool calling: el repositorio incluye train_log.json y v7_t4_fp16_eval.json, lo que facilita reproducir y comparar configuraciones de QLoRA en un entorno de una sola T4.
- Filtrado previo en sistemas de atención al cliente: puede decidir qué herramienta de consulta (pedidos, facturación, estado) activar a partir del mensaje del usuario, delegando la respuesta final a un modelo mayor.
- Investigación sobre generalización a herramientas no vistas: el resultado held-out del 82,9 % lo hace útil como punto de partida para estudiar la transferencia a esquemas de herramientas nuevos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre SakThai Bench v2 (multiset-selection-v2, 500 casos, modelo fusionado en fp16):

| Metrica | Valor |
|---|---|
| Overall Selection | 84,2 % |
| Overall Strict / Args | 30,7 % |
| Partial Arguments | 41,2 % |
| Held-Out Tools (n=41) | 82,9 % |
| Salidas degeneradas | 0 |

Comparación dentro de la familia SakThai (según la model card del autor):

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3 % | 89,4 % | 34,0 % |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | 32,3 % |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | no disponible |
| sakthai-context-0.5b-tools-sft-v7 (este) | 0,5B | Adaptador LoRA | no disponible | 84,2 % | 30,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos, y la familia SakThai indica que la variante fusionada de 0,5B "runs in about 1 GB".
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 en fp16; para inferencia cabe en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU consumer: sí, en modelos de gama de entrada; también es viable en CPU con cuantización, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador con la librería PEFT; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, y no hay GGUF publicado para este adaptador concreto (la familia sí ofrece GGUF en variantes fusionadas de 3B).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 0.5B tools-sft-v7 (este) | 0,5B (adaptador) | No disponible | 84,2 % selection / 30,7 % strict (bench-v2) | Apache 2.0 | Adaptador PEFT en HF |
| SakThai 0.5B merged-v8 | 0,5B (pesos completos) | No disponible | 84,4 % selection; BFCL v3 AST 47,6 % | Apache 2.0 | Pesos completos en HF |
| SakThai 1.5B tools-sft-v7 | 1,5B (adaptador) | No disponible | 90,6 % selection / 32,3 % strict; BFCL v3 AST 65,6 % | Apache 2.0 | Adaptador PEFT en HF |
| SakThai 3B merged-v6 | 3B (pesos completos) | No disponible | 89,4 % selection / 34,0 % strict; BFCL v3 AST 77,3 % | Apache 2.0 | Pesos completos + GGUF en HF |

La comparativa con modelos externos a la familia (por ejemplo, otros modelos de 0,5B especializados en function calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Precisión estricta de argumentos baja: 30,7 % en Overall Strict / Args y 41,2 % en argumentos parciales, lo que implica que los argumentos generados fallan con frecuencia aunque la herramienta seleccionada sea correcta.
- Sesgos conocidos: no se documentan; el entrenamiento es exclusivamente en inglés y sobre un dataset propio del autor, lo que puede introducir sesgos de dominio.
- Riesgo de alucinación: no evaluado de forma explícita; el benchmark solo mide selección de herramientas y argumentos, no la veracidad del texto generado.
- Limitación de idioma: solo inglés (en); no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto: no documentada en la model card; la secuencia de entrenamiento fue de 1536 tokens, por lo que contextos más largos no están validados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe verificarse.
- Estado experimental (EXP v7): los benchmarks son declarados por el autor y no están verificados (verified: false); el modelo es un adaptador PEFT, no pesos fusionados, por lo que requiere el modelo base para su uso.
- Existen versiones posteriores en la familia (0.5b-tools-sft-v10 y 0.5b-merged-v9), lo que sugiere que v7 puede estar superado.
- No hay cuantizaciones publicadas ni soporte documentado en motores de inferencia como llama.cpp u Ollama para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version posterior (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Version posterior (fusionada): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Perfil del autor: https://huggingface.co/Nanthasit

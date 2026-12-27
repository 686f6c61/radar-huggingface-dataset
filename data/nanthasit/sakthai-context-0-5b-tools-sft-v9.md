# Nanthasit/sakthai-context-0.5b-tools-sft-v9

## Resumen

SakThai Context 0.5B — Tool-Calling QLoRA v9 es un adaptador LoRA (PEFT) para generación de texto orientado a *tool calling*, desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se trata de la novena iteración de la línea de adaptadores de 0.5B de la familia SakThai, entrenada con QLoRA de 4 bits (NF4, rango 16) sobre el conjunto de datos sakthai-cycle-suite-v1 v1.7.0, en inglés y con verificación de fugas de datos.

El modelo aborda un problema muy concreto: dotar a un modelo de 0.5B parámetros de una capacidad fiable de selección e invocación de herramientas (function calling) en entornos con recursos muy limitados. Su relevancia radica en que demuestra que un adaptador de bajo coste sobre un modelo pequeño puede alcanzar métricas competitivas en benchmarks externos de tool calling como BFCL v3 (51,05 % en AST global, 75,75 % en selección no-live), con un entrenamiento de menos de dos horas en una GPU T4.

Al ser un adaptador LoRA y no un modelo de pesos completos, requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador, lo que reduce el almacenamiento y facilita el ajuste fino posterior, pero exige infraestructura compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (QLoRA 4-bit NF4, rango 16) |
| Parametros totales | 0,5B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; el entrenamiento usó secuencia de 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantización 4-bit NF4) sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El entrenamiento se realizó con la librería TRL (SFT) en una GPU Kaggle T4, en precisión fp16, con tamaño de batch 1×16, longitud de secuencia 1024, 2 épocas y tasa de aprendizaje 2e-4. El proceso duró 1 hora y 38 minutos, con una pérdida final de entrenamiento de 0,744 y una precisión de tokens en evaluación de 0,912, sin valores NaN ni fugas de datos detectadas.

El conjunto de datos empleado es sakthai-cycle-suite-v1 en su versión v1.7.0, orientado específicamente a tool calling y verificado contra fugas. La model card advierte explícitamente de que la pista `irrelevance_near_miss` de dicho dataset contiene nombres de herramientas tomados de funciones de BFCL v3 (19 de 33 nombres, 15 de ellos exclusivos del test de irrelevancia de BFCL) y 92 preguntas muy similares a prompts de BFCL, lo que probablemente infla la métrica de irrelevancia. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling: selección de herramientas y generación de llamadas en formato estructurado.
- Manejo de preguntas de irrelevancia (decidir no invocar ninguna herramienta cuando procede).
- Razonamiento multi-paso limitado, heredado del modelo base.
- Capacidad multilingüe: solo inglés declarado; no se garantiza soporte de otros idiomas.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador selecciona qué función invocar a partir de un catálogo de herramientas, con una tasa de selección del 83,8 % en sakthai-bench-v2, adecuado para asistentes de bajo coste en dispositivos con poca memoria.
- Automatización de agentes en el edge: al ocupar aproximadamente 1 GB en pesos completos fusionados (según la comparativa de la familia), puede desplegarse en dispositivos con recursos limitados para tareas de invocación de API sencillas.
- Clasificación y extracción de parámetros en pipelines de datos: el modelo puede usarse para convertir lenguaje natural en llamadas JSON a funciones internas, integrándose en flujos de automatización.
- Prototipado rápido de function calling: gracias a su tamaño reducido y a la licencia Apache 2.0, es útil para experimentar con esquemas de herramientas antes de escalar a modelos mayores.
- Filtro de irrelevancia en sistemas de diálogo: con un 67,08 % en BFCL v3 Irrelevance (posiblemente inflado, según el autor), puede actuar como primera capa para descartar peticiones que no requieren herramienta.
- Evaluación comparativa de adaptadores: sirve como referencia de la familia SakThai para medir el impacto de cambios en el dataset de entrenamiento (v8 vs v9) en métricas de selección y AST.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,8 |
| SakThai Bench v2 | Overall Strict | 30,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (n=1240) | Non-Live Selection | 75,75 |
| BFCL v3 (n=1240) | Non-Live AST | 44,25 |
| BFCL v3 (n=1240) | Overall AST | 51,05 |
| BFCL v3 (n=1240) | Irrelevance | 67,08 |

Comparación interna declarada frente a 0.5b-v8: held-out 85,4 % (frente a 78,0), irrelevancia BFCL 67,08 % (salto notable), AST 44,25 (frente a 47,6) y selección en bench-v2 83,8 % (frente a 84,4).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en pesos completos fusionados (dato de la comparativa de la familia para el modelo 0.5B); para el adaptador LoRA, la memoria depende del modelo base cargado en fp16 o cuantizado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una Kaggle T4.
- Cabe en GPU de consumo: sí, en GTX/RTX de gama media y baja, así como en CPU con llama.cpp si se fusiona y cuantiza.
- Opciones de despliegue: PEFT/Transformers para cargar el adaptador; vLLM, TGI, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF (no se documenta un GGUF oficial para este adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v9 (este) | 0,5B | Adaptador LoRA | 44,25 % | 83,8 % | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | Apache 2.0 |

Dentro de la familia, el modelo v9 sacrifica algo de AST frente al 0.5B fusionado v8 a cambio de una mejora sustancial en held-out tools (85,4 % frente a 78,0) e irrelevancia BFCL. Para mayor precisión en tool calling, la familia recomienda el modelo de 3B (86,5 % AST).

## Limitaciones y advertencias

- La puntuación de irrelevancia BFCL (67,08 %) está probablemente inflada por contaminación del dataset de entrenamiento con nombres de funciones y prompts de BFCL v3; el propio autor la considera una cota superior hasta que se reevalúe con una pista descontaminada.
- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- Al ser un adaptador LoRA, no es autónomo: requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar PEFT, lo que añade complejidad de despliegue frente a un modelo fusionado.
- El tamaño de 0,5B implica capacidad de razonamiento limitada y mayor riesgo de alucinación en tareas complejas o multi-paso.
- El rendimiento en AST (44,25 % no-live, 51,05 % global) es modesto comparado con modelos de mayor tamaño de la misma familia.
- Las métricas declaradas no están verificadas (marcadas como `verified: false`).
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribución y las condiciones de la licencia del modelo base Qwen2.5-0.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo recomendado 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo recomendado 0.5B fusionado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit

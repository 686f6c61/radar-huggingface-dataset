# Nanthasit/sakthai-context-1.5b-tools-sft-v8

## Resumen

SakThai Context 1.5B Tools SFT v8 es un adaptador LoRA (entrenado con QLoRA de 4 bits, rango 16) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit (House of Sak) y orientado especificamente a tool calling en ingles. Se trata de un fine-tune de tipo SFT (supervised fine-tuning) realizado con la libreria TRL sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su version v1.8.0, que incorpora la pista `parallel_complete` (400 filas de peticiones multiparte con valores explicitos por parte).

El modelo es relevante como caso de estudio de ingenieria de fine-tuning en un presupuesto minimo: se entreno en una unica GPU Kaggle T4 con precision fp16, batch 1x16, secuencia de 1024 tokens y 2 epocas, con un learning rate de 2e-4. Su interes tecnico radica en que el propio autor lo marca como **rechazado** para su tamano: la incorporacion de `parallel_complete` diluyo el rendimiento en BFCL v3 a 1.5B (55,3 % AST frente al 65,6 % de la version v7), por lo que v7 sigue siendo la mejor variante de 1.5B de la familia.

La ficha documenta un adaptador experimental de 0,1 GB de repositorio, con 30 descargas y 0 likes en el momento de la consulta, y con resultados de benchmark declarados por el autor pero no verificados externamente (`verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (QLoRA 4-bit NF4, rango 16) |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA es un subconjunto de parametros entrenables, no se detalla el numero exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencia 1024; el contexto nativo de Qwen2.5-1.5B-Instruct no se indica en la ficha) |
| Tipos de cuantizacion | no disponible (entrenamiento en QLoRA 4-bit NF4; no se listan formatos de cuantizacion para inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantizacion 4-bit NF4) sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizo con la libreria TRL en una unica GPU Kaggle T4, en precision fp16, con batch efectivo 1x16, longitud de secuencia 1024, 2 epocas y learning rate 2e-4.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 en su version v1.8.0, que incluye todas las pistas de v1.7.0 mas la pista `parallel_complete` (400 filas) disenada para atacar los fallos de `missing_call`, `extra_call` y `value-drift` en peticiones multiparte. El autor etiqueta el entrenamiento como "zero-leak" y "English-only". No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO (el pipeline indicado es SFT con LoRA/RSLoRA/QLoRA).

## Capacidades

- Generacion de texto conversacional en ingles con soporte de tool calling / function calling.
- Seleccion de herramientas (tool selection) con puntuacion declarada del 90,4 % en sakthai-bench-v2 y 77,12 % en BFCL v3 Non-Live Selection.
- Generacion de llamadas en formato AST (argumentos estructurados) con 55,31 % en BFCL v3 Non-Live AST.
- Soporte de llamadas paralelas (parallel tool calls), con una puntuacion de seleccion paralela del 83,3 % segun la model card.
- Razonamiento multiparte: la pista `parallel_complete` se entreno especificamente para peticiones con multiples partes y valores explicitos por parte.
- Capacidad de generalizacion a herramientas no vistas: 90,2 % en Held-Out Tools (n=41).
- Capacidad multilingue: limitada al ingles segun la etiqueta `language: en`.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Enrutamiento de herramientas en asistentes conversacionales: el modelo selecciona la funcion adecuada a partir de un catalogo de herramientas con un 90,4 % de acierto declarado en sakthai-bench-v2, lo que lo hace util como capa de decision en un pipeline donde la ejecucion la realiza un componente separado.
- Agentes ligeros en el borde (edge) con presupuesto de VRAM reducido: al ser un adaptador LoRA sobre un modelo de 1.5B, puede desplegarse en GPUs de consumo o incluso CPU con cuantizacion, gestionando llamadas a APIs externas sin salir del dispositivo.
- Extraccion estructurada de parametros en formularios y pipelines de datos: la pista `parallel_complete` entrena explicitamente la generacion de valores por parte en peticiones multiparte, util para convertir texto libre en llamadas JSON con argumentos.
- Evaluacion comparativa de tecnicas de fine-tuning: el modelo sirve como referencia reproducible de QLoRA r16 sobre Qwen2.5-1.5B con 2 epocas en una T4, util para investigar el efecto de pistas de datos adicionales en el rendimiento de tool calling.
- Prototipado rapido de integraciones function calling en entornos de desarrollo: al ser un adaptador PEFT, se puede cargar sobre el modelo base sin duplicar pesos, facilitando pruebas A/B entre versiones (v7 frente a v8) con el mismo backend de inferencia.
- Base para destilacion o como punto de partida de fine-tunes posteriores: el autor documenta la familia completa (0.5B, 1.5B, 3B) con puntuaciones publicadas, lo que permite usar este adaptador como baseline en experimentos de escalado de tamano.
- Filtrado de relevancia de herramientas (irrelevance detection): aunque la puntuacion de irrelevancia (70,0 %) esta marcada como probablemente inflada por contaminacion del dataset, el modelo incorpora comportamiento de rechazo de llamadas irrelevantes que puede evaluarse en entornos controlados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (todos con `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,4 |
| SakThai Bench v2 | Overall Strict | 31,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 |
| SakThai Bench v2 | Partial | 48,3 |
| SakThai Bench v2 | Degen | 0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 77,12 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 55,31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 60,08 |
| BFCL v3 (n=1240) | Overall Selection | 77,34 |
| BFCL v3 (n=1240) | Irrelevance | 70,0 (marcado como probablemente inflado) |

Comparacion interna con la version anterior de la familia (misma evaluacion en Colab, segun el autor):

| Modelo | BFCL v3 Selection | BFCL v3 AST | bench-v2 Selection |
|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v8 (este) | 77,1 | 55,3 | 90,4 |
| sakthai-context-1.5b-tools-sft-v7 | 88,4 | 65,6 | 90,6 |

El autor concluye que v8 queda **rechazado** a 1.5B porque la pista `parallel_complete` diluyo el rendimiento en BFCL respecto a v7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia del modelo base (Qwen2.5-1.5B-Instruct en fp16) se situa en torno a 3-4 GB de VRAM, y con cuantizacion 4-bit en torno a 1-2 GB; el adaptador LoRA anade una fraccion minima (repositorio de 0,1 GB).
- GPU recomendadas: el autor entreno en una unica Kaggle T4 (16 GB). Para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; tambien cabe en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de VRAM en fp16 o 2 GB en 4-bit.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador con la libreria `peft`. No se documentan conversiones a GGUF ni soporte verificado en llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparacion con otras variantes de la misma familia SakThai (datos declarados por el autor):

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 Selection | Estado |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3 % | 89,4 % | Flagship recomendado |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65,6 % | 90,6 % | Mejor 1.5B recomendado |
| sakthai-context-1.5b-tools-sft-v8 (este) | 1.5B | Adaptador LoRA | 55,3 % | 90,4 % | Rechazado a 1.5B |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47,6 % | 84,4 % | Opcion edge (~1 GB) |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores (por ejemplo, otros fine-tunes de tool calling sobre Qwen2.5-1.5B), por lo que esa comparacion se considera no disponible.

## Limitaciones y advertencias

- El autor marca explicitamente el modelo como **rechazado** para su tamano: rinde peor que la version v7 en BFCL v3 (55,3 % frente a 65,6 % AST) y solo iguala en bench-v2. No se recomienda su uso en produccion frente a v7.
- La puntuacion de irrelevancia de BFCL (70,0 %) esta marcada por el autor como **probablemente inflada** por contaminacion: el dataset de entrenamiento v1.8.0 incluye 19 nombres de herramientas de BFCL v3 (15 de ellos solo presentes en el test de irrelevancia) y 92 preguntas muy similares a prompts de BFCL. Debe leerse como cota superior hasta re-medirse con una pista descontaminada.
- Todos los resultados de benchmark tienen `verified: false`: son datos declarados por el autor, no verificados por un tercero.
- El modelo esta entrenado solo en ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- La puntuacion "Overall Strict" de sakthai-bench-v2 es baja (31,0 %), lo que sugiere que la generacion exacta de argumentos es fragil pese a la alta seleccion de herramientas.
- Riesgo de alucinacion en llamadas a funciones no documentado explicitamente, pero inherente a un modelo de 1.5B entrenado con SFT sobre un dataset propio y no verificado.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen2.5-1.5B-Instruct.
- Para desplegar el adaptador es obligatorio cargar el modelo base Qwen2.5-1.5B-Instruct; el repositorio solo contiene los pesos LoRA (0,1 GB), no un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada 1.5B (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Opcion edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function Calling Leaderboard (dataset de evaluacion): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard

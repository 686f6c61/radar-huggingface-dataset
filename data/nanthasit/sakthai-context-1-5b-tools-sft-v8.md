# Nanthasit/sakthai-context-1.5b-tools-sft-v8

## Resumen

SakThai Context 1.5B — Tool-Calling QLoRA v8 es un adaptador LoRA de la familia SakThai orientado a la llamada a herramientas (*tool calling*) en inglés, construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (1.5B parámetros). Lo desarrolla Nanthasit (House of Sak) y se entrena mediante QLoRA de 4 bits (NF4, rango 16) sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1 v1.8.0, que incorpora la pista `parallel_complete` (400 filas de peticiones multiparte) respecto a la versión anterior.

La relevancia de esta ficha es sobre todo documental: el propio autor marca el modelo como rechazado y superado por la versión v7 de la misma familia, ya que el 1.5B no absorbió bien la pista de llamadas paralelas y perdió rendimiento en BFCL v3 (55,31 % de AST no-live macro frente al 65,6 % de v7). Publica, eso sí, puntuaciones detalladas y reproducibles en SakThai Bench v2 y en el Berkeley Function-Calling Leaderboard v3 (n=1240), lo que permite evaluar con precisión qué se gana y qué se pierde al añadir `parallel_complete` en un modelo de 1,5B.

Se distribuye como adaptador PEFT (no como pesos completos), con licencia Apache 2.0, tamaño de repositorio de 0,1 GB, 109 descargas y 0 *likes*. El modelo usa etiquetas think internas del base solo si el autor las menciona; la model card no las detalla, por lo que no se asumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base); tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con secuencia de 1024 tokens) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 (r16); opciones de cuantizacion de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA (4 bits NF4, rango 16) de Qwen/Qwen2.5-1.5B-Instruct, entrenado con TRL sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su versión v1.8.0. Esa versión añade la pista `parallel_complete` (400 filas con peticiones multiparte y valores explícitos por parte, dirigida a corregir fallos de `missing_call`, `extra_call` y *value-drift*) sobre todas las pistas heredadas de v1.7.0. El entrenamiento se realizó en una única GPU Kaggle T4, en fp16, con *batch size* 1x16, secuencia de 1024 tokens, 2 épocas, llamadas paralelas x2 y tasa de aprendizaje 2e-4.

El objeto del ajuste es exclusivamente la generación de llamadas a herramientas en inglés, con enfoque *zero-leak* (sin filtraciones del conjunto de evaluación). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; el propio autor señala que, a 1.5B, la pista `parallel_complete` diluyó el rendimiento en BFCL, lo que motivó el rechazo de esta versión frente a v7 (misma comprobación de evaluación reproduce 88,4/65,6 en v7, lo que descarta un artefacto de plataforma).

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen2.5-1.5B-Instruct (capacidad general heredada).
- Tool calling / function calling: seleccion de herramientas y generacion de argumentos, incluido soporte de llamadas paralelas (entrenado con `parallel_complete`).
- Razonamiento de varios pasos encadenado a llamadas a herramientas (uso como agente en el sentido de seleccionar y emitir llamadas).
- Gestion de casos de irrelevancia (no invocar herramienta cuando no procede), aunque la puntuacion esta inflada segun el autor.
- Conversacional en ingles (pipeline text-generation, task conversational).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.
- No se documentan idiomas distintos del ingles.

## Casos de uso

- Enrutado de herramientas en un asistente interno de bajo coste: dado un catalogo de funciones (por ejemplo, consultas a base de datos o APIs REST), el modelo elige la herramienta correcta y genera los argumentos en JSON, con un coste de inferencia muy bajo por ser un adaptador sobre un modelo de 1,5B.
- Agentes de automatizacion de tareas con llamadas paralelas: para peticiones multiparte ("consulta el precio de A, B y C"), la pista `parallel_complete` de v1.8.0 esta pensada para reducir llamadas omitidas o sobrantes, aunque el autor advierte de que en 1.5B el efecto neto es negativo en BFCL.
- Evaluacion de tecnicas de ajuste QLoRA en entornos limitados: el entrenamiento se hizo en una unica GPU T4, por lo que este adaptador sirve como caso de estudio reproducible para investigar como afecta una pista nueva al rendimiento de tool calling.
- Prototipado de pipelines de function calling antes de pasar a un modelo mayor: permite validar esquemas de herramientas, prompts y flujos de ejecucion en local con ~1,5B parametros y licencia Apache 2.0.
- Generacion de ejemplos sinteticos de llamadas a herramientas para aumentar un dataset propio: con 90,4 % de seleccion en SakThai Bench v2, puede usarse para filtrar y ampliar conjuntos de entrenamiento con supervision humana posterior.
- Investigacion sobre contaminacion de benchmarks: el autor publica un aviso sobre la inflacion del 70,0 % en irrelevancia por nombres de herramientas compartidos con BFCL v3, lo que convierte a este modelo en un caso practico para disenar pruebas de descontaminacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,4 % |
| SakThai Bench v2 | Overall Strict | 31,0 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 % |
| SakThai Bench v2 | Partial | 48,3 % |
| SakThai Bench v2 | Degenerados | 0 |
| BFCL v3 (n=1240) | Non-Live Selection | 77,12 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 55,31 % |
| BFCL v3 (n=1240) | Overall AST | 60,08 % |
| BFCL v3 (n=1240) | Irrelevancia | 70,0 % (según el autor, probablemente inflado) |

Comparacion declarada por el autor frente a la version v7 de la misma familia: BFCL non-live 77,1 / 55,3 en v8 frente a 88,4 / 65,6 en v7; SakThai Bench v2 equivalente (90,4 frente a 90,6 de seleccion, 90,2 de *held-out* en ambos, 83,3 en seleccion de llamadas paralelas). No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,1 GB), por lo que es necesario cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 1,5B en fp16 se puede asumir como referencia el rango habitual de pocos GB, y menos aun con cuantizacion del modelo base (dato no declarado).
- GPU de entrenamiento declarada: una unica GPU Kaggle T4, fp16, batch 1x16, secuencia 1024.
- No se indican GPU recomendadas de inferencia (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: no se documentan en la model card; dado que es un adaptador PEFT, debe cargarse con la libreria `peft` sobre el modelo base (no se ofrecen pesos GGUF de este adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano · tipo | BFCL v3 AST | bench-v2 sel | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v8 (este) | 1.5B · adaptador LoRA | 55,3 % | 90,4 % | Apache 2.0 | Rechazado, superado por v7 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B · adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 | Recomendado (mejor 1.5B) |
| sakthai-context-3b-merged-v6 | 3B · pesos completos + GGUF | 77,3 % | 89,4 % | Apache 2.0 | Flagship de la familia |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6 % | 84,4 % | Apache 2.0 | Recomendado para edge (~1 GB) |

Segun la propia tabla del autor, la comparativa se limita a la familia SakThai; no se dispone de comparaciones frente a otros modelos externos de tool calling en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo rechazado y superado**: el autor recomienda usar sakthai-context-1.5b-tools-sft-v7 en su lugar; v8 se publica como evidencia del efecto negativo de `parallel_complete` a 1,5B.
- **Puntuacion de irrelevancia inflada**: el 70,0 % de BFCL irrelevance esta, segun el autor, probablemente inflado porque el dataset de entrenamiento (v1.8.0) incluye nombres de herramientas de BFCL v3 (19 de 33, de los cuales 15 aparecen solo en la prueba de irrelevancia) y 92 preguntas muy cercanas a los prompts de BFCL. Debe leerse como cota superior hasta re-medirlo con una pista descontaminada.
- **Solo ingles**: no hay soporte multilingue documentado.
- **Riesgo de alucinacion de argumentos**: el 31,0 % de *strict* en SakThai Bench v2 y el 55,31 % de AST en BFCL indican que, aunque la seleccion de herramienta es alta, la generacion exacta de argumentos falla con frecuencia.
- **Es un adaptador, no un modelo completo**: requiere descargar y cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct; sin el, no funciona.
- **Resultados no verificados**: todos los valores del model-index figuran con `verified: false` y fueron obtenidos en Kaggle T4; no hay reproduccion independiente publicada.
- **Licencia**: Apache 2.0 permite uso comercial, pero se hereda tambien la licencia y los terminos del modelo base Qwen2.5-1.5B-Instruct.
- La longitud de contexto de inferencia y las opciones de cuantizacion no estan documentadas en la informacion disponible; no asumir valores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Version recomendada (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Version edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Benchmark BFCL v3 (referencia externa): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard

# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF es una cuantizacion GGUF de un ajuste fino experimental del modelo denso MiniCPM5-2B (en su variante heretic-abliterated de insraq), publicada por el usuario Lucasgitguy-co. El modelo resultante tiene 2.516.756.480 parametros y esta orientado a generacion de texto en ingles, con soporte para llama.cpp y un flujo de uso pensado para el entorno de agentes Pi (tool calling sobre tareas de software aisladas).

El propio autor documenta que la release gate fallo: el entrenamiento no mejoro el rendimiento en las tareas Pi retenidas respecto al modelo de partida (1/3 en ambos casos) y degrada las metricas de civismo y respuestas directas (de 9/14 a 4/14). Se publica tal cual para que el resultado sea inspeccionable, y la recomendacion explicita del autor es usar el modelo base como opcion mas segura.

Su interes practico reside en dos aspectos: por un lado, es un ejemplo transparente de evaluacion negativa de un fine-tuning (con metricas de partida y de llegada publicadas); por otro, incluye cuantizaciones dinamicas propias con matriz de importancia (imatrix) y tablas de divergencia KL frente a BF16, utiles para quien quiera reproducir el metodo o evaluar el impacto de la cuantizacion en un modelo de ~2,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la arquitectura de MiniCPM5-2B; adaptadores LoRA de atencion fusionados en los pesos) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: Q4_K_M (usado en el ejemplo de servidor) y variantes dinamicas `dyn-Q3_K_M`, `dyn-Q4_K_M`, `dyn-Q5_K_M` con imatrix |
| Idiomas soportados | Ingles (tag `language: en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su padre, insraq/MiniCPM5-2B-heretic-abliterated (revision `8d83eaf42e30f4e4f164b8685be0ecdccd8ef0d8`). Sobre esa base se entrenaron adaptadores LoRA de atencion durante 96 actualizaciones, que posteriormente se fusionaron en los pesos. El ajuste utilizo 11 turnos Pi verificados y 896 ejemplos filtrados del dataset NousResearch/arete-data-pairs, junto con los datasets harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. Los rollouts Pi se ejecutaron sobre tareas de software aisladas con verificadores ocultos, y el checkpoint emplea respuestas de profesor existentes.

El autor publica ademas un metodo propio de cuantizacion dinamica (`lvw-calibrate`), inspirado en las dynamic quants de Unsloth pero no afiliado a ellas. Los ficheros `*-dyn-*.gguf` se generan con una matriz de importancia (`imatrix.gguf`) derivada de un conjunto de calibracion propio y asignan mas bits a embeddings, salida, atencion V, FFN down y bloques de borde. La divergencia KL frente a BF16 en texto retenido no visto por la imatrix es de 0,126952 (dyn-Q3_K_M), 0,037301 (dyn-Q4_K_M) y 0,009348 (dyn-Q5_K_M), frente a 0,20792, 0,054795 y 0,015828 de las cuantizaciones planas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Tool calling para el entorno Pi: la model card reporta 11 llamadas a herramienta Pi validas en la medicion local.
- Ejecucion de tareas de software en entornos aislados con verificadores ocultos (capacidad objetivo del ajuste, aunque el resultado medido no mejoro respecto al modelo base).
- Razonamiento interno: la model card menciona que en las mediciones el presupuesto de 128 tokens se consumio en razonamiento oculto (etiquetas think), lo que dejo respuestas vacias en parte de las preguntas.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Vision y audio: no disponibles.
- Modo thinking: presente de forma implicita (etiquetas think), sin control documentado de activacion/desactivacion.

## Casos de uso

- Evaluacion de fine-tuning y reproducibilidad: el modelo sirve como caso de estudio de una release gate fallida, con metricas de partida y de llegada publicadas, para disenar protocolos de evaluacion mas robustos antes de publicar adaptadores.
- Referencia para cuantizacion dinamica con imatrix: los ficheros `dyn-*` y las tablas de KLD permiten comparar el impacto de la cuantizacion en un modelo de ~2,5B y reproducir el metodo `lvw-calibrate` sobre otros modelos.
- Prototipado local de agentes con llama.cpp: el ejemplo `llama-server -hf ... --jinja -c 8192` permite levantar un endpoint compatible con OpenAI en una maquina de gama media para probar flujos de tool calling Pi sin depender de la nube.
- Pruebas de integracion de proveedores Pi: el modelo se registra como `local/pi-moe` en `pi-models.json`, util para validar la configuracion del cliente y el formato de llamadas a herramientas antes de conectar un modelo mayor.
- Banco de pruebas de cuantizacion en consumer GPU: con 1,3-2,0 GiB por fichero, es adecuado para medir throughput y latencia (la model card reporta 17,72 tokens/s de extremo a extremo en respuestas civicas abiertas) en GPUs de 8-12 GB.
- Investigacion sobre alineamiento y refusal: al derivar de una variante abliterated, puede usarse para estudiar el efecto de los adaptadores de atencion sobre comportamiento de rechazo, siempre que se respeten las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

La model card publica mediciones locales de piloto (no benchmarks estandar como MMLU o HumanEval):

| Medicion local | Dense (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas con letra / 14 | 9 | 4 |
| Llamadas a herramienta Pi validas | 12 | 11 |

Notas del autor: las filas del cuestionario subestiman el resultado porque el modo thinking no se desactivo en esa medicion; 5 de 14 respuestas (dense) y 10 de 14 (esta release) volvieron vacias al consumirse el presupuesto de 128 tokens en razonamiento oculto. La fila de tareas Pi no se ve afectada. El runtime usado fue `version: 1.0.0-dev (build 1, commit ad9d9e8)`, compilado con GNU 14.2.0 para Linux x86_64, con un throughput observado de 17,71723477617761 tokens generados por segundo en respuestas civicas abiertas.

Divergencia KL frente a BF16 (menor es mejor):

| Fichero | MiB | KLD | Plano MiB | KLD plano |
|---|---:|---:|---:|---:|
| `dyn-Q3_K_M` | 1334,2 | 0,126952 | 1231,6 | 0,20792 |
| `dyn-Q4_K_M` | 1657,1 | 0,037301 | 1489,0 | 0,054795 |
| `dyn-Q5_K_M` | 1982,0 | 0,009348 | 1724,3 | 0,015828 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,3 GiB (dyn-Q3_K_M) y ~2,0 GiB (dyn-Q5_K_M) solo para pesos; anadir margen para la cache KV segun contexto (el ejemplo usa 8192 tokens).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para las cuantizaciones Q3/Q4; para Q5 y contextos largos conviene 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en Apple Silicon por memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama y cualquier runtime compatible con GGUF; el repo declara `endpoints_compatible`.
- Latencia y throughput: 17,72 tokens/s de extremo a extremo reportados por el autor en el runtime indicado; no se detalla la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc (esta release) | ~2,5B denso | No disponible | Piloto: 1/3 tareas Pi, 4/14 civico, 11 tool calls validas | Apache-2.0 | GGUF en Hugging Face |
| insraq/MiniCPM5-2B-heretic-abliterated (modelo base) | ~2,5B denso | No disponible | Piloto: 1/3 tareas Pi, 9/14 civico, 12 tool calls validas | No disponible en la informacion proporcionada | Hugging Face |
| MiniCPM5-2B (modelo original) | ~2,5B denso | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

El autor recomienda explicitamente el modelo base sobre esta release, dado que las metricas de partida son iguales o mejores en todas las filas publicadas.

## Limitaciones y advertencias

- Release gate fallida: el entrenamiento no mejoro las tareas Pi retenidas y degrada el cuestionario civico y las respuestas directas (de 9/14 a 4/14). El autor recomienda usar el modelo base.
- Sesgos y comportamiento: al derivar de una variante heretic-abliterated, el modelo puede presentar un comportamiento de rechazo reducido; la model card advierte que la suite de evaluacion no establece neutralidad politica, capacidad general de programacion ni comportamiento de rechazo consistente.
- Alucinacion: no hay evaluaciones publicadas de fidelidad factual; las mediciones son de piloto y de alcance muy limitado (3 tareas Pi, 14 preguntas).
- Contexto e idioma: solo se declara ingles; la longitud de contexto no esta documentada y el ejemplo de servidor usa 8192 tokens.
- Razonamiento oculto: con presupuestos cortos (128 tokens) parte de las respuestas queda vacia porque el razonamiento consume el presupuesto; conviene ampliar el limite de generacion o desactivar el modo thinking si el runtime lo permite.
- Licencia: Apache-2.0 en esta release, pero la model card remite a las fichas del modelo base y de los datasets para licencia y procedencia; conviene verificar la cadena completa antes de uso comercial.
- Evaluaciones no representativas: las metricas publicadas son de piloto y no deben extrapolarse a capacidad general del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Conjunto de calibracion y comandos: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc/tree/main/calibration
- Herramienta de cuantizacion: https://github.com/Gitguy268/lvw-calibrate
- Dataset NousResearch/arete-data-pairs: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments

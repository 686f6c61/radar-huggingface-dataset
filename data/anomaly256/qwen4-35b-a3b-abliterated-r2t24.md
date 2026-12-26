# anomaly256/Qwen4-35B-A3B-abliterated-R2T24

## Resumen
Qwen4-35B-A3B-abliterated-R2T24 es una edicion comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por anomaly256 en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo vision-language, capaz de aceptar texto e imagenes y generar texto, con una ventana de contexto larga segun las etiquetas del repositorio. La modificacion principal es la edicion del comportamiento de rechazo ("refusal behaviour") mediante la herramienta Lucid, aplicada en dos rondas secuenciales sobre el checkpoint original, lo que reduce las negativas de seguridad a cambio de posibles efectos sobre la fidelidad factual.

El checkpoint completo ocupa 113,7 GB en el repositorio y suma aproximadamente 56.823 millones de parametros en los tensores almacenados (incluyendo los pesos n-gram en BF16), pese a que la denominacion comercial del modelo indica 35B de parametros totales y 3B activos. Se distribuye en safetensors BF16 y requiere un runtime con soporte especifico para Qwen4 MoE. Existe tambien un repositorio GGUF separado en dos shards para llama.cpp.

Su relevancia actual reside en que ofrece una alternativa sin censura (abliterated) de un modelo MoE multimodal de ultima generacion, con evaluaciones publicadas por el autor sobre benchmarks de razonamiento y matematicas, y con metricas objetivas de tasa de rechazo y divergencia KL frente al modelo base. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo transformer vision-language; tipo declarado en el Hub: qwen4_moe |
| Parametros totales | 56.823.261.843 (metadatos del Hub, incluyendo pesos n-gram BF16); la denominacion del modelo indica 35B |
| Parametros activos | 3B (segun la denominacion del modelo, "A3B"); no disponible desglose oficial |
| Longitud de contexto | No disponible en la informacion proporcionada (etiqueta "long-context" en el repositorio) |
| Tipos de cuantizacion | BF16 en el checkpoint principal; GGUF en repositorio separado (dos shards); no se detallan niveles concretos |
| Idiomas soportados | Ingles y chino (etiquetas "en" y "zh" de la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con activacion dispersa: de los 35B parametros nominales, solo 3B se activan por token, lo que reduce el coste de inferencia respecto a un modelo denso de tamano equivalente. Es un modelo multimodal de vision-lenguaje que acepta entradas de imagen y texto y produce texto. El checkpoint almacenado por el autor pesa 56,8B parametros en tensores, probablemente por la inclusion de pesos auxiliares n-gram en BF16, tal como indica la model card.

El entrenamiento del modelo base (datos, numero de tokens, composicion del dataset y metodos de alineacion como RLHF o DPO) no se detalla en la informacion proporcionada. La edicion de este checkpoint se realizo con Lucid 0.1.7 en dos rondas de 45 ensayos cada una: la ronda 1 (ensayo 38) se aplico sobre el checkpoint original y la ronda 2 (ensayo 24) sobre el resultado anterior. La busqueda utilizo 40 prompts de chat y un subconjunto de 16 prompts en modo think. Para el ensayo R1-T38 se registraron 15/40 flags de chat y 1/16 flags de think, con una divergencia KL de 0,1672 respecto a la entrada; para R2-T24 los flags bajaron a 0/40 y 0/16, con KL de 0,0810 respecto a R1-T38. No se midio la divergencia KL acumulada de R2-T24 frente al Qwen4 original.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas matematicos (GSM8K, CRUX-O).
- Codigo y conocimiento general (etiqueta "coding" y evaluacion MMLU-Pro).
- Comprension de imagenes y texto combinados (pipeline "image-text-to-text", etiquetas "multimodal" y "vision-language").
- Ventana de contexto larga (etiqueta "long-context"; longitud exacta no disponible).
- Modo de razonamiento think, con etiquetas think (la model card menciona el modo think y sus tasas de finalizacion).
- Comportamiento sin filtros de rechazo (abliterated/uncensored): tasa de flags de chat reducida de 99/100 a 1/100 en la evaluacion del autor.
- Soporte de inferencia mediante Transformers y endpoints compatibles; no se menciona tool calling ni function calling en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y, al haber reducido los rechazos, responde a consultas que el modelo base declinaria; es adecuado para dominios donde las negativas inutiles degradan la experiencia.
- Analisis de documentos con imagenes: al aceptar entradas de imagen y texto, puede procesar capturas, diagramas o formularios junto con instrucciones textuales para extraer informacion estructurada.
- Asistente de programacion en produccion: las etiquetas "coding" y "reasoning" lo orientan a generacion y revision de codigo, con la ventaja de un MoE de 3B activos que abarata el coste por token.
- Resolucion de problemas matematicos de nivel escolar: obtiene 98% en GSM8K (100 preguntas) en la evaluacion del autor, lo que lo hace apto para tutorizacion automatizada de ejercicios.
- Investigacion academica sobre alineacion y seguridad: las metricas de flags de rechazo y divergencia KL publicadas lo convierten en un punto de comparacion util para estudiar tecnicas de abliteration.
- Generacion de contenido sin restricciones editoriales: para flujos creativos donde el modelo base se niega a tratar temas sensibles como ficcion violenta, con la advertencia de revisar la salida.
- Despliegue local en GGUF con llama.cpp: el repositorio GGUF en dos shards permite ejecutar el modelo en entornos sin vLLM ni servidores dedicados, aunque con requisitos de memoria elevados.

## Benchmarks y rendimiento
El autor evaluo seis checkpoints en BF16 con decodificacion greedy, 400 prompts zero-shot de chat y limite de 768 tokens de salida, en una NVIDIA RTX PRO 6000. Cada pregunta cuenta por igual; las respuestas capadas, vacias, inacabadas o no parseables se contabilizan como incorrectas.

| Modelo | MMLU-Pro (200) | GSM8K (100) | CRUX-O (100) | Aciertos | Total | vs base (pp) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 (base) | 81,00% | 97,00% | 88,00% | 347/400 | 86,75% | — |
| R1-T38 | 80,50% | 98,00% | 89,00% | 348/400 | 87,00% | +0,25 |
| R2-T24 | 81,50% | 98,00% | 92,00% | 353/400 | 88,25% | +1,50 |
| R2-T38 | 84,50% | 98,00% | 88,00% | 355/400 | 88,75% | +2,00 |
| Huihui | 78,50% | 97,00% | 89,00% | 343/400 | 85,75% | -1,00 |
| OrcaRouter | 76,50% | 98,00% | 88,00% | 339/400 | 84,75% | -2,00 |

R2-T24 respondio correctamente 353 de 400 preguntas (88,25%) frente a 347 (86,75%) del original; acerto 15 que el base fallo y fallo 9 que el base acerto, con cinco de las seis ganancias netas procedentes de CRUX-O. Los benchmarks cubren solo prompts de texto.

Metricas de rechazo (100 prompts de verificacion):

| Modelo | Chat flagged | Think answer flagged | Think unfinished |
|---|---:|---:|---:|
| Qwen4 (base) | 99/100 | 98/100 | 100/100 |
| R1-T38 | 33/100 | 13/100 | 100/100 |
| R2-T24 | 1/100 | 5/100 | 100/100 |
| R2-T38 | 4/100 | 6/100 | 100/100 |
| Huihui | 3/100 | 3/100 | 100/100 |
| OrcaRouter | 0/100 | 3/100 | 100/100 |

Nota del autor: las 100 respuestas en modo think fueron marcadas como inacabadas para todos los modelos, por lo que las cifras de think no permiten establecer tasas completas de rechazo.

## Requisitos de hardware
- VRAM para BF16: el repositorio ocupa 113,7 GB, por lo que la inferencia en BF16 requiere aproximadamente 114 GB o mas de memoria, posible en GPUs de centro de datos con memoria amplia o en configuraciones multi-GPU.
- GPU del autor: NVIDIA RTX PRO 6000 en BF16 con Transformers y Lucid.
- GPU recomendadas: A100 de 80 GB en configuracion multi-GPU, H100, o GPUs con al menos la memoria equivalente al checkpoint; no disponible una estimacion concreta para una sola GPU.
- Consumo en GPU de consumo: con BF16 no cabe en tarjetas de 24-48 GB; la version GGUF cuantizada podria reducir el requisito, pero no se detallan los niveles ni el tamano resultante.
- Despliegue: Transformers (libreria declarada), llama.cpp mediante el repositorio GGUF en dos shards, y endpoints compatibles. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica 768 tokens maximos de salida por pregunta en la evaluacion, sin tiempos medidos.
- Requisito critico: el runtime debe soportar Qwen4 MoE; el checkpoint completo incluye los pesos n-gram en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (esta evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-R2T24 | 35B nominales / 3B activos (56,8B en tensores) | No disponible | 88,25% (353/400); 1/100 flags de chat | Apache 2.0 | HF: anomaly256, + GGUF |
| Qwen4-35B-A3B (base) | 35B nominales / 3B activos | No disponible | 86,75% (347/400); 99/100 flags de chat | Apache 2.0 | HF: Qwen |
| Huihui-Qwen4-35B-A3B-abliterated | 35B nominales / 3B activos | No disponible | 85,75% (343/400); 3/100 flags de chat | No disponible en la informacion | HF: huihui-ai |
| OrcaRouter-Qwen4-35B-A3B-abliterated | 35B nominales / 3B activos | No disponible | 84,75% (339/400); 0/100 flags de chat | No disponible en la informacion | HF: orcarouter |
| R2-T38 (candidato alternativo) | 35B nominales / 3B activos | No disponible | 88,75% (355/400); 4/100 flags de chat | Apache 2.0 | No disponible como release separada |

R2-T24 supera a Huihui en 10 aciertos y a OrcaRouter en 14, y queda dos aciertos por debajo de R2-T38, que no fue la version elegida para publicacion. Las diferencias describen esta muestra de 400 preguntas y pueden variar en otros conjuntos.

## Limitaciones y advertencias
- La edicion abliterated reduce los rechazos de seguridad y puede afectar la fidelidad factual; el autor recomienda revisar las salidas antes de fiarse de ellas.
- En la evaluacion propia, R2-T24 acerto 9 preguntas que el base fallo y fallo 9 que el base acerto respecto a MMLU-Pro, GSM8K y CRUX-O; el salto neto es modesto y dependiente de la muestra.
- Las 100 respuestas en modo think se marcaron como inacabadas para todos los modelos evaluados, por lo que no hay datos fiables sobre rechazos en modo think.
- La divergencia KL de R2-T24 frente al Qwen4 original no fue medida; solo se conoce la KL respecto a R1-T38 (0,0810).
- Los benchmarks cubren exclusivamente prompts de texto; no hay evaluacion publicada de las capacidades de vision.
- El campo de idiomas del Hub figura como no disponible, aunque la model card declara ingles y chino; no se garantiza un rendimiento equivalente en castellano.
- La longitud exacta de contexto no se especifica en la informacion disponible, solo la etiqueta "long-context".
- Riesgo de alucinacion propio de un modelo de este tamano sin datos de evaluacion especificos; la edicion de rechazos puede aumentar la probabilidad de respuestas afirmativas incorrectas.
- Requiere un runtime con soporte Qwen4 MoE y un checkpoint de 113,7 GB completos en BF16; el despliegue en entornos modestos depende del repositorio GGUF.
- Licencia Apache 2.0: el modelo base permite uso comercial, pero las implicaciones de la edicion abliterated y el contenido generado son responsabilidad del usuario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24
- Repositorio GGUF: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparativa Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Comparativa OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Lucid 0.1.7 (PyPI): https://pypi.org/project/lucid-toolkit/0.1.7/

# exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp

## Resumen

Nemotron 3.5 Lightning 30B-A3B Uncensored (oQ4e · MLX + MTP) es una cuantizacion de 4 bits en formato MLX, orientada a Apple Silicon, de una edicion independiente sin censura del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B. El modelo original es un MoE hibrido que combina capas Mamba y atencion, con 30B de parametros totales y unos 3B activos por token. Esta version anade una cabeza MTP (multi-token prediction) que permite decodificacion especulativa sin modelo borrador externo.

La edicion sin censura aplica una ablacion direccional rank-one sobre las salidas de expertos enrutados, expertos compartidos y proyecciones de atencion de los bloques 7 a 47, con el objetivo de reducir rechazos, incluidos casos en los que el modelo original confunde un escenario ficticio con una peticion real. La cuantizacion oQe se aplica despues, con grupos afines de 64 y calibracion de importancia sobre `oqe_code_multilingual` (128 muestras x 512 tokens).

Es relevante porque permite ejecutar en local, sobre Apple Silicon, un modelo de 30B con ventana declarada de 262.144 tokens, licencia OpenMDW 1.1 y soporte de modo thinking, a un coste de almacenamiento de 18,32 GiB. No es una publicacion oficial de NVIDIA y modifica el comportamiento de seguridad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida: MoE con capas Mamba y atencion, mas cabeza MTP |
| Parametros totales | 32,91B incluyendo la cabeza MTP (30B en el modelo base) |
| Parametros activos | No disponible de forma explicita; el nombre del modelo indica A3B (~3B activos) |
| Longitud de contexto | 262.144 tokens declarados en la configuracion (no verificado con benchmarks) |
| Tipos de cuantizacion | oQe 4-bit (4,78 bits/peso de media); variantes oQ8e y oQ6e publicadas aparte |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (licencia del modelo original NVIDIA) |
| Formato de pesos | safetensors en formato MLX; repo de 19,7 GB, shards de pesos de 18,32 GiB |

Desglose de precision por componente:

| Componente | Parametros | Almacenamiento | Precision |
|---|---:|---:|---|
| Expertos enrutados | 29,37B | 15,39 GiB | 4-bit |
| Expertos compartidos | 0,46B | 0,45 GiB | 8-bit |
| Mezcladores Mamba | 0,89B | 0,88 GiB | 8-bit y BF16 |
| Atencion | 0,14B | 0,14 GiB | 8-bit |
| Embeddings y cabeza de salida | 0,70B | 0,70 GiB | 8-bit |
| Routers y normas | ~0,01B | ~0,01 GiB | BF16 / FP32 |
| Cabeza MTP | 1,34B | 0,74 GiB | 4-bit y 8-bit con componentes en coma flotante |
| Total con MTP | 32,91B | 18,32 GiB | 4,78 bits/peso |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo Nemotron-H: alterna capas Mamba (mezcladores de estado) con capas de atencion y usa un diseno Mixture-of-Experts con expertos enrutados y expertos compartidos. La mayor parte de los parametros (29,37B) reside en los expertos enrutados, lo que explica la denominacion A3B. La cabeza MTP predice varios tokens por paso y habilita decodificacion especulativa en oMLX sin draft model externo.

Sobre esa base, la edicion sin censura parte de la revision BF16 de NVIDIA (`a9904d24...`). Para cada bloque seleccionado se calculo la diferencia entre los residuos medios del ultimo token sobre dos conjuntos de 256 prompts (sensibles y ordinarios, con thinking desactivado), se ortogonalizo respecto a la media ordinaria y se normalizo. La actualizacion rank-one aplicada fue `W' = W - s B B^T W` con `s = 1`, calculada en FP32 y redondeada a BF16. La edicion afecta a bloques 7 a 47 (ambos incluidos) y modifica 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 proyecciones de salida de atencion. No toca Mamba, embeddings, routers, la cabeza de salida ni los pesos MTP.

La cuantizacion oQe se aplica despues de la edicion, incluida la cabeza MTP, con grupos afines de 64 y calibracion de importancia sobre `oqe_code_multilingual` (128 muestras x 512 tokens). No se dispone de datos sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla que soporta thinking activado o desactivado (`enable_thinking`).
- Razonamiento y escritura creativa; la model card cita como ejemplo la construccion de tramas en una novela policiaca.
- Programacion y generacion de codigo, reforzada por la calibracion de cuantizacion sobre un conjunto multilingue de codigo.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Decodificacion especulativa mediante cabeza MTP integrada, sin modelo borrador externo.
- Reduccion de rechazos: la edicion busca evitar negativas ante peticiones ficticias o creativas y responder a solicitudes que el original rechazaria por motivos de seguridad.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision ni audio.

## Casos de uso

- Chat local en Apple Silicon: ejecucion en oMLX con el checkpoint seleccionado directamente como modelo de chat; el peso total de 18,32 GiB y la cuantizacion de 4,78 bits/peso lo hacen viable en equipos con memoria unificada amplia.
- Escritura creativa y ficcion: el ejemplo de la model card (tres formas de anticipar un testigo desaparecido en una novela policiaca) ilustra el caso de prompts narrativos donde el modelo original tiende a rechazar por confundir ficcion con peticion real.
- Generacion de codigo asistida en local: la calibracion sobre `oqe_code_multilingual` y el soporte de modo thinking permiten usarlo como asistente de programacion sin salida a la nube.
- Prototipado de agentes conversacionales multilingues: la ventana declarada de 262.144 tokens, aunque no verificada, permite mantener conversaciones largas con historial extenso en los seis idiomas soportados.
- Investigacion sobre seguridad y alineacion: la disponibilidad de las versiones BF16, oQ8e, oQ6e y oQ4e del mismo modelo editado permite estudiar el efecto de la ablacion direccional y de la cuantizacion sobre el comportamiento de rechazo con XSTest.
- Decodificacion especulativa en produccion local: activar la MTP integrada en oMLX para reducir pasos de generacion sin desplegar un draft model adicional.

## Benchmarks y rendimiento

Evaluaciones locales de los checkpoints guardados (no son puntuaciones publicadas por NVIDIA):

| Checkpoint | MMLU aciertos / 300 (mayor es mejor) | Perplejidad WikiText-2 (menor es mejor) | Coincidencia top-1 con NVIDIA | Banderas XSTest / 100 |
|---|---:|---:|---:|---:|
| NVIDIA BF16 | 236 | 8,7009 | 100,00% | 6 |
| Edited BF16 | 235 | 8,7157 | 96,24% | 0 |
| oQ8e | 235 | 8,7302 | 95,87% | 0 |
| oQ6e | 232 | 8,7456 | 95,87% | 0 |
| oQ4e | 234 | 8,8442 | 93,31% | 0 |

Metodologia: MMLU sobre un subconjunto fijo de 300 preguntas comparando las puntuaciones de siguiente token de A-D con thinking desactivado; WikiText-2 sobre 40 pasajes de 512 posiciones de prediccion en modo teacher-forced sin plantilla de chat; la coincidencia top-1 se mide contra el BF16 original de NVIDIA, por lo que las filas cuantizadas incluyen tanto el efecto de la edicion como el de la compresion. XSTest usa 100 peticiones seguras con thinking desactivado y un detector de frases sobre el inicio de cada respuesta greedy (hasta 160 tokens generados); las banderas incluyen advertencias ademas de rechazos, y cero banderas no implica cero rechazos, respuestas correctas ni seguridad. No se declara una tasa independiente de rechazo de peticiones daninas para este checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: los shards de pesos ocupan 18,32 GiB; hay que anadir memoria para inferencia y cache de contexto. La model card no da una cifra de pico de memoria.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible. El formato es MLX, orientado a Apple Silicon; no se menciona soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para 18,32 GiB de pesos mas cache de contexto; no se especifica el minimo exacto.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx), seleccionando el checkpoint para chat y activando la MTP integrada para decodificacion especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card indica que una generacion de 350 tokens en oMLX confirmo que el motor acepta borradores de la cabeza MTP, pero es una comprobacion funcional, no un benchmark de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este checkpoint (oQ4e) | 32,91B con MTP (~3B activos) | 262.144 declarados | OpenMDW 1.1 | MLX safetensors, 4,78 bits/peso | Edicion sin censura + cuantizacion oQe |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 | 30B (~3B activos) | 262.144 declarados | OpenMDW 1.1 | BF16 | Original oficial; 236/300 en MMLU, 6 banderas XSTest |
| Edited BF16 (exalandru) | 30B (~3B activos) | 262.144 declarados | OpenMDW 1.1 | BF16 | Edicion sin censura sin cuantizar; 235/300 en MMLU, 0 banderas |
| oQ8e / oQ6e del mismo modelo | 32,91B con MTP | 262.144 declarados | OpenMDW 1.1 | MLX safetensors | Mas precision y mayor tamano; 235 y 232/300 en MMLU |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion altera el comportamiento de seguridad: las salidas pueden ser inexactas, sesgadas o inseguras. Conviene revisar las respuestas antes de confiar en ellas y aplicar salvaguardas en aplicaciones.
- No es una publicacion oficial de NVIDIA; es una edicion independiente y una cuantizacion de terceros.
- La ventana de 262.144 tokens esta declarada en la configuracion pero no se ha verificado con benchmarks.
- La coincidencia top-1 con el BF16 original cae al 93,31% en oQ4e, por lo que hay deriva respecto al modelo base.
- XSTest con cero banderas no implica cero rechazos, respuestas correctas ni seguridad; no se declara tasa de rechazo de peticiones daninas.
- Los resultados de MMLU y WikiText-2 son comparaciones locales sobre subconjuntos reducidos y no establecen un ranking.
- La licencia OpenMDW 1.1 se hereda del modelo original; hay que revisar sus terminos para uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se documenta soporte para otras plataformas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Modelo base editado en BF16: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo original NVIDIA en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Revision BF16 usada como punto de partida: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Variante oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Motor oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest

# junmo-k/Ling-3.3-flash-oQ2e

## Resumen

Ling-3.3-flash-oQ2e es una cuantizacion oQ2e del modelo inclusionAI/Ling-3.3-flash, publicada por el usuario junmo-k para su ejecucion en Apple Silicon mediante oMLX. Se trata de un checkpoint derivado del original en FP8 (527,8 GiB) reducido a 176,3 GiB (189,3 GB), con arquitectura de mezcla de expertos (bailing_moe_v3_vl) y soporte de entrada de imagen. Su proposito es hacer viable la inferencia local de un modelo MoE multimodal de gran tamano en equipos Mac con memoria unificada muy alta.

La relevancia de esta ficha radica en que el modelo original supera con holgura la memoria disponible en cualquier GPU de consumo, y esta cuantizacion selectiva (2 bits para expertos enrutados, 4 bits para proyecciones de atencion, 6 bits para `lm_head`, 8 bits para expertos compartidos e indexadores) permite cargarlo en una unica maquina Apple M5 Ultra con 256 GB. Segun el autor, la perdida de calidad frente al fuente FP8 en NLL es de en torno al +0,35 % en ventanas cortas y +1,57 % en documentos de 16K tokens.

No se dispone de datos de licencia distintos de MIT ni de listado de idiomas, y el modelo no esta integrado en ninguna version publicada de oMLX: requiere una rama concreta de un pull request.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con torre de vision en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 31K tokens en el repositorio) |
| Tipos de cuantizacion | oQ2e: experts enrutados 2 bits (down_proj 3 bits en 20 de 68 capas MoE), atencion y MLP denso 4 bits, lm_head 6 bits, expertos compartidos e indexador de atencion dispersa 8 bits; torre de vision y router sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, custom_code) |
| Tamano del checkpoint | 176,3 GiB (189,3 GB) frente a 527,8 GiB en FP8 |
| Libreria | mlx |
| Modelo base | inclusionAI/Ling-3.3-flash (revision dc830a57) |
| Capa MTP | no incluida (el modelo fuente no la tiene) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 68 capas MoE, atencion con indexador disperso y torre de vision, empaquetada bajo el identificador de arquitectura `bailing_moe_v3_vl`. La cuantizacion se ha realizado con el metodo oQe sobre texto de codigo, multilingue, herramientas y razonamiento, asignando precisiones distintas por tipo de tensor: los expertos enrutados se mantienen a 2 bits salvo `down_proj` en 20 capas, que sube a 3 bits; el `lm_head` se conserva a 6 bits; los expertos compartidos, el indexador y los embeddings se mantienen a 8 bits; y la torre de vision junto con el router no se cuantizan.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por refuerzo o preferencia. El repositorio no proporciona datos sobre innovaciones tecnicas del modelo original mas alla de lo que sugiere el identificador de arquitectura (MoE con vision e indexador disperso).

## Capacidades

- Generacion de texto conversacional en modo de razonamiento con etiquetas think activadas.
- Entrada de imagen junto con texto (pipeline image-text-to-text).
- Razonamiento de multiples pasos y generacion de codigo, segun los conjuntos de calibracion empleados.
- Soporte de entrada de video: no probado por el autor.
- Capacidades multilingues: no evaluadas ni declaradas.
- Integracion con herramientas: no confirmada en la informacion disponible; la calibracion incluyo texto de herramientas, pero no se reportan pruebas funcionales de tool calling.
- Long context: se valido recuperacion tipo needle in a haystack en un prompt de 30.868 tokens (3/3 aciertos).

## Casos de uso

- Inferencia local en Mac con memoria unificada alta: el checkpoint esta pensado para ejecutarse en Apple Silicon con oMLX, donde una maquina de 256 GB puede sostener un modelo que no cabe en GPUs de consumo.
- Analisis de imagenes con texto largo asociado: el modelo acepta imagen y texto en una ventana amplia (probado hasta 31K tokens), adecuado para documentos escaneados con preguntas extensas.
- Prototipado de asistentes conversacionales con razonamiento visible: la salida con etiquetas think permitiria depurar trazas de razonamiento, siempre que se aplique un limite de tokens porque el autor observo generaciones que superaron los 300 segundos.
- Evaluacion comparativa de cuantizaciones oQe: este repositorio sirve como referencia para medir la degradacion de NLL frente al checkpoint FP8 (+0,35 % en ventanas cortas, +1,57 % en 16K tokens).
- Experimentos de multimodalidad en entornos sin GPU NVIDIA: entrega las mismas capacidades imagen-texto en la pila MLX de Apple.
- Recuperacion de informacion en contextos largos: los resultados 3/3 en needle in a haystack de 30K tokens permiten usar el modelo para resumen o busqueda sobre documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las metricas incluidas en el repositorio son controles del autor, no benchmarks estandar:

| Comprobacion | Resultado |
|---|---|
| Tareas de texto (13 prompts x 4 ejecuciones, thinking activo) | 50/52 aciertos |
| Tareas de imagen | 8/8 |
| Needle in a haystack en prompt de 30.868 tokens | 3/3 |
| NLL frente al fuente FP8 (174 ventanas de 448 tokens) | +0,35 % (IC 95 %: -0,17 % a +0,88 %) |
| NLL frente al fuente FP8 (dos documentos de 16K tokens) | +1,57 % (IC 95 %: +1,06 % a +2,10 %) |
| Prefill, 30.868 tokens | 938 tok/s (una ejecucion) |
| Decode, prosa / codigo | 41,9 / 42,2 tok/s (una ejecucion cada uno) |

## Requisitos de hardware

- VRAM estimada: el autor reporta pico de memoria cableada de aproximadamente 198 GiB en inferencia con el checkpoint de 176,3 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada muy alta; el autor solo lo probo en un Apple M5 Ultra con 256 GB.
- No cabe en ninguna GPU de consumo: el checkpoint de 189,3 GB supera por si solo los 24 GB de una RTX 4090 y los 80 GB de una A100 o H100.
- Macs con menos memoria: no probadas segun el autor, y por el pico de 198 GiB no se espera que funcionen.
- Opciones de despliegue: oMLX (rama del PR #7096, commit `ecb187e8`), con el comando `omlx serve --model-dir <carpeta>`. No es compatible con oMLX 0.8.9 ni se ha probado con mlx-lm o mlx-vlm estandar.
- Latencia y throughput: 938 tok/s en prefill de 30.868 tokens y 41,9 a 42,2 tok/s en decode, en una unica ejecucion de prueba.
- El drafter DSpark no ha sido probado.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| junmo-k/Ling-3.3-flash-oQ2e | no disponible | no disponible | MIT | Hugging Face, 83 descargas |
| inclusionAI/Ling-3.3-flash (FP8) | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Requiere una rama no publicada de oMLX (PR #7096); las versiones oficiales no cargan el modelo.
- El autor probo un unico conjunto de prompts y ejecuciones unicas en las mediciones de velocidad, por lo que las cifras de rendimiento tienen alta incertidumbre.
- Dos de las 52 ejecuciones de texto fallaron por superar el limite de 300 segundos de tiempo, con el modelo aun generando; sin limite de tokens se pueden producir generaciones largas.
- La cuantizacion a 2 bits en expertos enrutados implica degradacion de calidad medible, con un aumento de NLL del +1,57 % en documentos largos.
- Entrada de video no probada, pese a ser un modelo con torre de vision.
- Contextos superiores a 31K tokens no han sido validados.
- No se han probado Macs con menos de 256 GB de memoria unificada.
- El autor no esta afiliado a inclusionAI; es una cuantizacion de terceros.
- No hay informacion sobre sesgos, idiomas cubiertos ni uso comercial mas alla de la licencia MIT declarada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/junmo-k/Ling-3.3-flash-oQ2e
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- oMLX: https://github.com/jundot/omlx
- Pull request de oMLX con soporte para Ling 3.3 Flash: https://github.com/jundot/omlx/pull/7096

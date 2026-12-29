# houyuanchen/Qwen-Image-Edit-MT

## Resumen

Qwen-Image-Edit-MT es un modelo de edicion de imagenes multi-turno desarrollado por Houyuan Chen y colaboradores, publicado bajo el identificador `houyuanchen/Qwen-Image-Edit-MT`. Se trata de un ajuste fino completo (fine-tune) del transformer de Qwen-Image-Edit-2511 sobre trayectorias de edicion del metodo MTEdit, cuyo articulo se titula "MTEdit: Packed Trajectories Beat Rollouts for Multi-Turn Image Editing". El problema que resuelve es la edicion iterativa de una misma imagen a lo largo de varias instrucciones consecutivas, preservando los cambios aplicados en turnos anteriores en lugar de tratar cada edicion de forma aislada.

El modelo recibe una imagen y una instruccion por turno, utiliza la imagen mas reciente junto con una cache de las imagenes e instrucciones precedentes, y devuelve una imagen nueva por turno. El checkpoint contiene 20.430.401.088 parametros (20,43 mil millones) en el transformer, almacenados en 17 shards safetensors en FP32 que ocupan aproximadamente 81,7 GB en el repositorio. La inferencia se ha probado en BF16 sobre una unica NVIDIA H100 de 80 GB.

Es relevante ahora porque aborda una limitacion practica de los modelos de edicion de imagen: la deriva acumulada y la perdida de coherencia cuando se encadenan varias ediciones. El articulo propone entrenar con trayectorias empaquetadas en lugar de rollouts, y el modelo se publica junto con un benchmark especifico, MTEdit-Bench, y codigo de inferencia que implementa la atencion multi-turno y la cache de historial. La licencia del transformer ajustado es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para edicion de imagen (fine-tune completo de Qwen-Image-Edit-2511) |
| Parametros totales | 20.430.401.088 (20,43B) en el transformer |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (contexto basado en cache de imagenes e instrucciones por turno; no se especifica numero de tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en FP32 y la inferencia se ha probado en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (transformer ajustado); los componentes base se rigen por la licencia de Qwen-Image-Edit-2511 |
| Formato de pesos | safetensors (17 shards en FP32, ~81,7 GB) |

## Arquitectura y entrenamiento

El modelo parte del transformer de Qwen-Image-Edit-2511, un modelo de difusion para edicion de imagen a partir de texto, y se somete a un ajuste fino completo sin fusion de adaptadores ("full fine-tuned weights, no adapter merge"). Sobre esa base se entrena con trayectorias de edicion de MTEdit: secuencias de instrucciones encadenadas sobre una misma imagen. El articulo que lo respalda, "MTEdit: Packed Trajectories Beat Rollouts for Multi-Turn Image Editing" (arXiv:2610.23751), propone el empaquetado de trayectorias como estrategia de entrenamiento frente a los rollouts.

En inferencia, el modelo necesita un procesador, un codificador de texto y un VAE tomados de Qwen-Image-Edit-2511, que se descargan junto con los pesos ajustados (aproximadamente 99 GB en total). El runner oficial implementa una atencion multi-turno y una cache de historial; cargar solo el transformer en un pipeline de un solo turno omite ese historial y, por tanto, no reproduce el comportamiento multi-turno. Los valores por defecto de generacion son 40 pasos Euler, guidance 3, shift 3 y semilla 42. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Edicion de imagenes iterativa multi-turno: una instruccion por turno, produciendo una imagen por turno.
- Preservacion de ediciones anteriores mediante una cache de imagenes e instrucciones precedentes.
- Edicion guiada por lenguaje natural de objetos y atributos (color, vestuario, pelo, fondo, elementos anadidos).
- Consistencia entre turnos gracias a la atencion multi-turno implementada en el runner de inferencia.
- Almacenamiento de la cache de historial en memoria de host (`--cache cpu`) para secuencias largas.
- Soporte de ejecucion offline con directorios locales (`--model`, `--base`, `--offline`).
- Verificacion de integridad del checkpoint mediante `SHA256SUMS`.
- No se documentan capacidades de tool calling, agentes, audio, video ni thinking mode.

## Casos de uso

- Edicion iterativa de producto en comercio electronico: partir de una foto de catalogo y aplicar cambios sucesivos (color de prenda, fondo, elementos de atrezo) manteniendo el resto de la imagen coherente entre turnos.
- Diseno grafico asistido: refinar un cartel o una ilustracion en varias instrucciones consecutivas sin reescribir la escena completa, aprovechando la cache de historial.
- Retoque fotografico por pasos: corregir primero la iluminacion, luego el vestuario y despues anadir accesorios, comprobando tras cada turno que los cambios previos se conservan.
- Prototipado rapido de variantes visuales: generar secuencias de ediciones controladas sobre una misma imagen base para comparar alternativas de estilo.
- Investigacion en edicion de imagen multi-turno: reproducir los casos de MTEdit-Bench (por ejemplo, el caso step-wise 000 con ocho turnos y las instrucciones "Detailed" y semilla 42) para evaluar metodos de edicion iterativa.
- Creacion de contenido para redes sociales: transformar una fotografia personal en varias versiones encadenadas (color de camiseta, taza, peinado, cortina) sin perder la identidad de la escena.
- Construccion de datasets sinteticos de pares imagen-instruccion: encadenar ediciones para generar trayectorias etiquetadas destinadas a entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra cerrada; el checkpoint en FP32 ocupa 81,7 GB y la inferencia se ha probado en BF16, lo que reduce aproximadamente a la mitad el peso del transformer (en torno a 40 GB) mas el codificador de texto, el VAE y la cache de historial.
- GPU recomendadas: NVIDIA H100 de 80 GB es la unica configuracion probada oficialmente.
- Encaje en GPU de consumo: no disponible; el tamano del transformer en BF16 y la cache de historial hacen improbable su ejecucion en GPUs de consumo, aunque no se documenta.
- Opciones de despliegue: el runner oficial de MTEdit (`inference.py` del repositorio GitHub) implementa la atencion multi-turno y la cache; la libreria declarada es `diffusers` con pipeline `image-to-image`, pero cargar el transformer en un pipeline de un solo turno omite el historial. No se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Gestion de memoria: opcion `--cache cpu` para almacenar el historial en memoria de host con la computacion en GPU.
- Descarga total: aproximadamente 99 GB incluyendo el transformer ajustado y los componentes base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto multi-turno | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-Edit-MT | 20,43B (transformer) | Cache de historial y atencion multi-turno implementadas en el runner | Apache 2.0 | Pesos en Hugging Face, inferencia sin marcar en el Hub (`inference: false`) |
| Qwen-Image-Edit-2511 (modelo base) | no disponible en la informacion proporcionada | Edicion de imagen; sin cache multi-turno documentada | Licencia del modelo base (no detallada aqui) | Pesos y componentes en Hugging Face |
| Alternativas de edicion de imagen de ~20B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Deriva de detalles pequenos a medida que se acumulan ediciones; conviene revisar los cambios anteriores tras cada turno, especialmente al editar repetidamente el mismo objeto.
- Las secuencias largas requieren mas memoria para la cache de historial; se recomienda `--cache cpu` en esos casos.
- Cargar el transformer aislado en un pipeline de un solo turno elimina la cache de historial y no reproduce el comportamiento multi-turno.
- El repositorio esta marcado con `inference: false` en el Hub, por lo que no hay inferencia gestionada directa desde la pagina del modelo.
- No se informa del numero de parametros del resto de componentes (codificador de texto, VAE, procesador) ni de su licencia concreta; los componentes base provienen de Qwen-Image-Edit-2511.
- El modelo no cuenta con descargas ni "likes" en el momento de la consulta y se publico el 29 de diciembre de 2026; no hay evidencia publica de uso en produccion.
- No se especifican idiomas soportados por el codificador de texto ni sesgos conocidos.
- Riesgo de alucinacion visual: no documentado; no obstante, se trata de un modelo generativo de imagen y las ediciones pueden desviarse de la instruccion.
- La licencia Apache 2.0 cubre los pesos del transformer ajustado; el uso comercial de los componentes base depende de la licencia de Qwen-Image-Edit-2511, que debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/houyuanchen/Qwen-Image-Edit-MT
- Articulo (arXiv): https://arxiv.org/abs/2610.23751
- Proyecto: https://houyuanchen111.github.io/mtedit.github.io/
- Codigo de inferencia (GitHub): https://github.com/houyuanchen111/MTEdit#inference
- Instructivo de instalacion: https://github.com/houyuanchen111/MTEdit#installation
- Archivo del runner: https://github.com/houyuanchen111/MTEdit/blob/main/inference.py
- Dataset MTEdit-Bench: https://huggingface.co/datasets/houyuanchen/MTEdit-Bench
- Vista del conjunto de datos: https://huggingface.co/datasets/houyuanchen/MTEdit-Bench/viewer/step_wise/test
- Coleccion: https://huggingface.co/collections/houyuanchen/mtedit-6b334fc8c3ba1867c96c094c
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Sumas de verificacion: https://huggingface.co/houyuanchen/Qwen-Image-Edit-MT/blob/main/SHA256SUMS

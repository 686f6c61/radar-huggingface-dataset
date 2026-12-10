# kerasformers/gemma-3n-e4b

## Resumen

Gemma 3n E4B es un modelo multimodal (texto, imagen y audio) desarrollado originalmente por Google DeepMind y publicado bajo licencia Gemma. Esta ficha concreta, `kerasformers/gemma-3n-e4b`, es una conversion pura a Keras 3 del checkpoint base `google/gemma-3n-E4B`, realizada por el proyecto ZeroModels. Su interes principal es que una unica implementacion se ejecuta sin modificaciones sobre TensorFlow, PyTorch o JAX simplemente cambiando la variable de entorno `KERAS_BACKEND`, lo que facilita la portabilidad entre stacks.

El modelo esta disenado para inferencia en dispositivo ("on-device"), con innovaciones arquitectonicas orientadas a reducir el coste computacional y de memoria: AltUp, LAuReL, MatFormer, Per-Layer Embeddings, esparsidad de activaciones y comparticion de KV en las capas finales. La variante E4B es un checkpoint base (no instruction-tuned), pensado para completacion y ajuste fino, no para dialogos directos.

Es relevante ahora porque combina tres modalidades de entrada en un unico decoder de tamano contenido, con pesos en bfloat16 y soporte de cuantizacion int8, lo que lo hace candidato para prototipado rapido en entornos con recursos limitados y para investigacion sobre arquitecturas eficientes. El repositorio ocupa 32,6 GB y el acceso esta restringido por la licencia Gemma (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con AltUp, LAuReL, MatFormer, Per-Layer Embeddings, esparsidad de activaciones, KV-sharing en cola y atencion sliding/global 5:1; encoder de vision MobileNet-V5 y encoder de audio USM conformer |
| Parametros totales | no disponible (la nomenclatura E4B indica escala efectiva de 4B, sin cifra exacta en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`quantization="int8"`); pesos nativos en bfloat16; carga opcional en float32 |
| Idiomas soportados | en |
| Licencia | Gemma (gated, requiere aceptar los terminos de Google en el Hub) |
| Formato de pesos | pesos Keras para ZeroModels (carga via `from_weights`); safetensors upstream accesibles con prefijo `hf:` |

## Arquitectura y entrenamiento

El decoder de Gemma 3n apila varias innovaciones sobre la forma clasica de Gemma. AltUp realiza actualizaciones alternas sobre multiples flujos de estados ocultos en paralelo; LAuReL anade residuos aprendidos aumentados; MatFormer define anchos anidados por capa, lo que permite extraer submodelos de menor coste a partir del mismo entrenamiento; y las Per-Layer Embeddings trasladan parte del coste de embedding a cada capa. A esto se suma esparsidad de activaciones, comparticion de KV en las capas finales y un esquema de atencion con proporcion 5:1 entre ventanas deslizantes y atencion global.

Las modalidades no textuales entran mediante encoders dedicados: MobileNet-V5 para vision y un conformer USM para audio, ambos proyectando a soft tokens que se inyectan en el decoder. El checkpoint es la variante base (pretrained), orientada a completacion y ajuste fino; las variantes `-it` son las instruction-tuned. La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en este checkpoint base.

La aportacion especifica de esta ficha es la reimplementacion en Keras 3 dentro de ZeroModels: un unico codigo que corre sobre TensorFlow, PyTorch y JAX, con pesos bf16 y soporte de int8, y compatibilidad con los safetensors originales de Google mediante el prefijo `hf:`.

## Capacidades

- Generacion de texto y completacion, al ser un checkpoint base.
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`).
- Procesamiento de audio: transcripcion y razonamiento sobre voz mediante elementos de contenido de tipo audio.
- Entrada multimodal mixta en una misma conversacion (imagen, audio y texto).
- Portabilidad de backend: misma implementacion en TensorFlow, PyTorch y JAX.
- Carga en bfloat16 por defecto y opcion de cuantizacion int8.
- Ajuste fino sobre el checkpoint base para tareas concretas.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado multimodal en investigacion: cargar el modelo con `Gemma3nConditionalGenerate` y pasar conversaciones con imagenes y texto para evaluar rapidamente comportamiento en tareas de descripcion visual sin montar un stack especifico de PyTorch o JAX.
- Experimentacion con arquitecturas eficientes: estudiar el efecto de AltUp, MatFormer y la esparsidad de activaciones comparando el mismo checkpoint bajo distintos backends de Keras 3.
- Ajuste fino de un modelo base multimodal: partir de este checkpoint para adaptarlo a una tarea de dominio (por ejemplo, clasificacion de imagenes medicas o industriales) anadiendo una cabeza o un conjunto de datos etiquetado.
- Transcripcion y analisis de audio: usar los elementos de audio de la conversacion para transcribir segmentos de voz y despues razonar sobre el texto resultante en el mismo pase.
- Evaluacion comparativa de backends: medir latencia y consumo de memoria del mismo modelo en TensorFlow, PyTorch y JAX para decidir el stack de despliegue en un entorno concreto.
- Docencia y formacion tecnica: al ser una conversion legible en Keras 3 con documentacion propia, sirve para explicar el funcionamiento interno de un decoder multimodal moderno paso a paso.
- Integracion en pipelines de investigacion con cuantizacion: cargar en int8 para reducir huella de memoria en estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 32,6 GB; en bfloat16 la inferencia requiere del orden de esa cifra mas overhead de activaciones, por lo que no cabe en GPU de consumo de 24 GB sin cuantizar.
- Con cuantizacion int8 la huella se reduce aproximadamente a la mitad, lo que abre la puerta a GPUs de 24 GB (RTX 3090/4090) con margen limitado.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 o L40S para int8.
- Cabe en GPU de consumo solo en configuracion int8 y con contexto corto; no se garantiza en tarjetas de 16 GB o menos.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX mediante ZeroModels. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasformers/gemma-3n-e4b (esta ficha) | escala E4B (cifra exacta no disponible) | no disponible | texto, imagen, audio | Gemma (gated) | Hugging Face, 6 descargas |
| google/gemma-3n-E4B | escala E4B | no disponible | texto, imagen, audio | Gemma (gated) | Hugging Face (upstream) |
| zeromodels/gemma-3n-e4b-it | escala E4B | no disponible | texto, imagen, audio | Gemma (gated) | Hugging Face, instruction-tuned |
| zeromodels/gemma-3n-e2b | escala E2B | no disponible | texto, imagen, audio | Gemma (gated) | Hugging Face, variante menor |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no esta alineado para dialogos ni sigue instrucciones de forma fiable; para uso conversacional debe emplearse la variante `-it`.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a modelos generativos, agravado en modo completacion sin instrucciones.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Gemma con acceso restringido: es necesario aceptar los terminos de Google en el Hub upstream antes de descargar; el uso comercial esta sujeto a dichos terminos.
- El repositorio es una conversion de terceros (ZeroModels), no una publicacion oficial de Google; la fidelidad numerica respecto al original no esta certificada en la informacion disponible.
- Tamano de 32,6 GB en bf16: inviable en GPU de consumo sin cuantizar.
- Longitud de contexto no documentada: no debe asumirse una ventana larga en produccion sin verificacion empirica.
- Baja adopcion (6 descargas, 0 likes) y fecha de creacion reciente: menor rodaje comunitario y menos reportes de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerasformers/gemma-3n-e4b
- Modelo base upstream: https://huggingface.co/google/gemma-3n-E4B
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Gemma 3n en ZeroModels: https://imvision12.github.io/ZeroModels/gemma3n/
- Documentacion de carga de pesos: https://imvision12.github.io/ZeroModels/loading_weights/
- Coleccion Gemma 3n de ZeroModels: https://huggingface.co/collections/zeromodels/gemma-3n-6a8eae3398ab3b9e5848c2c7
- Variante instruction-tuned: https://huggingface.co/zeromodels/gemma-3n-e4b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms

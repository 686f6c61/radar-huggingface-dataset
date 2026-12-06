# ahmedselhady/XSDPO-Gemma-4-E4B-it-300x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0

## Resumen

XSDPO-Gemma-4-E4B-it es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario ahmedselhady en Hugging Face. El nombre del repositorio codifica la receta de entrenamiento: se ha aplicado XSDPO (una variante de optimizacion por preferencias) sobre un conjunto de datos llamado "mAceReason Math 300x5", con un job de Slurm identificado como 8494771, learning rate de 3e-6, coeficiente KL de 0.001, referencia de 10752 pasos, top-k de 100, congelado de capas y restriccion al ingles (en_only).

El modelo hereda la arquitectura y capacidades del Gemma 4 E4B instructivo, orientado a tareas de imagen-texto a texto (image-text-to-text) y conversacion. Con 8.612.189.514 parametros totales y un repositorio de 51.7 GB en safetensors, es un modelo de escala media que puede abordarse con hardware de gama alta de consumo o GPUs de centro de datos.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva mas alla de la receta de entrenamiento. No hay informacion publicada sobre licencia, idiomas, benchmarks ni limitaciones especificas. Se documenta aqui lo que puede inferirse de los metadatos y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 E4B |
| Parametros totales | 8.612.189.514 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre indica entrenamiento "en_only") |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | google/gemma-4-E4B-it |
| Tamano del repositorio | 51.7 GB |
| Checkpoint publicado | step 75 (revision `step-75`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 que procesa entradas de imagen y texto y genera texto. Sobre esa base se ha aplicado un ajuste fino con la receta XSDPO, una variante de optimizacion por preferencias (DPO-like) con regularizacion KL explicita (coeficiente 0.001) frente a una referencia de 10752 pasos. El nombre del repositorio indica un entrenamiento de 300 pasos por 5 epocas (300x5), learning rate 3e-6, top-k de 100, congelado de parametros ("frozen") y restriccion al ingles ("en_only").

El conjunto de datos utilizado es "mAceReason Math 300x5", lo que sugiere un enfoque en razonamiento matematico. El job de Slurm 8494771 identifica la ejecucion. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla de la propia XSDPO. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multimodal (imagen + texto a texto), heredada del modelo base Gemma 4 E4B-it.
- Procesamiento de imagenes junto con instrucciones textuales, segun el pipeline image-text-to-text declarado.
- Razonamiento matematico, presumiblemente reforzado por el entrenamiento sobre mAceReason Math.
- Soporte de tool calling / function calling: no disponible (no confirmado para este fine-tune).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el sufijo "en_only" sugiere entrenamiento restringido al ingles.
- Modo thinking, vision o audio adicional: no disponible mas alla de la vision implícita en el pipeline.

## Casos de uso

- Evaluacion de recetas de optimizacion por preferencias: este checkpoint sirve como referencia para investigadores que quieran reproducir o comparar XSDPO frente a DPO estandar sobre Gemma 4 E4B, cargando la revision `step-75`.
- Investigacion en razonamiento matematico multimodal: al haberse entrenado sobre mAceReason Math, puede emplearse para estudiar como afecta el ajuste por preferencias a la resolucion de problemas matematicos con apoyo visual.
- Experimentos de alineacion con restriccion de idioma: el sufijo "en_only" permite analizar el efecto de limitar el entrenamiento al ingles en un modelo multilingue de base.
- Punto de partida para fine-tunes posteriores: al ser un checkpoint intermedio (step 75), puede servir como inicializacion para nuevos ajustes en dominios especificos.
- Analisis de degradacion por congelado de capas: al haberse entrenado con parametros congelados, permite estudiar que capacidades del modelo base se preservan y cuales se pierden.
- Docencia y formacion: util como ejemplo practico de pipeline de entrenamiento con Slurm, XSDPO y checkpoints intermedios en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 17-18 GB solo para pesos, mas overhead de activaciones y cache KV, lo que situa el minimo practico en torno a 24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque no se confirman formatos de cuantizacion publicados para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) para inferencia en fp16 ajustada; RTX 3090/4080 para cuantizaciones.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16 con margen limitado, y en GPUs de 16-24 GB con cuantizacion (no confirmado para este checkpoint concreto).
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se generan pesos compatibles; no confirmado para este fine-tune.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XSDPO-Gemma-4-E4B-it (este) | 8.612.189.514 | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | no disponible en esta ficha | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria. La unica comparacion posible es con el modelo base google/gemma-4-E4B-it, del que este checkpoint deriva y cuyas especificaciones no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: solo indica la receta de entrenamiento y el checkpoint (step 75); no hay descripcion de capacidades, limitaciones ni evaluacion.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base google/gemma-4-E4B-it y en los terminos de Gemma.
- Idiomas: el sufijo "en_only" sugiere que el ajuste se realizo solo en ingles, lo que puede degradar el rendimiento en castellano u otros idiomas respecto al modelo base.
- Checkpoint intermedio: al ser el step 75 de un entrenamiento de 300x5, no es necesariamente el punto optimo; el autor indica usar la revision `step-75`.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion especifica para este fine-tune.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset mAceReason Math.
- Sin validacion externa: cero descargas y cero likes, sin benchmarks publicados; no recomendable para produccion sin evaluacion propia.
- Congelado de capas ("frozen"): puede limitar la adaptacion a dominios distintos del matematico.
- Repositorio de 51.7 GB: requiere espacio de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedselhady/XSDPO-Gemma-4-E4B-it-300x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revision del checkpoint: https://huggingface.co/ahmedselhady/XSDPO-Gemma-4-E4B-it-300x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0/tree/step-75
- Paper o blog de XSDPO: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible

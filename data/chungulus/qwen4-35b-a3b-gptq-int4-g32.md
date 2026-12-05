# Chungulus/Qwen4-35B-A3B-GPTQ-INT4-G32

## Resumen

Qwen4-35B-A3B-GPTQ-INT4-G32 es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Chungulus bajo licencia Apache 2.0. Se trata de una conversion GPTQ con granularidad de grupo 32 (G32) generada sobre un entorno CUDA de Colab, calibrada con 128 secuencias de 2.048 tokens extraidas de WikiText. El objetivo es reducir el espacio en disco y los requisitos de memoria del modelo original para facilitar su despliegue en hardware mas modesto.

El modelo base es multimodal (pipeline image-text-to-text), lo que implica que acepta imagenes y texto como entrada. La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque el recuento real de safetensors del repositorio asciende a 56.823.261.843 parametros, cifra que no coincide con la etiqueta del nombre.

La relevancia de esta ficha es limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, no incluye informacion sobre idiomas soportados ni benchmarks, y la model card es extremadamente escueta. Ademas, el modelo base Qwen4-35B-A3B no puede verificarse de forma independiente con la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) segun la nomenclatura A3B; no confirmado en la model card |
| Parametros totales | 56.823.261.843 (segun safetensors); la etiqueta del nombre indica 35B |
| Parametros activos | aproximadamente 3B segun la nomenclatura A3B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 con grupo de 32 (G32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria gptqmodel) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por la nomenclatura y el pipeline declarado (image-text-to-text) se deduce un transformer multimodal con torre de vision y mezcla de expertos, pero no se aportan detalles sobre el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento original. Tampoco se indica si el modelo base recibio RLHF, DPO u otras tecnicas de alineacion.

La unica informacion concreta sobre el proceso de cuantizacion es que se realizo con GPTQModel 7.15 sobre un runtime CUDA de Colab, con calibracion sobre 128 secuencias de 2.048 tokens de WikiText. El autor indica que se verificaron la configuracion del modelo, el inventario de tensores y las sumas de comprobacion de la subida, y que la conversion parte de la revision `849378c8db0d4537b7c6731738147378729d8920` del repositorio original. Se menciona un script `qwen4_vision_runtime.py` con una funcion `load_model` para cargar la torre de vision, pero no se detalla su contenido.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag `conversational`.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de vision incluida.
- Cuantizacion de 4 bits que reduce el peso en disco respecto al modelo original.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingues ni idiomas soportados.
- No se documentan capacidades especificas de codigo o matematicas.

## Casos de uso

- Despliegue de un modelo multimodal en infraestructura con VRAM limitada: la cuantizacion INT4-G32 reduce el peso del modelo respecto a los pesos originales en precision completa, lo que permite servirlo en GPUs con menos memoria que las requeridas por el modelo base.
- Experimentacion e investigacion con modelos MoE multimodales: util para estudiar el comportamiento de la cuantizacion GPTQ sobre una arquitectura con torre de vision, comparando la salida del modelo cuantizado con la del original.
- Prototipado de asistentes que reciben capturas de pantalla o imagenes junto a texto: el pipeline image-text-to-text permite construir demos de descripcion de imagenes o respuesta a preguntas visuales, siempre que se valide la calidad tras la cuantizacion.
- Evaluacion de pipelines de cuantizacion: sirve como referencia practica de como aplicar GPTQModel 7.15 con calibracion WikiText y verificar tensores y checksums en un flujo reproducible.
- Pruebas de integracion con gptqmodel: util para validar que la libreria carga correctamente un checkpoint cuantizado con grupo 32 en entornos CUDA.
- Docencia y formacion: ejemplo de publicacion de un modelo cuantizado con licencia permisiva para explicar el proceso de conversion, calibracion y publicacion en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 66,1 GB, por lo que el checkpoint en disco es de ese orden; en memoria, un modelo de 56.800 millones de parametros en 4 bits requiere aproximadamente 28 GB solo para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, se necesitarian GPUs con 40-80 GB de VRAM (A100, H100) o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de este tamano en 4 bits no cabe en una RTX 4090 (24 GB) sin offloading a CPU o sin cuantizacion mas agresiva.
- Opciones de despliegue: la model card solo menciona GPTQModel 7.15 y el script `qwen4_vision_runtime.py`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-INT4-G32 (este) | 56,8B (safetensors) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nombre | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- La cuantizacion GPTQ INT4 puede degradar la calidad de las respuestas respecto al modelo original; no se aportan evaluaciones que cuantifiquen esa perdida.
- La calibracion se realizo unicamente con WikiText, un corpus de texto en ingles; esto puede sesgar el comportamiento del modelo cuantizado hacia ese dominio y no cubre bien el modo multimodal.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni limitaciones de contexto.
- El recuento de parametros de safetensors (56,8B) no coincide con la etiqueta del nombre (35B), lo que genera incertidumbre sobre el tamano real y la arquitectura.
- El modelo base Qwen4-35B-A3B no puede verificarse con la informacion disponible; conviene confirmar su existencia y su model card antes de usarlo en produccion.
- El repositorio no tiene descargas ni likes, y la model card es muy escueta; no hay evidencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el autor remite a `LICENSE` para los terminos de redistribucion; conviene revisar ese fichero antes de un uso comercial.
- El script de carga `qwen4_vision_runtime.py` no esta documentado en detalle; su contenido y su mantenimiento no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-GPTQ-INT4-G32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

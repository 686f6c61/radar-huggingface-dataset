# mensaprodigy/Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP

## Resumen

MensaProdigy Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP es una cuantizacion de precision mixta del modelo multimodal Qwen4-35B-A3B, publicada por el usuario mensaprodigy. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos del modelo base de Qwen con un esquema de cuantizacion orientado al runtime oMLX (variante de MLX para Apple Silicon). El objetivo es reducir el espacio en disco y la memoria necesaria para inferencia manteniendo en BF16 aquellas partes sensibles a la cuantizacion: los tensores PLE, el predictor MTP y los tensores de vision.

El modelo base es un transformer de tipo Mixture of Experts con capacidades de imagen-a-texto (pipeline image-text-to-text), lo que implica que acepta entradas multimodales. El repositorio declara 56.823.261.843 parametros totales segun los safetensors, aunque el nombre comercial del modelo base indica 35B, lo que sugiere que la cifra del nombre corresponde a los parametros activos o a una convencion del autor del modelo original. El payload indexado ocupa aproximadamente 64,6 GB.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE multimodal de gran tamano en entornos Apple Silicon mediante oMLX 0.8.5 o superior, con un reparto de precision que busca preservar la calidad de los componentes criticos (vision y prediccion multi-token) mientras comprime el nucleo de pesos a 4 bits. No se incluyen benchmarks de inferencia en la release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, segun tags qwen4_moe; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre del modelo base indica 35B-A3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e 4-bit con group size 64 y calibracion mejorada en el nucleo; BF16 en tensores PLE, MTP y vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (indexado), compatible con transformers y oMLX |

## Arquitectura y entrenamiento

La informacion disponible describe una arquitectura MoE multimodal (tag qwen4_moe, pipeline image-text-to-text) con un componente de prediccion multi-token (MTP) y tensores PLE. No se detallan en la model card el numero de expertos, la dimension oculta, el numero de capas ni la composicion del dataset de entrenamiento del modelo base. Tampoco se indica si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica de esta release concreta es el esquema de precision mixta: el nucleo de pesos se cuantiza a 4 bits con oQe (group size 64, calibracion mejorada), mientras que los tensores PLE, el predictor MTP y los tensores de vision se mantienen en BF16 en shards sidecar dedicados. Este reparto busca evitar la degradacion que la cuantizacion agresiva provocaria en los modulos responsables de la prediccion especulativa y del procesamiento visual. El repositorio incluye un BUILD-MANIFEST.txt con los detalles de construccion y validacion de tensores, aunque se han omitido las rutas locales del sistema de ficheros.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen a texto: el pipeline declarado es image-text-to-text y los tensores de vision se conservan en BF16.
- Prediccion multi-token (MTP): el predictor se mantiene en BF16, lo que sugiere soporte de decodificacion especulativa o generacion acelerada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado para oMLX 0.8.5 o superior, por lo que encaja en flujos de trabajo sobre Mac con chip de la serie M que necesiten un MoE multimodal sin depender de GPUs dedicadas.
- Prototipado de aplicaciones vision-lenguaje: al conservar los tensores de vision en BF16, es adecuado para experimentar con tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados.
- Evaluacion de tecnicas de cuantizacion: util como referencia para estudiar el impacto de mantener PLE y MTP en BF16 frente a cuantizarlos, comparando calidad con el modelo base.
- Generacion acelerada con MTP: el predictor multi-token en BF16 permite probar decodificacion especulativa en entornos MLX y medir su efecto en latencia.
- Investigacion sobre MoE multimodal: sirve como banco de pruebas para analizar el comportamiento de un MoE de gran tamano con precision mixta en tareas de razonamiento y percepcion.
- Despliegue con transformers: al incluir configuracion, tokenizer y processor, puede cargarse en pipelines de transformers para integracion en servicios backend, siempre que el hardware soporte el payload de 64,6 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta release no incluye benchmark de inferencia.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el payload indexado es de aproximadamente 64,6 GB, por lo que se necesita al menos esa cantidad de memoria mas el overhead del runtime y del contexto.
- GPU recomendadas: no se especifican en la informacion. El destino declarado es oMLX sobre Apple Silicon, lo que implica memoria unificada de al menos 64 GB (configuraciones de 64, 96, 128 GB o superiores).
- Cabe en GPU de consumo: no hay datos que lo confirmen; un payload de 64,6 GB supera la VRAM de la mayoria de GPUs de consumo actuales.
- Opciones de despliegue: oMLX 0.8.5 o superior (runtime declarado) y transformers (libreria declarada). Otros runtimes como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MensaProdigy Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP | 56.823.261.843 | no disponible | Apache-2.0 | safetensors (oQ4e + BF16) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible | no disponible | Apache-2.0 | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache-2.0 (heredada) | no disponible | no disponible |

La comparativa se limita al modelo base, del que esta release es una cuantizacion. No se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits del nucleo puede introducir degradacion de calidad respecto al modelo base; no se aportan metricas que cuantifiquen esa perdida.
- El modelo esta orientado especificamente a oMLX 0.8.5 o superior; su uso fuera de ese runtime no esta validado en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de funcionamiento en produccion.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma del modelo base en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la model card del modelo base para condiciones adicionales.
- El BUILD-MANIFEST.txt publicado omite rutas locales, lo que limita la reproducibilidad exacta del proceso de construccion.
- El desajuste entre el nombre (35B) y los parametros reales en safetensors (56,8B) debe tenerse en cuenta al planificar requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mensaprodigy/Qwen4-35B-A3B-oQ4e-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada en la construccion: 849378c8db0d4537b7c6731738147378729d8920

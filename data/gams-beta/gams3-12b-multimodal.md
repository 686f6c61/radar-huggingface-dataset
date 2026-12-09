# GaMS-Beta/GaMS3-12B-Multimodal

## Resumen

GaMS3-12B-Multimodal es un modelo de lenguaje y vision (VLM) especializado en esloveno, desarrollado por GaMS-Beta como un ajuste fino supervisado (SFT) de google/gemma-3-12b-it. Resuelve la tarea de dar soporte multimodal de calidad a un idioma de bajos recursos como el esloveno, cubriendo respuesta a preguntas visuales, descripcion de imagenes y dialogo multimodal, tanto en esloveno como en ingles.

El modelo parte de la arquitectura Gemma 3 de 12.187.325.040 parametros y se entrena sobre una mezcla curada de 1.399.076 ejemplos que combina datos eslovenos de instruccion imagen-texto (LLaVA v1.5 traducido, Ilustrirani Slovenec, VLM Semantics SLO), corpus textuales eslovenos (noticias, Wikipedia, entidades y lugares) y los datos originales de ajuste textual de GaMS. La longitud maxima de secuencia durante el entrenamiento se limita a 3.000 tokens, con una media de 674,73 tokens por ejemplo.

Es relevante porque demuestra que es posible adaptar un VLM generalista de 12B a un idioma europeo de cobertura limitada mediante SFT sobre datos verificados por reglas, con licencia MIT y pesos en safetensors, lo que facilita su reutilizacion e integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (vision-language model) |
| Parametros totales | 12.187.325.040 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento limitado a 3.000 tokens por ejemplo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | esloveno (sl) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-12b-it, un transformer denso de 12B parametros con capacidad multimodal (procesamiento conjunto de imagen y texto). GaMS-Beta realiza un ajuste fino supervisado con un entrenador SFT propio sobre una mezcla de datos eslovenos e ingleses verificada por reglas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

La mezcla de entrenamiento tiene 1.399.076 ejemplos con una longitud maxima de 3.000 tokens y una media de 674,73 tokens. La composicion es: LLaVA v1.5 traducido al esloveno (456.829 ejemplos, 32,65%), LLaVA v1.5 en ingles (104.469, 7,47%), datos textuales originales de GaMS de entrenamiento (228.379, 16,32%) y validacion (24.854, 1,78%), noticias eslovenas (217.348, 15,54%), personas, asentamientos y puntos de interes eslovenos (168.380, 12,04%), Wikipedia eslovena (122.722, 8,77%), VLM semantics (40.189, 2,87%) e Ilustrirani Slovenec OCR (35.906, 2,57%). Los conjuntos publicos de referencia son SLO-VLM-IT-Dataset 1.0, Ilustrirani Slovenec Multimodal Document Understanding Dataset y VLM Semantics SLO Benchmark.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno en esloveno e ingles.
- Respuesta a preguntas visuales (VQA) sobre imagenes.
- Descripcion y subtitulado de imagenes (image captioning).
- Comprension de documentos con componente OCR, apoyada en el subconjunto Ilustrirani Slovenec OCR.
- Dialogo multimodal texto-imagen (pipeline image-text-to-text).
- Procesamiento de contenido cultural y geografico esloveno (personas, asentamientos, puntos de interes).
- Soporte de plantilla de chat mediante `apply_chat_template` de transformers.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, audio ni modo thinking.

## Casos de uso

- Atencion al cliente en esloveno: el modelo gestiona conversaciones multi-turno con entrada de imagenes (capturas, fotos de producto) y responde en esloveno, idioma para el que la mayoria de VLMs generalistas rinden por debajo de su nivel en ingles.
- Accesibilidad y descripcion de imagenes: generacion automatica de texto alternativo y descripciones en esloveno para contenidos web, aprovechando los datos de captioning de LLaVA traducido.
- Digitalizacion de documentos eslovenos: extraccion y comprension de texto en imagenes de documentos escaneados gracias al subconjunto OCR de Ilustrirani Slovenec.
- Turismo y patrimonio cultural: respuesta a preguntas sobre imagenes de ciudades, monumentos y puntos de interes eslovenos, apoyada en el subconjunto de personas, asentamientos y puntos de interes.
- Moderacion y analisis de contenido visual: clasificacion y descripcion de imagenes con contexto textual en esloveno dentro de pipelines de revision.
- Investigacion en NLP de bajos recursos: base para experimentos de adaptacion multimodal al esloveno, con licencia MIT y pesos safetensors que facilitan la reproducibilidad.
- Asistentes educativos: explicacion de imagenes y material visual en esloveno para entornos escolares, con dialogo multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 24-25 GB solo para pesos (12,19B parametros), mas overhead de activaciones y cache KV; se recomienda al menos 32 GB de VRAM en bf16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar.
- En GPU de consumo: una RTX 4090 (24 GB) queda al limite en bf16 y probablemente requiera cuantizacion o offloading; en cuantizacion de 8 bits o 4 bits podria caber, aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: transformers con `Gemma3ForConditionalGeneration` y `AutoProcessor` (metodo documentado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no se documentan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaMS3-12B-Multimodal | 12,19B | no disponible (entrenamiento a 3.000 tokens) | esloveno, ingles | MIT | Hugging Face (32 descargas) |
| google/gemma-3-12b-it (base) | 12B | no disponible en la informacion | multilingue (amplio) | Gemma Terms of Use | Hugging Face |
| Alternativas VLM de ~12B especializadas en idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en esloveno e ingles: el rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Entrenado con secuencias de hasta 3.000 tokens; el comportamiento con contextos mas largos no esta validado.
- Riesgo de alucinacion inherente a los VLMs, especialmente en descripcion de imagenes ambiguas o documentos de baja calidad.
- Sesgos potenciales heredados del modelo base Gemma 3 y de los corpus eslovenos utilizados (noticias, Wikipedia, LLaVA traducido), que pueden reflejar sesgos de genero, geograficos o culturales.
- La traduccion automatica de LLaVA v1.5 al esloveno puede introducir ruido linguistico en las respuestas.
- Licencia MIT declarada por el autor, pero al derivar de google/gemma-3-12b-it conviene revisar los terminos de uso de Gemma para uso comercial en produccion.
- Traccion muy baja (32 descargas, 0 likes) y publicacion reciente: no hay validacion externa ni benchmarks publicos que respalden el rendimiento.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia de alto rendimiento (vLLM, TGI), lo que limita el despliegue a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/GaMS-Beta/GaMS3-12B-Multimodal
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- SLO-VLM-IT-Dataset 1.0: https://clarin.si/repository/xmlui/handle/11356/2050
- Ilustrirani Slovenec Multimodal Document Understanding Dataset: https://www.clarin.si/repository/xmlui/handle/11356/2317
- VLM Semantics SLO Benchmark: https://huggingface.co/datasets/maticmatusek/VLM_semantics_SLO_benchmark

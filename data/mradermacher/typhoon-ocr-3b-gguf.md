# mradermacher/typhoon-ocr-3b-GGUF

## Resumen

typhoon-ocr-3b-GGUF es la version cuantizada en formato GGUF del modelo typhoon-ocr-3b, un modelo vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) y comprension de documentos, desarrollado originalmente por typhoon-ai y cuantizado por mradermacher. El modelo resuelve el problema de extraer texto estructurado de imagenes de documentos, con soporte nativo para ingles y tailandes, lo que lo hace especialmente relevante para flujos de digitalizacion de documentos en entornos multilingues del sudeste asiatico.

Con aproximadamente 3.085 millones de parametros (3B), el modelo combina un codificador visual con un modelo de lenguaje para procesar imagenes y generar texto de forma conversacional. La cuantizacion GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp y herramientas compatibles, reduciendo el peso desde los 6,3 GB en f16 hasta 1,4 GB en Q2_K.

La relevancia actual radica en la disponibilidad de un OCR de codigo abierto con licencia Apache 2.0 que puede desplegarse localmente sin dependencias de APIs externas, algo critico para aplicaciones que manejan documentos sensibles o que operan en entornos con conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal con codificador visual y modelo de lenguaje) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (en), tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base typhoon-ocr-3b es un modelo vision-lenguaje de aproximadamente 3B parametros que combina un codificador de imagenes con un modelo de lenguaje autorregresivo. La arquitectura exacta (tipo de codificador visual, familia del modelo de lenguaje subyacente, numero de capas y dimensiones) no se detalla en la informacion disponible. El modelo esta disenado para tareas de OCR y comprension de documentos, procesando imagenes como entrada y generando texto como salida en un formato conversacional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF realizada por mradermacher emplea cuantizaciones estaticas (convert_type: hf, quantize_version: 2) e incluye un fichero mmproj separado que actua como suplemento multimodal necesario para procesar las imagenes. Existe tambien una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/typhoon-ocr-3b-i1-GGUF, que suele ofrecer mejor calidad a tamanos equivalentes.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Comprension de documentos: extraccion de texto estructurado a partir de imagenes.
- Procesamiento multimodal: acepta imagenes como entrada ademas de texto.
- Generacion de texto conversacional en formato multi-turno.
- Soporte multilingue limitado a ingles y tailandes.
- Capacidad de ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- No se ha documentado soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- No se ha documentado modo thinking, vision avanzada mas alla de OCR ni capacidades de audio.

## Casos de uso

- Digitalizacion de documentos en tailandes e ingles: el modelo puede procesar imagenes de facturas, formularios y documentos escaneados y extraer el texto para su posterior indexacion o almacenamiento en bases de datos, aprovechando su soporte nativo para ambos idiomas.
- Automatizacion de entrada de datos: en lugar de teclear manualmente informacion de documentos fisicos, se puede enviar una foto o escaneo al modelo y obtener el texto estructurado, reduciendo errores humanos en procesos administrativos.
- Procesamiento de documentos en el borde (edge): gracias a las cuantizaciones Q4_K_S y Q4_K_M (1,9-2,0 GB), el modelo puede ejecutarse en dispositivos con recursos limitados, como mini-PC o portatiles sin GPU dedicada, para tareas de OCR en local.
- Cumplimiento normativo y privacidad: al ejecutarse localmente sin enviar documentos a APIs externas, es adecuado para sectores como salud, legal o financiero donde los documentos contienen datos sensibles y no pueden salir de la infraestructura propia.
- Archivado y busqueda documental: integrado en un pipeline de ingestion, el modelo puede convertir lotes de imagenes de archivo en texto buscable, facilitando la creacion de indices full-text sobre documentos historicos.
- Aplicaciones moviles o embebidas: la cuantizacion Q2_K (1,4 GB) permite considerar el despliegue en entornos con memoria muy restringida, aunque con menor calidad de reconocimiento, para aplicaciones de escaneo rapido en campo.
- Preprocesamiento para pipelines de NLP: el texto extraido por el modelo puede alimentar etapas posteriores de analisis (clasificacion, extraccion de entidades, traduccion) en sistemas de gestion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para cuantizaciones Q4 (incluyendo el fichero mmproj), alrededor de 4 GB para Q8_0, y aproximadamente 7 GB para f16.
- El fichero mmproj es obligatorio para el procesamiento de imagenes; debe cargarse junto con el modelo principal (0,9 GB en Q8_0 o 1,4 GB en f16 adicionales).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad. Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM para cuantizaciones Q4_K_S/Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (LM Studio, koboldcpp, entre otros). Para el modelo base en safetensors, transformers con aceleracion por GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| typhoon-ocr-3b-GGUF (este) | ~3,09 B | no disponible | en, th | Apache 2.0 | GGUF |
| typhoon-ocr-3b (base) | ~3,09 B | no disponible | en, th | Apache 2.0 | safetensors |
| Alternativas OCR de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables directos en la documentacion proporcionada. El modelo base typhoon-ocr-3b es la referencia inmediata, del que esta version GGUF es una cuantizacion. Para una comparativa rigurosa con otros modelos OCR (como Donut, TrOCR o PaddleOCR) seria necesario consultar benchmarks externos no incluidos en esta informacion.

## Limitaciones y advertencias

- Idiomas limitados: solo se documenta soporte para ingles y tailandes; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto que no aparece en la imagen, especialmente en documentos con baja calidad, ruido o tipografias poco comunes.
- La cuantizacion degrada la calidad: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.
- El fichero mmproj es imprescindible para el procesamiento de imagenes; sin el, el modelo no puede realizar OCR.
- No se dispone de informacion sobre sesgos especificos, limites de contexto ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar (atribucion y aviso de cambios).
- Al ser una cuantizacion de terceros (mradermacher), la responsabilidad sobre el comportamiento del modelo recae en el modelo base original de typhoon-ai.
- No se han documentado resultados de benchmarks que permitan estimar la precision del OCR en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/typhoon-ocr-3b-GGUF
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr-3b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/typhoon-ocr-3b-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#typhoon-ocr-3b-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- GitHub de mradermacher: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

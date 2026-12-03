# mradermacher/Drishti-2B-GGUF

## Resumen

Drishti-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Welltech-AI/Drishti-2B, publicada por el usuario mradermacher. Se trata de un modelo de vision-lenguaje (VLM) de pequeno tamano, con aproximadamente 1.880 millones de parametros, orientado a tareas de OCR, comprension de documentos (DocVQA) y grounding de interfaces graficas (GUI grounding). La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base emplea una arquitectura derivada de Qwen (la etiqueta del repositorio indica "qwen3_5") y se ha construido mediante una tecnica de "weight soup", es decir, la fusion de pesos de varios modelos entrenados. Esta orientado principalmente al idioma ingles y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su reducido tamano lo hace atractivo para despliegues en el borde (edge) y en entornos con recursos limitados.

La relevancia de esta ficha radica en que ofrece una via practica para probar un VLM especializado en OCR y documentos sin necesidad de GPU de datacenter, aunque la informacion publica sobre el modelo base es limitada y muchos detalles tecnicos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base derivada de Qwen (tag "qwen3_5"), weight soup |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Drishti-2B es un VLM construido sobre una arquitectura tipo transformer con un codificador visual acoplado a un modelo de lenguaje, segun indican las etiquetas del repositorio (vision, multimodal, vlm, qwen3_5). La tecnica de "weight soup" sugiere que los pesos finales resultan de promediar o fusionar varios checkpoints entrenados, una practica habitual para mejorar robustez sin reentrenar desde cero. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF la realiza mradermacher de forma estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se incluyen ficheros mmproj separados (f16 y Q8_0) necesarios para procesar imagenes en llama.cpp. No se han publicado (por este autor) cuantizaciones ponderadas o con imatrix en el momento de la ficha.

## Capacidades

- Generacion de texto y comprension de imagenes (VLM).
- OCR, con enfasis en OCR de idiomas indicos (tag "indic-ocr") y texto en general.
- Comprension de documentos y respuesta a preguntas sobre documentos (DocVQA).
- GUI grounding: localizacion de elementos de interfaz a partir de instrucciones.
- Conversacion multimodal multi-turno (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Razonamiento multi-paso y agentes: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el OCR indico puede implicar cobertura de escrituras indicas.
- Modo thinking, vision, audio: vision confirmada; thinking y audio no disponibles.

## Casos de uso

- Digitalizacion de documentos con OCR: el modelo puede extraer texto de imagenes de documentos escaneados, aprovechando su especializacion en OCR y DocVQA, y ejecutarse en local con llama.cpp.
- Respuesta a preguntas sobre documentos (DocVQA): util para asistentes que responden preguntas concretas sobre facturas, formularios o contratos a partir de una imagen.
- Automatizacion de interfaces (GUI grounding): permite identificar botones, campos y elementos de pantalla para agentes de automatizacion de escritorio o pruebas de UI.
- Procesamiento de documentos en el borde: al caber en cuantizaciones de 1,1-1,4 GB, puede desplegarse en dispositivos con poca memoria para tareas de OCR sin conexion.
- Extraccion de datos de recibos y tickets: pipeline de captura de campos estructurados en entornos de contabilidad o gastos.
- Prototipado rapido de aplicaciones multimodales: su tamano reducido permite iterar en estaciones de trabajo sin GPU dedicada, usando la version Q4_K_M o Q5_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,4 GB para cuantizaciones Q2_K a Q4_K_M, hasta ~2,1 GB en Q8_0 y ~3,9 GB en f16; anadir ~0,5-0,8 GB para el fichero mmproj.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien viable en CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y herramientas compatibles con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Drishti-2B-GGUF | ~1,88 B | no disponible | Apache 2.0 | GGUF | VLM especializado en OCR/DocVQA/GUI |
| Qwen2-VL-2B | ~2 B | no disponible | Apache 2.0 | safetensors/GGUF | VLM generalista multilingue |
| SmolVLM-2B | ~2 B | no disponible | Apache 2.0 | safetensors/GGUF | VLM ligero para el borde |
| Florence-2-base | ~0,23 B | no disponible | MIT | safetensors | Vision especializada en tareas |

Los datos de los modelos comparados son aproximados y no se han verificado contra la informacion proporcionada; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- La informacion publica sobre el modelo base es escasa: no hay datos de contexto, entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion inherente a los VLM, especialmente en OCR de documentos con baja resolucion o idiomas no cubiertos.
- Soporte de idiomas limitado al ingles segun la model card; el OCR indico puede no estar validado en todas las escrituras.
- La tecnica de weight soup puede introducir comportamientos impredecibles no documentados.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base original.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K) pueden degradar notablemente el OCR y el grounding.
- No se han publicado cuantizaciones ponderadas/imatrix por el autor, lo que limita opciones de optimizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Drishti-2B-GGUF
- Modelo base: https://huggingface.co/Welltech-AI/Drishti-2B
- Pagina de descargas del autor: https://hf.tst.eu/model#Drishti-2B-GGUF
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

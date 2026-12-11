# mradermacher/Iraya-7b-instruct-ocr-V1-GGUF

## Resumen

Iraya-7b-instruct-ocr-V1 es un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) desarrollado por IrayaEnergies, orientado a tareas de instruccion y reconocimiento optico de caracteres (OCR). Esta ficha describe la version cuantizada en formato GGUF publicada por mradermacher, un conocido generador de cuantizaciones de la comunidad de Hugging Face. El modelo base es `IrayaEnergies/Iraya-7b-instruct-ocr-V1`, y esta variante GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 7B especializado en OCR e instrucciones en hardware de consumo, algo inviable con los pesos originales en precision completa. El repositorio incluye un fichero `mmproj-fp16` de 1,5 GB, lo que indica que el modelo base es multimodal (procesa imagenes ademas de texto), coherente con su orientacion a OCR.

La informacion disponible sobre el modelo base es escasa: la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion y no detalla arquitectura, datos de entrenamiento ni benchmarks. Los datos tecnicos que se ofrecen a continuacion proceden del repositorio de Hugging Face y de la propia model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con proyector `mmproj`; presumiblemente transformer) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas `mmproj-fp16` para la parte multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales del modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El dato de parametros totales (7.615.616.512) es coherente con un transformer decoder-only de aproximadamente 7,6B parametros, tipico de la familia de modelos de 7B. La presencia del fichero `mmproj-fp16` (multi-modal supplement) confirma que el modelo incorpora un proyector multimodal que permite procesar imagenes junto con texto, lo que encaja con su especializacion en OCR.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio cuantizado unicamente documenta el proceso de conversion a GGUF: cuantizacion estatica (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) y la ausencia de cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto e instrucciones en ingles (modelo `instruct`).
- Reconocimiento optico de caracteres (OCR) sobre imagenes, gracias al componente multimodal (`mmproj`).
- Procesamiento de entradas multimodales imagen + texto, segun indica la presencia del proyector multimodal.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integracion con infraestructuras de inferencia tipo API.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma (`en`).
- Modo thinking, vision, audio u otras capacidades especiales: solo se confirma vision/OCR; el resto no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer texto de imagenes de facturas, formularios o apuntes gracias a su componente OCR multimodal, reduciendo la necesidad de pipelines separados de OCR + LLM.
- Procesamiento de tickets y recibos en back-office: integrado en un flujo que recibe la imagen del ticket y devuelve los campos estructurados en texto, adecuado por su tamano de 7B que permite despliegue en servidores modestos.
- Extraccion de texto de capturas de pantalla o imagenes de interfaz: util para tareas de automatizacion de QA o documentacion tecnica donde se necesita transcribir contenido visual.
- Asistente conversacional especializado en lectura de documentos: al ser un modelo `instruct` conversacional, puede mantener dialogos multi-turno sobre el contenido de una imagen previamente procesada.
- Prototipado rapido en local: las cuantizaciones Q4_K_M (4,8 GB) permiten ejecutar el modelo en una GPU de consumo o incluso en CPU, lo que facilita experimentacion sin infraestructura dedicada.
- Despliegue en edge o entornos con recursos limitados: la version Q2_K (3,1 GB) posibilita inferencia en dispositivos con poca VRAM, aunque con perdida de calidad, para tareas de OCR no criticas.
- Integracion en pipelines de CI/CD o herramientas internas mediante endpoints compatibles, para automatizar la transcripcion de documentacion grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~3,1 GB de pesos; ~4-5 GB de VRAM en total con overhead.
  - Q4_K_M: ~4,8 GB de pesos; ~6-7 GB de VRAM en total.
  - Q8_0: ~8,2 GB de pesos; ~10 GB de VRAM en total.
  - f16: ~15,3 GB de pesos; ~16-18 GB de VRAM en total.
  - El proyector multimodal `mmproj-fp16` anade ~1,5 GB adicionales cuando se procesan imagenes.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 24 GB o A100/H100 para f16. Para Q2_K basta una GPU de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4/Q5; en 6 GB con Q2_K/Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF (incluido el soporte multimodal de llama.cpp para `mmproj`). vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparacion rigurosa con alternativas. Se indica "no disponible" para benchmarks y metricas. A nivel estructural, podria compararse con otros modelos de 7B multimodales/OCR cuantizados en GGUF, pero la informacion proporcionada no incluye datos de esos modelos ni resultados del presente.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Iraya-7b-instruct-ocr-V1 (GGUF) | 7,6B | no disponible | no disponible | GGUF | no disponible |
| Alternativas de 7B OCR/multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); su uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (`IrayaEnergies/Iraya-7b-instruct-ocr-V1`) antes de usarlo en produccion.
- Ausencia de benchmarks: no hay evidencia publicada sobre su calidad en OCR, razonamiento o generacion, por lo que no se recomienda asumir un rendimiento concreto sin evaluacion propia.
- Riesgo de alucinacion: como todo LLM, puede generar texto plausible pero incorrecto, especialmente en OCR de imagenes de baja calidad o con tipografias complejas.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad; para tareas de OCR precisas se recomienda Q5_K_M o superior.
- El componente multimodal requiere el fichero `mmproj-fp16` adicional y un runtime con soporte multimodal; no todos los clientes GGUF lo manejan.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que limita la calidad maxima alcanzable en cuantizaciones pequenas.
- Informacion muy escasa sobre el modelo base: se desconoce la longitud de contexto, los datos de entrenamiento y las tecnicas de alineacion, lo que dificulta evaluar su idoneidad para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Iraya-7b-instruct-ocr-V1-GGUF
- Modelo base: https://huggingface.co/IrayaEnergies/Iraya-7b-instruct-ocr-V1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Iraya-7b-instruct-ocr-V1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

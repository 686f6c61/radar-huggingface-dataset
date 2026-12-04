# mradermacher/KuroVision-8B-Brasil-GGUF

## Resumen

KuroVision-8B-Brasil es un modelo de lenguaje y vision de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) desarrollado por engenho-ai dentro de la denominada "linha-kuro". El modelo esta especializado en tareas de vision-language, con un enfasis declarado en OCR para el portugues de Brasil y en su uso como agente de interfaces graficas (GUI agent). Esta ficha describe la version cuantizada en formato GGUF publicada por mradermacher, que facilita la ejecucion local del modelo mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que traslada un modelo multimodal de 8B a formatos ligeros (desde 3,4 GB en Q2_K hasta 16,5 GB en f16) que caben en GPUs de consumo, manteniendo los ficheros mmproj necesarios para el procesamiento de imagenes. El modelo base esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

No se dispone de informacion publica sobre la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks en la informacion proporcionada. Los datos tecnicos disponibles se limitan a los parametros totales, la licencia, los idiomas declarados (portugues e ingles) y el listado de cuantizaciones generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language basado en transformers) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base engenho-ai/KuroVision-8B-Brasil. Por el nombre, el tamano (8B) y las etiquetas de la model card, se trata de un modelo vision-language que combina un codificador visual con un modelo de lenguaje, empaquetado en formato GGUF junto con un fichero mmproj que contiene los pesos del proyector multimodal. El repositorio cuantizado incluye dos variantes del mmproj (Q8_0 de 0,9 GB y f16 de 1,3 GB), lo que confirma la presencia de una torre de vision separada.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion estatica (quantize_version 2, convert_type hf) y a listar los ficheros generados.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Procesamiento de imagenes y comprension visual (vision-language).
- OCR especializado en documentos y texto en portugues de Brasil.
- Uso como agente de interfaces graficas (GUI agent), segun las etiquetas del modelo.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Formato conversacional (tag conversational) para dialogos multi-turno.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Digitalizacion de documentos brasilenos: el modelo puede extraer texto de facturas, formularios y documentos escaneados en portugues de Brasil gracias a su especializacion en OCR, procesando la imagen y devolviendo el contenido estructurado.
- Automatizacion de tareas de escritorio: como GUI agent, puede interpretar capturas de pantalla e identificar elementos de interfaz para guiar flujos de automatizacion en aplicaciones de escritorio.
- Atencion al cliente en portugues: al ser conversacional y bilingue, puede gestionar dialogos multi-turno con usuarios brasilenos, aunque la longitud de contexto no esta documentada.
- Analisis de imagenes con texto: util para moderacion de contenido o extraccion de informacion de capturas, carteles y fotografias que contengan texto en portugues.
- Asistencia a personas con discapacidad visual: descripcion de imagenes y lectura de texto en pantalla en portugues, desplegado localmente con llama.cpp.
- Prototipado en entornos con recursos limitados: las cuantizaciones Q4_K_S (4,9 GB) y Q4_K_M (5,1 GB) permiten ejecutar el modelo en GPUs de consumo para pruebas de concepto de vision-language sin infraestructura cloud.
- Investigacion en OCR multilingue: como punto de partida para experimentos de reconocimiento de texto en portugues frente a otros modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 y 5 GB con Q4_K_S o Q4_K_M (mas el mmproj Q8_0 de 0,9 GB); en torno a 9-10 GB con Q8_0; aproximadamente 17-18 GB con f16 incluyendo el proyector.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 o A100 para Q8_0 y f16.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q5_K_M en tarjetas de 6-8 GB (Q2_K ocupa 3,4 GB), y con Q4_K_M en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; requiere cargar el fichero mmproj correspondiente para las funciones de vision. El modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroVision-8B-Brasil (esta ficha) | 8,19B | no disponible | Apache 2.0 | GGUF, safetensors | Vision-language con OCR en portugues y GUI agent |
| Alternativas de 7-8B vision-language | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos concretos de la misma categoria. Se recomienda consultar el modelo base engenho-ai/KuroVision-8B-Brasil para obtener datos comparativos adicionales.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo; al estar especializado en portugues de Brasil, su rendimiento en otros idiomas o variantes del portugues puede ser inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B, especialmente en tareas de OCR con imagenes de baja calidad o texto manuscrito.
- La longitud de contexto no esta documentada, lo que impide garantizar el rendimiento en conversaciones o documentos largos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales sobre los datos de entrenamiento o los pesos del codificador visual.
- El modelo esta optimizado para portugues de Brasil; su uso en castellano no esta documentado ni garantizado.
- No hay datos publicados de evaluacion que permitan estimar la fiabilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/KuroVision-8B-Brasil-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroVision-8B-Brasil
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/KuroVision-8B-Brasil-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#KuroVision-8B-Brasil-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/

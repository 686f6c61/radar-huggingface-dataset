# mradermacher/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8 es un modelo de vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) y comprension de documentos, desarrollado originalmente por el equipo PaddlePaddle. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base combina la familia ERNIE4.5 con el ecosistema PaddleOCR y esta disenado para tareas de image-to-text sobre documentos complejos.

Con aproximadamente 466 millones de parametros, el modelo se situa en la categoria de modelos ligeros, lo que facilita su despliegue en hardware de consumo. Su especializacion cubre no solo texto plano, sino tambien layout de documentos, tablas, formulas, graficos y sellos, lo que lo hace util para pipelines de digitalizacion y extraccion estructurada de informacion. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia actual de esta ficha radica en que ofrece una via practica para ejecutar un modelo OCR-VL especializado en local, sin depender de APIs en la nube, gracias a las cuantizaciones GGUF que reducen el peso a entre 0,3 y 1,0 GB segun el nivel de compresion. Esto lo convierte en una opcion atractiva para procesamiento de documentos en entornos con requisitos de privacidad o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en ERNIE4.5 y PaddleOCR (detalles de capas no disponibles) |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 4,4 GB (incluye todas las cuantizaciones) |
| Pipeline | image-to-text |
| Libreria | transformers |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza vision-lenguaje y su vinculacion con ERNIE4.5 y PaddleOCR. Se trata de un modelo de imagen a texto orientado a OCR y comprension de documentos, lo que implica un codificador visual acoplado a un decodificador de lenguaje. No se especifican el numero de capas, la dimension de los embeddings, el mecanismo de atencion ni la composicion del dataset de entrenamiento.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la presencia de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card de esta ficha corresponde unicamente al trabajo de cuantizacion realizado por mradermacher, que genera cuantizaciones estaticas (no ponderadas ni con imatrix) a partir de los pesos originales en safetensors. Las cuantizaciones se ofrecen en multiples niveles, desde Q2_K hasta f16, con tamanos que van de 0,3 GB a 1,0 GB.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Comprension de layout de documentos, incluyendo la identificacion de regiones y estructura.
- Extraccion de tablas.
- Reconocimiento de formulas matematicas.
- Interpretacion de graficos.
- Deteccion y lectura de sellos.
- Spotting (localizacion de texto en la imagen).
- Conversion de imagen a texto (image-to-text) en un unico paso.
- Soporte multilingue, con enfasis en ingles y chino.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.

No se dispone de informacion sobre soporte de tool calling, capacidades de agente, modo de razonamiento explicito ni procesamiento de audio.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer texto estructurado y tablas de documentos escaneados, aprovechando su capacidad de comprension de layout para separar campos como importes, fechas y conceptos.
- Procesamiento de articulos cientificos: gracias al reconocimiento de formulas y graficos, resulta adecuado para convertir PDFs de papers en texto y expresiones matematicas utilizables en pipelines de investigacion.
- Extraccion de datos de formularios administrativos: la deteccion de sellos y la comprension de layout permiten validar documentos oficiales y capturar campos clave en procesos de back office.
- Digitalizacion de libros y archivos historicos: el modelo puede transcribir texto de imagenes de paginas, incluyendo idiomas multilingues, para proyectos de preservacion documental.
- Automatizacion de la entrada de datos en ERP o CRM: integrado en un pipeline local con llama.cpp, puede procesar lotes de imagenes y volcar la informacion extraida a sistemas internos sin enviar datos a la nube.
- Analisis de documentacion financiera: la capacidad de leer tablas y graficos permite extraer series de datos de informes trimestrales o estados de cuentas para su posterior analisis.
- Procesamiento en entornos con privacidad estricta: al ejecutarse en local con cuantizaciones de menos de 1 GB, es viable en equipos de oficina sin conectividad, cumpliendo requisitos de confidencialidad.
- Indexacion de archivos escaneados para busqueda: la transcripcion a texto permite alimentar motores de busqueda internos o sistemas RAG sobre documentacion fisica digitalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 y 1,5 GB adicionales al peso de la cuantizacion, segun el contexto y el backend. Las cuantizaciones Q4_K_M (0,4 GB) y Q8_0 (0,6 GB) son las mas equilibradas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para mayor comodidad; A100 o H100 no son necesarias dado el reducido tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), y servidores compatibles con GGUF. El modelo base en safetensors puede servirse con transformers y, potencialmente, con vLLM o TGI si el soporte de la arquitectura esta disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, se espera una latencia baja en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (esta ficha, GGUF) | 466 M | no disponible | Apache 2.0 | GGUF | Especializado en OCR y documentos, cuantizado por mradermacher |
| PaddleOCR-VL-1.8 (base) | 466 M | no disponible | Apache 2.0 | safetensors | Version original sin cuantizar |
| Otros modelos OCR-VL | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La informacion sobre sesgos conocidos no esta disponible en la documentacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo de imagen a texto, puede producir transcripciones inexactas o inventar contenido en imagenes de baja calidad o con ruido.
- Limitaciones de contexto e idioma: el soporte se centra en ingles y chino, con cobertura multilingue no detallada; el rendimiento en otros idiomas puede ser inferior.
- Las cuantizaciones de menor calidad (Q2_K, Q3_K_S) pueden degradar la precision del OCR; se recomienda Q4_K_M o superior para produccion.
- Las cuantizaciones son estaticas; no se ofrecen versiones ponderadas ni con imatrix, lo que puede afectar ligeramente a la calidad frente a alternativas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de cualquier componente de PaddleOCR incluido.
- El modelo esta especializado en OCR y documentos; no es adecuado para tareas generales de lenguaje, razonamiento o codigo.
- No se dispone de informacion sobre el comportamiento en documentos manuscritos, imagenes de baja resolucion o idiomas distintos del ingles y el chino.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#PaddleOCR-VL-1.8-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/

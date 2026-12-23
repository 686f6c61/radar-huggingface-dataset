# mradermacher/P120-ThaiOCR-4B-GGUF

## Resumen

P120-ThaiOCR-4B-GGUF es la version cuantizada en formato GGUF del modelo P120-ThaiOCR-4B, desarrollado por PorsukR y convertida por mradermacher. Se trata de un modelo multimodal de 4.326 millones de parametros especializado en reconocimiento optico de caracteres (OCR) para tailandes, con soporte para comprension de documentos y texto manuscrito, y con capacidad de procesar tambien contenido en ingles.

El modelo base esta disenado para extraer texto de imagenes de documentos, lo que lo hace relevante para digitalizacion de archivos administrativos, formularios y manuscritos en tailandes, un idioma con escasa representacion en modelos OCR generalistas. La version GGUF permite ejecutar el modelo en hardware consumer mediante llama.cpp u otros motores compatibles, con cuantizaciones desde Q2_K (2,1 GB) hasta f16 (8,8 GB), ademas de ficheros mmproj para el componente multimodal.

La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de procesamiento documental. El repositorio incluye 13 cuantizaciones estaticas y dos variantes del proyector multimodal (mmproj), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector mmproj, arquitectura base no especificada en la informacion disponible) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base P120-ThaiOCR-4B en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal con componente proyector (ficheros mmproj), lo que confirma que procesa entradas de imagen junto con texto, coherente con su tarea de OCR y comprension documental. El numero de parametros totales es de aproximadamente 4,3 mil millones, lo que situa al modelo en la categoria de 4B.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (no se ofrecen cuantizaciones ponderadas o imatrix en el momento de la publicacion). El modelo base se distribuye en formato transformers y la version GGUF mantiene la compatibilidad con endpoints.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos en tailandes.
- Comprension de texto manuscrito en tailandes.
- Comprension documental (document understanding): extraccion de contenido estructurado de documentos.
- Procesamiento multimodal: acepta imagenes como entrada gracias al proyector mmproj.
- Soporte de ingles ademas de tailandes.
- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints de inferencia (endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, agentes, modo thinking, audio u otras capacidades avanzadas.

## Casos de uso

- Digitalizacion de archivos administrativos tailandeses: el modelo puede extraer texto de formularios, actas y documentos oficiales escaneados, aprovechando su especializacion en OCR tailandes y su capacidad multimodal para procesar imagenes directamente.
- Reconocimiento de manuscritos: adecuado para transcribir notas, cartas y documentos escritos a mano en tailandes, una tarea donde los OCR genericos tienen un rendimiento limitado.
- Procesamiento de documentos historicos: permite convertir archivos escaneados en texto editable para su posterior indexacion o analisis, con cuantizaciones ligeras (Q4_K_S de 2,7 GB) que reducen el coste de despliegue.
- Pipelines de extraccion de datos en produccion: al estar en formato GGUF y bajo licencia Apache 2.0, puede integrarse en servicios de backend que procesen lotes de imagenes documentales con llama.cpp.
- Digitalizacion de documentos bilingues tailandes-ingles: el soporte de ambos idiomas permite procesar documentos mixtos frecuentes en contextos empresariales y academicos de Tailandia.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU, facilitando el procesamiento local de documentos sensibles sin enviar datos a la nube.
- Indexacion y busqueda documental: el texto extraido puede alimentar sistemas RAG o motores de busqueda para consultar archivos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,8 GB (f16) solo para los pesos del modelo; hay que sumar entre 0,5 GB (mmproj-Q8_0) y 0,8 GB (mmproj-f16) para el proyector multimodal, mas el espacio de contexto y las activaciones.
- Cuantizaciones recomendadas por el autor: Q4_K_S (2,7 GB) y Q4_K_M (2,9 GB), marcadas como "fast, recommended"; Q6_K (3,7 GB) como "very good quality"; Q8_0 (4,7 GB) como "fast, best quality"; f16 (8,8 GB) considerada "overkill".
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de las cuantizaciones, el modelo cabe en GPU consumer como RTX 3060 (12 GB), RTX 4070, RTX 4080 o RTX 4090 con las cuantizaciones Q4 a Q8; las variantes Q2_K y Q3_K podrian ejecutarse en GPUs de 4-6 GB o en CPU.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF (Ollama, entre otros); el modelo base es compatible con transformers y endpoints. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (4B, multimodal, GGUF) con otros modelos de vision-lenguaje de tamano similar, pero no hay datos objetivos para establecer una comparativa de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| P120-ThaiOCR-4B-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar especializado en tailandes, el rendimiento en otros idiomas distintos del ingles puede ser limitado.
- Riesgo de alucinacion: como todo modelo generativo aplicado a OCR, puede producir texto inexistente o corromper caracteres en imagenes de baja calidad; se recomienda validacion en flujos criticos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte linguistico se limita a tailandes e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base PorsukR/P120-ThaiOCR-4B por si anade terminos adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar la precision del OCR; el autor recomienda Q4_K_S o superiores. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. El modelo base no incluye documentacion detallada de arquitectura ni de entrenamiento en la informacion disponible, lo que dificulta evaluar su robustez.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/P120-ThaiOCR-4B-GGUF
- Modelo base: https://huggingface.co/PorsukR/P120-ThaiOCR-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#P120-ThaiOCR-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/

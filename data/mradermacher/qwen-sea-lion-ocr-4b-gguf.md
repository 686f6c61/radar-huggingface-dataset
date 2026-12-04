# mradermacher/Qwen-SEA-LION-OCR-4B-GGUF

## Resumen

Qwen-SEA-LION-OCR-4B-GGUF es la version cuantizada en formato GGUF del modelo aisingapore/Qwen-SEA-LION-OCR-4B, un modelo vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) y lectura de escritura manual, desarrollado originalmente por AI Singapore (AISG) sobre la base de la familia Qwen 3.5. Esta publicacion corre a cargo de mradermacher, un conocido cuantizador de la comunidad que genera versiones estaticas en GGUF para su uso con llama.cpp y herramientas derivadas.

El modelo resuelve el problema del OCR multilingue en el sudeste asiatico, con soporte declarado para vietnamita (vi), tailandes (th), tamil (ta) e ingles (en). Con aproximadamente 4.326 millones de parametros (4,3B), se situa en el rango de modelos que pueden ejecutarse en hardware de consumo cuando se cuantizan a 4-5 bits, lo que lo hace practico para despliegues locales de digitalizacion documental.

La relevancia actual radica en que combina capacidades de vision-lenguaje con un enfoque especifico en OCR y escritura manual, un nicho donde los modelos generalistas suelen fallar en idiomas de baja representacion. Al estar disponible en multiples cuantizaciones GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), ofrece un abanico amplio de compromisos entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen 3.5 (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | vietnamita (vi), tailandes (th), tamil (ta), ingles (en) |
| Licencia | qwen-sea-lion-ocr-4b-research-use-rail-m (licencia de uso de investigacion, "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es aisingapore/Qwen-SEA-LION-OCR-4B, un modelo vision-lenguaje construido sobre la arquitectura Qwen 3.5, que combina un codificador visual con un modelo de lenguaje para tareas multimodales. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la innovacion tecnica concreta en el pipeline de OCR mas alla de la etiqueta "vision-language" y "handwriting".

La informacion disponible indica que se trata de una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) generada por mradermacher. Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, segun indica el propio autor. El repositorio incluye ficheros mmproj (multi-modal supplement) necesarios para el procesamiento de imagenes en llama.cpp.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Lectura de escritura manual (handwriting), segun la etiqueta del modelo.
- Procesamiento vision-lenguaje: combina entrada de imagen con generacion de texto.
- Soporte multilingue para vietnamita, tailandes, tamil e ingles.
- Generacion de texto conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos en vietnamita: el modelo puede extraer texto de imagenes de documentos escaneados en vietnamita, aprovechando su entrenamiento especifico en este idioma para manejar diacriticos y caracteres propios que los modelos generalistas suelen confundir.

- Procesamiento de formularios manuscritos en tailandes: adecuado para digitalizar formularios rellenados a mano en tailandes, gracias a su capacidad declarada de handwriting y su cobertura del alfabeto tailandes.

- Archivo y preservacion documental en tamil: permite convertir documentos historicos o administrativos en tamil a texto digital, un caso donde la mayoria de modelos OCR comerciales tienen cobertura limitada.

- Extraccion de texto en ingles para pipelines de gestion documental: util como componente OCR en flujos de ingestion de documentos en ingles, ejecutable localmente con cuantizaciones Q4_K_M de 2,9 GB.

- Despliegue en hardware de consumo para OCR local: al caber en cuantizaciones de 2-3 GB, puede ejecutarse en portatiles o estaciones sin GPU dedicada mediante llama.cpp, lo que facilita el procesamiento offline de documentos sensibles sin enviar datos a la nube.

- Investigacion en OCR multilingue del sudeste asiatico: sirve como modelo de referencia para experimentos academicos sobre reconocimiento de escritura manual en idiomas de baja representacion, dado su enfoque regional especifico.

- Preprocesamiento en pipelines RAG: integrado como paso previo de OCR para convertir imagenes de documentos en texto que alimente sistemas de recuperacion aumentada, especialmente en corpus multilingues del sudeste asiatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 4,7 GB (Q8_0) para los pesos del modelo de lenguaje, mas 0,5-0,8 GB adicionales para el fichero mmproj necesario en el procesamiento de imagenes.
- Cuantizacion recomendada: Q4_K_S o Q4_K_M (2,7-2,9 GB), marcadas como "fast, recommended" por el autor.
- GPU recomendadas: no especificadas en la informacion; por tamano, cualquier GPU con 6-8 GB de VRAM o mas deberia poder ejecutar las cuantizaciones de 4-5 bits con el mmproj cargado.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060/4060 y superiores) usando cuantizaciones Q4-Q5; las cuantizaciones Q2-Q3 podrian caber en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y otros frontends compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas OCR | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen-SEA-LION-OCR-4B (este, GGUF) | 4,3B | no disponible | vi, th, ta, en | Uso de investigacion (RAIL-M) | GGUF |
| Modelo base aisingapore/Qwen-SEA-LION-OCR-4B | 4,3B | no disponible | vi, th, ta, en | Uso de investigacion (RAIL-M) | safetensors |
| Alternativas OCR generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos OCR en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia de uso de investigacion: la licencia "qwen-sea-lion-ocr-4b-research-use-rail-m" es una licencia RAIL-M orientada a investigacion; el uso comercial puede estar restringido o requerir condiciones adicionales. Es imprescindible revisar el fichero LICENSE.md antes de cualquier despliegue en produccion.
- Cobertura linguistica limitada: solo se declaran vietnamita, tailandes, tamil e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Riesgo de alucinacion: como modelo generativo vision-lenguaje, puede producir texto plausible que no corresponde exactamente a la imagen, especialmente en documentos de baja calidad o con caracteres ambiguos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar sesgos derivados de los datos de entrenamiento del modelo base.
- Cuantizaciones de baja calidad: las versiones Q2_K y Q3_K_M se marcan como de menor calidad; para uso en produccion se recomienda Q4_K_M o superior.
- Ausencia de cuantizaciones ponderadas/imatrix: el autor indica que no estan disponibles, lo que puede afectar a la calidad relativa de las cuantizaciones pequenas frente a alternativas con imatrix.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar el procesamiento de documentos largos o conversaciones multi-turno extensas.
- Falta de benchmarks: no hay datos publicados de precision OCR (CER/WER) ni de rendimiento comparativo, lo que impide validar su calidad frente a alternativas sin pruebas propias.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Qwen-SEA-LION-OCR-4B-GGUF
- Modelo base: https://huggingface.co/aisingapore/Qwen-SEA-LION-OCR-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen-SEA-LION-OCR-4B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/

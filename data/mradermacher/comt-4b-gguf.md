# mradermacher/CoMT-4B-GGUF

## Resumen

CoMT-4B es un modelo de lenguaje de 4.411 millones de parametros (aproximadamente 4,4 B) desarrollado originalmente por Deiweiwei bajo el identificador Deiweiwei/CoMT-4B. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, un conocido publicador de cuantizaciones en Hugging Face, que pone a disposicion del modelo en multiples niveles de compresion para su uso con llama.cpp y herramientas compatibles. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo esta orientado a tareas conversacionales y se publica con el tag `conversational` en Hugging Face. Segun los metadatos del repositorio, incluye un componente multimodal: la presencia de ficheros `mmproj` (multi-modal projection) indica que el modelo base incorpora capacidad de vision, lo que lo situa en la categoria de modelos pequenos con soporte de imagen. El modelo base esta pensado para ingles (`language: en`).

La relevancia de esta ficha radica en que el repositorio de mradermacher es la via practica para ejecutar CoMT-4B en hardware de consumo: ofrece 13 variantes de cuantizacion desde Q2_K (1,9 GB) hasta f16 (8,9 GB), ademas de las proyecciones multimodales en Q8_0 y f16. Esto permite desplegar el modelo en GPUs consumer y en CPU con llama.cpp, algo inviable con los pesos originales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun tags de transformers) |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Deiweiwei/CoMT-4B en la informacion proporcionada. Los tags de Hugging Face indican `transformers` como libreria, lo que sugiere una arquitectura transformer estandar, pero no se especifica si emplea atencion lineal, mezcla de expertos u otras variantes. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es la cuantizacion: mradermacher ha generado cuantizaciones estaticas (no weighted/imatrix, que se publican en un repositorio separado `CoMT-4B-i1-GGUF`) con `quantize_version: 2` y `output_tensor_quantised: 1`. La presencia de ficheros `mmproj` confirma que el modelo base incorpora un proyector multimodal para entrada de imagenes, aunque no se detalla la arquitectura de vision subyacente.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational`.
- Procesamiento multimodal de imagenes: los ficheros `mmproj` indican soporte de vision (entrada de imagen junto a texto).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en ingles y desplegarse en local con llama.cpp usando las cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,3 GB), adecuadas para GPUs consumer con 6-8 GB de VRAM.
- Descripcion de imagenes y VQA ligera: gracias a los ficheros `mmproj` (Q8_0 de 0,6 GB o f16 de 0,9 GB), el modelo puede procesar imagenes junto a texto, util para prototipos de analisis de capturas o documentos escaneados en local.
- Prototipado rapido de aplicaciones de chat: la licencia Apache 2.0 y el tamano reducido permiten integrar el modelo en demos y MVPs sin coste de licencia ni infraestructura cloud.
- Procesamiento por lotes en CPU: con la cuantizacion Q2_K (1,9 GB) o Q3_K_S (2,2 GB) el modelo puede ejecutarse en servidores sin GPU para tareas de clasificacion o generacion de texto de baja latencia critica.
- Educacion e investigacion: modelo pequeno y abierto para experimentar con tecnicas de cuantizacion, evaluacion de modelos multimodales pequenos o ajuste fino sobre el modelo base.
- Filtrado y resumen de texto en ingles: con contexto conversacional, puede emplearse para resumir o reescribir textos cortos en pipelines locales donde la privacidad impide usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M (2,8 GB de fichero) y Q5_K_M (3,3 GB); unos 5,5 GB con Q8_0 (4,8 GB) y alrededor de 9,5 GB con f16 (8,9 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090 para las cuantizaciones altas; A100/H100 solo si se busca throughput masivo o f16.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 6 GB o mas de VRAM para Q4/Q5; con 4 GB para Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de endpoints (tag `endpoints_compatible`). Para vision, usar llama.cpp con el fichero `mmproj` correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al ser un modelo pequeno y sin informacion de dataset, el riesgo de sesgos inhererentes a los datos de entrenamiento es real.
- Alucinacion: sin datos de benchmarks ni de entrenamiento con RLHF, el riesgo de alucinacion no puede cuantificarse; en modelos de 4 B es habitualmente elevado en tareas factuales.
- Contexto: se desconoce la longitud de contexto soportada; no asumir ventanas largas sin verificacion empirica.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Deiweiwei/CoMT-4B por si difiere.
- Produccion: la cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior. Las cuantizaciones estaticas no son tan eficientes como las imatrix, disponibles en el repositorio `CoMT-4B-i1-GGUF`.
- Multimodalidad: el soporte de vision depende del fichero `mmproj` y del runtime (llama.cpp con soporte multimodal); no todos los clientes lo soportan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CoMT-4B-GGUF
- Modelo base: https://huggingface.co/Deiweiwei/CoMT-4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/CoMT-4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#CoMT-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# mradermacher/Fastino-GLiDE-1.2-GGUF

## Resumen

Fastino-GLiDE-1.2-GGUF es la version cuantizada en formato GGUF del modelo Fastino-GLiDE-1.2, publicado por el usuario mradermacher a partir del modelo original de XinyiYu. Se trata de un modelo de decision y clasificacion multimodal etiquetado como "decision-model", con aproximadamente 26.900 millones de parametros totales segun los metadatos del Hub. El repositorio ocupa 189,8 GB e incluye tanto cuantizaciones del modelo de lenguaje como ficheros mmproj para el componente multimodal.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 26,9B parametros en hardware de consumo mediante cuantizaciones que van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), con variantes intermitentes como IQ4_XS, Q4_K_M y Q6_K. Al ser un modelo de decision y clasificacion, su uso previsto no es la generacion libre de texto, sino tareas de clasificacion y toma de decisiones, potencialmente con entrada multimodal.

La licencia es "fastino-community", una licencia personalizada enlazada desde el repositorio del modelo original, por lo que las condiciones de uso comercial deben consultarse directamente en el enlace de licencia proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como decision-model y multimodal) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | fastino-community (other) |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos lo etiquetan como "decision-model", "classification" y "multimodal", lo que sugiere un modelo disenado para tareas de clasificacion y decision con soporte de entrada multimodal. El modelo base es XinyiYu/Fastino-GLiDE-1.2 y esta publicacion es una cuantizacion estatica realizada con la herramienta de mradermacher (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1).

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La presencia de ficheros mmproj (proyeccion multimodal) confirma que el modelo integra un componente de vision o multimodal, aunque no se detalla su naturaleza.

## Capacidades

- Clasificacion y toma de decisiones: el modelo esta etiquetado como "decision-model" y "classification", por lo que su funcion principal es clasificar entradas y apoyar decisiones.
- Procesamiento multimodal: la inclusion de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte para entradas multimodales (previsiblemente imagen y texto).
- Conversacional: los tags incluyen "conversational", lo que sugiere capacidad de mantener dialogos.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante endpoints compatibles.
- Idioma: soporte declarado unicamente para ingles.
- No se documenta soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion automatizada de documentos: el modelo puede recibir texto y devolver categorias o etiquetas, aprovechando su naturaleza de decision-model para tareas de enrutamiento de tickets, moderacion o triaje documental.
- Analisis multimodal de imagenes con texto asociado: gracias a los ficheros mmproj, puede procesar pares imagen-texto para clasificar contenido visual (por ejemplo, verificacion de productos o cribado de imagenes en flujos de trabajo).
- Sistemas de decision en produccion con restricciones de hardware: las cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) permiten desplegar el modelo en GPUs de consumo o servidores modestos, facilitando la integracion en pipelines internos.
- Enrutamiento conversacional: con el tag "conversational", puede gestionar turnos de dialogo para decidir la siguiente accion en un asistente, clasificando la intencion del usuario.
- Evaluacion y cribado de contenido en ingles: al estar orientado a clasificacion y soportar ingles, es adecuado para filtrar o priorizar contenido en flujos de revision humana.
- Prototipado local con llama.cpp u Ollama: las cuantizaciones ligeras (Q2_K de 11,2 GB, Q3_K_S de 12,2 GB) permiten experimentar en equipos con 12-16 GB de VRAM antes de escalar a versiones de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,2 GB (Q2_K) y 28,7 GB (Q8_0) solo para los pesos; hay que anadir el fichero mmproj (0,7 GB en Q8_0 o 1,0 GB en f16) y el overhead de contexto y KV cache.
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 32 GB (A100 40GB, H100, RTX A6000); para Q4_K_M (16,9 GB) basta una RTX 4090 (24 GB) o una RTX 4080 con margen ajustado; para Q2_K/Q3_K_S caben en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M segun el modelo de GPU; Q6_K (22,2 GB) y Q8_0 (28,7 GB) quedan fuera de la mayoria de GPUs de consumo.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia. No se menciona vLLM ni TGI para esta cuantizacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (decision-model multimodal de ~27B) en la informacion proporcionada. Los datos disponibles no permiten establecer una comparativa fiable con alternativas concretas, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo entrenado principalmente en ingles y orientado a clasificacion, puede presentar sesgos propios de los datos de entrenamiento no declarados.
- Riesgo de alucinacion: aunque es un modelo de clasificacion, no se descarta que en tareas generativas o conversacionales produzca salidas incorrectas; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: el unico idioma declarado es ingles; no se especifica la longitud de contexto, lo que impide garantizar el rendimiento en entradas largas.
- Restricciones de licencia: la licencia "fastino-community" es personalizada; es imprescindible revisar el enlace de licencia antes de cualquier uso comercial, ya que las condiciones no estan resumidas en la informacion disponible.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar la calidad de clasificacion; se recomienda validar con datos propios antes de desplegar. La ausencia de benchmarks publicados impide comparar su rendimiento con alternativas. El modelo base es de terceros (XinyiYu) y esta publicacion es una cuantizacion no oficial, por lo que conviene contrastar con el repositorio original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fastino-GLiDE-1.2-GGUF
- Modelo base: https://huggingface.co/XinyiYu/Fastino-GLiDE-1.2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fastino-GLiDE-1.2-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Fastino-GLiDE-1.2-GGUF
- Licencia: https://huggingface.co/fastino/GLiDE/blob/main/LICENSE
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

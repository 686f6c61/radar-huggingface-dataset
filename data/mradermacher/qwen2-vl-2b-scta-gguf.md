# mradermacher/qwen2-vl-2b-scta-GGUF

## Resumen

qwen2-vl-2b-scta-GGUF es una colección de cuantizaciones en formato GGUF del modelo medieval-data/qwen2-vl-2b-scta, un ajuste fino de Qwen2-VL-2B orientado a reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) sobre documentos históricos y medievales. El modelo base parte de la arquitectura Qwen2-VL, un transformer multimodal de aproximadamente 1.540 millones de parámetros que procesa conjuntamente imagen y texto. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source.

El interés de esta publicación reside en que permite ejecutar un modelo de visión-lenguaje especializado en lectura de manuscritos históricos en hardware de consumo, algo que el modelo original en precisión completa no facilita. Las cuantizaciones van desde Q2_K (0,8 GB) hasta f16 (3,2 GB), e incluyen un fichero mmproj-fp16 que actúa como suplemento multimodal necesario para el procesamiento de imágenes.

No se trata de un modelo de propósito general: está entrenado específicamente sobre el dataset scta/scta-htr-training-data y su dominio es la transcripción de texto manuscrito. Su relevancia actual radica en el creciente interés por digitalizar y transcribir fondos documentales históricos con modelos ligeros desplegables localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basada en Qwen2-VL |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj-fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Qwen2-VL-2B, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto de forma conjunta. El ajuste se ha realizado sobre el dataset scta/scta-htr-training-data, orientado a reconocimiento de texto manuscrito (HTR) en documentos históricos. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta publicación no está en el modelo en sí, sino en el trabajo de cuantización: mradermacher genera versiones estáticas en GGUF que permiten ejecutar el modelo con llama.cpp y herramientas compatibles. Se incluye un fichero mmproj-fp16 separado que contiene la proyección multimodal necesaria para procesar imágenes. Según la model card, no hay cuantizaciones ponderadas/imatrix disponibles por el momento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de documentos históricos y medievales.
- Procesamiento multimodal imagen-texto: acepta una imagen como entrada y genera texto.
- Generación de transcripciones de manuscritos, presumiblemente en inglés dado el idioma declarado.
- Conversación multimodal básica (tag conversational en los metadatos).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión, audio: solo visión; sin modo thinking ni audio documentados.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir páginas de manuscritos medievales escaneadas, integrado en un pipeline que segmente páginas y envíe cada imagen al modelo para obtener texto plano.
- Proyectos de humanidades digitales con presupuesto limitado: al caber en GPUs de consumo en cuantizaciones Q4, permite a investigadores sin acceso a clústeres procesar corpus documentales localmente.
- Transcripción asistida en bibliotecas y archivos: despliegue en estaciones de trabajo con una RTX 3060 o superior para generar borradores de transcripción que luego revisa un paleógrafo.
- Investigación en HTR: sirve como punto de partida o línea base cuantizada para comparar con otros modelos de reconocimiento de escritura manuscrita.
- Prototipado rápido de aplicaciones de lectura de documentos: gracias a los tamaños reducidos (0,8-1,7 GB), se puede integrar en demos y pruebas de concepto con llama.cpp sin infraestructura dedicada.
- Procesamiento por lotes en servidores modestos: la versión Q4_K_M (1,1 GB) más el mmproj permite ejecutar inferencia multimodal en CPU o GPU de gama media para lotes de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~0,8 GB (Q2_K) hasta ~3,2 GB (f16) para los pesos, más ~1,4 GB adicionales del mmproj-fp16 para el procesamiento de imágenes.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones Q4/Q5 junto con el mmproj; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más; las cuantizaciones Q2-Q4 podrían ejecutarse incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF y mmproj para modelos multimodales; vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen2-vl-2b-scta (este, GGUF) | ~1,54 B | no disponible | no disponible | GGUF | Especializado en HTR |
| Qwen2-VL-2B (original) | ~2 B | no disponible | no disponible | safetensors | Vision-lenguaje generalista |
| mradermacher/qwen2-vl-2b-instruct-GGUF | ~2 B | no disponible | no disponible | GGUF | Version instruct generalista cuantizada |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: su dominio es la transcripción de manuscritos históricos; el rendimiento en tareas generales de visión o texto será inferior al de modelos generalistas.
- Idioma: declarado únicamente en inglés, lo que puede limitar la transcripción de manuscritos en otras lenguas.
- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible verificar la licencia del modelo base (medieval-data/qwen2-vl-2b-scta) antes de usarlo en producción.
- Riesgo de alucinación: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente con manuscritos degradados o caligrafías difíciles.
- Cuantizaciones agresivas: Q2_K y Q3 pueden degradar notablemente la calidad de transcripción; se recomienda Q4_K_M o superior para tareas de precisión.
- Sin cuantizaciones imatrix: la model card indica que no hay versiones ponderadas disponibles, lo que puede afectar la calidad en tamaños pequeños.
- Contexto: no se ha publicado la longitud de contexto, lo que dificulta planificar el procesamiento de documentos largos.
- Dependencia del mmproj: para procesar imágenes es obligatorio descargar y configurar el fichero mmproj-fp16 junto con los pesos del modelo.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/qwen2-vl-2b-scta-GGUF
- Modelo base: https://huggingface.co/medieval-data/qwen2-vl-2b-scta
- Dataset de entrenamiento: https://huggingface.co/datasets/scta/scta-htr-training-data
- Página de descargas del autor: https://hf.tst.eu/model#qwen2-vl-2b-scta-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

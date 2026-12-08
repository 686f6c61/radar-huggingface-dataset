# mradermacher/komz-tts-max-v1-GGUF

## Resumen

komz-tts-max-v1 es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot, desarrollado originalmente por Synapsr y distribuido en formato GGUF por mradermacher. Está especializado en bretón (br) y francés (fr), con atención particular a los dialectos del bretón (kltg, Kerne-Leon-Treger) y una frecuencia de muestreo de salida de 24 kHz. Su arquitectura se apoya en la familia Qwen3-TTS, según indican las etiquetas de la model card, y cuenta con aproximadamente 1.733 millones de parámetros (1,73 B).

La relevancia de este modelo radica en su enfoque en una lengua minoritaria y regional como el bretón, para la que existen muy pocos recursos de síntesis de voz de calidad. La clonación de voz zero-shot permite generar habla con una identidad vocal determinada a partir de una muestra corta de referencia, sin necesidad de reentrenamiento. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

Esta ficha cubre específicamente la versión cuantizada en GGUF publicada por mradermacher, que abarca desde cuantizaciones Q2_K de 0,7 GB hasta f16 de 3,6 GB, incluyendo un suplemento multimodal (mmproj) para el procesamiento de las entradas de audio de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-TTS (según etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 1.733.157.888 (1,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Bretón (br), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como librería declarada) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna más allá de la etiqueta qwen3-tts, que sitúa el modelo en la familia de modelos de síntesis de voz de Qwen3. Se trata, por tanto, de un modelo text-to-speech con capacidad de clonación de voz zero-shot, que genera audio a 24 kHz. El repositorio incluye archivos mmproj (suplemento multimodal) en cuantizaciones Q8_0 y f16, lo que sugiere que el modelo procesa entradas de audio de referencia además del texto para realizar la clonación de voz.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otros ajustes posteriores. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal. La versión aquí descrita es una cuantización estática (static quants) realizada por mradermacher; según la model card, no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Síntesis de voz (text-to-speech) en bretón y francés a 24 kHz.
- Clonación de voz zero-shot: generación de habla con una identidad vocal de referencia a partir de una muestra de audio.
- Cobertura de dialectos del bretón (etiqueta kltg: Kerne-Leon-Treger).
- Procesamiento de entradas multimodales de audio mediante los archivos mmproj incluidos.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni generación de texto general; el modelo está orientado exclusivamente a TTS.
- No se documentan capacidades de visión ni de audio de salida más allá del habla sintetizada.

## Casos de uso

- Accesibilidad para hablantes de bretón: lectura en voz alta de contenidos digitales (noticias, documentos, webs) en bretón, una lengua con escasa cobertura de TTS comercial, usando la cuantización Q8_0 para máxima calidad.
- Audiolibros y narración en francés: generación de narración con una voz consistente mediante clonación zero-shot a partir de una muestra del narrador, con Q6_K como equilibrio entre calidad y tamaño.
- Preservación lingüística: creación de material audio para aprendizaje del bretón y sus dialectos, aprovechando la cobertura kltg del modelo.
- Asistentes de voz locales: despliegue en entornos sin conexión mediante llama.cpp u Ollama con cuantizaciones Q4_K_M (1,1 GB), adecuadas para dispositivos con recursos limitados.
- Doblaje y localización de contenido: generación de pistas de voz en francés y bretón para vídeos o cursos, clonando la voz del locutor original con una muestra de referencia.
- Prototipado de interfaces conversacionales: integración en pipelines de transformers para experimentar con TTS multilingüe (fr/br) en investigación de interacción voz-texto, usando f16 (3,6 GB) en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q2_K (0,7 GB de pesos más overhead), 1,5-2 GB para Q4_K_M (1,1 GB), 2-2,5 GB para Q8_0 (1,9 GB) y 4-5 GB para f16 (3,6 GB), sumando los archivos mmproj correspondientes (0,7-0,9 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar las cuantizaciones pequeñas; una RTX 3060/4060 (8-12 GB) permite f16 con margen; A100/H100 no son necesarias para un modelo de 1,73 B.
- Cabe en GPU consumer: sí, desde GPUs de gama de entrada con 4 GB (Q4_K_M) hasta gama media con 8 GB (f16).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y la librería transformers para los pesos originales; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion zero-shot | Licencia | Formato |
|---|---|---|---|---|---|
| komz-tts-max-v1 (GGUF) | 1,73 B | br, fr | Sí | Apache 2.0 | GGUF |
| Modelo base Synapsr/komz-tts-max-v1 | 1,73 B | br, fr | Sí | Apache 2.0 | safetensors (presumiblemente) |
| Alternativas TTS multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada; la comparativa se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Cobertura lingüística restringida a bretón y francés; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación acústica y de artefactos en la síntesis, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) y en textos con vocabulario o nombres propios poco frecuentes.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable (por ejemplo, el AI Act en la UE).
- Las cuantizaciones Q2_K y Q3_K_M se marcan en la model card como de menor calidad; para producción se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas/imatrix disponibles; la calidad relativa frente a estas no está documentada.
- No se documentan sesgos específicos del modelo, pero al entrenarse en bretón y francés puede reflejar sesgos de los datos de voz empleados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Synapsr/komz-tts-max-v1, ya que esta ficha se refiere solo a la cuantización.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/komz-tts-max-v1-GGUF
- Modelo base: https://huggingface.co/Synapsr/komz-tts-max-v1
- Página de descargas del cuantizador: https://hf.tst.eu/model#komz-tts-max-v1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

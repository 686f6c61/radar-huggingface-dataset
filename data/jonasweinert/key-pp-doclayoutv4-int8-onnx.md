# JonasWeinert/key-pp-doclayoutv4-int8-onnx

## Resumen

PP-DocLayoutV4 (ONNX, int8) es una cuantización estática a int8 en formato ONNX del modelo de análisis de maquetación documental PP-DocLayoutV4, desarrollado originalmente por el equipo PaddlePaddle de Baidu. Este artefacto concreto lo redistribuye JonasWeinert para la aplicación Key, un espacio de trabajo de investigación que analiza PDF en local, y su exportación a ONNX la realizó stefanj0. El modelo resuelve la detección de estructura de página: localiza títulos, párrafos, columnas, tablas, figuras, notas al pie, entradas de referencias y calcula el orden de lectura de una página.

La relevancia de esta versión radica en su eficiencia: al ser una cuantización int8, el archivo pesa aproximadamente 63 MB y, según la model card, se ejecuta unas 2,5 veces más rápido que PP-DocLayoutV3 fp32 en una CPU Apple M2 Max, con unos 175 ms por página a 8 hilos. Esto lo hace apto para procesamiento local en el dispositivo del usuario, sin depender de infraestructura en la nube.

Se trata de un modelo de detección de objetos (pipeline `object-detection`) con entrada de imagen de 800×800 píxeles y salidas de logits de clase, cajas delimitadoras y logits de orden de lectura. La licencia es Apache 2.0, heredada del modelo original, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo DETR (PP-DocLayoutV4), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 800×800) |
| Tipos de cuantizacion | int8 estática (único artefacto: `model_int8.onnx`) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, 63.312.950 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es PP-DocLayoutV4, un detector de maquetación documental de la familia PaddleOCR/PaddlePaddle. La arquitectura sigue el patrón de detección de objetos con consultas aprendidas (estilo DETR), con una entrada de imagen `pixel_values` de forma `[1, 3, 800, 800]` en RGB normalizado a `[0, 1]`, redimensionada sin preservar la relación de aspecto. Las salidas incluyen `logits` de forma `[1, 300, 25]` con activación sigmoide (25 clases heredadas de PP-DocLayoutV3), `pred_boxes` de forma `[1, 300, 10]` (centro y cuatro offsets de esquina), `relative_order_logits` y `successor_order_logits` de forma `[1, 300, 300]` para el orden de lectura, y `warp_params` de forma `[1, 5]`.

La innovación destacable es la decodificación del orden de lectura fuera del grafo: los logits de orden relativo y sucesor permiten reconstruir la secuencia de lectura de la página mediante un decodificador de referencia implementado en el código de Key (`plugins/org.key.pdf/crates/opendataloader-pdf-rs/src/onnx_layout.rs`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. La cuantización int8 se realizó de forma estática y, según la card, se verificó su concordancia con la exportación fp32.

## Capacidades

- Detección de maquetación documental en 25 clases: títulos, párrafos, columnas, tablas, figuras, notas al pie, entradas de referencias, entre otras.
- Predicción de cajas delimitadoras con centro y cuatro offsets de esquina para cada elemento detectado.
- Cálculo del orden de lectura de la página mediante logits de orden relativo y sucesor.
- Procesamiento de imágenes de página completa a resolución fija de 800×800.
- Inferencia local en CPU con ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente perceptivo de visión.
- No dispone de capacidades multilingües en sentido estricto, al operar sobre geometría de página y no sobre texto.

## Casos de uso

- Análisis de PDF en local para aplicaciones de escritorio: el modelo se descarga una vez (63 MB), se verifica su SHA-256 y se ejecuta en el dispositivo del usuario, lo que permite extraer la estructura de un PDF sin enviar el documento a un servidor. Es adecuado por su tamaño reducido y su latencia de ~175 ms por página en CPU.
- Extracción de orden de lectura para lectores de pantalla y accesibilidad: los logits de orden relativo y sucesor permiten reconstruir la secuencia correcta de bloques en documentos con columnas múltiples, mejorando la experiencia de usuarios con tecnologías de asistencia.
- Segmentación de tablas y figuras en pipelines de extracción de datos: al detectar tablas y figuras con cajas delimitadoras, se pueden recortar esas regiones y enviarlas a modelos especializados de OCR o de reconocimiento de tablas.
- Preprocesamiento para sistemas RAG sobre documentación técnica: identificar títulos, párrafos y referencias permite trocear el documento respetando su estructura semántica antes de generar embeddings, lo que mejora la calidad de la recuperación.
- Digitalización de artículos científicos: la detección de entradas de referencias y notas al pie facilita la extracción automática de bibliografía y metadatos en repositorios académicos.
- Indexación de archivos PDF en escritorio: integrado en un buscador local, el modelo permite construir un índice estructurado de la biblioteca de documentos del usuario sin coste de nube, aprovechando su ejecución en CPU y su bajo consumo de memoria.
- Verificación de integridad en pipelines de CI/CD documental: el hash SHA-256 fijo y la revisión anclada del repositorio permiten reproducir exactamente el mismo artefacto en cada ejecución, lo que resulta útil para auditorías de procesamiento documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una comparación de velocidad: en una CPU Apple M2 Max, el modelo int8 se ejecuta aproximadamente 2,5 veces más rápido que PP-DocLayoutV3 fp32, con unos 175 ms por página a 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el archivo ONNX pesa 63 MB y la inferencia puede ejecutarse íntegramente en RAM del sistema. En GPU, el consumo de memoria sería mínimo (por debajo de 1 GB), aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con ONNX Runtime. Cualquier GPU compatible con ONNX Runtime (por ejemplo, series NVIDIA A100, H100 o RTX 4090) podría ejecutarlo, pero no hay datos de rendimiento publicados.
- Cabe en cualquier ordenador de consumo: el caso de referencia es una CPU Apple M2 Max, y por su tamaño es viable en portátiles convencionales.
- Opciones de despliegue: ONNX Runtime es el runtime indicado; el código de referencia de Key está en `plugins/org.key.pdf/crates/opendataloader-pdf-rs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: ~175 ms por página a 8 hilos en Apple M2 Max; el throughput exacto en otras plataformas no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4 int8 ONNX (este) | no disponible | Imagen 800×800 | ~175 ms/página en M2 Max (8 hilos); ~2,5× más rápido que V3 fp32 | Apache 2.0 | Hugging Face (ONNX) |
| PP-DocLayoutV4 fp32 (original) | no disponible | Imagen 800×800 | Referencia base; más lento que la versión int8 | Apache 2.0 | Hugging Face (PaddlePaddle) |
| PP-DocLayoutV3 fp32 | no disponible | Imagen (no detallado) | ~2,5× más lento que V4 int8 según la card | Apache 2.0 | Hugging Face (PaddlePaddle) |

No se dispone de datos de benchmarks de precisión ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de visión sobre maquetación, los sesgos potenciales estarían ligados a los tipos de documento del dataset de entrenamiento (posiblemente académicos y técnicos), lo que podría reducir su precisión en formatos atípicos.
- Riesgo de alucinación en el sentido de detecciones falsas: al usar consultas aprendidas con 300 cajas candidatas, puede predecir elementos inexistentes o fusionar regiones en maquetaciones muy densas o con solapamientos.
- Limitación de resolución: la entrada se redimensiona a 800×800 sin preservar la relación de aspecto, lo que puede degradar la detección en páginas muy alargadas o con texto muy pequeño.
- El orden de lectura se decodifica fuera del grafo; un error en la implementación del decodificador (no incluida en el repositorio) afectaría a la calidad del resultado.
- Las 25 clases son las de PP-DocLayoutV3; no se documenta si V4 añade clases nuevas ni cómo se mapean.
- Licencia Apache 2.0: permite uso comercial, pero los derechos del modelo pertenecen a los autores originales (PaddlePaddle); conviene conservar los avisos de copyright y la cita del paper (arXiv:2612.04209).
- El artefacto se redistribuye sin modificar y con revisión anclada; cualquier actualización del modelo original requeriría una nueva revisión y un nuevo hash.
- No se especifican idiomas soportados ni métricas de precisión por clase, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JonasWeinert/key-pp-doclayoutv4-int8-onnx
- Modelo original: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Exportación int8 de origen: https://huggingface.co/stefanj0/PP-DocLayoutV4-int8-onnx
- Archivo ONNX de origen (revisión anclada): https://huggingface.co/stefanj0/PP-DocLayoutV4-int8-onnx/blob/239d33140715256e6b41dc2b990396f4e903e8e8/PP-DocLayoutV4-int8-v2.onnx
- Paper de referencia: arXiv:2612.04209

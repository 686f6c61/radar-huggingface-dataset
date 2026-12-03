# iapp/OpenThai2.0-OCR-Markdown

## Resumen

OpenThai2.0-OCR-Markdown es un modelo de conversión de imagen a texto (image-text-to-text) especializado en el parseo de documentos tailandeses e ingleses a Markdown estructurado. Lo desarrolla iApp Technology bajo la familia OpenThai (anteriormente OpenThaiGPT), y es un ajuste fino sobre el modelo base NVIDIA Nemotron-3.5-Parse, que aporta la arquitectura de parseo de documentos Nemotron Parse. El modelo resuelve el problema de digitalizar documentos con estructura compleja (tablas, fórmulas, orden de lectura) preservando la maquetación original, y resulta relevante por su tamaño compacto (0,63 mil millones de parámetros) que permite despliegue eficiente con vLLM.

La model card del repositorio hace referencia a la versión 2.2 (OpenThai2.2-OCR-Markdown-20261127), que constituye una actualización de pesos sobre la 2.0, por lo que conviene verificar qué versión concreta corresponde a los pesos descargados. El modelo mantiene las cajas de maquetación, las clases de bloque y el orden de lectura heredados de Nemotron Parse, de modo que funciona en cualquier infraestructura donde funcione el modelo base. Su foco principal es el tailandés, con soporte secundario de inglés.

La propuesta de valor se centra en el rendimiento en documentos tailandeses con tablas y en la velocidad de inferencia mediante decodificación especulativa con DFlash2 de NVIDIA, que según la model card lo hace aproximadamente 3 veces más rápido que la configuración por defecto. Es, por tanto, una opción orientada a pipelines de digitalización documental en producción con requisitos de latencia ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron Parse (image-text-to-text, custom_code), basada en transformer multimodal |
| Parametros totales | 630.800.504 (≈0,63 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de servicio de ejemplo usa `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se detallan cuantizaciones del modelo principal) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como `license: other`) |
| Formato de pesos | safetensors y ONNX (tags del repo) |
| Tamano del repositorio | 7,8 GB |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Pipeline | image-text-to-text |
| Descargas | 159.391 |
| Likes | 71 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Nemotron-3.5-Parse de NVIDIA, un modelo multimodal de imagen a texto orientado al parseo de documentos. Conserva la arquitectura del modelo base (etiquetada como `nemotron_parse` con `custom_code`), incluyendo el mecanismo de cajas de maquetación, clasificación de bloques y orden de lectura. El tamaño total de 630,8 millones de parámetros lo sitúa en la gama compacta, adecuada para servir muchas páginas por GPU.

Según la model card, la versión 2.2 se entrenó adicionalmente sobre 9.000 fotografías simuladas de documentos inclinados y pantallas fotografiadas, lo que mejora el rendimiento en fotos de móvil. El modelo incorpora un cabezal de borrador de un solo token integrado y admite decodificación especulativa con DFlash2 de NVIDIA (32 tokens de borrador), que acelera la inferencia sin degradar la precisión según los datos reportados. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Conversión de páginas de documento (imágenes, escaneos, PDFs, capturas) a Markdown estructurado.
- Representación de tablas como HTML con atributos `rowspan` y `colspan`.
- Representación de fórmulas como bloques `$$...$$`.
- Extracción de bloques con caja delimitadora y clase, en orden de lectura.
- Preservación opcional de cabeceras y pies de página mediante `PostprocessOptions` (`keep_page_headers_footers`, por defecto `False`).
- Tratamiento opcional de fotos de móvil: enderezado de páginas giradas o invertidas y aplanado (dewarp) de fotos curvadas o inclinadas.
- Soporte de idiomas tailandés e inglés.
- Integración con vLLM y con el cliente `DocumentParser` de NVIDIA.
- Decodificación especulativa mediante DFlash2 para reducir latencia.

## Casos de uso

- Digitalización masiva de archivos tailandeses: el modelo convierte lotes de páginas escaneadas a Markdown con tablas en HTML, adecuado para pipelines de ingestión documental gracias a su tamaño compacto y a la velocidad reportada de 0,51 s por página en una H100 con DFlash2.
- Extracción de tablas financieras o administrativas: la representación HTML con `rowspan`/`colspan` permite reconstruir tablas complejas y cargarlas posteriormente en hojas de cálculo o bases de datos.
- Procesamiento de documentos con fórmulas: aunque la model card reconoce que las fórmulas son el punto más débil, el modelo emite bloques `$$...$$` que pueden postprocesarse con renderizadores LaTeX.
- Digitalización de fotos de documentos tomadas con móvil: con las opciones `orient` y `dewarp` activadas, el modelo corrige orientación y curvatura antes del parseo, útil para aplicaciones de captura en campo.
- Construcción de bases de conocimiento y RAG: el Markdown estructurado y el orden de lectura facilitan la fragmentación (chunking) y la indexación de documentos tailandeses en sistemas de recuperación.
- Automatización de back office: integración del servicio vLLM con `DocumentParser` en flujos de extracción de datos de facturas, formularios y contratos en tailandés e inglés.
- Procesamiento por lotes de alta concurrencia: la configuración de 16 páginas simultáneas en 2,35 s por lote en una H100 permite dimensionar la capacidad de un servicio de digitalización.

## Benchmarks y rendimiento

Datos reportados en la model card (versión 2.2 frente a Typhoon OCR V2 0.8B; puntuaciones más altas son mejores):

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Documentos tailandeses con tablas | 95,0 | 89,0 | Victoria (+6,0) |
| Texto impreso tailandés (12 conjuntos) | 90,55 | 85,06 | Victoria (+5,5) |
| Tablas ThaiOCRBench | 67,9 | 67,9 | Empate |
| Fotos de móvil (MDPBench) | 86,1 | 84,7 | Empate |
| Fotos tailandesas (MDPBench) | 84,4 | 81,0 | Empate |
| Páginas fallidas | 0 de 2.270 | no disponible | — |
| Velocidad, una página a la vez | 0,51 s | 1,71 s | 3,4× más rápido |
| Velocidad, 16 páginas a la vez | 2,35 s | 4,70 s | 2,0× más rápido |

Donde el modelo base de comparación (Typhoon OCR V2 0.8B) supera a este modelo, según la propia model card: olmOCR-bench 81,7 frente a 72,4, OmniDocBench v1.6 89,4 frente a 77,9 (las fórmulas son el punto más débil) y error de página SEA-DocBench 0,108 frente a 0,124. Las mediciones de velocidad se realizaron en una H100 con decodificación especulativa (DFlash2, 32 tokens, frente al cabezal EAGLE-3 de 3 tokens de Typhoon).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 630,8 millones de parámetros, los pesos en safetensors ocupan aproximadamente 1,3 GB en FP16, aunque el repositorio completo pesa 7,8 GB por los artefactos adicionales (ONNX, borrador DFlash2).
- GPU recomendadas: la model card reporta mediciones en NVIDIA H100; no se especifican otras GPU probadas.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información disponible, aunque el tamaño del modelo es compatible con tarjetas de 8 GB o más en FP16.
- Despliegue: vLLM (Linux, o Windows bajo WSL2) con `--trust-remote-code`; cliente `DocumentParser` del paquete `nemotron_parse`. Para DFlash2 se requiere vLLM 0.34.0 o una build con soporte nativo de Nemotron Parse y DFlash2.
- Latencia: 0,51 s por página en una H100 con DFlash2; aproximadamente 1,5 s con el cabezal de borrador integrado y 2,6 s sin decodificación especulativa.
- Throughput: 16 páginas en 2,35 s en una H100 con DFlash2.
- Opciones de foto: el enderezado cuesta aproximadamente 0,7 s de CPU por foto de 12 megapíxeles y el aplanado unos 0,45 s; requiere `onnxruntime`, `opencv-python-headless` y `pyclipper`, además de los modelos UVDoc (32 MB) y OpenThai2.2-OCR-Text (8 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenThai2.0/2.2-OCR-Markdown | 0,63 B | no disponible (ejemplo de servicio a 16.384) | openmdw-1.1 | Hugging Face (iapp) | Fuerte en tailandés con tablas; más rápido con DFlash2 |
| Typhoon OCR V2 0.8B | 0,8 B | no disponible | no disponible | no disponible | Mejor en inglés y fórmulas según la model card |
| nvidia/Nemotron-3.5-Parse | no disponible | no disponible | no disponible | Hugging Face (nvidia) | Modelo base; el fine-tune conserva su stack de servicio |

## Limitaciones y advertencias

- Las fórmulas son el punto más débil del modelo: la model card reporta 77,9 en OmniDocBench v1.6 frente a 89,4 de Typhoon OCR V2 0.8B.
- Rendimiento inferior en inglés y en benchmarks con muchas fórmulas (olmOCR-bench 72,4 frente a 81,7).
- Solo cubre tailandés e inglés; no se declaran otros idiomas.
- La licencia openmdw-1.1 está etiquetada como `license: other`; es necesario revisar sus términos antes de un uso comercial.
- La model card del repositorio describe la versión 2.2, mientras que el identificador del repositorio es OpenThai2.0; conviene verificar la correspondencia entre pesos y versión documentada.
- Las builds de vLLM con soporte nativo devuelven el carácter tailandés ำ como dos caracteres; `DocumentParser` lo recompone con `standard_output=True` (por defecto).
- El uso de DFlash2 exige mantener la palabra "dflash" fuera de la ruta de la carpeta del modelo, ya que vLLM deduce el método de borrador a partir de la ruta.
- Riesgo de alucinación y de errores de transcripción inherente a los modelos OCR; no se documentan sesgos específicos en la información disponible.
- No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni procesos de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-OCR-Markdown
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Guía de ejecución (inglés): https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (tailandés): https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (chino): https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- Modelo de enderezado: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo de dewarp (UVDoc): https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Paper referenciado en tags: arxiv:2611.27494 (no verificado en la información disponible)

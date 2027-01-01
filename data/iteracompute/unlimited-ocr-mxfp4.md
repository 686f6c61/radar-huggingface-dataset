# IteraCompute/Unlimited-OCR-MXFP4

## Resumen
IteraCompute/Unlimited-OCR-MXFP4 es una cuantización de pesos en formato MXFP4 (perfil OCP MXFP4, W4A4/W4A16) del modelo baidu/Unlimited-OCR, un modelo de visión-lenguaje dedicado a OCR y comprensión de documentos. El modelo base combina un backbone visual SAM, un codificador de visión, un proyector y un decodificador de OCR en la clase `UnlimitedOCRForCausalLM`. La cuantización la ha publicado IteraCompute con el objetivo de reducir el tamaño del artefacto de 6,21 GiB a 2,76 GiB (-55,6 %) y poder ejecutar el modelo en una única GPU de consumo de 8 GB.

La relevancia de esta ficha es fundamentalmente práctica: ofrece una alternativa de bajo consumo de VRAM para tareas de extracción de texto e interpretación de documentos en inglés y chino, sin salir del marco de licencia MIT. El repositorio ocupa 3,0 GB, utiliza safetensors y `transformers`, está etiquetado para vLLM y `compressed-tensors`, y conserva en BF16/FP32 las capas sensibles (SAM, codificador de visión, proyector, embeddings, `lm_head` y normalizaciones).

No se declaran resultados de benchmarks de tarea en la model card; la evaluación publicada se limita a métricas de reconstrucción de pesos (SQNR).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje OCR (`UnlimitedOCRForCausalLM`): backbone SAM + codificador de visión + proyector + decodificador OCR; cuantización MXFP4 arquitectura-consciente |
| Parametros totales | No disponible (la model card cita 12,43 GiB en BF16 para el modelo base, no recuento de parámetros) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 / OCP MXFP4 (W4A4 / W4A16) con `compressed-tensors`; módulos sensibles conservados en BF16/FP32; etiquetado como 8-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (1 shard, 2,76 GiB / 2,96 GB) |

## Arquitectura y entrenamiento
El modelo deriva de baidu/Unlimited-OCR, cuya arquitectura se describe como `UnlimitedOCRForCausalLM`, combinando un backbone visual SAM (`model.sam_model.*`), un codificador de visión (`model.vision_model.*`), un proyector junto con `view_seperator` y `image_newline`, y un decodificador OCR. La cuantización de IteraCompute es solo de pesos (`weight-only`) y no uniforme: se cuantizan 2.163 matrices lineales con MXFP4 (1,25 GiB empaquetados), mientras que 1,51 GiB de módulos sensibles permanecen en BF16/FP32.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La model card no describe innovaciones de decodificación especulativa ni mecanismos de atención especiales. La procedencia está fijada a la revisión `17613a82366d5139300f00cf8984aef90dbfe57f` de baidu/Unlimited-OCR, con verificación de formas de tensores de escala, ausencia de NaN/Inf y sumas SHA256.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) y comprensión de documentos a partir de imagen y texto, con pipeline `image-text-to-text`.
- Extracción de texto y estructura en documentos de gran volumen, apoyada en el backbone SAM y el codificador de visión.
- Generación de texto conversacional (etiqueta `conversational`).
- Procesamiento bilingüe inglés y chino.
- Compatibilidad con vLLM y `compressed-tensors` para despliegue acelerado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: la model card menciona módulos de audio preservados en BF16/FP32, pero no se describen funciones concretas; no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso
- Digitalización de archivos administrativos: el modelo procesa imágenes de documentos para extraer texto con el codificador de visión y el decodificador OCR, y la cuantización MXFP4 permite desplegarlo en una GPU de 8 GB para este uso.
- Facturación y contabilidad: extracción automática de campos de facturas en inglés o chino por lotes, aprovechando que el artefacto de 2,76 GiB reduce el coste por instancia.
- Procesado de documentos escaneados en entornos de borde: ejecución en una única GPU de consumo para pipelines locales de OCR en oficinas o equipos de escritorio.
- Interpretación de documentos con disposición visual compleja: el backbone SAM y el codificador de visión ayudan a segmentar y codificar regiones, útil en formularios y tablas.
- Servicio de OCR como API: despliegue sobre vLLM con `compressed-tensors` para servir peticiones concurrentes de imagen-texto con baja huella de VRAM.
- Pipelines de búsqueda y archivado: conversión de documentos a texto para indexación, con soporte de en y zh para corpus mixtos.
- Prototipado de asistencia en escritorio: integración en asistentes locales (el artefacto cita IteraBot) para OCR sobre archivos del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea en la información disponible. El `model-index` del autor está vacío y la model card indica que la verificación se limita a SQNR de reconstrucción por tensor, integridad estructural y comprobación de NaN/Inf.

| Metrica de cuantizacion | Valor |
|---|---|
| Huella del artefacto (medida) | 2,76 GiB / 2,96 GB (-55,6 % frente a 6,21 GiB en BF16) |
| Matrices lineales cuantizadas | 2.163 (1,25 GiB empaquetados) |
| Precision preservada BF16/FP32 | 1,51 GiB |
| SQNR medio de reconstruccion | 18,994 dB (minimo 18,77 dB, RMSE equivalente 11,23 %) |

## Requisitos de hardware
- VRAM estimada para inferencia: el artefacto pesa 2,76 GiB; con activaciones y caché KV, el objetivo declarado es una GPU de 8 GB. No se publica VRAM pico medida.
- GPU recomendadas: el autor indica una GPU de consumo de 8 GB como mínimo; para servidores, no disponible.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM según el autor.
- Opciones de despliegue: vLLM con `compressed-tensors`, `transformers`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Variante | Tamano del artefacto | Contexto | Rendimiento de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCompute/Unlimited-OCR-MXFP4 | MXFP4 (`compressed-tensors`) | 2,76 GiB | No disponible | No disponible (solo SQNR 18,994 dB) | MIT | Hugging Face |
| baidu/Unlimited-OCR | BF16 (upstream) | 6,21 GiB | No disponible | No disponible | MIT | Hugging Face |
| IteraCompute/Unlimited-OCR-NVFP4 | NVFP4 | No disponible | No disponible | No disponible | MIT (heredada) | Hugging Face |

Otros modelos OCR/VLM comparables: no disponible en la información proporcionada.

## Limitaciones y advertencias
- La cuantización MXFP4 degrada la precisión de los pesos (SQNR medio 18,994 dB, RMSE equivalente 11,23 %); no hay evaluación de exactitud a nivel de tarea, por lo que la precisión OCR real debe validarse en el hardware y los datos propios antes de producción.
- Solo se declaran idiomas inglés y chino; el rendimiento en otros idiomas no está documentado.
- No se describen sesgos conocidos, pero al ser un modelo entrenado en corpus y documentos de en/zh puede reflejar sesgos de esa procedencia.
- Riesgo de alucinación en extracción de texto: no hay medición publicada; se recomienda verificación posterior de campos críticos.
- Restricciones de licencia: MIT, uso comercial permitido; se debe conservar la atribución del modelo base baidu/Unlimited-OCR.
- La cuantización preserva módulos sensibles en BF16/FP32, por lo que el despliegue requiere kernels compatibles con `compressed-tensors` y vLLM; no se garantiza compatibilidad con otros runtimes.
- El repositorio acusa 0 descargas y 0 likes en la fecha consultada; no hay evidencia de validación comunitaria.
- La model card incluye contenido promocional de productos de IteraCompute (API de pago, IteraBot); no constituye evaluación técnica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Unlimited-OCR-MXFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR
- Variante NVFP4: https://huggingface.co/IteraCompute/Unlimited-OCR-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Web de IteraCompute: https://iteracompute.com/

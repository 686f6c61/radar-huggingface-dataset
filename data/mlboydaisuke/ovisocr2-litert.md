# mlboydaisuke/OvisOCR2-LiteRT

## Resumen

OvisOCR2-LiteRT es la conversión al formato LiteRT-LM (`.litertlm`) del modelo OvisOCR2 de ATH-MaaS, un modelo de visión-lenguaje de 0,85B de parámetros entrenado por post-entrenamiento sobre Qwen3.5-0.8B para transcripción de documentos página a página. El autor del paquete es mlboydaisuke y su propósito es permitir inferencia on-device en dispositivos edge mediante el runtime LiteRT-LM de Google, sin necesidad de GPU de servidor ni de infraestructura en la nube.

El modelo recibe una imagen de página y devuelve una transcripción en Markdown en orden de lectura, convirtiendo tablas a HTML y fórmulas a LaTeX. El paquete cuantiza el decoder a int8 (dinámico en capas lineales y embeddings, float en convoluciones y regla delta) y mantiene el encoder de visión en fp16 con un adaptador int8, con entrada estática de 512×512 píxeles.

Su relevancia actual reside en que demuestra que un VLM documental de menos de 1B puede desplegarse en CPU o GPU integrada con cuantización int8 manteniendo correspondencia casi exacta (similitud 1.0000) con la referencia fp32 en tablas y fórmulas legibles a 512×512, a costa de perder capacidad conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido: Qwen3.5-0.8B (tag `gated-deltanet` + `qwen3_5`) con encoder de visión de 12 capas ViT conectado mediante contrato `fast_vlm` |
| Parametros totales | 0,85B (el paquete pesa 1,30 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de entrada de imagen fija en 512×512; contexto de texto no especificado en la ficha) |
| Tipos de cuantizacion | int8 (decoder: dinámico en lineales y embedding; convoluciones y regla delta en float, activaciones fp32), fp16 (encoder de visión), int8 (adaptador de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); fichero `OvisOCR2_int8.litertlm` |

## Arquitectura y entrenamiento

OvisOCR2 parte de Qwen3.5-0.8B y se post-entrena para tareas de parsing documental página a página. La arquitectura combina un decoder tipo Qwen3.5 (con innovaciones de la familia indicadas por las etiquetas `qwen3_5` y `gated-deltanet`, presumiblemente capas con regla delta atendida de forma selectiva) con un encoder de visión de 12 capas ViT propio del checkpoint. El paquete LiteRT-LM conecta ese ViT al contrato `fast_vlm` del runtime a una resolución estática de 512×512; la ficha afirma que el checkpoint comparte "cada byte de configuración" con Qwen3.5-0.8B-VL de litert-community, diferenciándose solo en los pesos.

El detalle de datos de entrenamiento (número de tokens, composición, uso de RLHF o DPO) no está publicado en la información disponible. La cuantización del decoder se realizó con cuantización dinámica en capas lineales y embeddings por parte del runtime LiteRT-LM (XNNPACK) en CPU, con convoluciones y regla delta en float. El paquete declara seis firmas de prefill y stop tokens `<|endoftext|>` e `<|im_end|>`, lo que permite un paro limpio frente a la generación sin `generation_config.json` del repo original en Hugging Face.

## Capacidades

- Transcripción de páginas de documento en orden de lectura a Markdown.
- Conversión de tablas a HTML `<table border="1">` con todas las celdas preservadas.
- Conversión de fórmulas matemáticas a LaTeX (verificado con la ley de Planck invertida, coincidencia exacta).
- Procesamiento de figuras y captions junto con el texto circundante.
- Ejecución en backend CPU y GPU con salidas idénticas byte a byte en la página de prueba publicada.
- Soporte de inferencia codiciosa (greedy) on-device mediante litert-lm ≥ 0.15.
- Capacidad conversacional general degradada por el post-entrenamiento OCR: el modelo tiende a transcribir el prompt en lugar de responder. No es apto como chat.

## Casos de uso

- Digitalización de informes financieros con tablas: el modelo transcribe títulos, párrafos, tablas HTML y captions de página completa a 512×512 con fidelidad total en las celdas verificadas. Adecuado para informes trimestrales renderizados con texto grande.
- Extracción de fórmulas científicas: artículos con ecuaciones aisladas se convierten a LaTeX símbolo a símbolo (verificado con la ley de Planck invertida). Útil para bases de conocimiento matemático y físico en dispositivos sin conexión.
- OCR de documentos administrativos en edge: despliegue en equipos de oficina o dispositivos sin GPU para digitalizar facturas, albaranes y formularios con tablas simples, ejecutando el `.litertlm` con el runtime LiteRT-LM y backend CPU.
- Pipeline de preprocesado para RAG documental: usar el paquete como primer paso para convertir PDFs renderizados a Markdown con tablas HTML y fórmulas LaTeX antes de indexar en un sistema de recuperación, ejecutando en servidores de bajo coste con CPU.
- Tiling de páginas densas: el autor recomienda trocear páginas con texto pequeño (9 pt) en regiones que sean legibles a 512×512, ya que la entrada estática no resuelve tipografías densas y el modelo inventa contenido después del legible. Adecuado para cuadernillos de exámenes o apuntes divididos por secciones.
- Prototipado on-device de aplicaciones de accesibilidad: transcripción de documentos en tiempo real en dispositivos móviles o portátiles sin acelerador dedicado, con la advertencia de crear un Engine nuevo por conversación en litert-lm 0.18.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona, en cambio, métricas de fidelidad de transcripción:

| Prueba | Resultado |
|---|---|
| Página de tabla 512×512 (CPU, greedy) | 20/20 celdas, título, párrafo y caption exactos; similitud 1.0000 frente a referencia fp32 |
| Backend GPU vs. CPU en la página de tabla | Salida idéntica byte a byte |
| Página de fórmula (ley de Planck invertida) | LaTeX exacto; similitud 1.0000 frente a referencia fp32 con posición 1D; 0.9968 frente a referencia M-RoPE completa (diferencia de un token `$B$`/`B`) |
| Página académica densa a 9 pt en 512×512 | El modelo transcribe el inicio, luego inventa y entra en bucle; la referencia fp32 se comporta igual |
| Sanidad conversacional de 8 preguntas | El modelo tiende a transcribir el prompt en lugar de responder; la referencia fp32 falla igual |

## Requisitos de hardware

- VRAM / memoria estimada: el fichero `OvisOCR2_int8.litertlm` ocupa 1,30 GB; se debe reservar algo más para el estado de inferencia y el buffer de imagen 512×512. Cabe holgadamente en 2 GB de memoria o VRAM.
- GPU recomendadas: no requiere GPU dedicada; el autor verificó que el backend CPU y el backend GPU producen salidas idénticas byte a byte en la página de prueba.
- Cabe en cualquier consumer GPU (RTX 30xx/40xx, incluso integradas) y en CPU de portátiles con 2 GB de RAM libres.
- Opciones de despliegue: exclusivamente el runtime LiteRT-LM (versión ≥ 0.15; la ficha advierte que en 0.18.0 hay un bug con Engine compartido resuelto en v0.20.0 mediante el commit e1f86b05 de 2026-11-03). No se distribuye en GGUF, safetensors ni vLLM.
- Latencia y throughput: no disponibles. La cuantización int8 de capas lineales en CPU se aplica por XNNPACK en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OvisOCR2-LiteRT (este) | 0,85B | no disponible | apache-2.0 | `.litertlm` | Paquete on-device int8, entrada fija 512×512 |
| ATH-MaaS/OvisOCR2 | 0,85B | no disponible | apache-2.0 | safetensors | Original en fp32; requiere stack HF y `eos_token_id` ampliado manualmente |
| litert-community/Qwen3.5-0.8B VL | 0,85B | no disponible | no disponible | `.litertlm` | Mismo camino de conversión, pesos distintos; modelo base generalista |
| Otros OCR VLMs | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- No es un modelo conversacional: el post-entrenamiento OCR degrada la capacidad de chat y el modelo tiende a transcribir el prompt en lugar de responder.
- Resolución de entrada fija en 512×512: el texto pequeño (9 pt) no es resoluble, y en esas páginas el modelo inventa y entra en bucle; hay que trocear o usar páginas con tipografía grande.
- Riesgo de alucinación documentado: tanto este build como la referencia fp32 divergen de la fuente en la región no legible.
- Bug del runtime litert-lm 0.18.0: compartir un Engine entre conversaciones reutiliza el estado recurrente de la conversación anterior. Hay que crear un Engine nuevo por conversación; el fix está en v0.20.0 (commit e1f86b05) pero el modelo no se ha probado en esa versión con Engine compartido.
- Si se compara con el repo original en Hugging Face, falta `generation_config.json` y el eos solo incluye `<|endoftext|>`; hay que añadir 248046 a `eos_token_id` para una parada correcta.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del inglés verificado en la página de prueba.
- Dependencia estricta del runtime LiteRT-LM ≥ 0.15; no es portable a otros motores de inferencia sin reconversión.
- La cuantización int8 en CPU implica cuantización dinámica del input de cada capa lineal por XNNPACK, con el coste de precisión asociado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (incluir aviso de licencia y cambios).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/OvisOCR2-LiteRT
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Runtime LiteRT-LM (repositorio): https://github.com/google-ai-edge/litert-lm
- Conversión de referencia Qwen3.5-0.8B VL: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Issue sobre Engine compartido en litert-lm: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit con el fix: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release v0.20.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0

# Ashain/LightOnOCR-3-0.8B-W8A16-MTP

## Resumen

LightOnOCR-3-0.8B-W8A16-MTP es una cuantización de 8 bits (W8A16, vía AutoRound + GPTQ) del modelo de OCR y comprensión de documentos LightOnOCR-3-0.8B de LightOn, a la que el autor independiente Ashain ha añadido una capa de predicción multi-token (MTP) entrenada para habilitar decodificación especulativa en vLLM. El modelo base se construye sobre Qwen3.5-0.8B y está especializado en transcribir imágenes de páginas (artículos, tablas, gráficos, manuscritos) a texto estructurado, sin necesidad de prompt de texto: se le pasa la imagen y devuelve el contenido.

La relevancia de esta variante es puramente de rendimiento: la capa MTP añade 20,45 millones de parámetros en bf16 (41 MB) que permiten a vLLM adivinar varios tokens por paso y verificarlos en una sola pasada, manteniendo exactamente la misma salida que el modelo de 8 bits sin MTP. Según las mediciones del autor, esto se traduce en aproximadamente 2× más velocidad en una única GPU de consumo (RTX 3050 Laptop de 6 GB), pasando de 113,9 a 223,2 tokens/s con 4 tokens especulativos.

El conjunto tiene 852.985.920 parámetros reales (según safetensors) y un repositorio de 1,3 GB. La licencia es Apache 2.0 y el único idioma declarado es el inglés. No está afiliado ni respaldado por LightOn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5-0.8B, con capa MTP adicional para decodificación especulativa |
| Parametros totales | 852.985.920 (modelo principal + capa MTP de 20,45 M en bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en vLLM con `--max-model-len 8192`) |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones de 16 bits) vía AutoRound + GPTQ; capa MTP en bf16; cabezal de borrador opcional en NVFP4 (4 bits) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo principal es una cuantización W8A16 del LightOnOCR-3-0.8B original, que a su vez deriva de Qwen3.5-0.8B y está afinado para OCR y comprensión de documentos. La innovación de este repositorio es la capa MTP: una única capa de decoder con atención completa, sus normalizaciones y una proyección de entrada, de 20,45 M de parámetros, mantenida en bf16 e inicializada a partir de los pesos `mtp.*` de Qwen3.5-0.8B (el modelo base de LightOnOCR-3 se distribuye con `mtp_num_hidden_layers: 0`, es decir, sin capa MTP). Esta capa se entrena para predecir la propia salida de LightOnOCR-3-0.8B; los pesos del modelo principal no se modifican.

El entrenamiento de la capa MTP no se detalla en la información disponible (número de tokens, composición del dataset ni si hubo RLHF/DPO). La decodificación especulativa funciona porque el modelo principal verifica cada token adivinado, de modo que un fallo de predicción solo cuesta tiempo y nunca altera el texto generado. El autor reporta tasas de aceptación con 4 conjeturas: 96% para la primera, 88% para las dos primeras, 81% para las tres primeras y 75% para las cuatro.

## Capacidades

- Transcripción OCR de imágenes de páginas completas a texto, sin prompt de texto (solo imagen de entrada).
- Comprensión de documentos: artículos científicos a dos columnas, informes técnicos, tablas densas, gráficos de líneas, transcripciones de audiencias y matemáticas manuscritas.
- Conversacional: pipeline `image-text-to-text` con plantilla de chat; soporta el modo thinking de Qwen3.5 (desactivable con `enable_thinking: false`).
- Decodificación especulativa MTP integrada para vLLM, con verificación exacta de las conjeturas.
- Procesamiento por lotes de varias páginas en paralelo (hasta 8 páginas en vuelo en las pruebas del autor).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Digitalización masiva de artículos científicos: el modelo procesa páginas a 400 DPI redimensionadas a 2048 px de lado mayor y transcribe texto, tablas y fórmulas; el autor midió 12 páginas/minuto en una RTX 3050 con MTP y 4 conjeturas.
- Extracción de tablas de informes financieros o técnicos: la prueba con el informe de Docling y una tabla densa muestra que el modelo reproduce la estructura tabular sin prompt adicional, lo que simplifica el pipeline (solo imagen de entrada).
- Procesamiento de gráficos y figuras: las figuras se emiten como marcador de imagen; el texto dibujado dentro de ellas no se transcribe, por lo que es adecuado para pipelines que separan texto y figuras y delegan las figuras a otro modelo.
- Tratamiento de manuscritos y matemáticas: la prueba con matemáticas manuscritas indica que el modelo maneja escritura a mano; útil para digitalizar apuntes o exámenes.
- Transcripción de audiencias y documentos legales escaneados: la prueba con una transcripción de audiencia sugiere uso en digitalización de archivos administrativos o judiciales con salida de texto plano.
- Servicio OCR de bajo coste en GPU de consumo: cabe en 6 GB de VRAM con `--gpu-memory-utilization 0.80 --max-num-seqs 8`, lo que permite desplegarlo en estaciones de trabajo o portátiles con RTX 3050 y similares.
- Backend compatible con la API de OpenAI: el cliente usa `OpenAI(base_url="http://localhost:8000/v1")`, por lo que se integra en aplicaciones existentes sin cambiar el código de cliente.

## Benchmarks y rendimiento

Datos del autor, una RTX 3050 Laptop (6 GB), vLLM 0.34.0, decodificación greedy, 13 páginas públicas, una página por petición:

| Configuracion | tokens/s | vs 8-bit simple | tokens por verificacion | mismo texto |
|---|---:|---:|---:|---:|
| BF16 original, sin MTP | 86,1 | 0,76× | – | – |
| 8-bit simple, sin MTP | 113,9 | 1,00× | – | referencia |
| 8-bit + MTP, 2 conjeturas | 186,9 | 1,64× | 2,86 | 13/13 |
| 8-bit + MTP, 3 conjeturas | 210,1 | 1,84× | 3,70 | 13/13 |
| 8-bit + MTP, 4 conjeturas | 223,2 | 1,96× | 4,41 | 13/13 |
| 8-bit + MTP, 5 conjeturas | 232,0 | 2,04× | 5,06 | 13/13 |
| 8-bit + MTP, 6 conjeturas | 236,5 | 2,08× | 5,63 | 13/13 |
| 8-bit + MTP, 3 conjeturas, sin capa de salida de borrador en 4 bits | 151,7 | 1,33× | 3,70 | 13/13 |

Artículo arXiv 2612.11687 (10 páginas, dos columnas, tablas, fórmulas y 4 figuras), procesado página a página:

| Configuracion | paginas/min | tiempo 10 paginas | palabras encontradas (paginas sin figura) | mismo texto que BF16 |
|---|---:|---:|---:|---:|
| BF16 original | 4,7 | 127 s | 99,6% | referencia |
| 8-bit simple | 6,2 | 96 s | 99,6% | 10/10 |
| 8-bit + MTP, 4 conjeturas | 12,0 | 50 s | 99,6% | 10/10 |

Procesamiento concurrente (23 páginas públicas):

| Paginas en vuelo | 1 | 2 | 4 | 8 |
|---|---:|---:|---:|---:|
| 8-bit simple, paginas/min | 7,6 | 12,4 | 17,4 | 22,7 |
| 8-bit + MTP (4 conjeturas), paginas/min | 14,7 | 21,9 | 27,9 | 32,5 |
| Ganancia de MTP | 1,93× | 1,77× | 1,60× | 1,43× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB; el autor lo ejecutó en una GPU de 6 GB con `--gpu-memory-utilization 0.80` y `--max-num-seqs 8`, por lo que 6 GB es un mínimo práctico razonable.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; las pruebas se hicieron en RTX 3050 Laptop. GPU sin hardware FP4 ejecutan el borrador NVFP4 con el kernel weight-only Marlin de vLLM.
- Cabe en GPU de consumo: sí, en RTX 3050 y superiores con 6 GB o más.
- Despliegue: vLLM 0.34.0 con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 4, "draft_lm_head_quantization": "nvfp4"}'`; también es compatible con transformers. Sin `--speculative-config`, se comporta como el modelo de 8 bits simple y la capa MTP queda sin usar.
- Latencia y throughput: 223,2 tokens/s en una página a la vez (RTX 3050, 4 conjeturas); 12 páginas/minuto en un artículo de 10 páginas; 32,5 páginas/minuto con 8 páginas en vuelo.
- Sin la opción de cuantización del borrador en 4 bits, se recomienda usar 3 conjeturas (aproximadamente 1,3× de ganancia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ashain/LightOnOCR-3-0.8B-W8A16-MTP | 853 M (incl. 20,45 M MTP) | 8192 | apache-2.0 | Hugging Face | 8 bits + MTP, ~2× más rápido que el 8-bit simple en vLLM |
| Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ | no disponible | no disponible | apache-2.0 | Hugging Face | Misma cuantización de 8 bits sin capa MTP; referencia de rendimiento |
| lightonai/LightOnOCR-3-0.8B | no disponible | no disponible | no disponible | Hugging Face | Modelo base BF16 original de LightOn; 86,1 tokens/s en la prueba del autor |
| Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | Modelo base de la arquitectura; origen de los pesos MTP iniciales |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de reconocimiento con otras alternativas de OCR.

## Limitaciones y advertencias

- Solo inglés declarado; no se garantiza calidad en otros idiomas.
- Las figuras se emiten como marcador de imagen: el texto dibujado dentro de ellas (etiquetas de diagramas, números de gráficos) no se transcribe, lo que reduce la cobertura al 93,1% en las 10 páginas del artículo de prueba.
- El 0,1% de las palabras de salida no aparecen en el texto del PDF (una fórmula almacenada de forma inusual); posible riesgo de alucinación en fórmulas y elementos no textuales.
- Se pierden números de sección en algunos encabezados y marcadores pequeños que apuntan a figuras.
- La ganancia de MTP se reduce con más páginas en vuelo (1,43× con 8 páginas frente a 1,93× con 1).
- La capa MTP solo se aprovecha con vLLM y `--speculative-config`; en otros motores o sin esa opción, el modelo se comporta como el 8-bit simple.
- No está afiliado ni respaldado por LightOn; es una build de terceros.
- La información disponible no documenta sesgos específicos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los términos del modelo base y de los pesos de Qwen3.5 subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashain/LightOnOCR-3-0.8B-W8A16-MTP
- Build de 8 bits sin MTP: https://huggingface.co/Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Artículo arXiv 2612.11687: https://arxiv.org/abs/2612.11687
- Artículo arXiv 2601.14251: https://arxiv.org/abs/2601.14251

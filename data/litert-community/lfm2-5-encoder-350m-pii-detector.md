# litert-community/LFM2.5-Encoder-350M-PII-Detector

## Resumen

LFM2.5-Encoder-350M-PII-Detector es un modelo de clasificación de tokens (token-classification) desarrollado por LiquidAI y distribuido en formato LiteRT (`.tflite`) por la comunidad litert-community. Su tarea es la detección de información personal (PII) mediante etiquetado de spans en estilo BIOES, cubriendo aproximadamente 40 categorías de datos personales en 16 idiomas y funcionando de forma completamente offline.

La relevancia de esta versión LiteRT radica en que está pensada para inferencia en dispositivo (on-device / edge), de modo que el texto que se analiza nunca abandona el teléfono o el equipo local. Esto la hace adecuada para pipelines de redacción (redaction) de PII en aplicaciones móviles o de escritorio con requisitos estrictos de privacidad. El modelo base es un encoder de 350 millones de parámetros, con dos recetas de cuantización publicadas (int8 dynamic-range y fp16) y dos firmas de entrada de longitud fija: `pii_128` y `pii_512`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia LFM2.5 Encoder de LiquidAI), exportado a LiteRT/TFLite |
| Parametros totales | 350M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 y 512 tokens (dos firmas fijas: `pii_128`, `pii_512`, batch 1, right-padded) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 364 MB) y fp16 (712 MB) |
| Idiomas soportados | 16 idiomas (según la model card; no se detalla la lista) |
| Licencia | lfm1.0 (etiquetada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | `.tflite` (LiteRT); tokenizer en `tokenizer.json`; esquema en `label_schema.json` |
| Pipeline | token-classification (etiquetado BIOES) |
| Numero de etiquetas | 109 definidas (ids 0–108); el eje de logits tiene 161 columnas, el resto sin usar |
| Tamano del repo | 3.1 GB |
| Libreria | litert |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia LFM2.5 de LiquidAI, adaptado a una tarea de etiquetado de secuencias (NER/PII) con esquema BIOES. La salida es un tensor `output_0` de forma `[1, S, 161]` con logits float32, que se decodifican tomando el argmax por token y reconstruyendo los spans BIOES. Las entradas son `input_ids` (int32, `[1, S]`) y `attention_mask` (int32, `[1, S]`), con el tokenizador anteponiendo el token especial de inicio de texto.

La versión publicada por litert-community es una conversión cuantizada del modelo base `LiquidAI/LFM2.5-Encoder-350M-PII-Detector`. Se ofrecen dos recetas: int8 dynamic-range (lineales y embedding en int8, convoluciones en float) orientada a móvil y escritorio, y fp16 con cómputo en float orientada a escritorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección y etiquetado de información personal (PII) en texto, con aproximadamente 40 tipos de entidades (correo electrónico, teléfono, nombres, etc.).
- Etiquetado a nivel de token con esquema BIOES, lo que permite reconstruir spans multi-token (por ejemplo, direcciones de correo o números de teléfono completos).
- Funcionamiento completamente offline en dispositivo, sin envío de texto a servidores externos.
- Soporte multilingüe: 16 idiomas según la model card (la lista concreta no está disponible).
- Dos ventanas de contexto fijas (128 y 512 tokens) seleccionables mediante firma del modelo.
- Inferencia determinista en tiempo: al ser firmas de forma fija, la latencia no depende del idioma ni del contenido de la entrada.
- No es un modelo generativo: no produce texto ni razonamiento; su única salida es la clasificación de tokens.

## Casos de uso

- Redacción de PII en aplicaciones móviles: el modelo se ejecuta en el propio dispositivo con LiteRT, de modo que los datos personales del usuario nunca salen del teléfono; se usaría para enmascarar correos, teléfonos y nombres antes de registrar o enviar texto a un backend.
- Cumplimiento de RGPD en formularios y chats: integrado en el cliente, permite detectar y ocultar datos personales antes de persistirlos en logs o bases de datos, reduciendo la exposición regulatoria.
- Preprocesado de datasets para entrenamiento: se emplea para anonimizar corpus antes de compartirlos o publicarlos, etiquetando spans de PII con BIOES para su sustitución por marcadores.
- Filtrado en pipelines de atención al cliente: detecta datos sensibles en transcripciones o tickets antes de pasarlos a modelos generativos o a sistemas de analítica.
- Anonimización de documentos en escritorio: con la variante fp16 (712 MB) se procesan documentos locales en equipos de sobremesa con fidelidad completa respecto a la referencia en PyTorch.
- Verificación de cumplimiento en herramientas de desarrollo: como paso previo en pipelines de CI/CD que revisan que los artefactos o fixtures no contengan PII real.
- Detección en entornos con conectividad limitada o air-gapped: al no requerir red, es adecuado para sistemas industriales o sanitarios con restricciones de salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, F1 sobre corpus etiquetados, etc.) en la información disponible. La model card incluye únicamente mediciones de latencia y una nota de paridad cualitativa:

| Dispositivo | Hilos | `pii_128` | `pii_512` |
|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 34,9 ms | 111,9 ms |
| iPhone 17 Pro | 6 | 52 ms | no medido |

- Las cifras de Mac son la mediana de 20 ejecuciones en caliente (ai-edge-litert 2.1.6, XNNPACK).
- La cifra del iPhone es una única ejecución, no una mediana.
- Primera inferencia tras la carga: 376 ms en Mac frente a 34,9 ms en régimen estable (preparación del grafo). La carga del modelo en iPhone fue de 0,38 s.
- Latencia estable independiente del idioma: 36,4 / 37,3 / 36,6 ms en `pii_128` para frases en inglés, japonés y árabe de 17, 21 y 27 tokens.
- Paridad de precisión (comprobación puntual de una sola frase, no un benchmark): fp32 y fp16 reproducen exactamente las etiquetas de la referencia PyTorch; int8 mantiene intactos los spans multi-token y perdió una única etiqueta de fin de entidad con margen de 0,53 logits.

## Requisitos de hardware

- VRAM/RAM para inferencia: 364 MB para el archivo int8 (`wi8fc`) y 712 MB para el fp16, más el overhead del runtime LiteRT y del tokenizador.
- GPU recomendadas: no aplica; la inferencia medida es en CPU con XNNPACK. No se documenta aceleración por GPU.
- Cabe en GPU de consumo: no es el escenario objetivo; el modelo está orientado a CPU móvil y de escritorio. En cualquier caso, el tamaño (364–712 MB) es manejable en equipos de consumo.
- Opciones de despliegue: runtime LiteRT (`ai-edge-litert` en Python, APIs SignatureRunner en Android/iOS con C API, Rust/Swift/Kotlin para el tokenizador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: 34,9 ms (`pii_128`) y 111,9 ms (`pii_512`) en Apple M4 Max con 8 hilos; 52 ms (`pii_128`) en iPhone 17 Pro con 6 hilos. Al ser batch 1 y forma fija, el throughput equivale a una inferencia por cada intervalo indicado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-Encoder-350M-PII-Detector (LiteRT) | 350M | 128 / 512 tokens (fijo) | `.tflite` | lfm1.0 | On-device, ~40 tipos de PII, 16 idiomas |
| LiquidAI/LFM2.5-Encoder-350M-PII-Detector (base) | 350M | no disponible | PyTorch (referencia) | lfm1.0 | Modelo original del que deriva esta conversión |
| Alternativas de detección de PII | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparables |

## Limitaciones y advertencias

- La comprobación de precisión publicada es una única frase de prueba, no un benchmark sobre un corpus etiquetado; la recall en casos límite no está cuantificada.
- La cuantización int8 puede perder etiquetas en decisiones con margen bajo (se documentó una pérdida de una etiqueta de fin de entidad con margen de 0,53 logits).
- El eje de logits tiene 161 columnas pero solo 109 están definidas; es necesario restringir el argmax a las primeras 109 para evitar lecturas incorrectas.
- Longitud de contexto fija (128 o 512 tokens) con batch 1 y padding a la derecha; los textos más largos deben trocearse, con el riesgo de partir entidades en los límites.
- La lista concreta de los 16 idiomas soportados no está disponible en la información proporcionada.
- La licencia lfm1.0 (`other`) puede imponer restricciones al uso comercial; deben revisarse los términos del archivo LICENSE antes de desplegar en producción.
- El modelo solo etiqueta tokens; no genera texto ni explica sus decisiones, y no se han documentado sesgos específicos.
- La variante fp16 está orientada a escritorio: en móvil, los límites de memoria y el desempaquetado fp32 por firma de XNNPACK la hacen menos adecuada.
- La primera inferencia tras la carga tiene un coste adicional de preparación del grafo (376 ms medidos en Mac).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-PII-Detector
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector
- Demo Space: https://huggingface.co/spaces/LiquidAI/pii-detection

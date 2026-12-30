# bobbybob420/sheet-music-lyrics-ocr

## Resumen
`sheet-music-lyrics-ocr` (`lyrics-ocr-v1`) es un modelo de OCR de palabras y sílabas desarrollado por el usuario bobbybob420, afinado sobre el checkpoint base oficial `baudm/parseq` (23,83 M de parámetros) y exportado a ONNX de grafo estático autocontenido. Su propósito es leer letras impresas en partituras vocales escaneadas del siglo XIX y principios del XX, un dominio especialmente difícil por la tipografía serif vintage, las contracciones y elisiones arcaicas (`o'er`, `'tis`, `flash'd`, `didn't`, `I'll`), las sílabas aisladas de 1 a 3 caracteres, las litografías desvaídas, los escaneos sobre pergamino teñido y el sangrado de fotocopias de baja resolución.

Se entrenó con 745.273 recortes sintéticos generados con Verovio a partir de 2.066 partituras vocales de dominio público, sin solapamiento con las canciones empleadas en la evaluación con escaneos reales. El modelo resuelve el cuello de botella de la digitalización y búsqueda de letras en corpus musical histórico, y se integra en el proyecto `sheet-music-thing` como etapa de reconocimiento dentro de un pipeline de alineación lírica.

Los artefactos publicados son dos ficheros ONNX autocontenidos (46,8 MB en FP16 y 92,2 MB en FP32) con entrada de imagen de 32 × 128 píxeles y salida de logits de forma `[batch_size, 20, 95]`. No es un modelo generativo: es un reconocedor de recortes de palabra con vocabulario ASCII imprimible fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (PARSeq, `baudm/parseq` base) con decodificación autoregresiva desplegada en grafo estático |
| Parametros totales | 23,83 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (OCR de recorte de imagen; secuencia de salida fija de 20 pasos como máximo) |
| Tipos de cuantizacion | FP16 y FP32 (no se publican variantes INT8) |
| Idiomas soportados | No disponible (vocabulario ASCII imprimible `0x21..0x7E`; entrenamiento centrado en letras vocales en inglés del siglo XIX y principios del XX) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`lyrics-ocr-v1-fp16.onnx`, `lyrics-ocr-v1-fp32.onnx`) más `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura PARSeq de `baudm/parseq`: un encoder visual y un decoder transformer con decodificación autoregresiva y paso de refinamiento cloze. La exportación a ONNX utiliza un grafo estático desenrollado de 20 pasos con `AR + refine=1`, sin operaciones de bucle dinámico, y se reporta una paridad exacta del 100,00 % entre PyTorch y ONNX (0 desaciertos sobre 2.000 muestras sintéticas de validación). Los metadatos de decodificación (`charset`, `temperature`, `decode_mode`, `refine_iters`, `img_height`, `img_width`, `aspect_pad`, `max_label_length`) van embebidos en `model.metadata_props`. La calibración de confianza aplica temperature scaling con T = 0,7824, que reduce el ECE de validación de 0,01566 a 0,00284.

El entrenamiento partió del checkpoint `baudm/parseq` y usó 745.273 recortes sintéticos de palabra y sílaba renderizados con Verovio a partir de 2.066 partituras vocales de dominio público, con 6 perfiles de degradación de escaneo, tipografías serif del siglo XIX (Modern, Didone, Scotch, Fat-Face, Clarendon y ultracondensadas) y aproximadamente un 10 % de recortes ASCII limpios sin partituras para evitar olvido catastrófico. Se emplearon 6 épocas (`best_epoch=5`), tamaño de lote 384, AdamW con lr = 1,5e-4 (encoder 5e-5), label smoothing 0,02, EMA 0,999 y un muestreo 50/50 entre dominio dual RGB y escala de grises normalizada Stage-A. No se documenta uso de RLHF ni DPO.

## Capacidades
- Reconocimiento de texto (OCR) a nivel de palabra y de sílaba sobre recortes de imagen de 32 × 128 píxeles.
- Manejo de contracciones y elisiones arcaicas del inglés del siglo XIX (`o'er`, `'tis`, `flash'd`, `didn't`, `mother's`, `I'll`).
- Reconocimiento de sílabas aisladas de 1 a 3 caracteres, habituales en particellas vocales.
- Robustez frente a tipografía serif vintage, litografías desvaídas, pergamino teñido y sangrado por fotocopia de baja resolución.
- Salida con puntuación de confianza calibrada por temperatura (media geométrica de probabilidades por carácter, expresada en porcentaje).
- Diccionario de salida restringido a 94 caracteres ASCII imprimibles sin espacio, más el token de fin de secuencia en el índice 0.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto libre.

## Casos de uso
- Digitalización de cancioneros y partituras vocales históricas: el pipeline segmenta la imagen en recortes de palabra mediante cajas de Tesseract y los pasa por el modelo, reduciendo la tasa de error de palabra del 14,15 % al 12,32 % frente a la línea base `Tesseract + RapidOCR` sobre 7.612 palabras de referencia.
- Búsqueda y alineación lírica en archivos musicales digitalizados: las letras extraídas se alinean con el texto de las obras para permitir búsquedas por verso en catálogos de dominio público; el modelo es la etapa de OCR dedicada de `sheet-music-thing`.
- Reconocimiento de particellas y fragmentos con tipografía de imprenta del XIX: las sílabas aisladas de 1 a 3 caracteres, donde los OCR genéricos fallan, se reconocen dentro del diccionario ASCII con la confianza calibrada por temperatura.
- Procesado de colecciones con calidad de escaneo heterogénea: los 6 perfiles de degradación del entrenamiento cubren litografías desvaídas y fotocopias con sangrado, lo que permite procesar fondos antiguos sin reprocesado página a página.
- Verificación automática de calidad de OCR en pipelines de catalogación: la confianza por palabra permite enrutar los recortes de baja puntuación a revisión manual en lugar de aceptar errores silenciosos.
- Integración en flujos de reimpresión y transcripción asistida: la salida exacta en ASCII imprimible y la paridad PyTorch-ONNX garantizan transcripciones reproducibles sobre hardware heterogéneo (GPU con `CUDAExecutionProvider` o CPU).

## Benchmarks y rendimiento

Validación sintética con 89.350 recortes no vistos de 257 obras retenidas:

| Metrica | Resultado |
|---|---|
| Precisión de palabra (`AR + refine=1`) | 99,80 % |
| CER global | 0,090 % |
| Subconjunto de apóstrofes (n = 10.115) | 99,69 % de precisión de palabra, 0,122 % CER |
| Throughput en NVIDIA L40S (FP16) | 14,98 ms por 100 recortes (~15 ms por página) |

OCR lírico extremo a extremo sobre escaneos reales (35 PDF vintage, 120 páginas, 7.612 palabras de referencia, frente a la línea base `Tesseract + RapidOCR`):

| Split | Canciones / Paginas / Palabras | WER linea base | WER `lyrics-ocr-v1` | Delta | Regresiones (> +1,0 pp) |
|---|---:|---:|---:|---:|---|
| Dev | 14 / 48 / 2.993 | 15,14 % (453) | 13,87 % (415) | −1,27 pp (−38) | 0 |
| Holdout bloqueado | 14 / 47 / 3.278 | 13,45 % (441) | 10,98 % (360) | −2,47 pp (−81) | 1 (+1,53 pp / +3) |
| Holdout externo ciego (`temp7`) | 7 / 25 / 1.341 | 13,65 % (183) | 12,16 % (163) | −1,49 pp (−20) | 0 |
| Total 35 canciones | 35 / 120 / 7.612 | 14,15 % (1.077) | 12,32 % (938) | −1,83 pp (−139) | 1 (28/35 mejoradas, 3 empatadas) |

## Requisitos de hardware
- VRAM: el fichero FP16 ocupa 46,8 MB y el FP32 92,2 MB; el modelo cabe íntegro en cualquier GPU consumer, incluso en tarjetas con 4 GB.
- GPU recomendadas: NVIDIA L40S es la plataforma de referencia del benchmark (14,98 ms por 100 recortes en FP16). Por tamaño y arquitectura, cualquier GPU con soporte CUDA es suficiente; no se publican mediciones con A100, H100 ni RTX 4090.
- Despliegue: `onnxruntime` con `CUDAExecutionProvider` o `CPUExecutionProvider`; el modelo es un ONNX autocontenido con metadatos de decodificación embebidos, por lo que no requiere scripts de configuración externos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~15 ms por 100 recortes (~15 ms por página) en L40S con FP16; no se publican cifras de CPU.
- Nota de interoperabilidad: los ficheros `lyrics-ocr-v1-fp16.onnx` (SHA-256 `7e7597a2eb0a5054de5b2b8df02f7da2171ed764286079b4c3fd953295387acb`) y `lyrics-ocr-v1-fp32.onnx` (SHA-256 `1a688b24e04faccc93242d31bfdeef590cd4be3e467cece17673fc470fe891ee`) se sirven con sus checksums en `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lyrics-ocr-v1` | 23,83 M | Recorte 32 × 128, salida de hasta 20 caracteres | 12,32 % WER en 35 escaneos reales; 99,80 % en validación sintética | Apache-2.0 | Hugging Face, ONNX FP16/FP32 |
| `baudm/parseq` (base) | 23,83 M | Recorte de escritura impresa | No disponible para el dominio de letras de partituras | Apache-2.0 | Hugging Face y GitHub |
| `Tesseract + RapidOCR` (línea base del autor) | No disponible | Imagen de página completa | 14,15 % WER en el mismo conjunto de 35 canciones | No disponible | Herramientas de código abierto |

La comparación con OCR genéricos sobre página completa no es estrictamente homogénea: el modelo del artículo opera sobre recortes segmentados por Tesseract, de modo que su WER refleja únicamente la etapa de reconocimiento, no la segmentación.

## Limitaciones y advertencias
- El vocabulario de salida es estrictamente ASCII imprimible sin espacio (`0x21..0x7E`): no reconoce caracteres acentuados, diacríticos ni alfabetos no latinos, algo relevante si se pretende aplicar el modelo a letras en otros idiomas.
- La salida se limita a 20 caracteres por recorte (pasos de decodificación desenrollados); puede truncar palabras o tokens excepcionalmente largos.
- El modelo espera recortes ya segmentados: la calidad del OCR global depende de la etapa previa de detección de cajas de palabra, no incluida en el artefacto.
- El entrenamiento es exclusivamente sintético a partir de renders de Verovio con degradaciones simuladas; la generalización a estilos tipográficos o métodos de escaneo no representados en los 6 perfiles no está evaluada.
- Los benchmarks reales provienen de un conjunto propio de 35 PDF y 7.612 palabras de referencia, sin terceros independientes, y se miden dentro de un pipeline concreto (Tesseract word boxes + PARSeq Fusion v3), por lo que no son directamente comparables con cifras de otros trabajos.
- Se registra una regresión de +1,53 pp (+3 palabras) en un conjunto de 14 canciones del holdout bloqueado; el resto de splits no presenta regresiones superiores a +1,0 pp.
- La confianza por palabra debe aplicarse tras dividir los logits por T = 0,7824; omitir la calibración invalida la interpretación de los porcentajes.
- No se publican datos de sesgo demográfico ni de idioma; el ID de autoría (`bobbybob420`) y el proyecto asociado indican un desarrollo individual sin proceso de revisión documentado.
- La licencia Apache-2.0 permite uso comercial, pero las partituras de dominio público usadas como fuente de render deben verificarse de forma independiente si se reutiliza el modelo en un corpus distinto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bobbybob420/sheet-music-lyrics-ocr
- Checkpoint base: https://huggingface.co/baudm/parseq
- Repositorio PARSeq: https://github.com/baudm/parseq
- Proyecto `sheet-music-thing`: https://gitlab.com/bobbybob-the-nabob/sheet-music-thing

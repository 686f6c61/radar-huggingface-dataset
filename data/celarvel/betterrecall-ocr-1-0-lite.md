# Celarvel/BetterRecall-OCR-1.0-Lite

## Resumen

BetterRecall-OCR-1.0-Lite es un modelo de reconocimiento de texto (OCR de línea, no de detección) desarrollado por Celarvel como fine-tuning de PaddleOCR PP-OCRv6_small_rec. Su función es leer una línea de texto ya recortada y devolver la cadena correspondiente; la detección de texto queda en manos de un modelo separado. Está pensado específicamente para texto en pantalla: ventanas, menús, chats, documentos, páginas web y código, con especial atención al vietnamita con todos sus diacríticos, idioma que el modelo original no cubre en su diccionario.

El modelo parte de la familia PP-OCRv6 de PaddlePaddle (licencia Apache 2.0) y se distribuye en formato ONNX con tres precisiones (fp32, fp16, int8), lo que permite desplegarlo desde CPU hasta NPU con un tamaño mínimo de 6,3 MB. La versión Lite prioriza velocidad y ligereza frente a la versión completa: en texto limpio de pantalla ambas rinden casi igual, pero la Lite es entre 2 y 13 veces más rápida según el runtime, a costa de perder precisión en texto pequeño, comprimido o en fotografías reales.

Es relevante ahora porque cubre un nicho poco atendido: OCR de alta precisión sobre capturas de pantalla multilingües (27 idiomas declarados, incluidos vietnamita, chino y japonés de interfaz) con un coste computacional mínimo, apto para ejecución local en portátiles con iGPU o NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto de PaddleOCR (PP-OCRv6_small_rec), exportada a ONNX; arquitectura interna no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de línea, no generativo) |
| Tipos de cuantización | fp32, fp16, int8 (mixta) |
| Idiomas soportados | vi, en, zh, ja, ca, cs, da, de, es, et, fi, fr, hr, hu, id, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (rec-fp32.onnx 21,2 MB; rec-fp16.onnx 10,7 MB; rec-int8.onnx 6,3 MB) más diccionario de caracteres dict-vi.txt (75 KB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de PaddlePaddle/PP-OCRv6_small_rec, un reconocedor de líneas de texto de la familia PaddleOCR. La arquitectura concreta (backbone, cabeza de decodificación CTC o similar) no se detalla en la model card; lo que sí se especifica es que la salida es una cadena de texto a partir de una imagen de línea recortada, y que la detección es un modelo aparte.

El entrenamiento se centró en texto renderizado de pantalla en vietnamita y mixto, con evaluación separada en fuentes no vistas, texto no visto y texto en inglés, chino y japonés de interfaz. Para recuperar el rendimiento en fotografías reales perdido en un fine-tuning anterior, esta versión se entrenó además con texto renderizado sobre fotos reales y destilación desde el modelo original, y luego se mezclaron los pesos con el modelo ajustado a pantalla (la precisión en pantalla se mantiene dentro de 0,5 puntos). No se dispone de datos sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO, que en un modelo OCR no aplican del mismo modo.

## Capacidades

- Reconocimiento de una línea de texto recortada y devolución de la cadena correspondiente.
- Lectura de texto en pantalla: ventanas, menús, chats, documentos, páginas web y código.
- Vietnamita completo con todos los diacríticos (el modelo original carece de 88 letras vietnamitas con marcas de tono en su diccionario).
- Inglés y otras lenguas de escritura latina, chino y japonés de interfaz.
- Lectura de texto en fotogramas de vídeo y fotografías, con las limitaciones indicadas más abajo.
- Soporte de cuantización fp32, fp16 e int8 para distintos runtimes (OpenVINO iGPU/NPU/CPU y ONNX Runtime CPU).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo especializado de OCR, no un LLM.

## Casos de uso

- Indexación y búsqueda de contenido en pantalla: BetterRecall usa el modelo para leer lo que aparece en pantalla y permitir búsquedas posteriores; la ventana de contexto no aplica, pero la precisión del 97,67 % en líneas de pantalla mixtas lo hace adecuado para este flujo.
- Captura de chats y mensajería: lectura de conversaciones multi-idioma (vietnamita, inglés, chino, japonés) con diacríticos completos, útil para exportar o buscar historiales.
- Digitalización de documentación en pantalla y páginas web: extracción de texto de capturas para pipelines de RAG o archivado, con 94,35 % de precisión en texto no visto.
- Lectura de código y terminales: al estar ajustado a texto de pantalla, reconoce código y salidas de consola con fuentes monoespaciadas habituales.
- OCR local en portátiles sin GPU: la variante int8 (6,3 MB) corre a 3,6 ms por línea en CPU int8 con OpenVINO, lo que permite procesar capturas en tiempo real en hardware modesto.
- Procesamiento de fotogramas de vídeo: lectura de subtítulos o texto en pantalla en vídeos, aunque con menor precisión en escenas reales que en pantalla.
- Aplicaciones de accesibilidad: transcripción de texto en pantalla para lectores de pantalla o asistentes, con latencia de 2,9 ms por línea en iGPU fp16.

## Benchmarks y rendimiento

Precisión por línea (%), considerando correcta solo si coincide cada carácter. "Stock" es PP-OCRv6_small publicado.

| Conjunto | Stock | Lite | Δ vs stock |
|---|---|---|---|
| val (pantalla, vi y mixto) | 51,47 | 97,67 | +46,20 |
| eval-fonts (fuentes no vistas) | 19,80 | 92,65 | +72,85 |
| eval-text (texto no visto) | 20,93 | 94,35 | +73,42 |
| gate-en (pantalla inglés) | 91,34 | 97,07 | +5,73 |
| gate-zh (pantalla chino) | 86,20 | 98,63 | +12,43 |
| gate-ja (pantalla japonés) | 50,21 | 94,00 | +43,79 |
| val3 (pantalla sobre foto) | 54,76 | 87,11 | +32,35 |
| vintext-dev (escena vi) | 42,93 | 52,10 | +9,17 |
| textocr-val (escena en) | 55,13 | 54,37 | −0,76 |
| jawild-dev (rótulos ja) | 58,65 | 49,12 | −9,53 |
| bctr-dev (escena zh) | 62,60 | 24,73 | −37,87 |
| mlt-latin (escena latina) | 81,43 | 78,60 | −2,83 |
| mlt-zh (escena zh) | 72,08 | 36,88 | −35,20 |
| mlt-ja (escena ja) | 52,73 | 46,73 | −6,00 |
| photo-check (zh/ja sobre foto) | 72,54 | 60,43 | −12,11 |

Condiciones difíciles (media de seis conjuntos de pantalla, precisión por línea %):

| Condición | Lite fp32 | Full fp32 | Lite int8 | Full int8 |
|---|---|---|---|---|
| limpio | 95,4 | 95,7 | 95,0 | 95,1 |
| texto de 12 px | 80,7 | 83,3 | 79,5 | 80,0 |
| texto de 9 px | 58,3 | 62,4 | 56,4 | 57,8 |
| 12 px y JPEG q35 | 41,0 | 45,4 | 40,4 | 41,0 |
| JPEG q20 | 86,0 | 87,4 | 84,9 | 85,7 |
| tres líneas unidas | 80,5 | 82,5 | 79,5 | 79,6 |
| bajo contraste | 94,6 | 95,3 | 93,4 | 94,4 |
| desenfoque gaussiano | 92,8 | 93,6 | 91,8 | 89,7 |

Velocidad (ms por línea en lotes de 8, portátil con iGPU Intel y NPU):

| Runtime | Lite | Full |
|---|---|---|
| OpenVINO iGPU, fp16 | 2,9 | 7,8 |
| OpenVINO NPU, fp16 | 5,1 | 9,8 |
| OpenVINO CPU, int8 | 3,6 | 9,6 |
| ONNX Runtime CPU, fp32 | 3,9 | 52,5 |

## Requisitos de hardware

- VRAM estimada: mínima; el modelo int8 ocupa 6,3 MB y el fp32 21,2 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte OpenVINO o ONNX Runtime; el benchmark usa una iGPU Intel. Para fp16 en GPU dedicada, modelos como RTX 4090 o A100 no son necesarios pero funcionan.
- Cabe en GPU consumer: sí, en todas; también en iGPU y NPU integradas.
- Opciones de despliegue: OpenVINO (iGPU, NPU, CPU) y ONNX Runtime (CPU); al ser ONNX, integrable en pipelines propios.
- Latencia y throughput: 2,9 ms por línea en iGPU fp16 y 3,9 ms en CPU fp32 con ONNX Runtime; la versión int8 en CPU OpenVINO baja a 3,6 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Precisión en pantalla |
|---|---|---|---|---|---|
| BetterRecall-OCR-1.0-Lite | Reconocedor OCR (fine-tune) | 27 (vi, en, zh, ja, latinas) | Apache 2.0 | ONNX fp32/fp16/int8 | 97,67 % en val |
| BetterRecall-OCR-1.0 (full) | Reconocedor OCR (fine-tune) | 27 | Apache 2.0 | ONNX fp32/fp16/int8 | 97,57 % en val; mejor en texto pequeño y fotos |
| PaddleOCR PP-OCRv6_small_rec (stock) | Reconocedor OCR base | Sin vietnamita completo | Apache 2.0 | Paddle / ONNX | 51,47 % en val; mejor en escenas zh/ja |
| PaddleOCR PP-OCRv6 (familia general) | OCR completo (detección + reconocimiento) | Múltiples | Apache 2.0 | Paddle | no disponible para comparación directa |

## Limitaciones y advertencias

- El modelo solo reconoce líneas ya recortadas; requiere un modelo de detección separado para localizar el texto en la imagen.
- Peor rendimiento que el modelo original en texto chino y japonés de fotografías reales: −37,87 puntos en BCTR y −35,20 en MLT-zh, por falta de datos de escena con licencia para entrenamiento.
- También pierde precisión en rótulos japoneses (−9,53 en JaWildText) y en texto latino de escena (−2,83 en MLT-latin).
- En condiciones difíciles (texto de 9 px, JPEG q35) la precisión cae hasta el 41 % en fp32 y el 40,4 % en int8.
- La versión int8 es ligeramente menos precisa que fp32 y en desenfoque gaussiano rinde peor que fp32 (91,8 frente a 92,8).
- Riesgo de alucinación de caracteres en texto ambiguo o de baja calidad, inherente a los modelos OCR.
- Sesgos no documentados en la model card; el entrenamiento se centró en vietnamita e interfaces multilingües, por lo que otros dominios pueden estar infrarepresentados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los conjuntos de evaluación de investigación (VinText, BCTR, ICDAR MLT 2019) si se reutilizan.

## Enlaces

- Hugging Face: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0-Lite
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- PaddleOCR (repositorio): https://github.com/PaddlePaddle/PaddleOCR
- OpenVINO: https://github.com/openvinotoolkit/openvino
- ONNX Runtime: https://github.com/microsoft/onnxruntime

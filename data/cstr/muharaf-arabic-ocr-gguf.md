# cstr/muharaf-arabic-ocr-GGUF

## Resumen

Muharaf Arabic OCR GGUF es la conversión nativa a formato GGML/GGUF del backbone `sdkv2/muharaf-arabic-ocr`, un reconocedor de líneas manuscritas en árabe con arquitectura CNN-Transformer-CTC y 4,25 millones de parámetros. Lo publica el usuario `cstr` y está pensado para su uso con el runtime CrispEmbed bajo la arquitectura `muharaf`, cubriendo la tarea de reconocimiento de texto manuscrito (HTR) a nivel de carácter sobre un único recorte de línea pre-segmentado.

El modelo resuelve la transcripción de líneas manuscritas árabes en manuscripts históricos y documentos escaneados, produciendo texto en orden lógico mediante decodificación CTC voraz. Es relevante porque ofrece una alternativa reproducible y de bajo peso en el ecosistema GGUF frente al checkpoint PyTorch original, con cuantizaciones verificadas (F16 y Q8_0) que mantienen paridad numérica con el modelo de referencia.

La información disponible indica que este repositorio contiene únicamente el backbone en inferencia voraz: los componentes de re-ranking del upstream (beam calibrado con LM de 5-gramas de caracteres y un re-ranker neuronal de riesgo) no están portados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-Transformer-CTC (pooling de atención en altura, 4 capas de encoder, 166 clases CTC, entrada en escala de grises de 96 px) |
| Parametros totales | 4.244.263 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo procesa un recorte de línea de hasta 4096 px de ancho; rechaza anchos superiores) |
| Tipos de cuantizacion | F16 y Q8_0 publicados; Q6_K y recetas de 4 bits probadas pero no publicadas porque alteran el texto decodificado en 4–8 líneas de la muestra |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | GGUF (`muharaf-arabic-ocr-f16.gguf`, `muharaf-arabic-ocr-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor caracter-a-carácter con encoder CNN acoplado a un Transformer de 4 capas y cabeza CTC de 166 clases, con pooling de atención sobre la dimensión de altura y entrada en escala de grises de 96 píxeles. Emplea decodificación CTC voraz en orden lógico. No consta el número de tokens de entrenamiento, la composición del dataset (más allá de que procede del dataset Muharaf, bajo licencia CC-BY-NC-SA-4.0), ni si se aplicó RLHF/DPO; los datos no están disponibles en la información proporcionada.

La conversión se realizó con el script `models/convert-muharaf-to-gguf.py` de CrispEmbed sobre la revisión `e75d511257d6a0c0ffdede92308e8e022c79e1c5` del checkpoint upstream, y la cuantización Q8_0 se generó con `crispembed-quantize` a partir del F16, siendo reproducible byte a byte con un build CPU Release. El autor reporta paridad por etapas frente al PyTorch original: en F32, `cos_min = cos_global = 1.0000000`, `max_abs` de logits de `2.4e-5` y 0 discrepancias de argmax en 72 (corto) y 384 (largo) frames; en F16, `cos_min` de logits de 0.9999999.

## Capacidades

- Reconocimiento de texto manuscrito árabe (HTR/OCR) a nivel de carácter sobre recortes de línea.
- Transcripción en orden lógico mediante CTC voraz (sin LM ni beam en este paquete).
- Aceptación de imágenes en escala de grises de 96 px de altura y hasta 4096 px de ancho.
- Salida image-to-text compatible con el pipeline `image-to-text`.
- No dispuesto: tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio, modo thinking o multilingüismo más allá del árabe.

## Casos de uso

- Digitalización de manuscritos históricos árabes: tras segmentar páginas con un detector (DBNet u similar), se introducen los recortes de línea al modelo y se obtiene texto procesable para catalogación e indexación.
- Preservación y archivo patrimonial: integrar el modelo en pipelines de digitalización masiva para generar transcripciones preliminares que después revisa un paleógrafo.
- Búsqueda en fondos documentales escaneados: generar transcripciones de líneas manuscritas para construir índices de texto completo consultables.
- Sistemas de accesibilidad y lectura asistida: transcripción de notas y cartas manuscritas árabes en aplicaciones de lectura sobre documentos escaneados.
- Investigación en HTR: el paquete GGUF permite reproducir resultados del backbone sin depender de PyTorch, con cuantizaciones validadas que facilitan experimentos en CPU.
- Despliegue embebido y de bajo recurso: los ficheros F16 (10,5 MB) y Q8_0 (7,4 MB) habilitan inferencia en entornos sin GPU y con memoria muy limitada.
- Enriquecimiento de datasets y pipelines de etiquetado: usar el modelo como etiquetador preliminar de líneas manuscritas árabes en una fase de pre-anotación.

## Benchmarks y rendimiento

Panel de CER sobre el test split de Muharaf (primeras 100 líneas del parquet público, greedy CTC, sin LM ni beam):

| Metrica | F16 | Q8_0 | PyTorch upstream |
|---|---|---|---|
| CER bruto | 0.1710 | 0.1710 | 0.1713 |
| CER normalizado | 0.1707 | 0.1707 | no disponible |
| WER | 0.5585 | 0.5621 | no disponible |

- Barrido de cuantización sobre 11 líneas (3 recortes reales de demo + 8 líneas sintéticas renderizadas): F16 igualó 11/11 líneas decodificadas con 0 discrepancias de argmax sobre 1545 frames; Q8_0 igualó 11/11 con 8 discrepancias de argmax en frames casi empatados y `cos_global` mínimo de logits de 0.999936.
- Q6_K y recetas 4-bit alteraron el texto decodificado en 4–8 líneas, por lo que no se publican.

Nota del autor: el panel de 100 líneas es un subconjunto acotado (7,5 % del test split) y no es una comparación con otros sistemas OCR ni una evaluación completa.

## Requisitos de hardware

- VRAM aproximada: mínima; el fichero Q8_0 ocupa 7,39 MB en disco y el F16 10,53 MB, por lo que el conjunto de pesos cabe holgadamente en CPU.
- GPU recomendadas: no se especifican en la información proporcionada; el modelo se validó en CPU local.
- Cabe en GPUs consumer: sí, cualquier GPU moderna con más de 1 GB de VRAM disponible es más que suficiente, aunque no es requisito.
- Opciones de despliegue: runtime CrispEmbed (`--ocr-engine muharaf`, `-m muharaf-arabic-ocr-f16`, o vía API C con arquitectura GGUF `muharaf`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor reporta solo tiempos relativos de conversión y cuantización reproducibles en un build CPU Release, sin cifras de rendimiento inferencial.

## Comparativa con modelos similares

No se han documentado en la información proporcionada comparativas frente a otros sistemas OCR árabes. Se compara únicamente con el checkpoint upstream del que deriva:

| Modelo | Parametros | Contexto/entrada | CER (panel de 100 líneas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muharaf Arabic OCR GGUF (este repo, F16/Q8_0) | 4,24 M | Recorte de línea en grises 96 px de alto, hasta 4096 px de ancho | 0.1710 / 0.1707 (bruto/norm.) | MIT | Hugging Face GGUF + CrispEmbed |
| `sdkv2/muharaf-arabic-ocr` (PyTorch upstream) | 4,24 M | Igual | 0.1713 bruto (+ re-rankers opcionales 0.1416 y 0.1331) | MIT | Hugging Face (revisión `e75d511...`) |

Otros modelos OCR árabes comparables: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo backbone: no incluye los re-rankers del upstream (beam calibrado + LM de 5-gramas de caracteres con CER ~0.1416, ni neural-LM + risk reranker con CER ~0.1331), porque su código de conducción no está en el repositorio original; este paquete decodifica en modo voraz.
- El panel de evaluación es un subconjunto acotado de 100 líneas (7,5 % del test split) y no sustituye una evaluación completa.
- Rechaza anchos superiores a 4096 px en el runtime nativo.
- Espera un único recorte de línea pre-segmentado; requiere un detector de líneas (por ejemplo DBNet) para páginas completas.
- Restricción de datos: los pesos se entrenaron con el dataset Muharaf, cuyos términos son CC-BY-NC-SA-4.0. Aunque los pesos se liberan bajo MIT, la procedencia de los datos impone condiciones que deben revisarse antes de un uso comercial.
- Riesgo de alucinación de caracteres habitual en OCR: la decodificación voraz sin LM puede producir transcripciones incorrectas en caligrafías difíciles; se recomienda revisión humana en producción.
- No soporta otros idiomas distintos del árabe ni tareas ajenas al OCR de líneas manuscritas.
- No se documentan sesgos específicos ni cifras de latencia o throughput.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/cstr/muharaf-arabic-ocr-GGUF
- Checkpoint upstream: https://huggingface.co/sdkv2/muharaf-arabic-ocr (revisión `e75d511257d6a0c0ffdede92308e8e022c79e1c5`)
- Ficheros citados en la model card: `UPSTREAM.md` (procedencia), `manifest.json` (hashes), `LICENSE` (MIT)
- Ficheros GGUF: `muharaf-arabic-ocr-f16.gguf` (10 528 448 bytes, SHA-256 `ee5e1530c63ae26ea16665ec8dd9d8cafadf283b9cd6a62760d6f41125defb9d`) y `muharaf-arabic-ocr-q8_0.gguf` (7 393 120 bytes, SHA-256 `805edab190ae452ffc87663ee3244bc3ecf4b04982393d5b5493a08e74a57c15`)
- Documentación de CrispEmbed y del convertidor `models/convert-muharaf-to-gguf.py`: no se han encontrado enlaces públicos en la información disponible.

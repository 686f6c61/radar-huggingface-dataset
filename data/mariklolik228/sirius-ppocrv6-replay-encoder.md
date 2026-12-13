# mariklolik228/sirius-ppocrv6-replay-encoder

## Resumen

Sirius PP-OCRv6 Cyrillic replay-encoder es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto manuscrito médico en escritura cirílica, desarrollado por el usuario mariklolik228. Se trata de un ajuste fino (fine-tuning) del modelo base metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors, un reconocedor de PP-OCRv6 en su variante medium para cirílico, adaptado mediante CTC y supervised replay durante 240 pasos iniciales y posteriormente continuado sobre una colección médica ampliada.

El modelo resuelve un problema concreto: el reconocimiento de líneas de texto manuscrito en contextos clínicos, un dominio donde los OCR genéricos rinden deficientemente por la variabilidad caligráfica y la terminología especializada. Opera sobre recortes de texto rectificados (no páginas completas), por lo que requiere un detector PP-OCRv6 separado para procesar documentos completos. La arquitectura subyacente es un reconocedor CTC de PP-OCRv6 en formato ONNX, con exportaciones para inferencia en onnxruntime.

La relevancia actual del modelo es limitada y experimental: se publica junto con un estudio de ablación sobre cinco continuaciones de entrenamiento, con métricas de validación y test, y con la advertencia explícita de que el rendimiento varía fuertemente por dominio (el WER en OmniDocBench empeora de 38,77% a 200,44% en un slice de 20 bloques). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total es de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC de PP-OCRv6 (variante medium), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | FP16 (TensorRT), exportaciones ONNX float32; no se detallan otras |
| Idiomas soportados | Cirílico (por el modelo base); no se detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (best.pt), ONNX (replay.onnx, replay-decoded.onnx, expanded.onnx) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto basado en CTC derivado de PP-OCRv6 medium para cirílico. La entrada son tensores RGB de forma float32 en convención de canales BGR del reconocedor, formato NCHW, altura fija de 48 píxeles y anchura dinámica, con batch dinámico. El modelo opera sobre recortes de texto rectificados; las páginas completas requieren un detector PP-OCRv6 independiente. Las exportaciones ONNX producen logits CTC de anchura dinámica (replay.onnx) o confianza por frame e IDs de token con sesgo de blank aplicado (replay-decoded.onnx).

El entrenamiento partió del checkpoint del modelo base y se realizó en dos fases: una primera adaptación de 240 pasos con CTC y supervised replay, y un estudio posterior de cinco continuaciones sobre una colección médica ampliada de 10.827 recortes únicos. La validación seleccionó el checkpoint ponderado por dominio en el paso 4.386. El estudio incluye cuatro checkpoints de comparación con sus historiales completos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO (no aplicable a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en escritura cirílica sobre recortes de línea rectificados.
- Reconocimiento de texto impreso en cirílico (heredado del modelo base PP-OCRv6 medium).
- Salida de logits CTC y decodificación con confianza por frame y IDs de token.
- Inferencia con batch dinámico y anchura dinámica, adecuada para líneas de longitud variable.
- Exportación ONNX compatible con onnxruntime y con TensorRT FP16 para aceleración.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al cirílico según el modelo base; no se detalla la lista completa de idiomas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de historiales clínicos manuscritos: el modelo reconoce líneas de texto médico manuscrito en cirílico, lo que permite convertir notas clínicas escaneadas en texto estructurado para su incorporación a sistemas de historia clínica electrónica. Es adecuado por su ajuste específico al dominio médico, aunque con las cautelas de precisión indicadas en los benchmarks.
- Procesamiento por lotes de recortes de línea: dado que acepta batch dinámico y anchura dinámica, puede procesar grandes volúmenes de recortes de línea en pipelines de digitalización masiva, con un rendimiento medido de 20,86 páginas/s en una pasada caliente sobre 56 páginas con TensorRT FP16 en una asignación A100 7g.40GB.
- Integración en pipelines OCR de dos etapas: combinado con un detector PP-OCRv6, permite construir un sistema completo de página a texto para documentos médicos, usando el detector para localizar líneas y este modelo para reconocerlas.
- Extracción de entidades clínicas: el texto reconocido puede alimentar etapas posteriores de extracción de entidades (medicamentos, dosis, diagnósticos) en sistemas de procesamiento de lenguaje natural clínico, siempre que la tasa de error sea aceptable para el caso de uso.
- Investigación en OCR de escritura manuscrita: el repositorio incluye paper, curvas de entrenamiento, ledger de ediciones y checkpoints de ablación, lo que lo hace útil como material de estudio reproducible para investigar el ajuste fino de reconocedores CTC en dominios especializados.
- Archivado y búsqueda de documentos históricos médicos: permite indexar y hacer buscable texto manuscrito en cirílico de archivos clínicos históricos, con la advertencia de que el CER del 22,48% en el test médico histórico limita la fiabilidad para búsqueda exacta.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Modelo | Validación Clean Opus (496 líneas), CER / WER de corpus | Test médico histórico (56 recortes), CER / WER de corpus |
|---|---:|---:|
| Replay publicado (paso 240) | 39,74% / 67,11% | 23,42% / 64,10% |
| Expandido, ponderado (paso 4.386) | 30,28% / 60,43% | 22,48% / 60,26% |

La diferencia en el test congelado fue de −0,94 puntos porcentuales en CER (intervalo pareado del 95%: −3,05 a +1,23) y −3,85 puntos en WER (−9,86 a +1,30). El rendimiento varió por dominio: el WER en OmniDocBench aumentó del 38,77% al 200,44% en el slice de 20 bloques. Sistemas anteriores del proyecto alcanzaron un 22,01% de CER en los mismos 56 recortes.

En cuanto a throughput, la exportación ONNX del modelo expandido procesó 20,86 páginas/s en una pasada caliente sobre 56 páginas con detección CUDA y reconocimiento TensorRT FP16 en una asignación A100 7g.40GB; en esa asignación, tres predicciones de recorte difirieron de PyTorch. La configuración de página completa más rápida medida alcanzó 21,64–21,88 páginas/s en A100 40 GB, y la configuración recomendada (detector CUDA y reconocedor TensorRT) rindió a 20,16 páginas/s. No se dispone de referencias completas de las páginas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo es un reconocedor de tamaño medio (repo de 1,0 GB con múltiples artefactos), por lo que la inferencia de una sola línea es ligera.
- GPU recomendadas: A100 40 GB (mediciones publicadas), asignación A100 7g.40GB (medición de throughput). No se especifican requisitos mínimos.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del reconocedor, aunque no se aportan mediciones en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: onnxruntime (librería declarada), TensorRT FP16 para aceleración, exportaciones ONNX (replay.onnx, replay-decoded.onnx, expanded.onnx). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo OCR).
- Latencia y throughput: 20,86 páginas/s en A100 7g.40GB con TensorRT FP16 (pasada caliente, 56 páginas); 21,64–21,88 páginas/s en A100 40 GB para página completa; 20,16 páginas/s con detector CUDA y reconocedor TensorRT.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Sirius PP-OCRv6 Cyrillic replay-encoder | Reconocedor CTC PP-OCRv6 medium ajustado | Cirílico | Apache 2.0 | Hugging Face (0 descargas) | CER 22,48% en test médico de 56 recortes |
| metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors (modelo base) | Reconocedor CTC PP-OCRv6 medium | Cirílico | no disponible en la información | Hugging Face | no disponible |
| Sistemas anteriores del mismo proyecto | Reconocedor OCR médico | Cirílico | no disponible | no disponible | CER 22,01% en los mismos 56 recortes |

No se dispone de datos de otros modelos comparables de la misma categoría (reconocedores OCR cirílicos especializados en manuscrito médico) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa recortes de texto rectificados; las páginas completas requieren un detector PP-OCRv6 separado, lo que añade complejidad y fuentes de error al pipeline.
- El rendimiento varía fuertemente por dominio: el WER en OmniDocBench empeoró de 38,77% a 200,44% en el slice de 20 bloques, lo que indica un riesgo alto de degradación fuera del dominio médico de entrenamiento.
- Las métricas de validación son elevadas (CER 30,28% / WER 60,43% en Clean Opus; CER 22,48% / WER 60,26% en test médico histórico), lo que limita su uso en producción donde se requiera alta fidelidad.
- La diferencia en el test congelado no es estadísticamente concluyente: el intervalo pareado del 95% para CER incluye el cero (−3,05 a +1,23), por lo que la mejora del modelo expandido sobre el replay publicado no está demostrada con significación.
- En la asignación A100 7g.40GB, tres predicciones de recorte difirieron entre ONNX y PyTorch, lo que introduce variabilidad según el backend de inferencia.
- No se dispone de referencias completas de las páginas, lo que limita la evaluación de la precisión a nivel de página completa.
- No se detalla la lista completa de idiomas soportados más allá del cirílico.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors tiene licencia no especificada en la información disponible, lo que conviene verificar antes de un uso comercial.
- Riesgo de sesgo hacia el dominio médico de entrenamiento (10.827 recortes) y hacia la escritura cirílica; no se documentan sesgos demográficos o caligráficos específicos.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres, cuantificado por las tasas de CER y WER publicadas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-11-19), lo que sugiere un estado experimental y sin validación comunitaria.

## Enlaces

- [Hugging Face: mariklolik228/sirius-ppocrv6-replay-encoder](https://huggingface.co/mariklolik228/sirius-ppocrv6-replay-encoder)
- [Modelo base: metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors](https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_safetensors)
- [Research paper (PDF)](train/paper.pdf) y [versión texto](train/paper.md) (rutas relativas dentro del repositorio)
- [Resultados y ablaciones de origen](train/study/results.md)
- [Curvas de entrenamiento](train/expanded/curves.png)
- [Ledger de recuento de ediciones](train/study/med56-edits.csv)
- [Checkpoint PyTorch seleccionado](train/expanded/best.pt)
- [Checkpoints de ablación y checksums](train/ablations/summary.json)
- [Exportación ONNX](inference/expanded.onnx)
- [Visor del dataset médico](https://huggingface.co/datasets/mariklolik228/sirius-ocr-datasets/viewer/mas_medical/train)
- [Esquema y anotación](data/mas/README.md)
- [Receta de entrenamiento expandido](train/expanded/README.md)
- [Inferencia y throughput](inference/README.md)
- [Proyecto GitHub: Maksim339/bv2026-medical-ocr](https://github.com/Maksim339/bv2026-medical-ocr/tree/f7550d30517e2f049b49c1c11f3ba7fbe9f9a383)

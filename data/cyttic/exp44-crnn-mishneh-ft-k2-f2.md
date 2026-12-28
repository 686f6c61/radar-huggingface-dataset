# cyttic/exp44-crnn-mishneh-ft-k2-f2

## Resumen

`exp44-crnn-mishneh-ft-k2-f2` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por `cyttic`, publicado en Hugging Face con licencia MIT. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con cabeza CTC, entrenado específicamente para transcribir líneas de manuscritos hebreos en escritura sefardí del siglo XV, en concreto textos del *Mishneh Torah* conservados en la British Library (Or. 10037).

El modelo es un finetune del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f2` (semilla 42, fold 2) y forma parte del experimento `exp44` sobre transcripción de manuscritos con páginas sin etiquetar. El conjunto de entrenamiento es muy reducido: 153 líneas transcritas procedentes de únicamente 2 páginas. Sobre las páginas de desarrollo (2 páginas, 152 líneas), reporta un CER de 0,0365 y un WER de 0,1628 con decodificación greedy.

Su relevancia es doble. Por un lado, es un caso práctico de finetune de OCR histórico con muy pocos datos etiquetados. Por otro, los pesos completos ocupan apenas 5,3 millones de parámetros, lo que lo hace viable en cualquier GPU consumidora o incluso en CPU. Es, sin embargo, un modelo muy especializado: la exactitud reportada aplica a la misma colección y folio utilizados en el desarrollo, no a manuscritos generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripción por líneas, no de lenguaje) |
| Tipos de cuantización | safetensors en precisión de origen; no se publican versiones GGUF, ONNX ni INT8 |
| Idiomas soportados | hebreo manuscrito (escritura sefardí, siglo XV); no consta soporte multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura indicada por el autor es CRNN con decodificación CTC: una pila convolucional extrae características de la imagen de la línea y una componente recurrente modela la secuencia antes de la salida CTC. El checkpoint es un finetune desde `cyttic/exp44-crnn-mishneh-pre-k2-f2` (run `a_f2_ft_s42`, semilla 42, fold 2), lo que significa que parte de un modelo preentrenado en la misma colección.

Los datos de entrenamiento son 153 líneas transcritas de 2 páginas del *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escriba sefardí). Las imágenes de línea y los conjuntos sintéticos no se publican en el repositorio. Las transcripciones provienen de la HTR Winter School 2025 (grupo de hebreo, coordinado por Bianca Plattner) bajo licencia CC BY-SA 4.0, y las imágenes de la British Library y la National Library of Israel dentro del proyecto "Ktiv". No se informa de número de tokens, composición completa del dataset, ni de fases de RLHF o DPO, dado que el modelo no es generativo de lenguaje.

## Capacidades

- Transcripción de líneas de manuscrito hebreo a texto, mediante imagen a secuencia con CTC.
- Especialización en escritura sefardí del siglo XV y en el contenido del *Mishneh Torah*, Or. 10037.
- Reconocimiento de una sola línea por pasada; no está pensado para documentos completos sin segmentación previa.
- No dispone de búsqueda web, tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de visión general más allá del OCR de líneas.
- No consta soporte multilingüe ni de otros alfabetos.

## Casos de uso

- Digitalización asistida de un fondo hebreo acotado: aplicar el modelo línea a línea sobre páginas segmentadas de Or. 10037 y revisar manualmente los errores, aprovechando un CER reportado de 0,0365 en las páginas de desarrollo.
- Prueba de concepto de pipelines HTR con muy pocos datos etiquetados: replicar el flujo de finetune folio a folio (153 líneas) para estimar cuánta anotación humana mínima hace falta antes de escalar a un fondo.
- Componente de transcripción en un sistema OCR de dos etapas: segmentador de líneas (por ejemplo, proyección de píxeles o Kraken) seguido del CRNN para obtener texto bruto que luego se corrige con un modelo de lenguaje hebreo.
- Extracción de texto para búsqueda en catálogos de manuscritos: transcribir las líneas de una digitalización y almacenar el resultado con su bounding box para consultas sobre el corpus.
- Validación académica de transcripciones existentes: comparar la salida del modelo con transcripciones humanas para medir discrepancias y detectar errores de copia entre ediciones del *Mishneh Torah*.
- Baseline de investigación en HTR histórico: como punto de partida de tamaño mínimo (5,3 M de parámetros) para comparar frente a CRNN mayores, TrOCR o modelos basados en transformer en el mismo conjunto.
- Inferencia en entornos muy limitados: por tamaño de pesos, puede ejecutarse en CPU o en una GPU de gama baja para pruebas de laboratorio o cuadernos de investigación.

## Benchmarks y rendimiento

Los datos proporcionados corresponden a una evaluación de desarrollo (2 páginas, 152 líneas, decodificación greedy over el mismo folio utilizado en el entrenamiento), no a un test independiente:

| Conjunto | Métrica | Valor |
|---|---|---|
| Development (2 páginas, 152 líneas, greedy) | CER | 0,0365 |
| Development (2 páginas, 152 líneas, greedy) | WER | 0,1628 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para 5,3 M de parámetros más los buffers de activación de la pila CNN/RNN; el tamaño del repo en el Hub es de 0,0 GB.
- GPU recomendadas: no requiere GPU dedicada; funcionaría en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) y en CPU.
- Cabe en GPU consumidora: sí, sin restricciones prácticas por memoria.
- Opciones de despliegue: no consta soporte oficial para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje. El uso habitual sería cargar los safetensors con PyTorch y ejecutar inferencia con un pipeline de OCR/HTR propio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos directamente comparables en la información proporcionada. Por categoría (CRNN + CTC para HTR hebreo) no hay alternativas citadas en la ficha. Como referencia externa no verificada en la búsqueda, herramientas como Kraken o TrOCR se usan en HTR, pero sus métricas en Or. 10037 no están disponibles.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k2-f2 | 5,3 M | no aplica | CER 0,0365 / WER 0,1628 en dev (2 páginas) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sobreajuste probable: 153 líneas de entrenamiento y 152 líneas de evaluación sobre las mismas 2 páginas del mismo manuscrito. Las métricas no son representativas de manuscritos no vistos.
- Dominio muy restringido: escritura sefardí del siglo XV y un único texto (*Mishneh Torah*, Or. 10037). No se garantiza generalización a otros escribas, fechas o géneros.
- Requiere segmentación de líneas previa: no es un modelo de página completa.
- No se publican las imágenes ni los conjuntos sintéticos usados en el entrenamiento, lo que impide reproducir el entrenamiento exactamente.
- Posible ambigüedad sobre las transcripciones: provienen de CC BY-SA 4.0; el repo se distribuye bajo MIT, conviene revisar la compatibilidad de licencias si se reutilizan los datos fuente.
- Riesgo de alucinación textual en pasajes degradados: CTC puede producir secuencias plausibles pero incorrectas en líneas con tinta tenue o daño, por lo que requiere revisión humana.
- Idioma: no consta soporte para hebreo moderno, árabe ni latín; no se reportan métricas multilingües.
- Uso comercial: la licencia MIT de los pesos permite uso comercial, pero la titularidad de las imágenes originales (British Library / National Library of Israel) puede condicionar la redistribución de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f2
- Checkpoint base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2
- Transcripciones HTR Winter School 2025 (hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto "Ktiv" (imágenes): no disponible (no se proporciona URL directa en la información)

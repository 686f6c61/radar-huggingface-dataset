# cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed44

## Resumen

`exp44-crnn-mishneh-pre-unlab-f0-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el autor `cyttic` en el marco del experimento `exp44`, que evalúa el método de páginas sin etiquetar con un lector CRNN con cabecera CTC. El modelo corresponde a la ejecución `c_f0_pre_s44`: preentrenamiento desde cero, semilla 44 y partición (fold) 0, entrenado sobre 50.000 líneas sintéticas del conjunto local `mt_glyph_c_f0_50k`.

El objetivo del modelo es transcribir líneas de escritura manuscrita hebrea sefardí del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV). Los datos de transcripción provienen del grupo de hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner) y las imágenes del proyecto "Ktiv" de la British Library y la National Library of Israel.

Es relevante como pieza reproducible de investigación en HTR de bajo recurso: el modelo es pequeño (unos 5,33 M de parámetros) y mitiga la escasez de líneas etiquetadas mediante preentrenamiento con líneas sintéticas, alcanzando un CER de 0,1985 y un WER de 0,8113 en las páginas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (lector de líneas) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito sefardí) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente convolucional (CRNN) con decodificación CTC, típica en reconocimiento de texto manuscrito a nivel de línea: capas convolucionales para extracción de características visuales seguidas de capas recurrentes y una salida CTC que permite alinear secuencias sin segmentación a nivel de carácter. El modelo tiene 5.329.926 parámetros y se entrenó desde cero (pretrain from scratch) con la semilla 44 y la partición 0.

El entrenamiento utilizó 50.000 líneas sintéticas generadas localmente (`mt_glyph_c_f0_50k`), en el marco del método de páginas sin etiquetar (`exp44`). No se dispone de información sobre número de épocas, hiperparámetros, composición exacta del dataset ni sobre uso de técnicas como RLHF o DPO (no aplicables a un modelo de reconocimiento). La evaluación se realizó sobre 2 páginas de desarrollo (152 líneas) con decodificación greedy, obteniendo CER 0,1985 y WER 0,8113.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) sobre escritura hebrea sefardí.
- Transcripción de líneas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV).
- Decodificación CTC con estrategia greedy.
- Entrenamiento reproducible mediante preentrenamiento desde cero sobre líneas sintéticas.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- Capacidad multilingüe: no disponible; el modelo está orientado a un único dominio script (hebreo sefardí).

## Casos de uso

- Transcripción asistida de manuscritos hebreos medievales: generar transcripciones preliminares de líneas para revisión humana, reduciendo el trabajo manual en proyectos de digitalización.
- Investigación en HTR de bajo recurso: servir como línea base reproducible (5,33 M de parámetros, semilla fija) para comparar métodos de preentrenamiento sintético.
- Evaluación del método de páginas sin etiquetar: reproducir el experimento `exp44` y comparar el impacto del preentrenamiento con datos sintéticos frente a entrenamiento solo con etiquetas.
- Integración en pipelines de digitalización patrimonial: procesar lotes de imágenes de líneas y producir texto candidato con métricas de confianza CTC para priorizar la revisión.
- Estudios filológicos asistidos: obtener transcripciones aproximadas de manuscritos sefardíes para búsqueda y localización de pasajes en corpus digitales.
- Generación de datos sintéticos y aumento de datos: reutilizar el diseño de generación de líneas (`mt_glyph`) como componente de un pipeline de aumento para otros manuscritos hebreos.
- Benchmarking de modelos HTR pequeños: comparar el rendimiento de un CRNN-CTC de 5,3 M de parámetros frente a modelos más grandes en el mismo conjunto de desarrollo (2 páginas, 152 líneas).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Desarrollo (2 páginas, 152 líneas) | CER | 0.1985 |
| Desarrollo (2 páginas, 152 líneas) | WER | 0.8113 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 M de parámetros en precisión de 32 bits el modelo ocupa aproximadamente 21 MB de pesos, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU actual (incluso integradas) es suficiente.
- Cabe en GPU de consumo: sí; el modelo es lo bastante pequeño para ejecutarse en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan; los pesos están en formato safetensors, por lo que se requiere cargar el modelo con la librería del autor (no especificada) o convertirlo. No hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables en el mismo conjunto de evaluación ni referencias a alternativas CRNN-CTC para hebreo manuscrito.

## Limitaciones y advertencias

- El modelo se evaluó únicamente sobre 2 páginas de desarrollo (152 líneas), por lo que las métricas tienen alta incertidumbre y no garantizan generalización a otros manuscritos o escrituras.
- El WER de 0,8113 es elevado; en la práctica la salida requiere revisión humana sustancial.
- Entrenado exclusivamente con 50.000 líneas sintéticas y un único manuscrito (*Mishneh Torah*, Or. 10037); el dominio y la distribución de datos son muy limitados.
- No se publican las imágenes de línea ni los conjuntos sintéticos, lo que dificulta la reproducción completa del experimento.
- Orientado a hebreo sefardí; no se documenta soporte para otros idiomas o alfabetos.
- Licencia MIT: permite uso comercial, pero las transcripciones de origen están bajo CC BY-SA 4.0 (atribución y compartir igual), por lo que conviene verificar las obligaciones derivadas al redistribuir datos asociados.
- Riesgo de alucinación: en modelos CTC no aplica el concepto de generación libre, pero sí existe riesgo de errores sistemáticos en caracteres y palabras; no se documentan análisis de sesgos.
- No se especifica el pipeline ni la librería de inferencia; el despliegue en producción requiere trabajo adicional de integración.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed44
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto "Ktiv" (imágenes, British Library / National Library of Israel): no disponible como URL en la información proporcionada.

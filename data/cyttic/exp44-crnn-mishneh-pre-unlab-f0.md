# cyttic/exp44-crnn-mishneh-pre-unlab-f0

## Resumen

`exp44-crnn-mishneh-pre-unlab-f0` es un modelo de reconocimiento de texto manuscrito (HTR) que implementa un lector CRNN con cabeza CTC, entrenado sobre 50.000 líneas sintéticas. Lo desarrolla el usuario `cyttic` y forma parte de la serie experimental `exp44`, centrada en un método de "páginas no etiquetadas" aplicado a un segundo manuscrito. La ejecución documentada corresponde a `c_f0_pre_s42`: preentrenamiento desde cero, semilla 42 y partición (fold) 0.

El modelo se ha evaluado sobre el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037), fechado en el siglo XV y escrito en escritura sefardí hebrea. En las páginas de desarrollo publicadas (2 páginas, 152 líneas, decodificación greedy) obtiene un CER de 0,1894 y un WER de 0,7965. Con 5.329.926 parámetros, es un modelo pequeño orientado a un dominio muy concreto: la transcripción línea a línea de texto hebreo manuscrito.

Su relevancia es limitada fuera de ese nicho, pero resulta útil como referencia reproducible para experimentos de HTR con datos sintéticos y para comparar la eficacia de métodos de preentrenamiento con páginas no etiquetadas en un corpus hebraico de reducidas dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no lingüístico) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible en los metadatos; el corpus de evaluación es hebreo (escritura sefardí) |
| Licencia | MIT |
| Formato de pesos | safetensors (según metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN CTC: una pila convolucional extrae características de la imagen de la línea manuscrita, una capa recurrente modela la secuencia resultante y una cabeza CTC produce la transcripción sin necesidad de segmentación a nivel de carácter. No se proporcionan detalles sobre el número y tipo de capas, dimensiones ocultas ni tipo de celda recurrente (LSTM, GRU u otra).

El entrenamiento se realizó desde cero (preentrenamiento) con la semilla 42 y sobre la partición 0, usando 50.000 líneas sintéticas del conjunto local `mt_glyph_c_f0_50k`. El modelo forma parte de la variante "pre-unlabelled-pages" del experimento 44; no se detalla si hubo fases posteriores de ajuste con datos reales. Las transcripciones de referencia provienen del HTR Winter School 2025 (grupo de hebreo, coordinado por Bianca Plattner) bajo licencia CC BY-SA 4.0, y las imágenes del proyecto Ktiv de la British Library y la National Library of Israel. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de líneas manuscritas: transcripción de imagen de línea a secuencia de caracteres mediante CRNN + CTC.
- Especialización en escritura hebrea sefardí de manuscritos medievales, en concreto del *Mishneh Torah* (British Library, Or. 10037).
- Decodificación greedy documentada en la evaluación de desarrollo.
- Entrenamiento y validación sobre líneas sintéticas, pensado para entornos con pocas páginas etiquetadas.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multimodales más allá de la entrada de imagen de línea.
- No se documenta capacidad multilingüe fuera del hebreo del dominio evaluado.

## Casos de uso

- Transcripción asistida de manuscritos hebreos: el modelo procesa líneas individuales de imágenes del *Mishneh Torah* y devuelve transcripciones candidatas, útiles como borrador para revisión humana.
- Investigación en HTR con datos sintéticos: sirve como punto de partida reproducible (semilla 42, fold 0) para medir el efecto del preentrenamiento con páginas no etiquetadas.
- Evaluación comparativa de pipelines CRNN + CTC: su tamaño reducido (5,3 M de parámetros) y su licencia MIT lo hacen adecuado como línea base en experimentos académicos.
- Etiquetado preliminar de corpus: generación de transcripciones iniciales sobre corpus no etiquetados que después se corrigen manualmente, aprovechando la salida greedy.
- Validación de datasets sintéticos: permite comprobar si un conjunto sintético como `mt_glyph_c_f0_50k` transfiere de forma razonable a páginas reales del manuscrito.
- Prototipado de visores de manuscritos: integración en herramientas de consulta de fondos digitalizados (Ktiv, British Library) para ofrecer búsqueda aproximada sobre el texto hebreo.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a las páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (development, greedy) | 0.1894 |
| WER (development, greedy) | 0.7965 |
| Lineas evaluadas | 152 |
| Paginas evaluadas | 2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos dentro de la model card.

## Requisitos de hardware

- Con 5,33 M de parámetros, la inferencia es muy ligera; no se han publicado estimaciones de VRAM.
- Cabe con holgura en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) e incluso podría ejecutarse en CPU para procesamiento por lotes de líneas individuales.
- No se documentan opciones de despliegue específicas (vLLM, llama.cpp, Ollama, TGI). Al tratarse de un modelo CRNN + CTC con pesos safetensors, requiere una implementación propia o un script de inferencia adaptado.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

No se han documentado comparativas con modelos alternativos en la información disponible. Como referencia del estado del arte en HTR hebreo, existirían modelos como Kraken o Transkribus, pero no se dispone de datos verificados para incluirlos en una tabla comparativa.

| Modelo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-unlab-f0 | 5.329.926 | no disponible | 0.1894 (dev, 2 pag.) | MIT | Hugging Face |
| Alternativas de HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluación muy limitada: solo 2 páginas y 152 líneas, lo que hace que el CER y el WER publicados tengan poca robustez estadística.
- El WER (0.7965) indica que la transcripción completa de líneas dista mucho de ser fiable; el uso en producción exige revisión humana.
- Especialización estrecha: el modelo está entrenado para un manuscrito concreto (Or. 10037) y escritura sefardí; su rendimiento fuera de ese dominio no está documentado.
- No se publican las imágenes ni los conjuntos sintéticos de entrenamiento, lo que dificulta la reproducción exacta del experimento.
- Licencia MIT para el modelo, pero las transcripciones de referencia del repositorio del HTR Winter School están bajo CC BY-SA 4.0, lo que hay que tener en cuenta si se reutilizan esos datos.
- No se documentan sesgos, comportamiento en otras escrituras ni requisitos de formato de imagen de entrada; conviene verificarlos antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f0
- Transcripciones de referencia (HTR Winter School 2025, Hebrew group): https://github.com/HTR-School-Vienna/2025-hebrew

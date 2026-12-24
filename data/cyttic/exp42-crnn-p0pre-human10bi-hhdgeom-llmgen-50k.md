# cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k

## Resumen

`exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC entrenada desde cero para leer líneas de texto manuscrito, concretamente sobre el conjunto sintético `cyttic/heb-human10bi-hhdgeom-llmgen-50k`, generado a partir de la geometría de manuscritos del dataset Pinkas (texto hebreo histórico). El modelo pertenece a la familia de experimentos "Pinkas pilot (exp42)", run `crnn_p0pre`, semilla 42.

El modelo es relevante como pieza de investigación en un pipeline experimental de lectura automática de manuscritos: no es un modelo de lenguaje generativo, sino un reconocedor de líneas con salida de secuencia, y sus métricas publicadas (CER 0,8632 y WER 1,0000 sobre 3 páginas de desarrollo) indican que su uso práctico actual es limitado y debe considerarse un baseline experimental. El repositorio contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y un registro de entrenamiento, pero el tamaño del repo figura como 0,0 GB en los metadatos.

El modelo no está pensado para generación de texto ni para tareas de razonamiento: su única función es transcribir líneas manuscritas en escritura hebrea procedentes del dominio Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabecera CTC para OCR/HWR de líneas |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (modelo denso, no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | no disponible (solo se ofrecen pesos en safetensors) |
| Idiomas soportados | no disponible (el entrenamiento usa texto hebreo del dominio Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto por secuencias: un extractor convolucional procesa la imagen de la línea manuscrita y una capa recurrente modela la secuencia vertical de características, seguida de una cabecera de conexión temporal (CTC) que decodifica la transcripción. El entrenamiento se realizó desde cero (`p0pre`), sin pesos preentrenados, con semilla 42 (exp42), sobre un conjunto sintético de 50.000 muestras (`llmgen-50k`) generado a partir de la geometría de manuscritos hebreos del dataset Pinkas con 10 binarios humanos (`human10bi`) y geometría `hhdgeom`.

No se documentan en la información disponible el número de tokens, la composición detallada del dataset, si hubo RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa, attention lineal o mecanismos híbridos. En el caso de un CRNN, técnicas como RLHF o DPO no aplican en su forma habitual.

## Capacidades

- Reconocimiento de texto manuscrito por líneas (OCR/HWR) mediante decodificación CTC greedy.
- Transcripción de páginas del dominio Pinkas (manuscritos hebreos históricos) y de muestras sintéticas del conjunto `cyttic/heb-human10bi-hhdgeom-llmgen-50k`.
- No es un modelo de lenguaje: no genera texto libre, no razona, no resuelve matemáticas ni conversa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; todo indica un entrenamiento centrado en texto asociado al dominio Pinkas.
- Capacidades especiales: no disponibles (sin modo thinking, visión generalista ni audio).

## Casos de uso

- Transcripción experimental de líneas manuscritas de Pinkas: el modelo recibe una imagen de línea y produce una secuencia de caracteres vía CTC; es su aplicación directa, aunque con CER de 0,8632 debe usarse solo como baseline de investigación.
- Generación de líneas sintéticas etiquetadas para aumento de datos: combinado con el dataset `cyttic/heb-human10bi-hhdgeom-llmgen-50k`, permite crear pares imagen-transcripción para entrenar otros reconocedores.
- Comparación de arquitecturas OCR: sirve como referencia CRNN desde cero frente a modelos preentrenados en experimentos del proyecto Pinkas.
- Validación de pipelines de lectura de manuscritos históricos: se puede integrar en un flujo de segmentación de líneas para estudiar tasas de error por página.
- Estudio de sensibilidad a la geometría manuscrita: el nombre del run (`hhdgeom`) sugiere que la geometría es una variable experimental; se puede analizar cómo afecta al CER.
- Educación e investigación en OCR: ejemplo reproducible (semilla 42, resultados incluidos en `results.json` y `dev_predictions.tsv`) para enseñar entrenamiento CRNN-CTC.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden a 3 páginas de desarrollo (108 líneas, imagen con contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.8632 | Dev Pinkas (3 páginas, 108 líneas) |
| WER | 1.0000 | Dev Pinkas (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo no es de lenguaje generalista. Tampoco se ofrecen comparaciones con otros sistemas OCR en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~5,33 millones de parámetros, los pesos ocupan aproximadamente 21 MB en fp32 o ~11 MB en fp16; el consumo real vendrá dominado por las activaciones de la CNN sobre imágenes de línea.
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; no se requieren aceleradores de gama alta. Una GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; también en CPU para volúmenes bajos.
- Opciones de despliegue: no disponibles de forma específica; al ser safetensors y un CRNN-CTC, requiere cargarlo con PyTorch u otro framework compatible y ejecutar el decodificador CTC. Opciones como llama.cpp, vLLM, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | 5.329.926 | CRNN + CTC | no aplica | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas CRNN-CTC genéricas | no disponible | CRNN + CTC | no aplica | variable | no disponible |
| Otros runs del proyecto Pinkas (exp42) | no disponible | no disponible | no aplica | cc-by-nc-sa-4.0 (este run) | no disponible |

No se dispone de información suficiente sobre modelos comparables en la información proporcionada; las alternativas quedan marcadas como no disponibles.

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo: CER 0,8632 y WER 1,0000 sobre 108 líneas indican que la salida es prácticamente inservible para transcripción real; el modelo funciona como baseline experimental.
- Evaluación mínima: solo 3 páginas (108 líneas), por lo que las métricas tienen alta varianza y no permiten generalizar.
- Sesgo y dominio restringido: entrenado sobre datos sintéticos generados a partir de la geometría de Pinkas; el comportamiento fuera de ese dominio (otras caligrafías, otras lenguas, documentos modernos) es desconocido.
- Riesgo de alucinación/secuencias erróneas: CTC puede producir transcripciones plausibles pero incorrectas; no hay mecanismo de confianza documentado.
- Limitaciones de licencia: CC-BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir igual; si se integra en producto, revisar implicaciones derivadas.
- Caveats de producción: no se documentan procesos de cuantización, exportación a formatos de inferencia optimizados ni pruebas de robustez ante ruido, rotación o contraste.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de LLM ni usarse para generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset citado en la model card: `cyttic/heb-human10bi-hhdgeom-llmgen-50k` (referencia textual; no se proporciona URL directa)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible

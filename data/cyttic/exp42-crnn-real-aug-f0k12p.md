# cyttic/exp42-crnn-real-aug-f0k12p

## Resumen

exp42-crnn-real-aug-f0k12p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, publicado por el usuario cyttic en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un sistema especializado en la transcripción de líneas de texto manuscrito, entrenado específicamente sobre el corpus histórico Pinkas (manuscritos hebreos de registro comunal). El modelo parte de un entrenamiento desde cero (no es un fine-tune de un modelo previo) con semilla 42.

El modelo tiene 5.329.926 parámetros totales, lo que lo sitúa en la categoría de modelos muy ligeros, aptos para inferencia en CPU o GPUs de consumo. Se entrenó con 428 líneas reales del corpus Pinkas, con aumento de datos activado durante el entrenamiento, y se evaluó sobre un conjunto de desarrollo de 3 páginas (108 líneas) con estiramiento de contraste, obteniendo un CER de 0,1287 y un WER de 0,4309 en decodificación voraz (greedy).

Su relevancia es acotada: se trata de un experimento piloto (exp42) dentro de una serie de pruebas, no de un modelo de producción general. Resulta útil como referencia para investigaciones sobre OCR de manuscritos históricos con pocos datos y aumento agresivo, y como punto de partida reproducible para experimentos similares sobre el dataset Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, típica de los sistemas de reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea de texto, una capa recurrente modela la secuencia temporal y la salida se decodifica mediante CTC sin necesidad de alineación carácter a carácter. El entrenamiento se realizó desde cero (finetune from scratch) con semilla 42, sobre 428 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas.

El entrenamiento aplicó aumento de datos en tiempo de ejecución mediante el script `exp42_pinkas/pinkas_augment.py`, con plegado de rotación A1. Se reservaron páginas completas como conjunto de validación (Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2, Page 116_1) para evitar fuga de información entre líneas de la misma página. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se documentan detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO (no aplicable a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR de línea completa).
- Transcripción de manuscritos históricos hebreos del corpus Pinkas.
- Decodificación CTC voraz (greedy) para generar la secuencia de caracteres.
- Robustez parcial ante variaciones mediante aumento de datos (rotación, estiramiento de contraste).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe general; su dominio es el corpus de entrenamiento.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Investigación en OCR de manuscritos históricos: sirve como línea base reproducible para comparar técnicas de aumento de datos y arquitecturas CRNN sobre el corpus Pinkas, dado que el autor publica resultados.json, dev_predictions.tsv y el log de entrenamiento.
- Transcripción asistida de registros comunales hebreos: el modelo puede procesar líneas segmentadas de páginas Pinkas y generar transcripciones candidatas que un humanista revise, reduciendo el trabajo manual inicial.
- Experimentos de aumento de datos: al estar entrenado con `pinkas_augment.py` y rotación A1, permite evaluar el impacto del aumento en un corpus pequeño (428 líneas) frente a modelos sin aumento.
- Prototipado de pipelines OCR en entornos con recursos limitados: con 5,3 M de parámetros, puede ejecutarse en CPU o en GPUs de consumo para pruebas de concepto.
- Evaluación de estrategias de validación por páginas: el modelo ilustra la reserva de páginas completas como held-out, útil para diseñar protocolos de evaluación en OCR histórico.
- Docencia y demostraciones: por su tamaño reducido y licencia MIT, es adecuado para ejemplos prácticos de CRNN+CTC en cursos de visión por computador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1287 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,4309 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo indicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas actuales e incluso en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (no es un modelo de transformers estándar); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k12p | 5,3 M | no aplica | CER 0,1287 / WER 0,4309 (dev) | MIT | Hugging Face |
| Modelos CRNN+CTC genéricos para OCR histórico | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos OCR comerciales (p. ej. motores propietarios) | no disponible | no aplica | no disponible | propietaria | no disponible |

No se dispone de información sobre modelos comparables de la misma serie exp42 ni de resultados de terceros sobre el mismo conjunto de evaluación, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado únicamente con 428 líneas del corpus Pinkas; su generalización fuera de ese dominio es muy limitada.
- El WER de 0,4309 en desarrollo indica una tasa de error elevada a nivel de palabra, poco adecuada para transcripción automática sin revisión humana.
- Riesgo de alucinación y errores sistemáticos en caracteres poco representados en el conjunto de entrenamiento.
- No se documentan sesgos específicos, pero el corpus histórico puede reflejar sesgos de la fuente original.
- Licencia MIT: permite uso comercial, pero el modelo depende de datos Pinkas con licencia CC-BY-4.0, cuya atribución debe respetarse.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; su uso está restringido al OCR de líneas.
- El repositorio tiene 0 descargas y tamaño 0.0 GB reportado, lo que sugiere que los pesos pueden no estar completamente disponibles o que el repo es mínimo; conviene verificar antes de usarlo en producción.
- No hay información sobre cuantizaciones ni sobre compatibilidad con runtimes estándar, lo que complica el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k12p
- Dataset Pinkas (Zenodo 2019): referencia citada en la model card, sin URL directa disponible en la información proporcionada.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

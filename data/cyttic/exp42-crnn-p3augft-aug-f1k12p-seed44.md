# cyttic/exp42-crnn-p3augft-aug-f1k12p-seed44

## Resumen

exp42-crnn-p3augft-aug-f1k12p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por cyttic dentro de su serie experimental exp42, orientada al reconocimiento de texto en manuscritos hebreos históricos del corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, afinada a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` con semilla 44 sobre 374 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas.

El modelo no es un LLM generativo: es un lector CTC especializado en transcribir líneas de manuscritos escaneados a secuencia de caracteres. Con 5.329.926 parámetros, está pensado para inferencia ligera y para servir como componente de un pipeline de digitalización documental. Su relevancia es acotada: es un artefacto de investigación reproducible (semilla fija, partición de validación explícita, registro de entrenamiento incluido) más que un modelo de propósito general.

La model card reporta un CER de 0.1020 y un WER de 0.3423 sobre un conjunto de desarrollo de 3 páginas y 108 líneas, con preprocesado de estiramiento de contraste y decodificación voraz. No se publican resultados de benchmarks estándar ni comparativas con otros sistemas HTR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, no de secuencia larga) |
| Tipos de cuantización | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible explícitamente; orientado a escritura hebrea manuscrita (corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: un extractor convolucional que procesa la imagen de la línea y una capa recurrente que produce la secuencia de logits, entrenada con pérdida CTC para alinear sin segmentación explícita a nivel de carácter. El modelo parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k`) y se afina con 374 líneas reales de 12 páginas del corpus Pinkas, con aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py` (incluye rotación, pliegue A1).

La partición de evaluación está definida de forma explícita: las páginas retenidas son pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. El conjunto de desarrollo empleado para las métricas consta de 3 páginas y 108 líneas, con estiramiento de contraste como preprocesado y decodificación voraz. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se documenta el número total de tokens ni composición detallada del dataset de preentrenamiento.

## Capacidades

- Transcripción de líneas de manuscritos hebreos históricos a secuencia de caracteres mediante decodificación CTC.
- Reconocimiento robusto a variaciones de rotación y contraste gracias al aumento de datos en entrenamiento.
- Salida a nivel de carácter con alineación CTC, apta para integración en pipelines de digitalización.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo está especializado en el dominio Pinkas.
- Capacidades especiales (thinking mode, visión general, audio): no disponibles; la visión se limita a lectura de líneas de texto.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos del corpus Pinkas y puede integrarse en un pipeline de OCR por línea para acelerar la catalogación de fondos documentales.
- Investigación en HTR: sirve como baseline reproducible (semilla 44, partición fija) para comparar variantes de aumento de datos y arquitecturas CRNN en manuscritos semíticos.
- Reentrenamiento y *fine-tuning* sobre nuevos corpus: al ser un checkpoint MIT de 5,3 M de parámetros, se puede afinar sobre colecciones locales con recursos modestos.
- Preetiquetado asistido: genera transcripciones preliminares que un revisor humano corrige, reduciendo el coste de anotación en proyectos de transcripción.
- Validación de pipelines de preprocesado: permite medir el impacto de técnicas como estiramiento de contraste o corrección de rotación sobre el CER.
- Docencia y experimentación: su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja para demostraciones de CTC y HTR en cursos de visión por computador.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1020 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0.3423 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 5,3 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en modelos como GTX 1050, RTX 3050 o superiores.
- Opciones de despliegue: inferencia directa con PyTorch a partir de los pesos safetensors; no se documenta soporte para vLLM, llama.cpp u Ollama (no aplicables a un CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f1k12p-seed44 | 5,3 M | no disponible | 0.1020 | MIT | Hugging Face |
| Checkpoint base exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros sistemas HTR para hebreo histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado sobre el corpus Pinkas; el rendimiento fuera de ese dominio o de esa caligrafía no está garantizado.
- El CER de 0.1020 se mide sobre solo 108 líneas de 3 páginas; la varianza estadística de la estimación es alta.
- Riesgo de errores de transcripción en caracteres ambiguos o poco representados en el conjunto de entrenamiento (solo 374 líneas reales).
- No se documentan sesgos; al ser un modelo de transcripción, el riesgo principal es la infidelidad al original más que sesgos semánticos.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0 y conviene verificar la atribución en productos derivados.
- No es un modelo generativo ni soporta instrucciones, tool calling ni conversación; no debe emplearse para tareas de lenguaje general.
- No se han publicado curvas de entrenamiento detalladas más allá de la referencia al *train log*; la reproducibilidad depende de los scripts de aumento de datos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f1k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Dataset Pinkas (Zenodo, 2019): https://zenodo.org/records/3235757 (Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0)

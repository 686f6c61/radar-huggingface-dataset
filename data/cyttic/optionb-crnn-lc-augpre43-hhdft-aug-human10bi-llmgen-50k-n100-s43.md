# cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s43

## Resumen

El modelo `optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s43`, publicado por el usuario `cyttic` en Hugging Face, es un reconocedor de líneas de texto manuscrito (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con salida CTC. Su arquitectura sigue el estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. El modelo se ha entrenado computacionalmente sobre el conjunto de datos HHD con la partición Option-B (`cyttic/hhd-optionb-split`), dentro de un estudio de curva de aprendizaje con solo 100 líneas de entrenamiento procedentes de 11 escritores.

El propósito de este checkpoint no es la producción en sí, sino la evaluación experimental del rendimiento del reconocimiento de escritura manual con datos de entrenamiento muy limitados, partiendo de un modelo preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43`). Con apenas 5,3 millones de parámetros, es un modelo ligero orientado a investigación, con resultados publicados de CER 0,1194 y WER 0,4785 sobre 955 líneas de test.

Su relevancia ahora reside en el interés por reconstrucción de documentos históricos y OCR manuscrito de bajo recurso, donde los modelos CRNN+CTC siguen siendo competitivos frente a enfoques basados en transformers multimodales por su bajo coste de inferencia y entrenamiento. La licencia MIT facilita su reutilización tanto en investigación como en desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN + CTC, estilo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN (*Convolutional Recurrent Neural Network*) con función de pérdida CTC para reconocimiento de texto manuscrito a nivel de línea. La parte convolucional consiste en cinco bloques de capas convolucionales, que actúan como extractor de características sobre la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia temporal antes de la decodificación CTC. Esta configuración es habitual en herramientas como PyLaia para HTR, y resulta especialmente adecuada para datos de entrenamiento escasos porque tiene una capacidad paramétrica muy moderada (5,3 M de parámetros).

El entrenamiento se ha realizado sobre la partición HHD Option-B (`cyttic/hhd-optionb-split`) en la ejecución `lc_wgsaug43_n100_s43`, con semilla 43. El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` y utiliza una curva de aprendizaje con solo 100 líneas de entrenamiento procedentes de 11 escritores (subconjuntos anidados de escritores con `SUBSET_SEED` 42). Se aplicó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor epoch fue el 31, evaluando contra el 20% de escritores fijos de dev, sin fase 2. La evaluación de test se realizó sobre 955 líneas en modo greedy y con entrada sometida a estirado de contraste (*contrast-stretched*).

## Capacidades

- Reconocimiento de líneas de texto manuscrito (HTR) a partir de imágenes, con salida de transcripción mediante CTC greedy decoding.
- Entrenamiento sobre datos de muy bajo recurso: 100 líneas y 11 escritores para el ajuste final.
- Aumento de datos activado durante el entrenamiento (pinkas augmentation), lo que aporta cierta robustez ante variaciones de escritura.
- Decodificación greedy doméstica (no se documenta beam search ni modelo de lenguaje).
- Capacidad multilingüe: no disponible.
- Soporte de tool calling, agentes, visión general, audio o modo de razonamiento: no es aplicable; es un modelo puramente de reconocimiento de texto manuscrito.

## Casos de uso

- Digitalización de manuscritos de archivo: el modelo puede transcribir líneas de imágenes históricas escaneadas gracias a su arquitectura CRNN entrenada específicamente en un split de HHD, siendo adecuado como línea base para valorar el impacto de pocos datos de etiquetado en proyectos de patrimonio documental.
- Prototipado en estudios de aprendizaje de bajo recurso: con 100 líneas de entrenamiento el modelo permite investigar cómo escala el CER/WER con curvas de aprendizaje antes de invertir en etiquetado masivo; es útil como referencia experimental reproducible.
- Ajuste fino (fine-tuning) sobre colecciones concretas de escritores: al ser un checkpoint de 5,3 M de parámetros, puede reentrenarse o adaptarse en una única GPU consumidora con pocos ejemplos, lo que resulta útil para colecciones privadas de pequeño tamaño.
- Detección de deterioro por cambio de escritor: combinado con un split basado en escritores (como el HHD Option-B), puede servir para medir la generalización a escritores no vistos en un 20% de dev/test, ayudando a calibrar expectativas de despliegue.
- Aplicación en pipelines de OCR ligero en CPU: al ser un modelo pequeño y con arquitectura CRNN, es candidato para integración en servicios de escaneo embebidos o servidores sin GPU, siempre que la precisión obtenida (CER 0,1194) cumpla los requisitos.
- Evaluación de técnicas de aumento de datos: al documentarse explícitamente el pipeline `exp42_pinkas/pinkas_augment.py`, el modelo sirve como referencia para comparar configuraciones de augmentation en tareas HTR con datos escasos.

## Benchmarks y rendimiento

Los únicos resultados aportados en la información disponible proceden de la model card, sobre 955 líneas de test con decodificación greedy y entrada con estirado de contraste:

| Conjunto | Métrica | Valor |
|---|---|---|
| Test (955 líneas, greedy, contrast-stretched) | CER | 0,1194 |
| Test (955 líneas, greedy, contrast-stretched) | WER | 0,4785 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas directas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,33 M de parámetros, el peso en precisión completa ocupa aproximadamente 21 MB adicionales al buffer de activaciones; no se dispone de una cifra exacta de VRAM recomendada en la información proporcionada.
- GPU recomendadas: no disponibles en la información. Un modelo de este tamaño es compatible con prácticamente cualquier GPU moderna e incluso con inferencia en CPU.
- Cabida en GPU de consumo: por tamaño (≈5,3 M de parámetros) cabe con holgura en cualquier GPU de consumo; no se documenta ningún requisito específico.
- Opciones de despliegue: no se menciona explícitamente vLLM, llama.cpp, Ollama ni TGI. Al ser un modo CRNN+CTC de PyLaia, lo esperable es cargarlo desde la librería de PyLaia/`torch` y exportar los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos alternativos. Como referencia de la misma categoría y arquitectura (CRNN estilо PyLaia con CTC), se podría citar el propio checkpoint preentrenado del que deriva, aunque la información disponible no incluye sus métricas finales.

| Modelo | Parámetros | Contexto | CER | WER | Licencia |
|---|---|---|---|---|---|
| Este modelo (n100, seed 43) | 5.329.926 | No aplica | 0,1194 | 0,4785 | MIT |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo se entrenó con solo 100 líneas de 11 escritores, por lo que su generalización a otras colecciones, escritores o formatos es muy limitada pese al preentrenamiento base; el WER de 0,4785 en test indica una precisión moderada a nivel de palabra.
- Métrica de evaluación restringida: los resultados publicados corresponden a decodificación greedy y entrada con estirado de contraste; el rendimiento con otras condiciones de preprocesado no está documentado.
- No hay información sobre sesgos; al ser un modelo de reconocimiento de texto, los sesgos relevantes procederían de la sobrerrepresentación de ciertos estilos caligráficos y escritores en HHD.
- No se documenta soporte multilingüe: no disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de transcripciones erróneas (sustituciones, omisiones) en imágenes degradadas o con caligrafía no vista.
- La licencia MIT permite uso comercial siempre que se conserve el aviso de licencia; no hay restricciones adicionales documentadas.
- No se indica pipeline oficial en Hugging Face (el campo aparece como "no disponible"), por lo que la carga debe hacerse por etiqueta de arquitectura o directamente con PyLaia.
- El checkpoint se ha publicado el mismo día de la creación de la ficha y no tiene descargas ni likes, por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre43-hhdft-aug-human10bi-llmgen-50k-n100-s43
- Split de referencia HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

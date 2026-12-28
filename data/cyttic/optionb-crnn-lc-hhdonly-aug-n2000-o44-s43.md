# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-o44-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una CRNN (red convolucional recurrente) con decodificación CTC para lecturas a nivel de línea, con una arquitectura de estilo PyLaia compuesta por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. El modelo tiene 5.329.926 parámetros y se distribuye en formato `safetensors` bajo licencia MIT.

El modelo se ha entrenado desde cero sobre una división concreta del conjunto de datos HHD llamada "Option-B" (referenciada como `cyttic/hhd-optionb-split`), dentro del experimento `lc_hhdonly_n2000_o44_s43` con semilla 43. Forma parte de un estudio de curvas de aprendizaje: se entrenó con solo 2000 líneas de entrenamiento procedentes de 173 escritores (subconjuntos anidados de escritores con `SUBSET_SEED` 44) y sin fase 2 de ajuste.

Su relevancia es metodológica más que de producto: cuantifica qué calidad se alcanza en lectura de líneas manuscritas con un presupuesto de datos reducido. En el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) obtiene un CER de 0,0813 y un WER de 0,3471. No es un modelo conversacional ni multilingüe: es un modelo específico de reconocimiento de líneas manuscritas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, opera línea a línea) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (acompañado de `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de tipo PyLaia: la imagen de una línea manuscrita pasa por 5 bloques convolucionales que extraen mapas de características a lo largo del eje horizontal, y la secuencia resultante se procesa con una BiLSTM de 3 capas bidireccional. La salida se decodifica con CTC, lo que permite alinear imagen y transcripción sin segmentación explícita de caracteres. El entrenamiento se realizó desde cero, sin pesos preentrenados.

Los datos de entrenamiento son 2000 líneas de 173 escritores del conjunto HHD Option-B, construidas como subconjuntos anidados de escritores con `SUBSET_SEED` 44. Se aplicó *data augmentation* en entrenamiento (implementado en `exp42_pinkas/pinkas_augment.py`), el mejor checkpoint se seleccionó en la época 47 sobre el 20 % fijo de escritores de desarrollo y no hubo fase 2. En inferencia se aplica un estiramiento de contraste de la imagen de entrada y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea: convierte la imagen de una línea en una transcripción de caracteres mediante CTC.
- Salida a nivel de carácter, con métricas de calidad reportadas en CER y WER.
- Funciona sobre entradas preprocesadas con contraste estirado (la pipeline de evaluación así lo indica).
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No se documenta soporte de *tool calling*, agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas (idiomas soportados: no disponible).
- No se documentan modos especiales (thinking, visión general, audio) más allá de la lectura de líneas manuscritas.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas aisladas de documentos escaneados, y el CER de 0,0813 sobre 955 líneas indica una calidad aprovechable como primera pasada con revisión humana posterior.
- Indexación y búsqueda de fondos documentales: aplicar la CRNN línea a línea sobre páginas segmentadas permite generar transcripciones para motores de búsqueda textual con coste computacional bajo (5,3 M de parámetros).
- Investigación en curvas de aprendizaje de HTR: el modelo es un punto de referencia reproducible (semilla 43, 2000 líneas, 173 escritores) para estudiar cuánto rinde un CRNN CTC con pocos datos.
- Generación de datos de anotación asistida: sus predicciones (`test_predictions.tsv`) y su WER de 0,3471 pueden servir para priorizar qué líneas requieren corrección humana en un flujo de etiquetado activo.
- Prototipos de lectura de manuscritos en el navegador o en dispositivos modestos: con 5,3 M de parámetros, el coste de inferencia por línea es mínimo y el modelo cabe en CPU.
- Comparación de arquitecturas y aumentación: sirve para aislar el efecto del *data augmentation* (activado en entrenamiento) frente a variantes sin aumentación en el mismo split.
- Validación de pipelines de preprocesado: permite comprobar el impacto del estiramiento de contraste en la entrada, ya que la métrica reportada depende explícitamente de ese preprocesado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Métrica | Valor |
|---|---|
| CER | 0,0813 |
| WER | 0,3471 |
| Checkpoint seleccionado | Época 47 (sobre 20 % fijo de escritores de desarrollo) |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5.329.926 parámetros y pesos en `safetensors`, el modelo es del orden de decenas de MB en precisión nativa, lo que permite ejecutarlo en CPU sin problemas.
- GPU recomendadas: no disponible. Cualquier GPU consumer o incluso CPU es suficiente por el tamaño del modelo.
- Cabe en GPU consumer: sí, con gran margen (el tamaño de repo reportado es 0,0 GB y el conteo de parámetros es de 5,3 M).
- Opciones de despliegue: no se documentan exportaciones a GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI. El archivo `model.safetensors` sugiere carga mediante `safetensors` en Python; el autor se refiere a estilo PyLaia, lo que apunta a un marco de HTR específico (no verificado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. A continuación se indica lo que se conoce:

| Modelo | Parámetros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s43 | 5.329.926 | no disponible | 0,0813 | MIT | Hugging Face, repo de 0 descargas |
| Alternativas CRNN/HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo reconoce líneas manuscritas del conjunto HHD Option-B; no es un modelo de propósito general.
- Entrenado con solo 2000 líneas y 173 escritores: el WER de 0,3471 refleja una calidad limitada para producción sin revisión humana.
- Dependencia del preprocesado: las métricas reportadas se obtuvieron con contraste estirado en la entrada; otros preprocesados pueden degradar el rendimiento.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe.
- Sin información de sesgos, alucinación ni evaluación fuera de dominio; el riesgo de errores de transcripción sistemáticos en escrituras no vistas es desconocido.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no hay garantías de idoneidad para un caso concreto.
- No se documentan cuantizaciones ni exportaciones a otros formatos; la integración en *runtimes* de producción requeriría trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes, y se creó el 2026-12-28: es un artefacto de experimento, no un modelo validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-o44-s43
- Dataset referenciado en la model card: https://huggingface.co/cyttic/hhd-optionb-split (referencia textual, no verificada)
- Archivo de aumentación citado: `exp42_pinkas/pinkas_augment.py` (ruta mencionada en la model card, sin URL)

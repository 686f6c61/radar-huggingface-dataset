# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s42

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s42` es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el autor `cyttic`. Se trata de un lector de líneas basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenado para transcribir líneas de texto manuscrito del corpus HHD bajo el denominado *Option-B split* (`cyttic/hhd-optionb-split`).

El modelo es un experimento de curva de aprendizaje (*learning curve*): se ha entrenado con solo 500 líneas de entrenamiento procedentes de 29 escritores, partiendo de un modelo preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`). El objetivo declarado es medir el rendimiento del sistema en un régimen de datos muy reducido, no ofrecer un modelo de producción generalista.

Con 5.329.926 parámetros, es un modelo muy compacto (del orden de 5 millones de parámetros), diseñado para ejecutarse en hardware modesto. Su relevancia es acotada: sirve como referencia experimental reproducible (semilla 42) para estudiar el efecto del tamaño del conjunto de entrenamiento en HTR con arquitecturas CRNN clásicas. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Salida | CTC (transcripción de secuencia de caracteres) |
| Corpus | HHD Option-B split (`cyttic/hhd-optionb-split`) |
| Datos de entrenamiento | 500 líneas de 29 escritores |
| Semilla | 42 |
| Mejor época | 53 (sobre 20 % de escritores de dev fijos) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica al estilo PyLaia: cinco bloques convolucionales que extraen características visuales de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida CTC que produce la transcripción sin necesidad de alineación explícita carácter a carácter. Esta familia de modelos es el estándar de facto en HTR de líneas para corpus históricos.

El entrenamiento parte del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre el split Option-B con la configuración `lc_wgsaug_n500_s42`. Se usan 500 líneas de entrenamiento de 29 escritores, seleccionadas mediante subconjuntos anidados de escritores (SUBSET_SEED 42), y se evalúa sobre un 20 % fijo de escritores de desarrollo. No hay fase 2 de entrenamiento. Se aplica aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). En test se usa decodificación greedy sobre entrada con estiramiento de contraste (*contrast-stretched*).

## Capacidades

- Reconocimiento de líneas de texto manuscrito (HTR) sobre imágenes de línea.
- Transcripción a nivel de carácter mediante decodificación CTC greedy.
- Modelo especializado en un único dominio (corpus HHD), no un modelo generativo de propósito general.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- Capacidades multilingües: no disponible.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá de la transcripción HTR.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: el modelo sirve como punto de referencia para medir cómo evoluciona el CER/WER al variar el número de líneas de entrenamiento (aquí, 500 líneas de 29 escritores), permitiendo comparar con configuraciones de más datos.
- Reproducción de experimentos: al fijar semilla 42 y un split concreto (`cyttic/hhd-optionb-split`), permite replicar resultados de forma controlada en estudios académicos de reconocimiento de escritura.
- Evaluación de aumentos de datos: dado que aplica `pinkas_augment.py` en entrenamiento, se puede usar para estudiar el impacto del aumento sobre corpus históricos con pocos datos.
- Prototipado de pipelines HTR ligeros: con ~5,3 M de parámetros, es adecuado para probar infraestructura de transcripción de líneas en entornos con recursos limitados antes de escalar a modelos mayores.
- Transcripción de colecciones manuscritas pequeñas del dominio HHD: puede aplicarse a líneas del mismo corpus y dominio para obtener transcripciones preliminares sujetas a revisión humana, dado su CER de 0,1030.
- Baseline en comparativas de arquitecturas: sirve como referencia CRNN frente a modelos transformer o híbridos en tareas de HTR con presupuesto de datos reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con estiramiento de contraste):

| Métrica | Valor |
|---|---|
| CER (test) | 0,1030 |
| WER (test) | 0,4293 |
| Líneas de test | 955 |
| Líneas de entrenamiento | 500 |
| Escritores de entrenamiento | 29 |
| Mejor época | 53 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPUs integradas y cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) sin problema.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un modelo CRNN con salida CTC y pesos safetensors, requeriría un runtime compatible con la arquitectura PyLaia-style (no es un modelo de la familia transformers estándar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, esta arquitectura CRNN CTC es la empleada habitualmente por herramientas de HTR como PyLaia o Transkribus, pero no se dispone de cifras verificables para establecer una comparación numérica.

| Modelo | Parámetros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 5.329.926 | no aplica | 0,1030 (test HHD) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 500 líneas de 29 escritores: la generalización a escritores y dominios no vistos es limitada; el WER de 0,4293 en test indica un rendimiento moderado a nivel de palabra.
- Especializado en el corpus HHD y en un split concreto; no es un modelo de HTR generalista.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni tareas fuera de la transcripción de líneas.
- Posibles sesgos derivados de la composición del corpus (escritores, estilo de escritura y época concretos); no se documentan análisis de sesgo.
- Riesgo de errores de transcripción (sustituciones, omisiones e inserciones de caracteres) inherente a la decodificación CTC greedy; se recomienda revisión humana en uso real.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se presenta como experimento de investigación.
- Idiomas soportados no documentados; no debe asumirse cobertura multilingüe.
- El repositorio no incluye pipeline declarado en Hugging Face, por lo que la integración requiere trabajo adicional de adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-s42
- Split del corpus: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k

# cyttic/exp44-crnn-mishneh-ft-unlab-f0

## Resumen

`cyttic/exp44-crnn-mishneh-ft-unlab-f0` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC. Lo desarrolla el usuario `cyttic` como parte del experimento `exp44`, que evaluaba un método de entrenamiento con páginas no etiquetadas (`unlabelled-pages method`). El modelo es un *finetune* del checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f0`, ejecutado con semilla 42 y partición 0 (`c_f0_ft_s42`).

El modelo está especializado en la lectura de manuscritos hebreos medievales, concretamente la transcripción del *Mishneh Torah* del manuscrito Or. 10037 de la British Library (siglo XV, escritura sefardí). Se entrenó con 154 líneas transcritas de dos páginas, un conjunto de datos extremadamente reducido. En el conjunto de desarrollo (2 páginas, 152 líneas) obtiene un CER de 0,0338 y un WER de 0,1558 en decodificación greedy.

Es relevante para la comunidad de humanidades digitales e investigación en HTR porque demuestra el uso de técnicas de entrenamiento débilmente supervisado o auto-supervisado sobre corpus manuscritos muy pequeños. Con 5,3 millones de parámetros, es un modelo pequeño pensado para un dominio muy concreto (hebreo manuscrito) y no para uso general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa imágenes de línea, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio específico: hebreo manuscrito sefardí) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estándar para HTR: un extractor de características convolucional procesa la imagen de la línea manuscrita, una capa recurrente modela la secuencia de características y una cabeza de clasificación emite probabilidades por carácter que se decodifican con CTC (Connectionist Temporal Classification). El objetivo CTC permite alinear secuencias de imagen y transcripción sin necesidad de segmentación a nivel de carácter. Con 5.329.926 parámetros, es un modelo del orden de 5 millones de parámetros.

El entrenamiento es un *finetune* desde `cyttic/exp44-crnn-mishneh-pre-unlab-f0` con semilla 42 y fold 0. Los datos de entrenamiento consisten en 154 líneas transcritas de 2 páginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardí). Las imágenes de línea y los conjuntos sintéticos no se publican. Las transcripciones provienen del HTR Winter School 2025 (grupo de hebreo, liderado por Bianca Plattner, licencia CC BY-SA 4.0) y las imágenes del proyecto "Ktiv" de la British Library y la National Library of Israel. El experimento `exp44` evalúa un método de páginas no etiquetadas; no se especifican detalles sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de línea en hebreo manuscrito sefardí medieval.
- Transcripción de línea completa a nivel de carácter mediante decodificación CTC.
- Especialización en el corpus *Mishneh Torah* (Or. 10037).
- Funciona sobre líneas de imagen pre-segmentadas; no se documenta segmentación de página.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión general, tool calling, agentes ni multilingüismo fuera del dominio hebreo manuscrito.

## Casos de uso

- Transcripción de líneas del manuscrito *Mishneh Torah* Or. 10037: el modelo está entrenado específicamente sobre este corpus y puede transcribir líneas del mismo con un CER de 0,0338 en el conjunto de desarrollo.
- Investigación en HTR con datos escasos: sirve como caso de estudio reproducible (semilla y fold documentados) para evaluar el método de páginas no etiquetadas (`exp44`) frente a un baseline pre-entrenado.
- Asistencia a proyectos de humanidades digitales: puede acelerar la transcripción preliminar de páginas del manuscrito que un paleógrafo revisa después, reduciendo el trabajo manual inicial.
- Comparación de modelos HTR en hebreo medieval: como checkpoint especializado y ligero (5,3 M de parámetros), permite medir el impacto del finetune con pocas líneas etiquetadas.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en CPU o GPU consumer sin requisitos de VRAM elevados.
- Generación de transcripciones preliminares para indexación y búsqueda en repositorios de manuscritos, con revisión humana posterior dada la tasa de error.

## Benchmarks y rendimiento

Los únicos datos proporcionados corresponden al conjunto de desarrollo del propio experimento (2 páginas, 152 líneas, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (conjunto de desarrollo) | 0,0338 |
| WER (conjunto de desarrollo) | 0,1558 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares (no hay MMLU, HumanEval, GSM8K ni métricas estándar, al no ser un modelo de lenguaje generativo).

## Requisitos de hardware

- Con 5,3 millones de parámetros, la inferencia es muy ligera; no se dispone de cifras de VRAM publicadas, pero el modelo cabe holgadamente en memoria de una GPU consumer básica o en CPU.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo series GTX/RTX), si bien no se especifican requisitos concretos.
- Opciones de despliegue: formato safetensors en el Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CRNN CTC). El despliegue requeriría el código CRNN/CTC del autor, no publicado en el Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Comparten categoría los modelos HTR específicos como los de la familia Kraken o Transkribus, pero no hay datos de ellos en la información suministrada, por lo que la comparación no está disponible.

## Limitaciones y advertencias

- Dominio extremadamente restringido: entrenado con solo 154 líneas de 2 páginas del manuscrito Or. 10037; su rendimiento fuera de este manuscrito, época o tradición escritural no está documentado.
- El CER de 0,0338 y el WER de 0,1558 se midieron sobre el conjunto de desarrollo, no sobre un conjunto de test independiente, lo que puede sobreestimar el rendimiento real.
- No se publican las imágenes de línea ni los conjuntos sintéticos, lo que impide reproducir el entrenamiento o la evaluación.
- Riesgo de alucinación: los modelos CTC pueden emitir transcripciones plausibles pero incorrectas, especialmente con grafías inusuales o abreviaturas del hebreo medieval.
- Licencia MIT para los pesos, pero las transcripciones de origen son CC BY-SA 4.0 y las imágenes pertenecen a la British Library / National Library of Israel; conviene revisar las condiciones de reutilización de las imágenes y los datos derivados.
- El repositorio tiene 0,0 GB y no se documenta pipeline ni archivo de configuración de inferencia, por lo que el uso en producción exigiría reconstruir el entorno de ejecución.
- No se especifican los idiomas soportados más allá de que el manuscrito está en hebreo; no hay evaluación multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f0
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f0
- Transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto "Ktiv" (imágenes): https://www.nli.org.il/en/manuscripts (British Library / National Library of Israel)

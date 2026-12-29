# cyttic/exp44-crnn-mishneh-ft-selftrain-f0

## Resumen

exp44-crnn-mishneh-ft-selftrain-f0 es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario `cyttic` y publicado bajo licencia MIT en Hugging Face. El modelo está especializado en la lectura de líneas de un manuscrito hebreo, concretamente el *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardí), y forma parte de una serie de experimentos (`exp44`) sobre un método de autoentrenamiento con páginas no etiquetadas.

El modelo se obtiene por fine-tuning del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f0` con semilla 42 y fold 0. Los datos de entrenamiento combinan 154 líneas transcritas de dos páginas anotadas manualmente y 269 líneas de otras páginas cuyas etiquetas fueron generadas por el modelo entrenado con esas dos páginas (pseudoetiquetado), lo que corresponde al planteamiento de *self-training*. Sobre las dos páginas de desarrollo (152 líneas), el autor reporta un CER de 0,0340 y un WER de 0,1567 con decodificación greedy.

El interés del modelo es metodológico: muestra hasta qué punto el autoentrenamiento con etiquetas sintéticas puede mejorar un lector CRNN-CTC aplicado a un registro histórico de baja disponibilidad de transcripciones humanas. No obstante, el repositorio no publica las imágenes de líneas ni los conjuntos sintéticos, y los metadatos indican 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que su reproducibilidad externa es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito); no se especifican otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, un esquema clásico para reconocimiento de líneas de texto manuscrito: la parte convolucional extrae características de la imagen de la línea, la parte recurrente modela la secuencia y la cabeza CTC emite las predicciones a nivel de carácter o token. No hay información publicada en la model card sobre número de capas convolucionales, tipo de capa recurrente (LSTM/GRU), dimensión oculta ni mecanismo de atención.

El entrenamiento parte del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f0` y emplea 423 líneas en total: 154 líneas transcritas de dos páginas del *Mishneh Torah* (Or. 10037) y 269 líneas de otras páginas cuya etiqueta proviene del modelo entrenado con esas dos páginas. La configuración corresponde a la ejecución `b_f0_ft_s42` del experimento `exp44`, con semilla 42 y fold 0. El autor reporta sobre las dos páginas de desarrollo (152 líneas) un CER de 0,0340 y un WER de 0,1567 usando decodificación greedy. Las transcripciones originales provienen del HTR Winter School 2025 (grupo de hebreo coordinado por Bianca Plattner) bajo licencia CC BY-SA 4.0.

## Capacidades

- Reconocimiento óptico de escritura hebrea manuscrita de estilo sefardí en imágenes de líneas.
- Transcripción secuencia a secuencia mediante decodificación CTC con estrategia greedy.
- Aprendizaje con datos parcialmente pseudoetiquetados (self-training) sobre manuscritos sin transcripción humana.
- Especialización documental en el *Mishneh Torah* del manuscrito Or. 10037 (siglo XV).
- No se documentan capacidades de generación de texto natural, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo distinto del hebreo.
- No se documenta soporte de decodificación por haz, diccionario léxico ni corrección posterior.

## Casos de uso

- Digitalización asistida de manuscritos hebreos medievales: el modelo se aplicaría línea a línea sobre recortes de página del Or. 10037 para obtener transcripciones preliminares con CER del 3,4 %, reduciendo el trabajo de revisión humana.
- Investigación en HTR con datos escasos: sirve como línea base para evaluar cuánto mejora un CRNN-CTC cuando se añaden pseudoetiquetas generadas por el propio modelo (269 líneas extra frente a 154 transcritas).
- Reconstrucción de corpus en proyectos con presupuesto limitado de anotación: permite transcribir páginas no etiquetadas y filtrar después las líneas más fiables para ampliar el conjunto de entrenamiento en iteraciones sucesivas.
- Validación de pipelines de HTR: con el CER y el WER reportados, es un candidato para pruebas de integración en infraestructuras de transcripción documental antes de escalar a modelos mayores.
- Estudios filológicos comparativos: la transcripción automática de un código halájico sefardí facilita la búsqueda de términos y la comparación entre ediciones manuscritas.
- Docencia y formación en humanidades digitales: el modelo ejemplifica de forma compacta (5,3 millones de parámetros) el flujo CRNN-CTC aplicado a escritura histórica, con un coste computacional bajo para laboratorios con GPU modesta.
- Detección de errores de transcripción en proyectos colaborativos: el desajuste entre la salida automática y la transcripción humana señala líneas que merecen revisión prioritaria.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| 2 paginas de desarrollo (152 lineas), decodificacion greedy | CER | 0,0340 |
| 2 paginas de desarrollo (152 lineas), decodificacion greedy | WER | 0,1567 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- Al tratarse de un CRNN con 5,3 millones de parámetros, la inferencia es muy ligera: el peso en precisión de 32 bits ronda los 21 MB, y en 16 bits, unos 11 MB.
- VRAM estimada: menos de 1 GB para procesar una línea de imagen en el rango de tamaños habituales, aunque la cifra exacta no está publicada.
- GPU recomendadas: tarjetas consumer de gama básica (por ejemplo GTX 1060 o superiores) son suficientes; también puede ejecutarse en CPU con latencias aceptables para uso por lotes.
- No se publican estimaciones de latencia ni de throughput.
- Formatos de despliegue: los metadatos del Hub indican únicamente `safetensors`; no se ofrece versión GGUF, ONNX ni integración declarada con vLLM, llama.cpp, Ollama o TGI, al no ser modelos de lenguaje los que estas herramientas suelen desplegar.
- El tamaño del repositorio indicado por el Hub es de 0,0 GB, coherente con un checkpoint de muy pocos parámetros; conviene comprobar que los pesos están realmente presentes al descargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-selftrain-f0 | 5,3 M | no disponible | CER 0,0340 / WER 0,1567 sobre 2 paginas | MIT | Hugging Face, 0 descargas |
| cyttic/exp44-crnn-mishneh-pre-k2-f0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos HTR de hebreo (comparables) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de modelos directamente comparables en la información proporcionada; el único pariente identificado es el checkpoint base del que deriva este fine-tuning.

## Limitaciones y advertencias

- Rendimiento medido sobre una muestra muy reducida: dos páginas y 152 líneas de un único manuscrito; no hay evaluación en una partición de test independiente.
- La evaluación usa decodificación greedy; no se documenta si la decodificación por haz o con modelo de lenguaje mejora los resultados.
- El autoentrenamiento puede amplificar sesgos y errores sistemáticos del modelo base al emplear sus propias predicciones como etiquetas de entrenamiento.
- Riesgo alto de dominio cerrado: el modelo está afinado para un manuscrito concreto en escritura sefardí; no hay evidencia de generalización a otros manuscritos, tipos de letra o idiomas.
- Las imágenes de líneas y los conjuntos sintéticos no están publicados, por lo que no es posible reproducir las métricas ni reintentar el entrenamiento desde este repositorio.
- Los datos de transcripción originales están bajo CC BY-SA 4.0, mientras que el checkpoint se publica bajo MIT; conviene revisar las obligaciones de atribución y compartición derivadas del uso de las transcripciones.
- La licencia MIT permite uso comercial, pero no hay garantías de precisión para aplicaciones de producción sin una fase de validación sobre el corpus propio.
- Idiomas soportados no declarados oficialmente en los metadatos del Hub; solo la model card menciona el hebreo del manuscrito.
- Repositorio recién creado (29 de diciembre de 2026) con 0 descargas y 0 likes: sin evidencia de uso comunitario ni mantenimiento.
- No se documentan sesgos culturales o históricos del modelo ni evaluaciones de robustez frente a ruido, manchas o deterioro del soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f0
- Checkpoint base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imágenes del manuscrito (proyecto Ktiv, British Library / National Library of Israel): no disponible como URL directa en la información proporcionada.

# cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s43` es un modelo CRNN (red convolucional recurrente) para lectura de líneas de texto manuscrito (line reader) mediante CTC, publicado por el usuario cyttic en Hugging Face. No es un modelo de lenguaje generativo, sino un reconocedor de escritura manuscrita a nivel de línea entrenado desde cero con un pipeline de estilo PyLaia y exportado en formato safetensors.

El modelo pertenece a una curva de aprendizaje del experimento `lc_hhdonly_n500_o44_s43`, orientado a medir el rendimiento con solo 500 líneas de entrenamiento procedentes de 50 escritores del dataset HHD (split Option-B, `cyttic/hhd-optionb-split`). La arquitectura combina 5 bloques convolucionales con una BiLSTM de 3 capas y decodificación CTC voraz. Su interés radica en servir como punto de referencia de bajo número de muestras y en validar el pipeline de aumento de datos (`exp42_pinkas/pinkas_augment.py`).

El modelo ocupa 5,33 M de parámetros, se distribuye con licencia MIT y reporta en su split de test (955 líneas) un CER de 0,1172 y un WER de 0,4750. Es un artefacto de investigación, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + BiLSTM de 3 capas + cabeza CTC (estilo PyLaia) |
| Parametros totales | 5.329.926 (aprox. 5,33 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no de contexto secuencial) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio) |
| Idiomas soportados | no disponible (tarea de reconocimiento de escritura manuscrita, sin especificar idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un CRNN de 5 bloques convolucionales seguido de una BiLSTM de 3 capas y una cabeza de decodificación CTC, con convenciones de la librería PyLaia. Es decir, procesa una imagen de línea manuscrita, extrae secuencias de características con convoluciones y las modela bidireccionalmente con la LSTM, usando CTC para alinear el texto de salida sin necesidad de segmentación por carácter. No hay innovaciones descritas fuera de ese esquema estándar; el autor cita explícitamente el estilo PyLaia.

El entrenamiento se realizó desde cero (`from scratch`) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en el run `lc_hhdonly_n500_o44_s43` con semilla 43. La curva de aprendizaje utilizó 500 líneas de entrenamiento de 50 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 44`). Se activó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor checkpoint fue la época 81 sobre el 20 % fijo de escritores de desarrollo, sin fase 2. No se menciona el uso de RLHF, DPO ni datos adicionales de texto sintético.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) mediante CTC.
- Decodificación voraz (greedy) de la secuencia de caracteres.
- Entrada procesada con estiramiento de contraste (`contrast-stretched input`), según la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es multilingüe en el sentido habitual de los LLM: la model card no indica idioma ni vocabulario; el entrenamiento se realizó sobre el split HHD Option-B de un conjunto de escritores.
- No tiene modo thinking, visión de imágenes naturales, audio ni generación libre de texto; su "visión" es específicamente lectura de imágenes de línea manuscrita.

## Casos de uso

- Transcripción de formularios manuscritos escaneados: el modelo está entrenado para líneas de texto con CTC y salida greedy, así que puede canalizar cada línea recortada de un formulario como entrada y obtener una transcripción con errores de carácter en torno al 11,7 % CER en test.
- Digitalización de archivos históricos con anotaciones lineales: sirve como baseline para comparar pipelines de reconocimiento de escritura manuscrita con solo 500 líneas de entrenamiento, lo que es habitual en archivos con recursos de etiquetado muy limitados.
- Evaluación de pipelines de aumento de datos: al ser una ejecución con augmentación activa (`exp42_pinkas/pinkas_augment.py`) y semilla fija 43, permite reproducir comparativas entre configuraciones de entrenamiento.
- Investigación en curvas de aprendizaje para HTR: el run forma parte de un experimento `lc_hhdonly_n500_o44_s43` con subconjuntos anidados de escritores, útil para estudiar el efecto del número de escritores frente al número de líneas.
- Validación de split de escritores: al entrenar con 50 escritores y evaluar con un 20 % fijo de escritores de desarrollo (955 líneas de test), sirve para medir generalización a escritores no vistos.
- Integración en prototipos de OCR manuscrito: al ser un safetensors de 5,33 M de parámetros con licencia MIT, puede desplegarse en CPU o GPU pequeña para pruebas de concepto de transcripción línea a línea.
- Benchmark de referencia para técnicas de adaptación de dominio: un modelo de 5,33 M parámetros con CER 0,1172 y WER 0,4750 en test puede usarse como base para aplicar ajuste fino o sustitución del backbone en pipelines PyLaia.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles en la model card son los del test (955 líneas, decodificación greedy, entrada con estiramiento de contraste):

| Metrica | Valor |
|---|---|
| CER (test) | 0,1172 |
| WER (test) | 0,4750 |
| Lineas de test | 955 |
| Mejor epoca | 81 (sobre 20 % fijo de escritores de dev) |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamaño de 5,33 M de parámetros, el peso del modelo es del orden de decenas de MB en precisión completa, pero el requisito real depende de la resolución de las imágenes de línea procesadas, no documentado.
- GPU recomendadas: no disponible; el modelo no especifica GPU de entrenamiento ni inferencia.
- Cabe en GPU consumer y en CPU: probablemente sí por el reducido tamaño de parámetros, aunque no se ha publicado una medición de VRAM ni de latencia.
- Opciones de despliegue: no disponible; el repo solo incluye safetensors y artefactos de evaluación. Al seguir convenciones PyLaia, sería esperable un cargador compatible con esa librería, pero no se detalla en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada: la model card no cita alternativas ni resultados de otros sistemas, y el repositorio no incluye comparativas. No disponible.

## Limitaciones y advertencias

- Riesgo de error de reconocimiento alto: el WER de 0,4750 sobre 955 líneas de test indica que cerca de la mitad de las palabras presentan al menos un carácter erróneo en esta configuración de entrenamiento con solo 500 líneas.
- Entrenamiento con datos muy limitados (500 líneas de 50 escritores): la generalización a escritores, estilos y dominios no vistos fuera del split HHD Option-B no está validada.
- Sesgo de dominio: el modelo se entrenó exclusivamente sobre el split `cyttic/hhd-optionb-split`; el rendimiento en otras colecciones, manuscritos modernos o alfabetos distintos no está documentado.
- No se especifican idioma, vocabulario de salida ni conjunto de caracteres; no se debe asumir soporte para un idioma concreto.
- El pipeline exacto de inferencia (normalización, estiramiento de contraste, preprocesado de imagen) se describe de forma resumida en la model card; reproducir el CER de 0,1172 depende de aplicar ese mismo preprocesado.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantía ni soporte del autor; el artefacto tiene 0 descargas y 0 likes, sin señales de mantenimiento.
- Artefacto de investigación con fecha de creación 2026-12-27 y actualización del mismo día: no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-o44-s43
- Split de datos citado en la model card: `cyttic/hhd-optionb-split` (referencia textual; no se ha verificado el enlace en la información disponible)
- Script de aumento de datos citado en la model card: `exp42_pinkas/pinkas_augment.py` (referencia textual, no se ha verificado el enlace)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

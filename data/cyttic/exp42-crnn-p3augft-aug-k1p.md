# cyttic/exp42-crnn-p3augft-aug-k1p

## Resumen

exp42-crnn-p3augft-aug-k1p es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el autor cyttic dentro de su serie experimental "exp42". Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, especializado en transcribir texto manuscrito hebreo del corpus Pinkas, un conjunto de registros históricos comunitarios judíos datado en el siglo XVIII.

El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, entrenado con semilla 42 sobre 12 líneas reales del Pinkas pertenecientes a una única página de adaptación. Incorpora aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Con 5.329.926 parámetros, es un modelo muy compacto orientado a una tarea vertical y acotada, no a propósito general.

Su relevancia es limitada: se trata de un artefacto de investigación con cero descargas y cero interacciones en Hugging Face, publicado bajo licencia MIT. Su interés principal radica en servir como ejemplo de adaptación de bajo coste de un modelo HTR a un dominio documental específico mediante *fine-tuning* con pocas muestras y aumento de datos. Los resultados en el conjunto de desarrollo son modestos (CER 0,4283, WER 0,9296), lo que refleja la dificultad extrema de la escritura manuscrita histórica hebrea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: hebreo manuscrito historico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila de capas convolucionales extrae características visuales de la imagen de la línea de texto, una o varias capas recurrentes modelan la secuencia y una capa de salida con CTC permite alinear secuencia de imagen y secuencia de caracteres sin segmentación explícita. El modelo es un ajuste fino del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, con semilla 42.

El entrenamiento de ajuste se realizó sobre 12 líneas reales del Pinkas provenientes de una sola página de adaptación, con aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`). Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se dispone de información sobre el número total de tokens, la composición completa del dataset ni sobre el uso de RLHF o DPO, que no resultan aplicables a una tarea de transcripción supervisada carácter a carácter. El repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento (`train log`).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de texto hebreo histórico.
- Transcripción a nivel de carácter mediante decodificación CTC (greedy en la evaluación reportada).
- Adaptación a un dominio documental concreto (registros del Pinkas) mediante ajuste fino con pocas muestras.
- Aumento de datos en entrenamiento para mejorar la robustez frente a variaciones de escritura.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general ni audio.
- No dispone de soporte de *tool calling*, *function calling* ni comportamiento agéntico.
- Capacidades multilingües: no disponibles; el modelo está orientado a hebreo manuscrito del corpus Pinkas.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo puede transcribir líneas manuscritas de registros comunitarios (Pinkas) para proyectos de preservación documental, aprovechando su especialización en ese dominio concreto.
- Investigación en HTR histórica: sirve como punto de partida reproducible (semilla fija, scripts de aumento incluidos) para experimentar con adaptación de bajo coste a nuevos manuscritos.
- Anotación asistida de corpus: las transcripciones pueden usarse como propuesta inicial que un paleógrafo revisa y corrige, reduciendo el esfuerzo manual frente a la transcripción desde cero.
- Búsqueda sobre fondos documentales: al convertir imágenes en texto, permite indexar y buscar términos dentro de colecciones de manuscritos digitalizados.
- Docencia y formación en humanidades digitales: ejemplo práctico y ligero de pipeline CRNN+CTC aplicado a escritura histórica.
- Evaluación de técnicas de aumento de datos: el repositorio incluye el script de aumento y los resultados de desarrollo, lo que permite medir el impacto del *data augmentation* en un caso real.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4283 |
| WER (Word Error Rate) | 0,9296 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso en CPU para inferencia por lotes pequeños).
- GPU recomendadas: cualquier GPU moderna; una RTX 3060 o superior es más que suficiente. Para entrenamiento o ajuste fino, una RTX 4090 o A100 acelera el proceso pero no es imprescindible.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en sistemas integrados.
- Opciones de despliegue: no se especifican en la información disponible; al ser un CRNN con pesos safetensors, requeriría un *runtime* compatible con la arquitectura (PyTorch u otro framework que cargue safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los modelos HTR genéricos (por ejemplo, los basados en TrOCR o en arquitecturas CRNN entrenadas sobre IAM o RIMES) operan sobre escritura latina moderna y no cubren hebreo histórico; la comparación directa con este modelo requeriría datos que no se han publicado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k1p | 5,3 M | no disponible | CER 0,4283 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,4283 y WER de 0,9296 en desarrollo indican que aproximadamente el 43 % de los caracteres y el 93 % de las palabras presentan errores; no es apto para transcripción automática sin revisión humana.
- Entrenado con solo 12 líneas reales de una única página: riesgo alto de sobreajuste y escasa generalización a otras manos, páginas o colecciones.
- Dominio muy restringido: hebreo manuscrito histórico del corpus Pinkas; no se garantiza su funcionamiento en otros idiomas, scripts o tipos de documento.
- Sesgos conocidos: no documentados explícitamente; al derivarse de un corpus histórico concreto, puede heredar sesgos de estilo y vocabulario de ese fondo.
- Riesgo de alucinación: en HTR el equivalente son errores de sustitución, omisión e inserción de caracteres, especialmente probables en zonas de bajo contraste o escritura degradada.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- Para producción: requiere validación en el dominio objetivo y un flujo de revisión humana; no se recomienda su uso autónomo en digitalización masiva.
- Sin información sobre cuantización ni sobre formatos de despliegue optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3475382 (referencia citada en la model card; URL exacta no verificada)
- Repositorio del autor en Hugging Face: https://huggingface.co/cyttic

# erhanfirat/ayesoft-aligner-tr

## Resumen

`erhanfirat/ayesoft-aligner-tr` es una conversión a ONNX cuantizada a int8 del modelo `mpoyraz/wav2vec2-xls-r-300m-cv7-turkish`, un wav2vec2 XLS-R de 300 millones de parámetros ajustado para reconocimiento de voz en turco. El modelo resultante está diseñado específicamente para alineamiento forzado (forced alignment) de texto turco conocido sobre audio de narración, produciendo marcas de tiempo a nivel de palabra, no para reconocimiento de voz general.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (0,4 GB en el repositorio, pesos int8) para pipelines de subtitulado, sincronización de transcripciones y anotación de corpus de audio en turco, con una licencia permisiva CC BY 4.0 y un formato de despliegue estándar (ONNX Runtime). El modelo base fue entrenado sobre Common Voice 7.0 y MediaSpeech en turco, y la conversión preserva vocabulario y preprocesado originales sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 XLS-R (transformer convolucional + encoder de atención) |
| Parametros totales | 300 millones (modelo base `wav2vec2-xls-r-300m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio en ventanas; salida en frames de 20 ms) |
| Tipos de cuantizacion | int8 dinámica (QInt8, per-channel, solo MatMul) sobre ONNX |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17), archivo `model.int8.onnx` |
| Libreria | onnx |
| Tamano del repo | 0,4 GB |
| Modelo base | `mpoyraz/wav2vec2-xls-r-300m-cv7-turkish` (revisión `708639f50559d7970f462e13ec64d3f059ca89f6`) |
| Entrada | `input_values` (audio 16 kHz mono, media cero y varianza unitaria) |
| Salida | `logits` (frames de 20 ms, 38 clases, blank = 0) |

## Arquitectura y entrenamiento

El modelo deriva de `facebook/wav2vec2-xls-r-300m`, un encoder self-supervised de 300 millones de parámetros preentrenado sobre audio multilingüe, y fue ajustado por Muhammet Poyraz sobre Common Voice 7.0 y MediaSpeech en turco con un cabezal CTC de 38 clases (letras turcas, apóstrofo y delimitador de palabra `|`). La conversión realizada por `erhanfirat` exporta el modelo a ONNX (opset 17) y aplica cuantización dinámica int8 con ONNX Runtime, sin reentrenamiento ni cambios en vocabulario o preprocesado.

Las comprobaciones reportadas por el autor indican que la diferencia máxima absoluta en log-probabilidades entre el ONNX fp32 y el modelo PyTorch original es de `5e-05`, y que la concordancia de argmax por frame entre int8 y fp32 es `1.0` en una entrada de prueba. No se detalla el número de tokens de audio utilizados en el ajuste del modelo base ni si hubo etapas de RLHF o DPO (en un modelo CTC de ASR no serían de aplicación habituales).

## Capacidades

- Alineamiento forzado de texto turco conocido sobre audio de narración, generando marcas de tiempo a nivel de palabra.
- Reconocimiento de voz CTC en turco (capacidad heredada del modelo base, aunque el autor advierte que no debe usarse como ASR general).
- Procesamiento de audio a 16 kHz mono con normalización media cero y varianza unitaria.
- Salida en frames de 20 ms con 38 clases y blank = 0.
- Ejecución en ONNX Runtime con pesos int8, apta para CPU y dispositivos con recursos limitados.
- No dispone de tool calling, modo de razonamiento, capacidades de visión ni soporte multilingüe más allá del turco.

## Casos de uso

- Subtitulado y sincronización de transcripciones: dado un texto turco ya transcrito y su audio, el modelo produce marcas de tiempo por palabra para generar subtítulos SRT/VTT alineados con precisión.
- Anotación de corpus de audio: en proyectos de investigación con grabaciones turcas y transcripciones previas, permite segmentar automáticamente el audio por palabra para construir datasets etiquetados.
- Verificación de calidad de transcripciones: comparando la alineación forzada con la duración esperada de cada palabra se detectan omisiones o inserciones en transcripciones manuales.
- Sincronización de audiolibros y narraciones: alinea el texto de un libro con la locución para crear versiones "read-along" o karaoke de texto.
- Pipelines de búsqueda sobre audio: al disponer de marcas de tiempo por palabra, se puede indexar y recuperar fragmentos concretos de una grabación a partir de consultas textuales.
- Evaluación de modelos ASR en turco: el alineador sirve como referencia para medir errores de temporización de otros sistemas de reconocimiento en el mismo idioma.
- Despliegue en entornos con recursos limitados: al ser un ONNX int8 de 0,4 GB, puede ejecutarse en CPU en servicios de procesamiento por lotes sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta comprobaciones de fidelidad de la conversión: diferencia máxima absoluta de `5e-05` entre ONNX fp32 y PyTorch en log-probabilidades, y concordancia de argmax por frame de `1.0` entre int8 y fp32 en una entrada de prueba. No hay métricas de WER, precisión de alineamiento ni latencia publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB en disco con pesos int8, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; al ser un modelo de 300 M de parámetros en ONNX int8, es viable en GPU consumer (RTX 3060, RTX 4090) y en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque el autor no lo confirma.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `erhanfirat/ayesoft-aligner-tr` | 300 M | audio 16 kHz, frames de 20 ms | CC BY 4.0 | ONNX int8 | Alineamiento forzado en turco |
| `mpoyraz/wav2vec2-xls-r-300m-cv7-turkish` | 300 M | audio 16 kHz | no disponible en la informacion | PyTorch | Modelo base, ASR CTC en turco |
| `facebook/wav2vec2-xls-r-300m` | 300 M | audio 16 kHz | no disponible en la informacion | PyTorch | Preentrenamiento multilingüe, sin ajuste turco |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que el modelo no debe usarse como reconocedor de voz general, sino para alineamiento forzado de texto conocido.
- No se ofrece ninguna garantía de precisión; el autor indica que no se hace "accuracy guarantee".
- La conversión no está respaldada por los autores originales, Meta ni Mozilla.
- Solo soporta turco; no hay capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Common Voice y MediaSpeech, hereda los sesgos de esos corpus.
- Riesgo de alucinación: relevante si se usa como ASR libre en lugar de alineador; en alineamiento forzado el riesgo se limita a errores de temporización.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución obligatoria a Muhammet Poyraz y al modelo base.
- Caveat de producción: la cuantización int8 puede degradar ligeramente la precisión en entradas fuera de distribución, aunque la concordancia de argmax reportada en la prueba es 1.0.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/erhanfirat/ayesoft-aligner-tr
- Modelo base: https://huggingface.co/mpoyraz/wav2vec2-xls-r-300m-cv7-turkish
- Modelo preentrenado original: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

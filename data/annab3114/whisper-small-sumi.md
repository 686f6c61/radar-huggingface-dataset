# Annab3114/whisper-small-sumi

## Resumen

Annab3114/whisper-small-sumi es un modelo de reconocimiento automatico del habla (ASR) derivado de la familia Whisper de OpenAI, en su variante "small", publicado por el usuario Annab3114 en Hugging Face. El identificador "sumi" sugiere un ajuste fino (fine-tuning) sobre el checkpoint base whisper-small, aunque la model card no documenta el corpus ni el procedimiento de entrenamiento empleado. El repositorio incluye pesos en formato safetensors y registros de TensorBoard, lo que indica que se ha realizado un proceso de entrenamiento o ajuste con seguimiento de metricas.

El modelo cuenta con 241.734.912 parametros, coherente con la arquitectura encoder-decoder transformer de Whisper small (aproximadamente 244 millones de parametros en la version original). El tamano del repositorio (7,7 GB) es notablemente superior al de los pesos safetensors, lo que sugiere la presencia de checkpoints intermedios o artefactos de entrenamiento adicionales. Con 41 descargas y 0 likes, se trata de un modelo de nicho, probablemente experimental o de investigacion, sin documentacion publica sobre licencia, idiomas soportados ni resultados de evaluacion.

Su relevancia es limitada fuera de su contexto especifico de uso: no hay evidencia publicada de que supere al whisper-small original en tareas generales de transcripcion, y la ausencia de model card detallada impide evaluar su calidad de forma rigurosa. Se recomienda precaucion antes de emplearlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small base: 30 segundos de audio por ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI en su variante small: un encoder transformer que procesa representaciones log-Mel del audio y un decoder autorregresivo que genera tokens de texto, con 12 capas en encoder y decoder, dimensión de modelo de 768 y 12 cabezas de atencion. El checkpoint base de Whisper small fue entrenado por OpenAI con 680.000 horas de audio etiquetado de forma debil, y esta variante "sumi" parece ser un ajuste fino posterior, a juzgar por los registros de TensorBoard y el identificador del repositorio.

No se dispone de informacion sobre el corpus de ajuste, el numero de pasos, la funcion de perdida, la posible aplicacion de tecnicas como RLHF o DPO, ni sobre innovaciones tecnicas especificas. La etiqueta "sumi" no viene acompanada de explicacion en los metadatos disponibles. Tampoco se documenta si se ha modificado la tokenizacion o el vocabulario multilingue del modelo original.

## Capacidades

- Transcripcion de voz a texto (ASR) en la medida en que lo permita el ajuste realizado sobre whisper-small.
- Traduccion de audio a texto en ingles, heredada potencialmente del checkpoint base de Whisper (no confirmado para esta variante).
- Deteccion de idioma y transcripcion multilingue, si el ajuste no ha degradado estas capacidades del modelo original (no verificable con la informacion disponible).
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana, con encadenamiento para audio mas largo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos especiales como thinking mode.
- No se documentan capacidades de vision ni de audio mas alla de la transcripcion estandar de Whisper.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir grabaciones de hasta 30 segundos por segmento en texto, encadenando ventanas para reuniones completas, siempre que el ajuste "sumi" no haya degradado la calidad del whisper-small original.
- Subtitulado automatico de videos: generacion de subtitulos en formato SRT o VTT a partir de la pista de audio, aprovechando la salida con marcas temporales que Whisper produce de forma nativa.
- Prototipado de asistentes de voz: integracion como modulo ASR en pipelines de voz a texto para experimentacion academica o pruebas de concepto, dado el bajo numero de descargas y la falta de documentacion.
- Investigacion sobre ajuste fino de ASR: el repositorio incluye registros de TensorBoard, lo que lo hace util como referencia para estudiar curvas de entrenamiento en tareas de fine-tuning de Whisper.
- Transcripcion de audio en un dominio especifico: si el ajuste "sumi" se realizo sobre un corpus concreto (por ejemplo, un idioma o acento particular), el modelo podria rendir mejor que el base en ese dominio, aunque esto no esta documentado.
- Evaluacion comparativa de checkpoints: uso como punto de comparacion frente a whisper-small original en experimentos de investigacion sobre degradacion o mejora tras fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER (word error rate), MMLU, ni de ninguna otra metrica en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos (241,7 M de parametros x 4 bytes), mas overhead de activaciones y buffers de audio; en la practica, entre 1,5 y 2,5 GB.
- VRAM estimada en fp16: aproximadamente 0,5 GB para pesos, con overhead total en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060). Para procesamiento por lotes de audio, se recomienda RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), faster-whisper, whisper.cpp, vLLM (soporte experimental para Whisper), TGI (soporte limitado), Ollama (no soporta Whisper de forma nativa).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para whisper-small en GPU consumer, la literatura general situa la transcripcion en tiempo real o mas rapida que tiempo real, pero no hay datos especificos de esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Annab3114/whisper-small-sumi | 241,7 M | 30 s de audio por ventana (heredado) | no disponible | Hugging Face, 41 descargas |
| openai/whisper-small | 244 M | 30 s de audio por ventana | MIT (segun repositorio original de OpenAI) | Hugging Face, ampliamente usado |
| openai/whisper-base | 74 M | 30 s de audio por ventana | MIT | Hugging Face |
| openai/whisper-medium | 769 M | 30 s de audio por ventana | MIT | Hugging Face |

El modelo "sumi" comparte arquitectura y tamano con whisper-small, pero carece de la documentacion, licencia explicita y evaluacion publica del original. Sin datos de WER, no es posible afirmar que mejore al checkpoint base; en ausencia de informacion, se recomienda usar openai/whisper-small como referencia y tratar esta variante como experimental.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, idiomas, licencia ni evaluacion, lo que impide verificar su calidad y sus condiciones de uso.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor o asumirse restricciones hasta que se aclare.
- Riesgo de alucinacion: los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido; sin evaluacion especifica, este riesgo persiste.
- Sesgos desconocidos: al no documentarse el corpus de ajuste, no se pueden identificar sesgos de idioma, acento o dominio.
- Posible degradacion multilingue: un fine-tuning sobre un corpus limitado puede reducir el rendimiento en idiomas no representados en el ajuste.
- Tamano del repositorio (7,7 GB) desproporcionado respecto a los pesos: indica artefactos de entrenamiento adicionales que pueden complicar el despliegue y el almacenamiento.
- Bajo numero de descargas (41) y ausencia de likes: no hay evidencia de uso comunitario ni de validacion externa.
- No se recomienda su uso en produccion sin una evaluacion propia de WER en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Annab3114/whisper-small-sumi
- Repositorio original de Whisper (OpenAI): https://github.com/openai/whisper
- Checkpoint base de referencia: https://huggingface.co/openai/whisper-small

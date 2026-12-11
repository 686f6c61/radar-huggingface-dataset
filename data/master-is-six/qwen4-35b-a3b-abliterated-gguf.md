# master-is-six/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una cuantizacion GGUF de la variante "abliterated" (sin rechazo) del modelo Qwen4-35B-A3B, publicada por el usuario master-is-six. Se trata de un transformer de tipo Mixture of Experts (MoE) derivado del modelo base Qwen/Qwen4-35B-A3B, que combina 35 mil millones de parametros nominales con 3 mil millones de parametros activos por token, segun indica el nombre. El autor aplica una tecnica de "abliteration" (modificacion de pesos para eliminar los comportamientos de rechazo aprendidos durante el alineamiento) y distribuye el resultado en formato GGUF con cuantizacion asistida por imatrix, orientado a su ejecucion en llama.cpp, Ollama y LM Studio.

El modelo se presenta bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y esta etiquetado para generacion de texto conversacional en ingles y chino. Con mas de 51.000 descargas, es una de las variantes derivadas de Qwen4 mas populares dentro de la comunidad de modelos sin censura, aunque el repositorio acumula muy pocos likes (2) y no incluye una model card detallada con resultados de evaluacion mas alla de la etiqueta generica `eval-results`.

La relevancia de esta ficha radica en documentar una publicacion de la comunidad que no sigue el ciclo habitual de release de un laboratorio: el autor no es el desarrollador original del modelo base, la informacion tecnica publica es escasa y parte de los datos de arquitectura deben inferirse del nombre y del modelo base referenciado. Esto condiciona tanto la fiabilidad de las especificaciones como las advertencias de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de Qwen/Qwen4-35B-A3B; el nombre indica 35B totales y 3B activos |
| Parametros totales | 35B segun el nombre del modelo; el dato real reportado en safetensors es 55.518.065.792 (aproximadamente 55,5B), discrepancia no aclarada por el autor |
| Parametros activos | 3B segun el nombre del modelo (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix; los niveles concretos (Q4_K_M, Q5_K_S, etc.) no se detallan en la informacion disponible |
| Idiomas soportados | ingles (en) y chino (zh) segun los tags; la ficha de idiomas figura como no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) en el que solo una fraccion reducida de los parametros se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano nominal. El nombre "35B-A3B" sigue la convencion de Qwen para indicar 35 mil millones de parametros totales y 3 mil millones activos. No obstante, el dato de parametros reportado en safetensors (55,5B) no coincide con esa cifra, y la informacion disponible no permite determinar si se trata de un error de etiquetado, de un recuento que incluye pesos adicionales o de una variante ampliada del modelo base.

Sobre el entrenamiento no hay datos publicados en la informacion proporcionada: se desconoce el numero de tokens, la composicion del dataset, la existencia de fases de RLHF, DPO o instruccion tuning, y la ventana de contexto nativa. El autor aplico una transformacion de "abliteration" sobre los pesos, una tecnica que modifica las direcciones de activacion asociadas a los comportamientos de rechazo para reducir la probabilidad de que el modelo decline peticiones. Esta transformacion no es un reentrenamiento y puede degradar la coherencia y la calidad del alineamiento original. La cuantizacion se realizo con imatrix, que calibra los pesos de cuantizacion a partir de un dataset de calibracion para preservar mejor la calidad en niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos de asistente.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Generacion de codigo y matematicas: capacidad probable por herencia del modelo base, aunque no se documentan resultados especificos.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingues limitadas a ingles y chino segun los tags del repositorio.
- Comportamiento sin rechazo (abliterated): el modelo esta disenado para no declinar peticiones que el modelo base rechazaria.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas, comparandolo con el Qwen4-35B-A3B original en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el modelo base aplicaria filtros; el caracter abliterated elimina esos rechazos, con la advertencia de que la calidad puede resentirse.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF con imatrix, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, sin depender de infraestructura en la nube.
- Prototipado rapido de asistentes conversacionales en ingles o chino: su formato GGUF y su compatibilidad con LM Studio permiten montar un chatbot local en minutos para pruebas de concepto.
- Experimentacion con modelos MoE en entornos con VRAM limitada: con 3B parametros activos, la inferencia es mas ligera que la de un modelo denso de 35B, lo que facilita pruebas en hardware modesto.
- Analisis de sesgos y robustez: util para evaluar como la eliminacion de rechazos afecta a la toxicidad, la veracidad y la coherencia en comparacion con el modelo base.
- Fine-tuning posterior o destilacion: puede servir como punto de partida para experimentos de ajuste sobre una base sin censura, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se detallan metricas concretas (MMLU, HumanEval, GSM8K u otras) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se detallan los niveles de cuantizacion publicados. Como referencia orientativa, un modelo MoE de 35B en GGUF suele requerir entre 20 y 30 GB en cuantizaciones de 4-5 bits, y mas de 40 GB en 8 bits; estas cifras son estimaciones generales, no datos del repositorio.
- GPU recomendadas: para cuantizaciones altas, A100 40/80 GB o H100; para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian ser suficientes, aunque no esta confirmado.
- GPU consumer: es probable que quepa en RTX 4090/3090 en cuantizaciones de 4 bits o inferiores, pero el autor no publica requisitos verificados.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, segun los tags del repositorio; tambien es compatible con endpoints estandar (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-GGUF (este) | 35B nominales / 3B activos (55,5B en safetensors) | no disponible | Apache 2.0 | GGUF, acceso gated | Variante sin rechazo de la comunidad |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Pesos originales en HF | Modelo oficial, alineado y con rechazos |
| master-is-six/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | HF | Precursor directo de esta variante |

No se dispone de datos de rendimiento comparado ni de otras alternativas de la misma categoria documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo base, lo que puede producir contenido danino, ofensivo o ilegal si se usa sin salvaguardas; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- La discrepancia entre los 35B del nombre y los 55,5B reportados en safetensors no esta explicada; conviene verificar el modelo antes de dimensionar infraestructura.
- No hay model card detallada: se desconocen el contexto nativo, los niveles de cuantizacion disponibles, los datos de entrenamiento y los benchmarks.
- La transformacion de pesos puede degradar la coherencia, el razonamiento y la calidad del alineamiento original; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo elevado de alucinacion, agravado por la falta de datos de evaluacion y por el caracter no oficial del modelo.
- Idiomas limitados a ingles y chino segun los tags; el rendimiento en castellano no esta documentado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.
- El repositorio acumula pocos likes y una unica actualizacion reciente; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Precursor: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored

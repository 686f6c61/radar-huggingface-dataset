# classla/xlm-r-rogsent-si

## Resumen

xlm-r-rogsent-si es un modelo de regresión de sentimiento para esloveno desarrollado por Ivan Porupski en el Instituto Jožef Stefan (CLARIN.SI). A partir de una unica intervencion (un turno de dialogo o una frase suelta), devuelve un valor escalar en el rango [0, 5] sobre la escala ordinal de sentimiento ParlaSent, que puede redondearse a una etiqueta de 6 clases o colapsarse a tres categorias (negativo, neutro, positivo). El modelo esta afinado sobre classla/xlm-r-parlasent, un XLM-RoBERTa base de unos 560 millones de parametros.

El modelo resuelve un problema concreto: la clasificacion de sentimiento en habla transcrita y dialogos parlamentarios eslovenos, un dominio con abundante material neutro y escasez de ejemplos positivos. La evaluacion principal se realiza sobre transcripciones automaticas (ASR), lo que lo orienta a un uso realista en produccion y no solo sobre texto gold limpio.

Es relevante por su especializacion linguistica (esloveno, un idioma de bajos recursos) y por su enfoque de regresion escalar en lugar de clasificacion directa, que preserva la informacion ordinal de la escala. Existe un hermano consciente del contexto, classla/xlm-r-rogsent-ctx-si, que incorpora turnos previos del dialogo y mejora notablemente las metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabeza de regresion escalar |
| Parametros totales | 559.891.457 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens recomendados en el ejemplo de uso (no se especifica el maximo del encoder) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre XLM-RoBERTa, un encoder transformer multilingue, y sustituye la cabeza de clasificacion por una de regresion que produce un unico escalar. La prediccion se redondea al entero mas cercano para obtener la etiqueta ordinal de 6 clases (0 a 5) y despues se colapsa a tres clases: los valores 0 se mapean a negativo, 1-3 a neutro y 4-5 a positivo.

El ajuste fino se realizo sobre ROG-Dialog v2, un corpus de dialogo hablado esloveno con anotacion ordinal de sentimiento por intervencion. El conjunto de entrenamiento consta de 10.558 intervenciones, con 1.323 de desarrollo y 2.233 de test (14.114 en total). La distribucion de etiquetas esta sesgada hacia lo neutro, con el positivo infrarrepresentado. Solo se uso la transcripcion gold (rog_dia_full) como entrada de entrenamiento: una mezcla de gold y ASR rindio peor en el ancla de despliegue (F1_3 de 0.467 con gold frente a 0.445 con mezcla y 0.460 solo con ASR). El checkpoint publicado corresponde a la semilla 42, seleccionada como la mejor de cinco semillas (42, 1337, 2024, 7, 99).

## Capacidades

- Regresion de sentimiento escalar en el rango [0, 5] para una unica intervencion en esloveno.
- Clasificacion ordinal de 6 clases mediante redondeo del escalar.
- Clasificacion ternaria (negativo, neutro, positivo) mediante colapso de la escala.
- Procesamiento de frases sueltas y de turnos individuales de dialogo.
- Robusto ante texto procedente de transcripcion automatica (ASR), no solo texto gold.
- No soporta tool calling, agentes, vision ni audio: es un clasificador de texto puro.
- Capacidad multilingue limitada al esloveno en la practica, aunque la base XLM-R sea multilingue.

## Casos de uso

- Analisis de sentimiento en transcripciones de reuniones parlamentarias: el modelo convierte cada intervencion en un escalar de sentimiento, lo que permite agregar la tonalidad de un debate por orador o por sesion.
- Monitorizacion de calidad en centros de atencion telefonica: al operar sobre ASR, puede puntuar el tono de cada turno transcrito y detectar conversaciones con sentimiento negativo para revision humana.
- Investigacion en linguistica de corpus: la salida escalar preserva la gradacion del sentimiento, util para estudios estadisticos sobre grandes volumenes de dialogo esloveno.
- Etiquetado asistido de nuevos corpus: el modelo puede preanotar intervenciones para que anotadores humanos solo revisen los casos dudosos, reduciendo el coste de anotacion.
- Analisis de opinion en medios y redes eslovenas: clasificacion rapida de comentarios o fragmentos de texto para paneles de tendencia.
- Filtrado previo en pipelines de moderacion: deteccion de intervenciones claramente negativas para priorizar su revision dentro de un flujo mayor.
- Componente en sistemas de analisis de dialogo: integrado junto al hermano consciente del contexto para enriquecer la representacion del estado emocional de una conversacion.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. F1_3 es el macro F1 tras redondear el escalar, colapsar a tres clases y evaluar; la columna media ± sigma agrega cinco semillas.

| Conjunto de evaluacion | n | F1_3 media ± sigma (n=5) | F1_3 (semilla 42) | Spearman rho (semilla 42) |
|---|---:|---:|---:|---:|
| ROG-gold-full | 2233 | 0.453 ± 0.037 | 0.487 | 0.255 |
| ROG-gold-2s | 434 | 0.547 ± 0.072 | 0.591 | 0.416 |
| ROG-asr-full (dev) | 2233 | 0.437 ± 0.024 | 0.467 | 0.222 |
| ParlaSent-test | 366 | 0.543 ± 0.061 | 0.538 | 0.668 |
| ParlaSpeech-matched | 295 | 0.700 ± 0.060 | 0.690 | 0.891 |

Advertencia del autor: las etiquetas de ParlaSpeech-matched proceden del propio modelo base classla/xlm-r-parlasent, por lo que esas cifras miden la cercania al etiquetado del modelo base y no la generalizacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos; en fp16 alrededor de 1,1 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- GPU de datacenter (A100, H100) no necesarias para inferencia; utiles solo para reentrenamiento o lotes muy grandes.
- Despliegue compatible con transformers, Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles; tambien puede exportarse a ONNX para servir a bajo coste.
- Al ser un encoder de ~560M de parametros con entradas de 128 tokens, la latencia por intervencion es baja y el throughput alto en GPU moderna; no se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classla/xlm-r-rogsent-si | 559.891.457 | 128 tokens recomendados | Regresion escalar sobre una intervencion | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-rogsent-ctx-si | no disponible | no disponible | Regresion con turnos previos de contexto | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-parlasent (base) | no disponible | no disponible | Clasificacion de sentimiento parlamentario | no disponible | Hugging Face |

El hermano consciente del contexto mejora el F1_3 en ROG-gold-full de 0.487 a 0.578 (+0.091) y casi duplica el Spearman rho (0.255 a 0.468), por lo que es preferible cuando se dispone de los turnos anteriores. No se dispone de datos de benchmarks de terceros para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Sesgo de clase: el corpus de entrenamiento es mayoritariamente neutro y el positivo esta infrarrepresentado, lo que puede infravalorar el sentimiento positivo.
- Riesgo de alucinacion bajo en sentido estricto (es un clasificador), pero las predicciones sobre dominios distintos del dialogo parlamentario o de atencion pueden ser poco fiables.
- Solo esloveno: no debe usarse con otros idiomas aunque la base XLM-R sea multilingue.
- Entrada limitada a una unica intervencion; sin contexto previo pierde informacion relevante del dialogo (para eso existe el modelo ctx).
- Las metricas sobre ParlaSpeech-matched no son una medida independiente de generalizacion, segun advierte el propio autor.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- El checkpoint publicado es la mejor de cinco semillas, lo que puede sobreestimar ligeramente el rendimiento esperado en produccion frente a la media del conjunto de semillas.
- El modelo se entreno solo con texto gold; su rendimiento sobre ASR es menor (F1_3 de 0.467 frente a 0.487 en gold).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-si
- Modelo hermano consciente del contexto: https://huggingface.co/classla/xlm-r-rogsent-ctx-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Corpus ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/2637
- Paper de referencia (arXiv:2309.09783): https://arxiv.org/abs/2309.09783

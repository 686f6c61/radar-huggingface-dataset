# armpln/clasificador-muchocine

## Resumen

`armpln/clasificador-muchocine` es un clasificador de texto en espanol que predice la puntuacion en estrellas (de 1 a 5) de una resena de cine a partir de su resumen. El modelo parte de `mrm8488/electricidad-base-discriminator`, un discriminador ELECTRA en espanol de unos 110 millones de parametros, y se ha ajustado fino sobre el conjunto de datos `rubrix/frases_muchocine`, que recoge resenas de la web MuchoCine etiquetadas con una valoracion de 1 a 5 estrellas.

Se trata de un ejercicio academico de ajuste fino con la API `Trainer` de Hugging Face, no de un modelo orientado a produccion. Su interes practico es limitado: sirve como ejemplo reproducible de clasificacion de sentimiento granular (5 clases en lugar de positivo/negativo) sobre texto en espanol con una arquitectura ELECTRA de tamano base, ligera y rapida de desplegar.

El modelo declara una exactitud de 0,9983 en el conjunto de evaluacion, aunque esa cifra debe interpretarse con cautela dado el caracter de ejercicio del proyecto y la ausencia de una particion de test independiente documentada. La licencia no esta especificada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador, transformer encoder) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud maxima del tokenizador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de secuencia, 5 clases (LABEL_0 a LABEL_4) |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un ELECTRA discriminador de tamano base. ELECTRA sustituye el objetivo de modelado de lenguaje enmascarado por un objetivo de deteccion de tokens reemplazados: un generador pequeno produce tokens sustitutos y el discriminador aprende a identificar, para cada posicion, si el token es original o reemplazado. Esto permite entrenar con senal densa en todas las posiciones y resulta mas eficiente en computo que BERT a igualdad de rendimiento. Sobre esta base se anade una cabeza de clasificacion de secuencia con 5 etiquetas.

El ajuste fino se realizo con la API `Trainer` de Hugging Face, usando padding dinamico (`DataCollatorWithPadding`), AdamW con betas (0,9; 0,999) y epsilon 1e-8, tasa de aprendizaje 5e-5 con planificador lineal, semilla 42, tamano de lote 64 (entrenamiento y evaluacion) y 3 epocas. El conjunto de datos de origen es `rubrix/frases_muchocine`, publicado como una unica particion `unlabelled` de 69.732 filas; la model card no detalla la division entre entrenamiento y evaluacion ni la composicion exacta del corpus. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo de clasificacion.

## Capacidades

- Clasificacion de texto en espanol en 5 clases ordinales que corresponden a valoraciones de 1 a 5 estrellas.
- Prediccion de sentimiento granular sobre resenas de cine, con intensidad (no solo polaridad positiva o negativa).
- Procesamiento de entradas de hasta 512 tokens, suficiente para resumenes de resenas.
- Inferencia ligera: al ser un encoder de 110 millones de parametros, el coste por peticion es bajo en CPU y trivial en GPU.
- Integracion directa con el pipeline `text-classification` de Transformers.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue: no, unicamente espanol.

## Casos de uso

- Analisis de sentimiento en resenas de cine: dado un resumen de critica en espanol, el modelo devuelve la clase de 1 a 5 estrellas, lo que permite agregar valoraciones de forma automatica en un catalogo o agregador de criticas.
- Etiquetado asistido de corpus: uso como preetiquetador para acelerar el annotation de resenas en espanol, con revision humana posterior; su bajo coste de inferencia lo hace adecuado para lotes grandes.
- Filtrado y moderacion de opiniones: clasificar resenas por intensidad permite priorizar la revision de las mas negativas (1-2 estrellas) en plataformas de contenido.
- Prototipado academico y docencia: ejemplo reproducible de ajuste fino con `Trainer` para cursos de PLN; el pipeline en una linea permite demostrar el flujo completo en clase.
- Baseline en experimentos de clasificacion: punto de partida para comparar tecnicas de ajuste fino, aumento de datos o modelos mayores sobre el mismo corpus de resenas.
- Extraccion de senal de calidad en recomendadores: incorporar la prediccion de estrellas como caracteristica adicional en un sistema de recomendacion de peliculas, siempre que se valide en el dominio objetivo.
- Analisis de tendencias por genero o director: agregando predicciones sobre resenas agrupadas se pueden estimar valoraciones medias por categoria, con las cautelas de sesgo descritas mas abajo.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Exactitud (epoca 3) | 0,9983 |
| Perdida de validacion (epoca 3) | 0,0114 |
| Exactitud (epoca 2) | 0,9972 |
| Perdida de validacion (epoca 2) | 0,0147 |
| Exactitud (epoca 1) | 0,9861 |
| Perdida de validacion (epoca 1) | 0,0569 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El `model-index` de la model card esta vacio. Las cifras anteriores proceden de la validacion interna del autor y no de un conjunto de test independiente, por lo que no deben compararse directamente con resultados de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision FP32 (110 millones de parametros), y alrededor de 0,25 GB en FP16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para clasificacion de frases cortas. En GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente; A100 o H100 solo tendrian sentido para procesamiento masivo en lote.
- Cabe en GPU consumer: si, en practicamente todas (incluidas GTX 1050 Ti, RTX 3060, RTX 4090).
- Opciones de despliegue: `transformers` con `pipeline`, servidores de inferencia como TGI o vLLM (si bien vLLM esta optimizado para generacion, admite modelos de clasificacion), exportacion a ONNX, y conversion a GGUF para llama.cpp aunque no es el flujo habitual para encoders de clasificacion. Ollama no es la via natural para este tipo de modelo.
- Latencia y throughput: no se han publicado mediciones. Por el tamano del modelo, en CPU se espera un orden de milisegundos a decenas de milisegundos por frase corta; en GPU, throughput de cientos a miles de frases por segundo en batching, aunque estas cifras son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armpln/clasificador-muchocine | 110 M | 512 | Clasificacion 5 clases (resenas cine, es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | 110 M | 512 | Modelo base ELECTRA (es), sin cabeza de clasificacion | no disponible | Hugging Face |
| BERT-base multilingue | 178 M | 512 | Modelo base, requiere ajuste para clasificacion | Apache 2.0 | Hugging Face |
| BETO (bert-base-spanish-wwm-cased) | 110 M | 512 | Modelo base BERT en espanol, requiere ajuste | no disponible | Hugging Face |

La comparacion es estructural: los tres alternativos son modelos base que necesitarian ajuste fino para la misma tarea, mientras que `clasificador-muchocine` ya incorpora la cabeza de clasificacion de 5 clases. No hay datos publicados que permitan comparar rendimiento en la misma tarea con otros clasificadores de resenas en espanol.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con resenas de cine en espanol de MuchoCine; el rendimiento en otros dominios (productos, servicios, redes sociales) u otras variedades del espanol es desconocido y probablemente inferior.
- Etiquetas genericas: la configuracion usa `LABEL_0` a `LABEL_4`; es necesario mapearlas manualmente a las estrellas 1-5 segun la tabla de la model card.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en entradas fuera de distribucion; conviene calibrar los logits antes de usar umbrales.
- Sesgos: puede reflejar sesgos presentes en las resenas de origen (por ejemplo, opiniones sobre generos, directores o paises), que se traducirian en predicciones sistematicamente sesgadas para ciertos contenidos.
- Licencia no especificada: la ausencia de licencia explicita impide asumir permisos de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Uso previsto educativo: la propia model card indica que no esta pensado para produccion ni para tomar decisiones sobre usuarios o contenidos reales.
- Validacion no independiente: la exactitud de 0,9983 procede del conjunto de validacion durante el entrenamiento, sin particion de test separada documentada; puede estar sobreestimada.
- Longitud maxima de 512 tokens: los resumenes mas largos se truncan, lo que puede eliminar informacion relevante para la clasificacion.
- Sin soporte multilingue: entradas en otros idiomas produciran predicciones sin significado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Conjunto de datos: https://huggingface.co/datasets/rubrix/frases_muchocine

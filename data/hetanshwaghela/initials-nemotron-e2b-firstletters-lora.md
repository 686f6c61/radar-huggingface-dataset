# hetanshwaghela/initials-nemotron-e2b-firstletters-lora

## Resumen

`hetanshwaghela/initials-nemotron-e2b-firstletters-lora` es un adaptador LoRA (PEFT) de rango 16 sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, desarrollado por el usuario hetanshwaghela para la White Circle Halo Competition. Su proposito es la prediccion de texto en escritura por iniciales: el usuario introduce la primera letra (o varias) de las palabras que quiere decir y el sistema ordena continuaciones plausibles. El caso de uso objetivo son personas que emplean comunicacion aumentativa y alternativa (AAC), donde cada pulsacion tiene un coste elevado.

El adaptador pesa 48.377.240 bytes y se entrenó en dos fases sobre el modelo base: una primera etapa de 13.252 pasos con 200.000 filas de escritura por iniciales y 12.030 de replay general, seguida de una etapa de reparacion de instrucciones de 1.024 pasos adicionales con una mezcla fija de 16.384 filas. El resultado publicado es una mejora sustancial en la metrica Exact@3 (del 0,79% del modelo base sin ejemplos al 59,15% con el adaptador, y del 7,72% con four-shot base al 59,15%).

No es un modelo autonomo: es el componente de prediccion de texto detras de un teclado o interfaz de escaneo, y requiere que la interfaz anfitriona mantenga las letras tecleadas como autoritativas y no sustituya silenciosamente el texto del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only del modelo base Nemotron 3.5 Bolt E2B; rango 16, alpha 32, dropout 0 |
| Parametros totales | No disponible para el adaptador; el modelo base es E2B (2.000 millones aproximados segun nomenclatura) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.024 tokens (longitud maxima de entrenamiento del adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (PEFT LoRA, 48.377.240 bytes) |
| Modulos objetivo | query, key, value, output, gate, up y down del modelo de lenguaje |
| Revision del modelo base | a72c56a64fbff24246ca8ffb44e7e445c1d08631 |
| SHA-256 pesos | 7e8c17b0174984f89546de06d92321bf6c29f2ef606317065b1d6a0250cd8560 |
| SHA-256 config | d2c239523cb0ab5078e6471693dacc006b721c01f434493d7e1fa30c49557410 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Nemotron 3.5 Bolt E2B en precision BF16, con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y de la MLP (query, key, value, output, gate, up, down). El entrenamiento se realizo en modo completion-only con longitud maxima de 1.024 tokens y sin packing, con microbatch 8 y dos microbatches de acumulacion (batch efectivo 16).

La primera etapa entrenó una epoca sobre 212.030 filas: 200.000 de escritura por iniciales (de las cuales 45.410, un 22,705%, usan slots de palabra parcialmente deletreada) y 12.030 de replay general generadas por el propio modelo base, sin destilacion de otro modelo. Se uso tasa de aprendizaje 1e-4 con schedule coseno, 500 pasos de warmup, weight decay 0,01, Adam beta2 0,95 y semilla 42. El checkpoint original completo el paso 13.252, pero no fue aceptable para publicacion: en seis ejecuciones de referencia de 1.428 elementos mostro caidas de instruccion de entre 5,03 y 7,38 puntos y excesos de limite de longitud de +10 a +16.

La etapa de reparacion de instrucciones continuo durante 1.024 pasos adicionales sobre una mezcla secuencial fija de 16.384 filas (14.336 de escritura y 2.048 de replay: 1.300 de reglas verificadas, 127 de instrucciones simples, 256 de replay general largo y 365 de replay general ordinario), con 14 filas de escritura y 2 de replay por actualizacion. Tasa 3,5e-5, schedule coseno, 32 pasos de warmup y semilla 42. El checkpoint 1.024 se eligio por desempate pre-registrado frente al 512 (menos impactos de limite de longitud y mejor resultado en el panel largo). El run completo consumio 952 segundos de Modal.

## Capacidades

- Prediccion de texto por iniciales: dado un conjunto de letras iniciales, propone continuaciones de frase ordenadas por probabilidad.
- Soporte de palabras parcialmente deletreadas en los slots de entrada (el 22,705% de las filas de entrenamiento de la primera etapa).
- Seguimiento de instrucciones generales suficiente para prompts correctivos, como sustituir una palabra erronea.
- Reproduccion de estilo del modelo base en el replay general, al no haberse destilado de otro modelo.
- Generacion de varias sugerencias alternativas (la evaluacion Exact@3 mide si alguna de las tres primeras coincide con la frase pretendida).
- Capacidad de razonamiento y generacion general heredada del modelo base, aunque no evaluada de forma especifica en la informacion disponible.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Comunicacion aumentativa y alternativa (AAC): el adaptador es el componente de prediccion detras de un teclado o interfaz de escaneo; el usuario teclea iniciales y el sistema muestra frases candidatas, reduciendo el numero de pulsaciones necesarias por palabra.
- Teclados predictivos de bajo coste de interaccion: en dispositivos con entrada limitada (un solo interruptor, mirada o escaneo secuencial), el modelo propone continuaciones que el usuario selecciona, aprovechando la mejora de Exact@3 del 0,79% al 59,15%.
- Correccion asistida de frases: el adaptador conserva seguimiento de instrucciones para prompts correctivos como reemplazar una palabra concreta, lo que permite integrarlo en un flujo de edicion donde el usuario pide cambios sobre la sugerencia mostrada.
- Evaluacion de investigacion en prediccion de texto: el artefacto incluye mediciones reproducibles con seeds fijas (42, 17 y 73) sobre paneles congelados, util para comparar tecnicas de LoRA en tareas de escritura por iniciales.
- Integracion con decodificador restringido: cuando la interfaz necesita garantia dura de que cada frase mostrada respeta las letras tecleadas, el adaptador se combina con un decodificador restringido que filtra las continuaciones validas.
- Prototipado de interfaces de accesibilidad: el adaptador permite construir demos de teclados predictivos con un modelo base de 2.000 millones de parametros y un adaptador de 48 MB, sin necesidad de reentrenar el modelo completo.
- Reproduccion de experimentos negativos: el artefacto documenta el experimento First Lost Word, que no supero la puerta de publicacion, como referencia metodologica para futuras iteraciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre paneles congelados (Exact@3 = al menos una de las tres primeras frases mostradas coincide exactamente con las palabras pretendidas tras la normalizacion de evaluacion):

| Medicion | Base sin ejemplos | Base four-shot | Adaptador publicado |
|---|---:|---:|---:|
| Muestras crudas que satisfacen las iniciales | 2,37% | 9,62% | 74,68% |
| Frase pretendida en el subconjunto valido por letras de 128 muestras crudas | 0,79% | 8,28% | 68,13% |
| Exact@3 | 0,79% | 7,72% | 59,15% |
| Exact@3 en redacciones no vistas y no casi duplicadas | 0,17% | 2,52% | 44,22% |

El autor indica que la comparativa congelada de escritura incluye filas para base sin ejemplos, base four-shot y adaptador con tres seeds. La evaluacion sellada fresca se ejecuto una sola vez. La latencia en portatil offline no se midio y no se reclama.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Nemotron 3.5 Bolt E2B en BF16 (aproximadamente 4 GB de pesos para 2.000 millones de parametros) mas el adaptador LoRA de 48 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base es de 2.000 millones de parametros, por lo que deberia caber en GPUs consumer con suficiente VRAM, aunque no se confirma.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos segun el autor ("offline laptop latency remains unmeasured and is not claimed").

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la misma categoria en la informacion proporcionada. El autor compara el adaptador exclusivamente contra el modelo base Nemotron 3.5 Bolt E2B en configuracion sin ejemplos y four-shot (ver tabla de benchmarks). No se han publicado resultados frente a otros adaptadores de escritura por iniciales ni frente a modelos de AAC de otros desarrolladores.

## Limitaciones y advertencias

- No es una ayuda a la comunicacion por si mismo: es el componente de prediccion de texto detras de un teclado o interfaz de escaneo; la interfaz anfitriona debe mantener las letras tecleadas como autoritativas y no sustituir silenciosamente el texto del usuario.
- Requiere un decodificador restringido cuando la interfaz necesita garantia dura de que cada frase mostrada respeta las letras tecleadas.
- La etapa inicial de entrenamiento no fue aceptable para publicacion por caidas de instruccion de 5,03 a 7,38 puntos y excesos de limite de longitud de +10 a +16; el adaptador publicado es el checkpoint de reparacion 1.024, pero el margen de seguimiento de instrucciones sigue siendo un punto a vigilar en produccion.
- El experimento First Lost Word no supero la puerta de publicacion y no forma parte del artefacto; la perdida de la primera palabra en muestras independientes fue del 61,7% frente al 26,2% de una palabra aleatoria emparejada, lo que indica una debilidad conocida en frases largas.
- Exact@3 en redacciones no vistas y no casi duplicadas cae al 44,22%, frente al 59,15% en el panel general, lo que sugiere sobreajuste parcial al conjunto de evaluacion.
- La latencia en portatil offline no se ha medido; no hay datos de rendimiento en produccion.
- Licencia openmdw-1.1: deben revisarse sus terminos para uso comercial antes de desplegar el adaptador; no se detallan restricciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hetanshwaghela/initials-nemotron-e2b-firstletters-lora
- Writeup publico: https://huggingface.co/spaces/hetanshwaghela/initials-aac-writeup
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Repositorio de entrenamiento (commit citado): 5ca849c30945167365a9aee0962268028f74052c

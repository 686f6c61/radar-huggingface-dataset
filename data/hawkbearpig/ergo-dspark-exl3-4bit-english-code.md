# HawkBearPig/Ergo-dspark-EXL3-4bit-english-code

## Resumen

Ergo DSpark EXL3 4-bit, English and code head es una cuantizacion en formato EXL3 del modelo borrador (draft model) Amazon-FMR/Ergo-dspark, publicada por el usuario HawkBearPig. Se trata de un modelo de decodificacion especulativa de 1.236 millones de parametros efectivos en su empaquetado cuantizado (el checkpoint base declara 3,24 B de parametros con cinco capas decodificadoras de anchura 8.192) que propone los siguientes tokens para que el modelo objetivo Ergo los verifique en una sola pasada. El modelo objetivo decide cada token, de modo que la cuantizacion del borrador afecta a la velocidad de generacion, nunca al contenido del texto final.

La relevancia de este empaquetado es puramente de eficiencia: reduce el checkpoint BF16 de 6,48 GB a 2,47 GB, con capas a 4 bits por peso, proyeccion tap a 6 bits y una cabeza de salida propia de 4 bits sobre 152.064 tokens en ingles y codigo. Al sustituir la cabeza completa de Ergo (262.144 tokens, 1,61 GB) por una cabeza reducida (0,57 GB), cada paso del borrador lee menos pesos y se acorta, lo que se traduce en mas tokens por segundo sin alterar la salida verificada.

El modelo esta pensado para despliegues con dgpp sobre clusters de DGX Spark junto a los packs EXL3 de Ergo, y su licencia es la Amazon Ergo Open-Weights License. Es un componente de infraestructura de inferencia, no un modelo de proposito general: no se invoca de forma autonoma, sino como acelerador de un modelo objetivo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (modelo borrador para decodificacion especulativa), 5 capas de anchura 8.192 |
| Parametros totales | 1.236.365.825 (empaquetado cuantizado); checkpoint base: 3,24 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`: capas a 4 bits, proyeccion tap a 6 bits, cabeza de salida a 4 bits; normas, cabeza de Markov y cabeza de confianza en BF16 |
| Idiomas soportados | en (ingles; la cabeza cubre tokens ASCII, tipograficos comunes, especiales y de byte) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (EXL3, un unico archivo; requiere `custom_code`) |

## Arquitectura y entrenamiento

El borrador es un transformer decodificador de cinco capas de anchura 8.192 que lee los estados del modelo objetivo tras las capas 1, 16, 31, 46 y 61 del pack Ergo 3.25 bpw tal como lo sirve dgpp. Cada fila de un bloque lee el contexto previo al bloque y las filas del propio bloque hasta la suya. Incorpora una proyeccion tap de 6 bits (`fc`, 8.192 x 40.960), una cabeza de Markov y una cabeza de confianza que conservan sus tensores BF16 y sus nombres originales del checkpoint.

La cuantizacion se realizo con el cuantizador EXL3 de exllamav3 contra las entradas que cada matriz ve en un bloque de borrador, con calibracion sobre 42 secuencias de 1.024 tokens de codigo fuente, escritura tecnica, prosa y sesiones de chat. Cada matriz cuantizada se almacena como una cuadrupla EXL3 (`trellis` int16, `suh` float16, `svh` float16 y el marcador escalar `mul1`). Como las activaciones del borrador son grandes y un producto EXL3 mantiene su entrada rotada en media precision, el pack desplaza una potencia de dos del factor de entrada al de salida en las diez matrices que lo necesitan, sin alterar cada matriz; `exl3_input_shift` en `config.json` lista los desplazamientos y `quantization_report.json` documenta el margen de cada matriz sobre la mayor entrada vista en calibracion. La cabeza de salida propia (`draft_head`, 152.064 x 8.192 a 4 bits) se acompana de `d2t`, que mapea cada fila de la cabeza a su id de token en orden ascendente, y de las filas correspondientes en `markov_head.markov_w2.weight`.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa: propone bloques de hasta siete tokens que el modelo objetivo Ergo verifica en una pasada.
- Modo de verificacion con profundidad adaptativa: la profundidad de verificacion sigue la confianza del borrador (`mtp_schedule` en dgpp).
- Cobertura de vocabulario restringida a 152.064 tokens (ingles y codigo): tokens ASCII, caracteres tipograficos comunes, tokens especiales y tokens de byte.
- Capacidad de proponer tokens fuera de su cabeza: no; el 0,02 % de los tokens del texto de evaluacion cae fuera de sus filas y Ergo los escribe un paso despues.
- Soporte de tool calling: no aplica (es un modelo borrador, no un modelo conversacional).
- Soporte de agentes y razonamiento multi-paso: no aplica directamente; acelera al modelo objetivo que los ejecute.
- Capacidades multilingues: limitadas al ingles y al codigo por el recorte de vocabulario; existe una variante con la cabeza propia de Ergo para cualquier idioma.
- Capacidades especiales: integracion con el servidor dgpp y con los packs EXL3 de Ergo; no dispone de vision ni audio.

## Casos de uso

- Aceleracion de inferencia de Ergo en produccion: desplegar este pack como borrador en un fichero de despliegue de dgpp (`dflash_model`) junto al pack Ergo 3.25 bpw para elevar el throughput de 25,5 a 42,1 tokens/s en un unico prompt de codigo con una DGX Spark.
- Servicio de generacion de codigo de baja latencia: al proponer bloques con una tasa de aceptacion de 3,36 propuestas por bloque en codigo fuente, reduce el tiempo hasta el primer token util en asistentes de programacion que verifiquen con Ergo.
- Atencion al cliente automatizada en ingles: con 3,10 propuestas aceptadas por bloque en sesiones de chat, acelera respuestas multi-turno manteniendo la salida identica token a token a la del modelo objetivo.
- Despliegue en clusters de cuatro DGX Spark: el pack esta medido en esa configuracion con filas FP8 de clave y valor, alcanzando 65,5 tokens/s con cuatro peticiones concurrentes.
- Reduccion de huella de memoria en nodos con VRAM limitada: los 2,47 GB frente a los 6,48 GB del BF16 permiten reservar mas memoria para el modelo objetivo y el cache KV en el mismo nodo.
- Procesamiento por lotes de documentacion tecnica: aunque la tasa de aceptacion en escritura tecnica es baja (1,18 propuestas por bloque), sigue reduciendo el coste por token en pipelines de resumen y generacion de documentacion en ingles.
- Evaluacion comparativa de estrategias de cuantizacion de borradores: sirve como referencia para medir el impacto de la cuantizacion en la tasa de aceptacion frente al borrador BF16, que practicamente coincide (2,31 frente a 2,31 en el conjunto global).

## Benchmarks y rendimiento

Tasa de aceptacion del borrador sobre 10.240 tokens no vistos en calibracion, con bloques de siete propuestas iniciados en cada posicion:

| Texto | Bloques | Aceptadas, BF16 | Aceptadas, este pack | Acuerdo en la 1.ª propuesta | Acuerdo en la 7.ª |
|---|---:|---:|---:|---:|---:|
| Todo el texto | 10.160 | 2,31 | 2,31 | 96,6 % | 86,0 % |
| Sesiones de chat | 1.016 | 3,09 | 3,10 | 92,8 % | 82,5 % |
| Codigo fuente | 4.064 | 3,36 | 3,36 | 98,6 % | 90,0 % |
| Escritura tecnica | 3.048 | 1,18 | 1,18 | 95,8 % | 81,7 % |
| Prosa | 2.032 | 1,50 | 1,50 | 95,4 % | 86,5 % |

Rendimiento medido en cuatro DGX Sparks con el pack Ergo 3.25 bpw, filas FP8 de clave y valor y profundidad de verificacion adaptativa:

| Metrica | BF16, FP8 al cargar | Cabeza propia de Ergo | Este pack |
|---|---:|---:|---:|
| Paso del borrador, una peticion | 7,5 ms | 6,1 ms | 4,3 ms |
| Tokens/s, una peticion, prompt de codigo | 39,9 | 40,7 | 42,1 |
| Tokens/s, una peticion, respuesta de chat | 36,9 | 37,9 | 38,9 |
| Tokens/s, cuatro peticiones | 63,2 | 64,5 | 65,5 |

Ergo sin borrador escribe 25,5 tokens/s con una peticion y 46,5 con cuatro. El texto es identico token a token en todas las columnas.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,47 GB para los pesos del borrador, mas las activaciones en media precision y el cache KV del modelo objetivo.
- GPU recomendadas: DGX Spark (configuracion medida, cuatro nodos); no se documentan otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el formato EXL3 requiere exllamav3 y el servidor dgpp.
- Opciones de despliegue: dgpp con `dflash_model` apuntando a este pack y `mtp_schedule: true`; requiere `custom_code` y el runtime exllamav3. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso del borrador de 4,3 ms; 42,1 tokens/s con una peticion de codigo y 65,5 tokens/s con cuatro peticiones en el cluster de cuatro DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Ergo-dspark EXL3 4-bit, EN/codigo) | 1,24 B empaquetados (3,24 B base) | no disponible | EXL3 safetensors | amazon-ergo-open-weight-license | Cabeza propia de 152.064 tokens, 2,47 GB, paso de 4,3 ms |
| HawkBearPig/Ergo-dspark-EXL3-4bit | 3,24 B base | no disponible | EXL3 safetensors | amazon-ergo-open-weight-license | Misma cuantizacion con la cabeza propia de Ergo (262.144 tokens), valido para cualquier idioma, paso de 6,1 ms |
| Amazon-FMR/Ergo-dspark (BF16) | 3,24 B | no disponible | safetensors BF16 | amazon-ergo-open-weight-license | Checkpoint de referencia, 6,48 GB, paso de 7,5 ms con FP8 al cargar |

## Limitaciones y advertencias

- La cabeza recortada a 152.064 tokens deja fuera el 0,02 % de los tokens del texto de evaluacion; el borrador no puede proponerlos y el modelo objetivo debe escribirlos un paso despues, lo que reduce ligeramente la aceleracion en textos con caracteres fuera de ASCII.
- El pack esta orientado a ingles y codigo; para otros idiomas debe usarse la variante con la cabeza propia de Ergo.
- No es un modelo autonomo: sin el modelo objetivo Ergo y el servidor dgpp no genera texto por si mismo.
- Al ser una cuantizacion a 4 bits, existe una perdida teorica de fidelidad en las propuestas, aunque las metricas publicadas muestran una tasa de aceptacion identica al BF16 en el conjunto global.
- Los desplazamientos de potencia de dos en diez matrices dependen de que las activaciones no superen el margen documentado en `quantization_report.json`; entradas fuera de ese rango podrian degradar la calidad de las propuestas.
- La licencia Amazon Ergo Open-Weights License impone condiciones especificas para uso comercial; deben revisarse en `LICENSE.md` antes de un despliegue en produccion.
- No se han publicado datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad para este empaquetado; al heredar el comportamiento del checkpoint base, los sesgos de este se trasladan al texto verificado por Ergo.
- El rendimiento medido corresponde a un cluster de cuatro DGX Spark; no hay datos de latencia ni throughput en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit-english-code
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Variante con la cabeza propia de Ergo: https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit
- Packs EXL3 de Ergo: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Servidor dgpp: https://github.com/HawkBearPig/dgpp
- exllamav3: https://github.com/turboderp-org/exllamav3

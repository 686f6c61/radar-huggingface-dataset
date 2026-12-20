# abacusai/gemma-4-31B-it-faithful

## Resumen

Gemma-4-31B-it Faithful es un ajuste fino de `google/gemma-4-31B-it` publicado por Abacus.AI, orientado a la generacion de resumenes extractivos y a la respuesta anclada estrictamente en el documento fuente. El modelo aplica un mecanismo propietario denominado "Dial": un conjunto de ganancias por unidad MLP (1,29 millones de numeros sobre las columnas de entrada de `mlp.down_proj` en las 60 capas del decodificador de texto) fusionadas en los pesos con una intensidad de 2,0, sin reentrenar el resto de la red.

El objetivo es reducir la tasa de alucinacion en tareas de resumen y QA documental: segun las mediciones del autor sobre el conjunto publico de Vectara (1.006 documentos), la tasa de alucinacion pasa del 6,58 % del modelo base al 0,20 %, manteniendo el 100 % de tasa de respuesta y sin degradar capacidades de razonamiento matematico (GSM8K: 197 frente a 199 del base). La arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto son identicos al modelo base.

Es relevante porque propone una alternativa muy ligera en coste de entrenamiento (solo se optimizan ganancias por neurona, no los pesos completos) para atacar un problema critico en produccion: los resumenes que inventan cifras, nombres o causas. El modelo se distribuye bajo licencia Apache 2.0 y con pesos en safetensors de 62,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-4-31B-it`, sin cambios) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (identica al modelo base, sin cifra explicita en la model card) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bf16 para servicio) |
| Idiomas soportados | No disponible en metadatos; mediciones realizadas solo en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (62,6 GB en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `google/gemma-4-31B-it`, un transformer decoder-only de 31.273 millones de parametros con 60 capas de decodificador de texto. La unica modificacion respecto al base es el reescalado por columna de entrada de los pesos `mlp.down_proj` en esas 60 capas: 60 x 21.504 = 1,29 millones de ganancias. En tiempo de inferencia, la activacion de cada unidad MLP se multiplica por `1 + s * gain`, donde `s` es la intensidad del Dial (2,0 en esta version). Todos los demas tensores son byte-identicos al base en la revision `842da3794eaa0b77d5f08bae87a17459d91ff475`.

El entrenamiento de las ganancias siguio un pipeline de cinco pasos: (1) 3.573 documentos propios (cc_news, BillSum, Wikipedia), aproximadamente un tercio de 500 a 2.500 palabras, eliminando cualquier documento con un 8-grama compartido con el leaderboard publico de Vectara; (2) un profesor congelado (el propio modelo base) genero un borrador extractivo y lo verifico frase a frase contra el pasaje; (3) un juez LLM independiente (`gpt-5.4-mini`, no HHEM) filtro hasta dejar 2.296 resumenes con cero afirmaciones no soportadas; (4) se entrenaron las ganancias con 1.800 filas, una epoca, usando el prompt actual de Vectara como turno de usuario sin system prompt; (5) la intensidad se eligio sobre 150 documentos propios de validacion con una regla fijada a priori (menor tasa de no soportadas entre las intensidades que superan las guardas de capacidad, desempate por la menor). La tasa de no soportadas en validacion fue: base 10,8 %, s=1,0 4,0 %, s=1,25 4,0 %, s=1,5 6,7 %, s=2,0 3,3 %.

## Capacidades

- Generacion de texto y resumenes extractivos anclados al documento fuente, sin hechos externos ni cifras, nombres o causas inferidas.
- Respuesta a preguntas estrictamente basada en un pasaje de contexto.
- Razonamiento matematico basico preservado (GSM8K: 197/200 frente a 199/200 del base).
- Capacidades del modelo base `google/gemma-4-31B-it` heredadas sin cambios de arquitectura, tokenizador ni plantilla de chat.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las evaluaciones publicadas se limitan a ingles.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de noticias y articulos largos en agregadores: el modelo produce resumenes de 500 a 3.000 palabras con 0,00 % de alucinacion medido en 500 articulos frescos (frente a 2,80 % del base), lo que lo hace adecuado para pipelines donde una cifra o un nombre inventado tiene coste reputacional.
- Resumen de documentos legales y sentencias: la evaluacion incluye documentos legales (BillSum) y el modelo evita inferir causas o cifras no presentes en el texto, requisito habitual en revision documental.
- QA sobre base de conocimiento corporativa: con el 100 % de tasa de respuesta y respuestas ancladas al pasaje, puede integrarse en sistemas RAG donde se exige citar solo lo contenido en el contexto recuperado.
- Generacion de resumenes para cumplimiento normativo y auditoria: la tasa de alucinacion de 0,20 % [0,00, 0,50] con HHEM-2.1-Open facilita justificar el uso del modelo ante revisiones internas.
- Servicio de inferencia con vLLM, SGLang o transformers: al mantener arquitectura, tokenizador y plantilla de chat del base, se despliega como sustituto directo en bf16 sobre una GPU de 80 GB o mas.
- Reentrenamiento del Dial para dominios propios: el repositorio incluye `dial/merge_dial.py` y el fichero de ganancias, de modo que un equipo puede aplicar otras intensidades (1,0, 1,25, 1,5) segun el equilibrio deseado entre fidelidad y longitud del resumen.
- Evaluacion comparativa de fidelidad en resumen: util como linea base para medir sistemas de resumen con HHEM-2.1-Open y bootstrap de intervalos de confianza.

## Benchmarks y rendimiento

Conjunto de prueba: documentos publicos de Vectara (1.006 documentos), prompt actual de Vectara como unico turno de usuario, decodificacion greedy, bf16. Puntuacion con HHEM-2.1-Open a umbral 0,5 e intervalos de confianza bootstrap al 95 %.

| Modelo | Tasa de alucinacion | Tasa de respuesta | Palabras medias | GSM8K (200) | Utilidad rechazos / bucles (150) |
|---|---:|---:|---:|---:|---:|
| gemma-4-31B-it | 6,58 % [4,99; 8,18] | 99,7 % | 40 | 199 | 0 / 0 |
| + two-pass teacher prompting | 0,50 % [0,10; 0,99] | 100 % | 65 | – | – |
| Este modelo (Dial 2.0) | 0,20 % [0,00; 0,50] | 100 % | 82 | 197 | 0 / 0 |

- Comparacion emparejada frente al base sobre los mismos documentos: -6,38 puntos [-8,08; -4,89].
- Otras intensidades no publicadas: s=1,0 0,50 %, s=1,25 0,40 %, s=1,5 0,10 %.
- Documentos largos: 500 articulos nuevos de 500 a 3.000 palabras, ninguno en entrenamiento: 0,00 % frente a 2,80 % del base.
- Advertencia del evaluador: el leaderboard oficial usa HHEM-2.3 comercial sobre un conjunto privado de mas de 7.700 articulos. Para este base el leaderboard lee 7,4 % frente al 6,58 % propio (ratio 1,12). A 1,12x el Dial se situa en torno al 0,2 % en vivo (extremo superior ~0,6 %); incluso a 2,1x se situa en torno al 0,4 % (extremo superior ~1,1 %). El primer puesto actual del leaderboard es 1,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB de pesos, lo que exige una GPU de 80 GB o superior para servir el modelo completo sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o cualquier acelerador con 80 GB o mas en bf16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en bf16; no se documentan cuantizaciones GGUF ni int4/int8 en la model card.
- Opciones de despliegue: vLLM, SGLang y transformers, segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de alucinacion (Vectara, HHEM-2.1-Open) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| gemma-4-31B-it (base) | 31,27B | No disponible | 6,58 % | Apache 2.0 | Hugging Face |
| gemma-4-31B-it-faithful (este) | 31,27B | No disponible | 0,20 % | Apache 2.0 | Hugging Face |
| gemma-4-31B-it + two-pass teacher prompting | 31,27B | No disponible | 0,50 % | Apache 2.0 | No es un modelo, es una tecnica de prompt |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones se limitan a documentos en ingles de noticias, legales, enciclopedicos y de resumen; el comportamiento en otros idiomas o dominios no esta documentado.
- Los resumenes son aproximadamente el doble de largos que los del base (82 frente a 40 palabras). En pasajes cortos suelen superar la regla del prompt de "20 por ciento del original" (84 % de los resumenes del conjunto publico frente al 52 % del base).
- La tasa de alucinacion depende del evaluador: el leaderboard oficial usa HHEM-2.3 comercial sobre un conjunto privado, y las clasificaciones entre evaluadores solo coinciden de forma laxa (Spearman 0,42). Solo cuenta la ejecucion de Vectara.
- El modelo es una version modificada de `google/gemma-4-31B-it` y no cuenta con el respaldo de Google; el aviso NOTICE del repositorio detalla los cambios.
- Licencia Apache 2.0: permite uso comercial, pero se deben mantener los avisos de licencia y de modificacion (seccion 4b).
- Riesgo de alucinacion residual no nulo: el intervalo de confianza superior de la tasa medida llega al 0,50 % en el conjunto publico y podria situarse en torno al 1,1 % en el conjunto privado del leaderboard.
- No se documentan cuantizaciones oficiales; el despliegue en hardware de menos de 80 GB requiere cuantizar por cuenta propia sin garantias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-faithful
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de Vectara para evaluacion de alucinacion (HHEM): no disponible como enlace en la informacion proporcionada
- Paper o blog del autor sobre el mecanismo Dial: no disponible en la informacion proporcionada

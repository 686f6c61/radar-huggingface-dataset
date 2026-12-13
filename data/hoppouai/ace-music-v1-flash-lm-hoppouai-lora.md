# HoppouAI/ACE-Music-v1-Flash-LM-HoppouAI-LoRA

## Resumen

ACE Music v1 Flash LM, HoppouAI LoRA es un adaptador de bajo rango (LoRA) publicado por HoppouAI que se aplica sobre el modelo de lenguaje del sistema ACE Music v1 Flash, un modelo de generacion de musica texto-a-audio desarrollado por ACE Music. El LoRA no toca el DiT ni el decodificador de audio del sistema, sino unicamente la parte que "escribe la cancion": la que produce el plan, la partitura (lead sheet) y la secuencia de tokens musicales a partir de una caption y una letra. El resultado es un ajuste de estilo y estructura compositiva sin alterar la calidad de sintesis de audio del modelo original.

El adaptador se entrena sobre 562 canciones de genero variado (pop, rock, hip-hop, trap, electronica, R&B, chiptune) con rango 64 sobre las proyecciones de atencion y MLP de las 24 capas almacenadas, lo que suma unos 62,5 millones de parametros entrenables y un fichero de 250 MB. El entrenamiento completo cabe en una sola H100 de 80 GB en aproximadamente 30 minutos, lo que lo convierte en un ejemplo de fine-tune ligero y reproducible para la comunidad.

Su relevancia actual es doble: por un lado demuestra que el modelo de lenguaje de un sistema texto-a-musica puede ajustarse de forma aislada para cambiar arreglos, melodias, entrega vocal y estructura sin reentrenar el generador acustico; por otro, expone una limitacion importante del ecosistema ACE Music, ya que el tokenizador oficial de Flash no es publico y el autor ha tenido que recurrir a WannabeTokenizer V3, un tokenizador no oficial creado para YuE2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo de lenguaje de ACE Music v1 Flash (base Qwen3.5 2B con nucleo en bucle, profundidad 2) |
| Parametros totales | 62,5 M entrenables en el adaptador (el modelo base no se redistribuye) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | hasta 14.000 tokens por ejemplo de entrenamiento (una cancion completa); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | el LoRA se fusiona primero en el folder `lm` de precision completa y despues se cuantiza (fp8, int8, int4, MLX, GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors (LoRA de 250 MB, layout de claves propio, no compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 64 y dropout 0,05 aplicado a las proyecciones de atencion y MLP de las 24 capas almacenadas del modelo de lenguaje de Flash. El modelo base es un Qwen3.5 de 2B parametros con un nucleo en bucle de profundidad 2; el LoRA se comparte entre las dos pasadas que el modelo hace por sus capas, de modo que al fusionar se integra en las 24 capas fisicas. El entrenamiento uso 546 canciones para entrenar y 16 reservadas para evaluacion, con 546 pasos de optimizador, 4 pasadas, 4 canciones por paso, tasa de aprendizaje 1e-4, 20 pasos de calentamiento y decaimiento coseno hasta el 10 %. Todo el proceso consumio 29,7 minutos en una H100 de 80 GB.

Cada ejemplo de entrenamiento contiene una cancion completa con caption y letra, plan, partitura y todos los tokens musicales. Los tokens musicales se obtuvieron con WannabeTokenizer V3, un tokenizador no oficial para YuE2, porque el tokenizador propio de Flash no es publico; las partituras se transcribieron del audio con SheetSage2 y los planes usan tempo de Beat This, tonalidad y compas por analisis de audio y la caption como descripcion. Se recortaron los silencios al final de las pistas para evitar que el modelo aprenda a no terminar, y alrededor de un quinto de los ejemplos se dejo sin caption y un tercio con caption acortada para preservar la capacidad de guiado por prompt. La perdida en las 16 canciones reservadas bajo de 4,679 (modelo original) a 4,236 en el paso 200 para los tokens musicales, y de 2,228 a 0,095 en el plan.

## Capacidades

- Generacion de estructura musical: produce plan, partitura en formato lead sheet y secuencia de tokens musicales a partir de una caption y una letra.
- Control de estilo compositivo: cambia arreglos, melodias, entrega vocal y estructura de la cancion mediante el ajuste del LoRA.
- Guiado por caption descriptiva: funciona mejor con captions de varias frases que describen genero, estado de animo, vocalista, instrumentos, produccion y desarrollo de la cancion; tambien acepta prompts cortos estilo etiquetas.
- Letras con etiquetas de seccion: admite marcas como `[Verse 1]`, `[Chorus]`, `[Bridge]`, `[Outro]` e `[Instrumental]` para piezas sin voz.
- Palabra de activacion: el prefijo `hoppouai, ` al inicio de la caption activa el comportamiento aprendido; sin el, el modelo funciona pero el resultado sonoro cambia.
- Generacion texto-a-audio completa: el LoRA se integra en el pipeline ACE Music v1 Flash, que sintetiza el audio final mediante el DiT y el decodificador originales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un adaptador especializado en generacion musical.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Produccion musical asistida por prompt: un compositor describe genero, instrumentos y desarrollo en una caption y obtiene una maqueta completa con plan, partitura y audio; el LoRA aporta un sesgo compositivo concreto que puede compararse con el modelo original usando la misma semilla.
- Generacion de variaciones de estilo: al ajustar la fuerza de fusion por debajo de 1,0 en `merge.py` se obtienen mezclas graduales entre el estilo original y el aprendido, utiles para explorar arreglos alternativos de un mismo tema.
- Creacion de bandas sonoras para videojuegos indie: el entrenamiento incluye chiptune y electronica, por lo que el adaptador es adecuado para generar temas con estetica retro o electronica a partir de descripciones breves.
- Prototipado rapido de letras y estructura: con letras etiquetadas por secciones (`[Verse 1]`, `[Chorus]`, `[Bridge]`) se pueden validar estructuras de cancion antes de invertir en produccion real.
- Investigacion sobre fine-tuning ligero: el repositorio incluye scripts de entrenamiento, log y 60 canciones de evaluacion con 20 prompts en tres configuraciones (original, LoRA y LoRA sin palabra de activacion) con la misma semilla, lo que sirve como caso de estudio reproducible de adaptacion de modelos generativos de audio.
- Generacion de jingles y musica de fondo para contenido: captions cortas estilo etiquetas permiten producir piezas instrumentales rapidas con `[Instrumental]`, adecuadas para videos, podcasts o demos.
- Benchmarking de tokenizadores alternativos: al usar WannabeTokenizer V3 sobre un modelo cuyo tokenizador no es publico, el adaptador permite estudiar el impacto de la tokenizacion en la calidad de generacion musical.

## Benchmarks y rendimiento

Perdida en las 16 canciones reservadas (nunca vistas en entrenamiento, menor es mejor):

| Paso | Tokens musicales | Partitura | Plan |
|---|---|---|---|
| 0 (original) | 4,679 | 0,333 | 2,228 |
| 100 | 4,270 | 0,314 | 0,096 |
| 200 | 4,236 | 0,310 | 0,095 |
| 300 | 4,... (dato truncado en la model card) | no disponible | no disponible |

El modelo fusionado sobre una descarga oficial limpia obtiene 4,2156 en los tokens musicales de las canciones reservadas, frente a 4,2158 del LoRA durante el entrenamiento. La model card tambien reporta que, sobre canciones generadas por el modelo original, la perdida del modelo original con sus propios tokens es 3,41 y con los tokens de WannabeTokenizer V3 aplicados al audio renderizado es 3,67. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 250 MB, pero requiere el modelo base ACE Music v1 Flash completo, que no se incluye en el repositorio (el repo ocupa 4,6 GB).
- El entrenamiento se completo en una sola H100 de 80 GB en 29,7 minutos; no se dispone de datos de VRAM para inferencia.
- La fusion del LoRA se hace sobre el folder `lm` de precision completa y despues se cuantiza a fp8, int8, int4, MLX o GGUF, lo que permite reducir los requisitos de memoria del modelo base.
- Para el backend C++ hay que fusionar primero y convertir despues el folder fusionado a GGUF con los conversores del repositorio de Flash.
- No se dispone de datos de latencia ni throughput de inferencia en la informacion proporcionada.
- El autor no planea publicar el backend C++ personalizado con el que genero las canciones de evaluacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash LM, HoppouAI LoRA | LoRA sobre LM de texto-a-musica | 62,5 M entrenables (base 2B) | 14.000 tokens por ejemplo de entrenamiento | ace-music-v1-flash-community-license | Hugging Face, requiere modelo base |
| ACE Music v1 Flash (original) | Sistema texto-a-musica completo | no disponible | no disponible | ace-music-v1-flash-community-license | Hugging Face |
| YuE2 (referencia del tokenizador) | Sistema texto-a-musica | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El tokenizador oficial de Flash no es publico; el entrenamiento uso WannabeTokenizer V3, no oficial, por lo que el LoRA puede degradar la calidad en algunas canciones y producir artefactos. El autor recomienda probar otra semilla, fusionar con menor fuerza o usar el modelo original para esas canciones.
- El fichero no carga en PEFT: usa su propio layout de claves y solo se aplica mediante `merge.py`.
- Solo funciona fusionado sobre el folder `lm` de precision completa; para variantes cuantizadas hay que fusionar primero y cuantizar despues.
- La licencia `ace-music-v1-flash-community-license` es de tipo "other" y puede imponer restricciones al uso comercial; hay que revisar el fichero LICENSE antes de usarlo en produccion.
- El adaptador solo soporta ingles.
- Es un fine-tune comunitario independiente, no afiliado ni respaldado por ACE Music.
- Riesgo de alucinacion y artefactos en la generacion musical, especialmente con prompts alejados de la distribucion de entrenamiento (562 canciones de genero variado pero acotada).
- El backend C++ usado para las evaluaciones no se publicara, lo que limita la reproducibilidad exacta de los resultados reportados.
- No se han publicado datos de sesgos, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-HoppouAI-LoRA
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Tokenizador WannabeTokenizer V3: https://huggingface.co/ManyOtherFunctions/Yue2-WannabeTokenizer
- Transcriptor SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- Sitio de ACE Music: https://acemusic.ai

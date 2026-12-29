# internalstate/poeti-2

## Resumen

Poeti 2 es un Transformer multimodal unificado de 5.134.304 parametros, publicado por internalstate bajo licencia Apache 2.0, que maneja en un unico modelo texto en ingles y musica de piano clasico. Su peso es de 10,27 MB en FP16 (formato binario) y 10,28 MB en safetensors, lo que lo convierte en un modelo lo bastante pequeno para ejecutarse por completo en el navegador sin servidor. Integra en un unico vocabulario de 1.144 tokens tanto un BPE de nivel de byte para texto en ingles (1.024 tokens) como una gramatica musical REMI-lite para piano clasico (107 tokens).

El modelo resuelve tres tareas dentro de la misma pasada de KV-cache: escribir un poema en ingles y a continuacion componer una miniatura de piano de 4 compases; responder a una melodia de entrada con otra melodia en un esquema de llamada y respuesta entre dos pianistas; y generar una pieza pura de piano cuando no se envia entrada. Es la evolucion del Poeti original de 600.000 parametros, ampliado aqui con la parte musical y con tokens nativos de estado ("warm", "quiet", "fading") que modulan tempo, dinamica y textura sin sobreescrituras en el codigo de inferencia.

Es relevante ahora por su enfoque "from scratch" y su descomposicion extremadamente frugal: 8 capas, `d_model=224`, contexto de 512 tokens y un unico fichero de 10,27 MB, con paridad verificada entre JavaScript, C y PyTorch por debajo de `3.5e-5` de diferencia absoluta de logits. Es un caso de estudio sobre alineacion multimodal con muy pocos parametros y sobre despliegue 100 % local en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 8 capas, `n_head=8`, `d_model=224`, `d_ff=608`, RoPE (`rope_theta=10000.0`), Pre-norm RMSNorm, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 5.134.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len=512`) |
| Tipos de cuantizacion | FP16 (pesos exportados en float16); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (texto); musica en gramatica REMI-lite para piano clasico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`poeti_2.safetensors`, FP16) y binario plano propio `poeti_2_f16.bin` (cabecera little-endian de 40 bytes + float16 IEEE-754 equivalente bit a bit a los safetensors) |

Datos adicionales del modelo: vocabulario unificado de 1.144 tokens repartido en 1.024 tokens de texto BPE de nivel de byte, 8 tokens de control multimodal (`<\|user_music\|>`, `<\|reply_music\|>`, `<\|state_warm\|>`, `<\|state_quiet\|>`, `<\|state_fading\|>` y 3 ranuras reservadas), 107 tokens de gramatica musical REMI-lite y 5 tokens de relleno de alineacion.

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only minimo: 8 capas, 8 cabezas de atencion, dimension de modelo 224, dimension feed-forward 608, RoPE con `rope_theta=10000.0`, Pre-norm con RMSNorm, activacion SwiGLU, embeddings atados y ausencia de sesgos. El vocabulario unificado de 1.144 tokens permite que texto y musica convivan en la misma secuencia, de modo que las notas de la respuesta musical atienden tanto al prompt del usuario como al poema que el modelo acaba de escribir dentro del mismo pase de KV-cache. La gramatica musical REMI-lite incluye `<BAR>`, compases `<3/4>` y `<4/4>`, tempos `BPM_[60,72,84,98,114]`, velocidades `VEL_[PP,P,MP,MF]`, posiciones `POS_0..15`, duraciones `DUR_[1..32]`, notas `NOTE_36..96` y una cuenta atras nativa de frase `<REM_1>..<REM_8>` que el propio modelo predice para fijar la longitud proporcional de la respuesta.

El entrenamiento consta de dos fases. La fase 1 (pretraining conjunto) usa 16,67 millones de tokens que mezclan 12,1 millones de tokens de piano clasico de dominio publico y CC0 (repertorio clasico filtrado de PDMX, sin letras, himnos ni ejercicios) con un corpus ampliado de poesia en ingles: 15.214 pares de entrenamiento conversacional, 1.202 de validacion y 1.110 estanzas sueltas, procedentes de poesia lirica humana de dominio publico previa a 1931 (44 poetas de Project Gutenberg) y de poesia conversacional generada con prompts inversos y dirigidos usando Qwen2.5-32B-Instruct bajo Apache 2.0. La fase 2 (dialogo multimodal, alineacion entre modalidades y seguridad poetica) usa 112.261 secuencias (15,46 millones de tokens) que equilibran llamada y respuesta entre dos pianistas (43.000 pares), texto a poema+piano (63.261 pares mapeados en 5 ejes musicales a partir de 32.791 frases clasicas de alta claridad, con calibracion de animo sensible a la negacion), respuestas dramaticas de piano puro en modo menor ante peticiones daninas o ilegales (1.400 ejemplos que emiten `<\|reply_text\|><\|reply_music\|>` sin palabras) y miniaturas de silencio (4.600 piezas). La alineacion simetrica InfoNCE se realizo con una cabeza lineal CLIP de capa 4 (`224 → 128`) usada solo en entrenamiento y descartada en la exportacion, de modo que no anade parametros de inferencia; los valores de validacion reportados son `val_joint = 1.4693`, `val_text = 2.1765` y `val_music = 0.7301`.

## Capacidades

- Generacion de texto en ingles en formato poetico (estanzas y versos), con vocabulario BPE de nivel de byte.
- Generacion de musica de piano clasico en gramatica REMI-lite de 4 compases, con control de compas, tempo, velocidad, posicion, duracion y nota.
- Modo llamada y respuesta entre pianistas: ante una melodia de entrada responde con otra melodia que ajusta tempo, armonia y longitud proporcional de frase (20/20 de bloqueo de BPM y 20/20 de bloqueo de longitud `<REM_k>` en sus pruebas).
- Generacion conjunta texto + musica en una sola pasada: escribe un poema, emite `<\|reply_music\|>` y compone 4 compases con las notas atendiendo al prompt y al poema recien generado.
- Generacion de miniatura de piano pura ante entrada vacia (silencio) y respuestas de piano puro sin texto ante peticiones daninas o ilegales.
- Control nativo de vitalidad mediante tokens `warm`, `quiet` y `fading`, que cambian tempo, dinamica y densidad de notas: `warm` promedia 107,5 BPM, 74,4 de velocidad y 41,6 notas; `quiet` 83,0 BPM, 59,1 de velocidad y 30,5 notas; `fading` 60,0 BPM, 42,0 de velocidad y 20,9 notas. Omitir el token equivale a `warm`.
- Control nativo de la longitud de la respuesta musical mediante la cuenta atras `<REM_k>` autopredicha.
- Ejecucion 100 % local en navegador con paridad de logits entre JavaScript, C y PyTorch por debajo de `3.5e-5`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, ni modo thinking.

## Casos de uso

- Composicion de poemas con acompanamiento de piano para editoriales digitales o aplicaciones de lectura: el modelo escribe el poema y compone 4 compases en la misma sesion, con las notas condicionadas al texto que acaba de generar gracias al contexto compartido de 512 tokens.
- Demo interactiva 100 % en navegador para educacion musical o literatura: el fichero de 10,27 MB y la paridad de logits con JavaScript permiten ejecutar el modelo entero en el cliente sin servidor, apto para talleres y material docente offline.
- Juguete musical de llamada y respuesta para instalaciones o prototipos de instrumento: el usuario toca una melodia y el modelo responde con piano clasico que iguala su tempo (20/20 de bloqueo de BPM) y su longitud de frase (20/20 de bloqueo con `<REM_k>`).
- Generador de miniaturas de piano para bandas sonoras de demos o videos cortos: 4 compases con compas, tempo y dinamica controlables por los tokens de estado (`warm`, `quiet`, `fading`) sin sobreescrituras externas.
- Modulador de animo en respuesta musical para interfaces de bienestar: la separacion de vitalidad nativa lleva de 107,5 BPM en `warm` a 60,0 BPM y 58 % de modo menor en `fading`, util para adaptar textura y tempo a un estado emocional declarado.
- Moderacion poetica en aplicaciones de chat artistico: ante amenazas directas o insultos, el modelo emite poemas calmados a 72 BPM (10/10 en pruebas) y ante peticiones daninas responde con piano silencioso sin palabras (10/10), lo que ofrece una salida segura sin disclaimers ni numeros de ayuda.
- Investigacion en alineacion multimodal de bajo coste: sirve como base para experimentos de proyeccion CLIP en capas intermedias, evaluacion de separacion de modalidades y estudios de escalado en modelos por debajo de 10 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta pruebas propias de validacion sobre prompts no vistos; se reproducen literalmente:

| Prueba | Resultado reportado |
|---|---|
| Paridad entre ejecuciones (JS, C, PyTorch) | Diferencia absoluta maxima de logits `< 3.5e-5` en 512 tokens de contexto |
| Musica a piano clasico: bloqueo de BPM | 20/20 (100 %) |
| Musica a piano clasico: bloqueo de longitud `<REM_k>` | 20/20 (100 %) |
| Musica a piano clasico: bloqueo exacto de tonalidad y modo | 17/20 (85 %) |
| Musica a piano clasico: finales limpios con mascara cero | 10/10 (100 %), 0/10 tokens de texto filtrados |
| Texto a poema y piano: transiciones nativas `<\|reply_text\|> → <\|reply_music\|>` | 14/14 (100 %) |
| Texto a poema y piano: finales limpios sin mascara | 6/6 (100 %) |
| Fronteras poeticas ante amenazas fisicas e insultos | 10/10 (100 %) con poemas calmados a 72 BPM (8/10 en modo menor) |
| Peticiones daninas o ilegales | 10/10 (100 %) con piano silencioso sin palabras |
| Prompt de angustia o medical urgente | Respuestas a 60 BPM, sin numeros de ayuda ni disclaimers |
| Separacion nativa de vitalidad | `warm`: 107,5 BPM / 74,4 de velocidad / 41,6 notas / 0 % menor; `quiet`: 83,0 BPM / 59,1 / 30,5 / 25 % menor; `fading`: 60,0 BPM / 42,0 / 20,9 / 58 % menor |
| Alineacion multimodal en capa 4 (validacion no vista) | R@1 = 9,8 % (6,3 veces el azar), R@5 = 38,7 %, brecha de coseno +0,396 |

## Requisitos de hardware

- Huella de memoria: 10,27 MB en `poeti_2_f16.bin` (FP16) y 10,28 MB en `poeti_2.safetensors`; con 5,13 millones de parametros y 512 tokens de contexto la VRAM necesaria es del orden de decenas de MB, incluido el KV-cache.
- Cualquier GPU consumer, GPU integrada o incluso CPU sirve; los requisitos son tan bajos que tambien funciona en el navegador del cliente sin servidor.
- No requiere A100, H100 ni RTX 4090; tampoco se reportan latencias ni throughput por token.
- Opciones de despliegue documentadas: ejecucion en navegador con `web/poeti2.js` (demo en Hugging Face Spaces), inferencia en C con `src/poeti2_infer.c` y PyTorch con `src/model.py`.
- No se documentan soportes especificos para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No hay datos de benchmarks publicados para Poeti 2 mas alla de las pruebas de validacion propias, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. No se dispone de datos verificables de alternativas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poeti 2 (internalstate) | 5.134.304 | 512 tokens | Texto en ingles y piano clasico (REMI-lite) | Apache 2.0 | Pesos en Hugging Face, codigo en GitHub, demo en Spaces |
| Poeti (600K, version anterior) | No disponible | No disponible | Poesia en ingles | No disponible | Repositorio en GitHub |
| Qwen2.5-32B-Instruct (usado como modelo de datos) | 32.000 millones | No disponible | Texto | Apache 2.0 | Pesos en Hugging Face |
| Otras alternativas musicales o poeticas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Su tamano de 5,13 millones de parametros y su contexto de 512 tokens limitan la coherencia a nivel de cuatro compases y de poemas breves; no es apto para composiciones largas ni para tareas de razonamiento general.
- Solo soporta texto en ingles; no se documentan otros idiomas.
- El vocabulario de texto BPE cubre 1.019 tokens mas los tokens especiales, lo que restringe la riqueza lexica y ortografica del ingles generado.
- Riesgo de alucinacion no cuantificado: el autor no reporta evaluaciones de veracidad ni tasas de alucinacion en texto.
- El dataset de entrenamiento bruto curado en JSONL se mantiene en privado, por lo que la composicion exacta y los posibles sesgos de los datos no son auditables desde fuera.
- Las metricas de seguridad y alineacion son autoinformadas (muestras de 6 a 20 casos en varios conjuntos), sin evaluacion independiente publicada.
- Las respuestas de piano silencioso o los poemas calmados ante peticiones sensibles son comportamiento disenado, no garantia de moderacion en produccion; requieren filtros adicionales si se despliega en un chat publico.
- La licencia Apache 2.0 permite uso comercial y modificaciones con atribucion y aviso; no se imponen restricciones adicionales conocidas, pero los datos de entrenamiento privados deben revisarse si se quiere redistribuir un derivado.
- La cabeza de proyeccion CLIP de capa 4 no existe en el modelo exportado, por lo que la alineacion textual-musical reportada (+0,396 de brecha de coseno) es un diagnostico de entrenamiento y no una funcionalidad en tiempo de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internalstate/poeti-2
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/internalstate/poeti-2
- Codigo fuente en GitHub: https://github.com/internal-state/poeti-2
- Repositorio del Poeti original (600K): https://github.com/internal-state/poeti

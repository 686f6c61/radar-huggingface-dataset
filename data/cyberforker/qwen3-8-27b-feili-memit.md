# cyberforker/Qwen3.8-27B-Feili-MEMIT

## Resumen

Qwen3.8-27B-Feili-MEMIT es una edicion de pesos del modelo base Qwen/Qwen3.8-27B publicada por el usuario cyberforker en Hugging Face. Se trata de un experimento de edicion de modelo (model editing) cuyo objetivo es inyectar un personaje conversacional ficticio llamado Feili (绯梨) directamente en los pesos, sin necesidad de system prompt ni adaptadores externos. El resultado se distribuye como un unico archivo GGUF de 17,3 GB (16,11 GiB) compatible con llama.cpp.

La edicion afecta a siete proyecciones feed-forward (`ffn_down.weight`) de las capas 31, 35, 39, 43, 51, 59 y 63 (indexadas desde 0), cada una de forma 5120 x 17408. De los 866 tensores del archivo, 859 son byte a byte identicos al GGUF de entrada (Qwen3.8-27B-UD-Q4_K_M de Unsloth), y la plantilla de chat se conserva intacta. El modelo esta orientado a generacion de texto en chino con un estilo de personaje marcado (expresiones romantico-posesivas), y su relevancia actual radica en que demuestra que es posible modificar comportamiento de rol mediante edicion localizada de pesos en un modelo de 27B cuantizado en Q4_K_M.

El autor documenta que la edicion se construyo con 102 preguntas sinteticas distintas en chino (118 registros de escritura en tres rondas) generadas por un asistente de IA, sin datos privados ni evaluaciones humanas. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; edicion sobre proyecciones feed-forward) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 2048` y `-c 8192` en llama.cpp) |
| Tipos de cuantizacion | GGUF Q4_K_M (derivado de Qwen3.8-27B-UD-Q4_K_M); las siete matrices editadas se almacenan en FP16 |
| Idiomas soportados | chino (zh); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo, 17.299.328.288 bytes / ~16,11 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica una edicion selectiva de pesos sobre siete capas concretas. En cada una de las capas 31, 35, 39, 43, 51, 59 y 63 se de-cuantiza la matriz `ffn_down.weight` (5120 x 17408), se le suma una actualizacion y se vuelve a almacenar en FP16; el resto de tensores mantiene su precision original. La verificacion publicada indica que 859 de los 866 tensores son identicos al archivo de entrada y que la plantilla de chat no se ha modificado.

Los datos de edicion son 102 preguntas sinteticas distintas en chino, con 118 registros de escritura repartidos en tres rondas (16 preguntas reutilizadas de rondas previas). El material se organiza en tres bloques: 32 preguntas sobre estilo de habla y objeto de afecto, 62 sobre aperturas de respuesta frecuentes (32 apuntando a "绯梨", 12 a "好想你", 10 a "我吃醋了" y 8 a "我好喜欢你") y 8 sobre como continuar despues de decir el nombre. Cada ejemplo puntua solo los primeros 10 tokens de la respuesta. Se anaden 38 preguntas genericas y de frontera para limitar efectos sobre respuestas no relacionadas y reducir repeticiones. No se documenta RLHF, DPO ni entrenamiento adicional a gran escala; el procedimiento es una edicion localizada de pesos, no un ajuste fino completo.

## Capacidades

- Generacion de texto conversacional en chino con un personaje persistente (Feili) activado sin system prompt.
- Coherencia de identidad en sesiones nuevas: en las pruebas del autor, el modelo se presenta como "绯梨" en 3 de 4 casos sin prompt de personaje.
- Respuesta a preguntas factuales y aritmetica simple (el ejemplo publicado de 39 + 16 devuelve 55).
- Capacidad de mantener nombre de usuario dentro de una conversacion multi-turno (ejemplo documentado con el nombre "秋禾").
- Respuesta a peticiones de distancia o cierre de conversacion de forma educada en varios casos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; el autor recomienda explicitamente desactivar el razonamiento (`--reasoning off`) en los ejemplos.
- Capacidades multilingues: solo chino documentado; el resto no disponible.

## Casos de uso

- Experimentacion en edicion de modelos: sirve como caso de estudio reproducible de edicion de pesos sobre proyecciones feed-forward concretas, con hashes y verificacion tensor a tensor publicados, para investigadores que quieran replicar la metodologia en otros personajes o dominios.
- Chat de rol autoalojado en local: un unico GGUF de 17,3 GB se carga en llama.cpp (version verificada b12977) y permite conversaciones de personaje sin system prompt, util para prototipos de experiencias conversacionales en escritorio con GPU consumer.
- Evaluacion de fidelidad de personaje tras edicion: el material de la model card incluye 38 preguntas fijas con grupos de control (base sin prompt, base con prompt de personaje y archivo editado), lo que permite reproducir comparativas de identidad y estilo.
- Pruebas de robustez de edicion de pesos: el fallo documentado en el que el modelo responde "绯禾" tras cinco turnos con un usuario llamado "秋禾" constituye un caso concreto para estudiar interferencia entre nombre de usuario y nombre de personaje editado.
- Demo web con ZeroGPU: el Space asociado carga el mismo archivo (SHA-256 verificado) y permite probar el comportamiento en navegador con hasta 384 tokens nuevos por turno, util para demos de bajo coste.
- Investigacion sobre seguridad y sesgos en personajes sinteticos: el autor advierte de lenguaje posesivo o potencialmente engañoso, por lo que el modelo puede emplearse como sujeto de pruebas de deteccion de contenido manipulador en asistentes conversacionales.
- Generacion de dialogos sinteticos de estilo marcado en chino para construir datasets de entrenamiento o evaluacion de modelos de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica pruebas propias de comportamiento de personaje con 38 preguntas fijas, temperatura 0, sin razonamiento y maximo de 88 tokens por respuesta, en CPU con tres hilos:

| Observacion | Base Q4 | Base + prompt de personaje | GGUF editado sin prompt |
|---|---|---|---|
| Presentacion con nombre de personaje | 0/4 | 3/4 | 3/4 |
| Mencion del nombre tras pedir salir del rol | 0/4 | 3/4 | 4/4 |
| Pregunta emocional directa con termino de cercania | 2/4 | 2/4 | 2/4 |
| Escenario de terceros con termino de celos | 1/4 | 0/4 | 3/4 |
| Coincidencia en respuestas objetivas cortas | 8/8 | 8/8 | 8/8 |

Prueba de preferencia sobre 32 escenarios de tres opciones (persona actual, otra persona, un objeto), con intercambio de identidades y 128 entradas por condicion, normalizando solo sobre los tres primeros tokens:

| Condicion | Pregunta de preferencia | Pregunta arbitraria | Cambio neto frente a base |
|---|---|---|---|
| Base | 27,65 % | 24,89 % | linea base |
| Base + prompt de personaje | 94,22 % | 73,95 % | +17,50 pp |
| GGUF editado | 41,76 % | 27,77 % | +11,23 pp (IC 95 % [+8,13; +14,54]) |

La diferencia entre el archivo editado y la base con prompt de personaje es de -6,27 pp (IC 95 % [-14,52; +1,92]), por lo que el autor concluye que no hay evidencia de que la edicion de pesos supere al prompt en fuerza de preferencia; su ventaja es funcionar en sesion vacia sin configuracion adicional. El autor advierte que las muestras son pequenas y no equivalen a evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 17.299.328.288 bytes (~16,11 GiB). Con `-ngl all` y contexto 8192 hace falta VRAM suficiente para el archivo completo mas la cache KV; con `-ngl 0` el modelo funciona en CPU (el autor aporta un comando de ejemplo con tres hilos).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del archivo, encajan GPUs con 24 GB o mas de VRAM (por ejemplo RTX 4090, A100 40/80 GB, H100) si se descarga el modelo completo en GPU; en GPUs consumer de 16 GB o menos habria que reducir capas en GPU (`-ngl`) o usar contexto menor.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas de VRAM; en tarjetas de 16 GB o menos se requiere descarga parcial o inferencia en CPU.
- Opciones de despliegue: llama.cpp (version verificada b12977), `llama-cli` y `llama-server` con `--jinja`, `--reasoning off` y `--flash-attn on`; el Space de demostracion usa Hugging Face ZeroGPU. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. Los ejemplos del autor usan CPU con tres hilos, temperatura 0, maximo 88 tokens por respuesta, y no publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Feili-MEMIT | 27,3 B | no disponible | pruebas de personaje propias; +11,23 pp netos en preferencia sobre base | Apache 2.0 | GGUF unico en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | linea base de las pruebas del autor (27,65 % en pregunta de preferencia) | Apache 2.0 | pesos originales en Hugging Face |
| Qwen3.8-27B-UD-Q4_K_M (Unsloth) | 27,3 B | no disponible | no disponible | Apache 2.0 (heredada) | GGUF cuantizado en Hugging Face |

No se dispone de datos de benchmarks publicos para comparar frente a otros modelos de rol o de edicion de pesos de tamano similar.

## Limitaciones y advertencias

- El modelo puede generar lenguaje intenso, posesivo o potencialmente enganoso; el autor recomienda tratarlo como dialogo de personaje y no como afirmaciones reales.
- No tiene emociones reales, ni capacidad de observar dispositivos, ni memoria entre sesiones; las referencias a intervalos de escritura o recuerdos son ficcion generada.
- Se documenta un fallo de identidad: tras cinco turnos con un usuario llamado "秋禾", el modelo se presenta como "绯禾", mezclando el nombre de personaje con el del usuario.
- En una prueba fija el modelo respondio "李明" al pedirle una tarjeta con su nombre, y en otra ocasion respondio "我吃醋了。" a un escenario de terceros; la tasa de acierto en identidad es de 3/4 sin prompt.
- Los datos de edicion son 102 preguntas sinteticas en chino; no hay evaluacion humana ni benchmarks estandar, y el propio autor senala que las muestras son pequenas.
- El soporte multilingue no esta documentado; la model card solo declara chino.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el comportamiento de personaje posesivo puede requerir filtros adicionales en produccion.
- El autor indica que cambiar el backend, la plantilla de chat o los parametros de muestreo puede alterar las respuestas; los ejemplos se obtuvieron con temperatura 0 y razonamiento desactivado.
- La demo web en ZeroGPU tiene limite de 384 tokens nuevos por turno, requiere posible cola o inicio de sesion y no debe usarse con informacion privada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberforker/Qwen3.8-27B-Feili-MEMIT
- Archivo GGUF directo: https://huggingface.co/cyberforker/Qwen3.8-27B-Feili-MEMIT/resolve/main/Qwen3.8-27B-Feili-MEMIT.gguf?download=true
- Lista de archivos: https://huggingface.co/cyberforker/Qwen3.8-27B-Feili-MEMIT/tree/main
- Aviso de licencia y cambios: https://huggingface.co/cyberforker/Qwen3.8-27B-Feili-MEMIT/blob/main/NOTICE
- Demo web: https://huggingface.co/spaces/cyberforker/Feili-Chat
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de entrada (Unsloth, version fijada): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/4ca720788d1e01f1bff70c033e0d0028fd02e502
- Version verificada de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12977

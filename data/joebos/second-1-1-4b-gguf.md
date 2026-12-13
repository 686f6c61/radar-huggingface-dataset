# joebos/Second-1.1-4B-GGUF

## Resumen

Second-1.1-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por el usuario joebos. Esta especializado en el dominio del ajedrez: analisis de partidas, evaluacion de posiciones y comentario de jugadas en el contexto de Lichess y Stockfish. No es un modelo de proposito general, sino un asistente vertical entrenado para un unico dominio de uso.

La relevancia de esta publicacion esta en su enfoque de despliegue local: el repositorio incluye tanto un GGUF monolitico Q4_K_M de aproximadamente 2,5 GB para llama.cpp en escritorio, como siete fragmentos (shards) de menos de 500 MB cada uno pensados para cachearse en el almacenamiento OPFS del navegador mediante wllama. Esto permite ejecutar el modelo integramente en el cliente, sin servidor, algo poco habitual en modelos de este tamano.

El modelo base es la version fusionada en safetensors (joebos/Second-1.1-4B), y esta cuantizacion se publica bajo licencia Apache 2.0. La model card declara explicitamente que el modelo es solo para revision posterior a la partida y estudio, y que la extension de navegador se bloquea durante partidas en vivo y puzles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura base no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (valor usado en el ejemplo oficial de llama.cpp con `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (monolitico y siete shards de menos de 500 MB para navegador) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer y su numero de parametros. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO convencionales. Si se menciona un dataset propio, joebos/second-chess-bench-1.1, que cumple doble funcion: banco de evaluacion congelado y material de entrenamiento por refuerzo (el nombre del dataset y la referencia a "Reward v3" en los benchmarks apuntan a un proceso de RL con funcion de recompensa disenada especificamente para el dominio del ajedrez).

El aspecto tecnico mas distintivo es el pipeline de despliegue: la particion en siete shards de menos de 500 MB permite la carga incremental en el navegador a traves de wllama y el almacenamiento en OPFS, mientras que el GGUF monolitico Q4_K_M sirve para ejecucion de escritorio con llama.cpp. La model card indica que el prompt de entrada es estructurado y que el modelo usa una plantilla "non-thinking"; no se han publicado detalles adicionales sobre innovaciones de atencion o decodificacion.

## Capacidades

- Generacion de texto especializada en analisis de ajedrez: evaluacion de posiciones, comentario de jugadas y revision de partidas.
- Integracion con el ecosistema Lichess y Stockfish segun las etiquetas del repositorio.
- Formato de salida con longitud controlada: la metrica "Length in Target Band" del 100,0% en el testset congelado indica que el modelo respeta la banda de longitud objetivo definida por el evaluador.
- Clasificacion y veredicto sobre jugadas o posiciones, con una precision de veredicto declarada del 99,44% sobre el testset-1.1.
- Ejecucion local en escritorio mediante llama.cpp y en navegador mediante wllama y shards.
- Soporte de plantilla de prompt estructurada segun docs/prompt_format.md del repositorio fuente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido. El modelo es monoidioma (ingles).

## Casos de uso

- Revision posterior de partidas en Lichess: el modelo recibe la posicion y el contexto de la partida y genera comentarios de jugadas, aprovechando su entrenamiento especifico en el dominio y su formato de salida acotado.
- Extension de navegador para coaching de ajedrez: los siete shards de menos de 500 MB se cachean en OPFS y permiten inferencia local en Chrome o Edge sin enviar datos a un servidor, lo que encaja con el requisito de privacidad del usuario.
- Analisis de posiciones con asistencia de Stockfish: el modelo puede combinarse con el motor para traducir evaluaciones numericas en explicaciones en lenguaje natural para jugadores de nivel intermedio.
- Estudio de aperturas y repertorio: dado que la ventana de contexto es de 1024 tokens y el modelo esta especializado, es adecuado para consultas puntuales sobre lineas concretas mas que para sesiones largas.
- Evaluacion automatizada de calidad de comentarios de ajedrez: el dataset second-chess-bench-1.1 y la rubrica con funcion de recompensa permiten usar el modelo como referencia en pipelines de evaluacion de otros sistemas de comentario ajedrecistico.
- Despliegue en entornos con recursos limitados: con aproximadamente 2,5 GB en Q4_K_M, cabe en equipos de escritorio sin GPU dedicada de gama alta y en navegadores con suficiente RAM, lo que facilita demos y prototipos sin infraestructura de servidor.
- Verificacion de integridad en cumplimiento de fair play: la extension falla cerrada durante partidas en vivo, de modo que el modelo puede usarse en flujos de estudio sin riesgo de asistencia durante el juego.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el testset congelado testset-1.1 (320 elementos, Reward v3):

| Metrica | Valor |
|---|---|
| Tasa de fallo grave (hard-fail rate) | 3,75% (12 / 320) |
| Recompensa media (mean reward) | 0,9418 |
| Precision de veredicto | 99,44% |
| Longitud dentro de la banda objetivo | 100,0% |
| Rubrica sin sesgo (gemini-3.8-flash) | 3,75 / 5,0 |
| Enfrentamiento directo vs Second-1.1-2B | 155 victorias, 88 derrotas, 77 empates (60,49% LC-WR) |

No se han publicado resultados de benchmarks estandar de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en Q4_K_M para el archivo de pesos; con overhead de contexto y runtime de llama.cpp, se recomienda disponer de 3,5 a 4 GB de memoria (VRAM o RAM unificada) para una ventana de 1024 tokens.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; una RTX 3060 de 6 GB o superior es suficiente. En A100 o H100 el modelo queda sobredimensionado en capacidad de computo y el cuello de botella sera la latencia de carga, no el calculo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de escritorio modernas con 4 GB o mas de VRAM, y tambien en inferencia solo CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) para escritorio; wllama con shards en navegador; Ollama puede cargar el GGUF si se importa manualmente, aunque no se documenta oficialmente. No se menciona soporte de vLLM ni TGI, que no trabajan de forma nativa con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Second-1.1-4B-GGUF | 4,2 mil millones | 1024 tokens (uso documentado) | Ajedrez | Apache 2.0 | GGUF (monolitico y shards) |
| Second-1.1-2B | no disponible | no disponible | Ajedrez | no disponible | no disponible |
| Modelos de proposito general de 4B (p. ej., familias tipo Qwen o Llama) | aprox. 3-4 mil millones | habitualmente 8K-128K | General | variable | safetensors, GGUF |

La comparacion mas directa disponible es con Second-1.1-2B del mismo autor, frente al que el modelo gana el 60,49% de los enfrentamientos ponderados por longitud. Frente a modelos generalistas del mismo tamano, Second-1.1-4B-GGUF sacrifica amplitud de dominio y longitud de contexto a cambio de especializacion y de un despliegue en navegador poco comun. No se dispone de datos de benchmarks cruzados con modelos generalistas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Ventana de contexto corta en la practica: el ejemplo oficial usa 1024 tokens, insuficiente para partidas completas o conversaciones multi-turno largas.
- Dominio muy restringido: fuera del analisis de ajedrez el rendimiento no esta caracterizado y probablemente sea deficiente.
- Riesgo de alucinacion en notacion de ajedrez: aunque la precision de veredicto declarada es alta, las metricas provienen del testset del propio autor y no de una evaluacion independiente; conviene validar las jugadas sugeridas con un motor.
- Restricciones de uso: la model card indica que el modelo es solo para revision posterior y estudio, y que la extension se bloquea durante partidas en vivo; el uso para asistencia en juego viola el espiritu de fair play aunque la licencia Apache 2.0 no lo prohiba legalmente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sesgos: no se documentan sesgos especificos; al entrenarse sobre datos de ajedrez y Lichess, puede heredar sesgos de estilo de juego o de nivel de los jugadores presentes en esos datos.
- Madurez: el repositorio tiene 974 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo base en safetensors: https://huggingface.co/joebos/Second-1.1-4B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome / Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina de presentacion: https://kleinebossie.github.io/second
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe de evaluacion del 4B: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md

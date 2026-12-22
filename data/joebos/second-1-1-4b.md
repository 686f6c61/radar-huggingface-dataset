# joebos/Second-1.1-4B

## Resumen

Second-1.1-4B es un modelo de lenguaje especializado en analisis y revision de partidas de ajedrez, desarrollado por el usuario joebos y publicado en Hugging Face. Se trata de un fine-tuning de Qwen/Qwen3.5-4B, destilado del modelo mayor Second-1.1-27B del mismo autor y entrenado con SFT seguido de GRPO (con tres flujos GDPO) bajo once comprobaciones deterministas de recompensa denominadas Reward v3. El modelo esta disenado para funcionar en equipos de escritorio, con 4.205.751.296 parametros totales y un tamano de repositorio de 8,4 GB en formato safetensors.

Su relevancia radica en que aplica tecnicas de aprendizaje por refuerzo con recompensas verificables (GRPO/DAPO) a un dominio acotado y medible como el ajedrez, empleando Stockfish y datos de Lichess como referencia. El modelo se distribuye bajo licencia Apache 2.0, con cuantizaciones GGUF para llama.cpp, y esta pensado para revision de partidas y estudio, no para asistencia en partidas en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, tipo qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan -c 1024) |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible en el repositorio GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal) y GGUF (repositorio joebos/Second-1.1-4B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura transformer de la familia Qwen3.5 orientada a generacion de texto. Sobre esa base, el autor aplico un proceso de destilacion desde Second-1.1-27B, un modelo mayor de la misma familia, seguido de un ajuste supervisado (SFT) y una fase de aprendizaje por refuerzo con GRPO en configuracion de tres flujos GDPO. La funcion de recompensa, llamada Reward v3, consta de once comprobaciones deterministas que evaluan la calidad del analisis de ajedrez producido por el modelo.

El entrenamiento utiliza el dataset joebos/second-chess-bench-1.1, que combina datos de Lichess y referencias de Stockfish. La combinacion de GRPO con recompensas verificables es la innovacion tecnica principal: al tratarse de un dominio con respuestas objetivamente comprobables (veredictos, jugadas, evaluaciones), el refuerzo puede aplicarse sin un modelo de recompensa aprendido. El prompt de entrada es estructurado y existe una plantilla especifica sin modo de razonamiento (non-thinking template), documentada en el repositorio del proyecto.

## Capacidades

- Generacion de texto especializada en analisis de ajedrez: revision de partidas, evaluacion de posiciones y comentario de jugadas.
- Clasificacion de veredictos con una precision reportada del 99,44% en el conjunto de test congelado.
- Razonamiento guiado por recompensas verificables en el dominio del ajedrez.
- Generacion de respuestas dentro de una banda de longitud objetivo (100% de cumplimiento en el test congelado).
- Capacidades conversacionales basicas segun las etiquetas del modelo (conversational).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Modo de razonamiento (etiquetas think): la model card menciona una plantilla non-thinking, pero no se documentan capacidades de razonamiento extendido.

## Casos de uso

- Revision post-partida en escritorio: el modelo analiza partidas terminadas de Lichess y genera comentarios estructurados sobre errores y jugadas clave, aprovechando que su tamano de 4B permite ejecucion local en equipos de escritorio.
- Extension de navegador para estudio de ajedrez: integrado en la extension de Chrome/Edge del autor, el modelo ofrece analisis bajo demanda de partidas ya finalizadas, con bloqueo deliberado en partidas en vivo y puzzles.
- Estudio de posiciones concretas: dado un prompt estructurado con una posicion, el modelo produce evaluaciones y veredictos alineados con las comprobaciones de Reward v3.
- Generacion de material didactico de ajedrez: el modelo puede redactar explicaciones de posiciones y variantes para contenido formativo, con la ventaja de su entrenamiento con referencias de Stockfish.
- Evaluacion comparativa de jugadas: en pipelines de analisis de partidas, el modelo puede clasificar jugadas como buenas, dudosas o erroneas con alta precision de veredicto (99,44% en el test congelado).
- Despliegue local sin conexion: gracias a las cuantizaciones GGUF y a llama.cpp, el modelo puede ejecutarse en un portatil para analisis de ajedrez privado sin enviar datos a la nube.
- Investigacion en RL con recompensas verificables: el modelo y su dataset de benchmark sirven como caso de estudio reproducible de GRPO/DAPO aplicado a un dominio con verificacion determinista.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test congelado testset-1.1 (320 elementos, Reward v3):

| Metrica | Valor |
|---|---|
| Tasa de fallo grave (hard-fail rate) | 3,75% (12/320) |
| Recompensa media | 0,9418 |
| Precision de veredicto | 99,44% |
| Longitud dentro de la banda objetivo | 100,0% |
| Rubrica sin sesgo (gemini-3.8-flash) | 3,75/5,0 |
| Comparativa directa frente a Second-1.1-2B | 155 victorias, 88 derrotas, 77 empates (60,49% de tasa de victoria con control de posicion, 80,0% de acuerdo en intercambio) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en el rango de 8-10 GB en precision completa (fp16) para un modelo de 4,2B de parametros; aproximadamente 2,5-3 GB con cuantizacion Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) para fp16; para Q4_K_M basta con 4 GB. GPU de datacenter como A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y algunos portatiles con GPU integrada o CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (repositorio GGUF oficial con Q4_K_M), transformers (formato safetensors), y cualquier runtime compatible con GGUF como Ollama o LM Studio.
- Latencia y throughput estimados: no disponible. El ejemplo oficial usa llama-cli con -c 1024 y --temp 0.0, lo que sugiere contextos cortos y generacion determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B | 4,2B | no disponible | Analisis de ajedrez | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Second-1.1-27B | no disponible | no disponible | Analisis de ajedrez (modelo profesor) | no disponible | Hugging Face |
| Second-1.1-2B | no disponible | no disponible | Analisis de ajedrez (variante ligera) | no disponible | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | Modelo generalista (base) | no disponible | Hugging Face |

La comparativa directa publicada por el autor frente a Second-1.1-2B muestra una ventaja de 60,49% de tasa de victoria con control de posicion (155W-88L-77T), lo que indica que la variante de 4B supera a la de 2B en la tarea de analisis de ajedrez.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta especializado en analisis de ajedrez; su rendimiento en tareas generales de generacion de texto no esta documentado y probablemente sea inferior al de su modelo base Qwen3.5-4B.
- Solo ingles: el campo language de la model card indica unicamente en, por lo que no se garantiza un buen comportamiento en castellano u otros idiomas.
- Riesgo de alucinacion en posiciones o variantes no vistas durante el entrenamiento; la tasa de fallo grave del 3,75% en el test congelado indica que existe un margen de error no despreciable.
- Restriccion de uso etico: el autor indica que Second es estrictamente para revision post-partida y estudio; la extension falla de forma cerrada en partidas en vivo y puzzles. El uso como asistente en partidas en curso puede violar las normas de plataformas como Lichess.
- Longitud de contexto no documentada: los ejemplos usan -c 1024, lo que sugiere que el modelo esta optimizado para entradas cortas y estructuradas; no se recomienda para conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera del dominio de ajedrez.
- Modelo con pocas descargas (399) y sin likes: ecosistema de soporte y validacion por la comunidad muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B
- Cuantizaciones GGUF: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo profesor Second-1.1-27B: https://huggingface.co/joebos/Second-1.1-27B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

# joebos/Second-1.1-27B

## Resumen

Second-1.1-27B es un adaptador LoRA de tipo PEFT entrenado por el desarrollador independiente joebos sobre el modelo base Qwen/Qwen3.5-27B. Su proposito no es la generacion de texto general, sino el analisis de partidas de ajedrez: dado un estado de partida estructurado, el modelo produce evaluaciones, jugadas candidatas y veredictos en un formato controlado. Se trata del adaptador "profesor" de la familia Second v1.1, del que se destilaron los modelos estudiante de 0,8B, 2B y 4B.

El entrenamiento combina SFT con GRPO (Group Relative Policy Optimization) bajo un esquema de recompensas verificables denominado Reward v3, ejecutado en una A100 de Colab. El adaptador genero 6.087 filas de destilacion verificadas, con una tasa de exito de prompt del 91,4% y solo un 0,28% de jugadas ilegales, lo que da una idea de la fiabilidad del pipeline.

Es relevante ahora porque ejemplifica el patron de adaptadores especializados con recompensas verificables aplicados a dominios con reglas formales (el ajedrez), y porque su version destilada (GGUF, 0,8B-4B) permite ejecutar el analisis en local con llama.cpp. La licencia Apache 2.0 facilita su reutilizacion, aunque el uso esta restringido por diseno al analisis post-partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-27B |
| Parametros totales | 27B (modelo base); tamano del adaptador no disponible (repo de 1,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de llama.cpp usan -c 1024) |
| Tipos de cuantizacion | adaptador en safetensors; el modelo base puede cargarse en AWQ 4-bit (cyankiwi/Qwen3.5-27B-AWQ-4bit); estudiantes en GGUF Q4_K_M |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-27B, un transformer denso de 27.000 millones de parametros. El entrenamiento se realizo en dos fases: primero SFT y despues GRPO con recompensas verificables (Reward v3), un esquema en el que la recompensa se calcula comprobando automaticamente la legalidad de las jugadas y la coherencia del veredicto, sin necesidad de un modelo juez. El entrenamiento se ejecuto en una GPU A100 en Colab.

La innovacion principal es el uso de recompensas verificables en un dominio con reglas formales como el ajedrez, lo que permite penalizar de forma objetiva las jugadas ilegales y las no fundamentadas. El adaptador resultante actua como profesor en un pipeline de destilacion: genero 6.087 filas verificadas que se usaron para entrenar los modelos estudiante Second-1.1-0.8B, 2B y 4B. El conjunto de evaluacion devset-1.1 contiene 160 elementos evaluados con Reward v3, con un 5,6% de fallos duros, un 0,9888 de puntuacion suave media, un 100% de precision en el veredicto y un 100% de longitud dentro de banda.

## Capacidades

- Analisis de posiciones de ajedrez a partir de una entrada estructurada (formato de prompt documentado en el repositorio).
- Generacion de evaluaciones y veredictos con verificacion de legalidad de jugadas.
- Produccion de jugadas candidatas fundamentadas en el estado de la partida.
- Modo no-thinking (plantilla especifica documentada).
- Integracion con Stockfish y Lichess como fuentes de contexto (segun los tags del modelo).
- Capacidades multilingues: solo ingles.
- No se documentan tool calling, agentes genericos, vision ni audio.

## Casos de uso

- Revision post-partida automatizada: el adaptador analiza una partida ya terminada y devuelve evaluaciones y jugadas candidatas verificadas, adecuado por su entrenamiento con recompensas que penalizan jugadas ilegales.
- Generacion de datos de entrenamiento para modelos pequenos: actua como profesor en pipelines de destilacion, como demuestra la produccion de 6.087 filas verificadas para los modelos Second-1.1.
- Extension de navegador para estudio de ajedrez: la extension oficial usa el modelo para revision post-partida y bloquea su uso durante partidas en vivo y puzles.
- Analisis por lotes de bases de datos de partidas: con vLLM y LoRA habilitado se pueden procesar muchos estados de partida en paralelo sobre una unica instancia del modelo base.
- Evaluacion de jugadas en entornos docentes: el veredicto con precision del 100% en el devset lo hace util para generar explicaciones de errores en clases o clubes.
- Investigacion en RL con recompensas verificables: el pipeline SFT + GRPO + Reward v3 sirve como referencia reproducible para otros dominios con reglas formales.
- Despliegue en local de bajo coste: mediante los estudiantes GGUF de 0,8B a 4B con llama.cpp, para analisis en equipos sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Devset 1.1 (160 items, Reward v3) | 5,6% fallos duros |
| Jugadas ilegales en devset | 0,0% |
| Jugadas no fundamentadas en devset | 0,0% |
| Puntuacion suave media | 0,9888 |
| Precision del veredicto | 100,0% |
| Longitud dentro de banda | 100,0% |
| Destilacion (RFT) | 6.087 filas verificadas, 91,4% exito de prompt, 0,28% jugadas ilegales |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-27B; el adaptador solo ocupa aproximadamente 1,0 GB.
- VRAM estimada para el modelo base: no disponible de forma explicita; con cuantizacion AWQ 4-bit cabe en una GPU de 24 GB (L4, RTX 4090).
- GPU recomendadas: A100 (entrenamiento), L4 de 24 GB (destilacion con vLLM y LoRA en 4-bit), RTX 4090 para inferencia cuantizada.
- Despliegue: peft, vLLM con --enable-lora, llama.cpp para los estudiantes GGUF (Q4_K_M de aproximadamente 1,2 GB en 2B y 2,5 GB en 4B).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Second-1.1-27B | 27B (base) + LoRA | no disponible | Ajedrez, recompensas verificables | apache-2.0 |
| Second-1.1-4B | 4B | no disponible | Ajedrez, estudiante destilado | no disponible |
| Second-1.1-2B | 2B | no disponible | Ajedrez, estudiante destilado | no disponible |
| Qwen3.5-27B (base) | 27B | no disponible | Proposito general | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de ajedrez de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Restringido por diseno a la revision post-partida de ajedrez; la extension bloquea su uso durante partidas en vivo y puzles (fair play).
- Solo soporta ingles.
- El modelo es un adaptador LoRA: no funciona de forma autonoma, requiere el modelo base Qwen/Qwen3.5-27B.
- El contexto usado en los ejemplos de llama.cpp es de 1024 tokens; la longitud maxima real no esta documentada.
- Riesgo de alucinacion en explicaciones cualitativas, aunque la legalidad de las jugadas se verifica automaticamente.
- Las metricas publicadas corresponden al devset del propio autor (160 items), sin validacion externa independiente.
- Licencia Apache 2.0 permite uso comercial, pero el proposito declarado es estudio y revision, no juego asistido en vivo.
- No se documentan sesgos especificos mas alla de los heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/joebos/Second-1.1-27B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Estudiantes GGUF: https://huggingface.co/joebos/Second-1.1-2B-GGUF · https://huggingface.co/joebos/Second-1.1-0.8B-GGUF · https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Informe devset: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-27B-dev.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B

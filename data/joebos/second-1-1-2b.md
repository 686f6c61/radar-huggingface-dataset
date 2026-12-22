# joebos/Second-1.1-2B

## Resumen

Second-1.1-2B es un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) desarrollado por joebos, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-2B. Su proposito es actuar como el "modelo por defecto para navegador" dentro de Second, una herramienta local de explicacion de jugadas de ajedrez a posteriori para Lichess: Stockfish calcula la evaluacion y las mejores lineas, y el modelo convierte esos hechos verificados en 2 a 4 frases en ingles sencillo.

El modelo es relevante porque ejemplifica un caso de uso muy acotado y verificable: en lugar de competir en capacidades generales, se especializa en transformar evaluaciones de motor en explicaciones legibles, con un pipeline de entrenamiento que combina destilacion de un modelo profesor de 27B con refuerzo mediante recompensas deterministas (GRPO/GDPO y 11 comprobaciones de ajedrez sin juez LLM en el bucle de RL). Su licencia Apache 2.0 y su publicacion en formato safetensors y GGUF (con shards para wllama) lo hacen directamente desplegable en local, incluido el navegador mediante extension de Chrome/Edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), fine-tuning de Qwen/Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (aprox. 1,88B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama.cpp usa `-c 1024` |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible en joebos/Second-1.1-2B-GGUF); shards para wllama |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante un pipeline en dos fases documentado como v1.1. Primero, destilacion de profesor: se entreno Second-1.1-27B sobre Qwen/Qwen3.5-27B y se destilaron 6.087 filas verificadas (91,4% de tasa de aprobacion de prompts, 0,28% de jugadas ilegales), empleando AWQ de 4 bits y LoRA nativo con vLLM sobre una GPU L4 de 24 GB. Despues, SFT del estudiante Qwen/Qwen3.5-2B seguido de GDPO GRPO en tres flujos, bajo 11 comprobaciones deterministas de Reward v3, sin juez LLM en el bucle de refuerzo.

La innovacion tecnica destacable es el uso de recompensas verificables especificas del dominio del ajedrez (evaluacion de jugadas, legalidad, bandas de longitud), lo que permite entrenar con RL sin depender de un evaluador externo. El prompt de entrada es estructurado y usa una plantilla "non-thinking", segun la documentacion del proyecto.

## Capacidades

- Generacion de texto en ingles orientada a explicaciones breves (2 a 4 frases) de jugadas de ajedrez a partir de evaluaciones de Stockfish.
- Razonamiento sobre hechos verificados del dominio del ajedrez: evaluacion, mejores lineas, legalidad de jugadas y veredictos.
- Control de longitud: el 100% de las salidas evaluadas quedan en la banda de longitud objetivo.
- Precision de veredicto: 100,0% en el conjunto de test congelado testset-1.1.
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para una unica transformacion de hechos a explicacion.
- Capacidades especiales: plantilla non-thinking; cuantizacion para ejecucion en navegador mediante wllama y extension de Chrome/Edge.

## Casos de uso

- Revision de partidas en Lichess: el modelo recibe la evaluacion y las mejores lineas de Stockfish y genera explicaciones en ingles de 2 a 4 frases por jugada, integrandose en el flujo post-partida de la extension Second.
- Extension de navegador con inferencia local: al publicarse shards GGUF para wllama y una extension de Chrome/Edge, el modelo puede ejecutarse en el navegador del usuario sin enviar datos a servidores externos.
- Estudio de errores de apertura y medio juego: para cada posicion, el modelo traduce la diferencia de evaluacion y la linea principal en una explicacion didactica, adecuada para jugadores aficionados.
- Analisis por lotes de partidas propias: con `llama-cli` y el GGUF Q4_K_M, se pueden procesar ficheros de partidas exportadas de Lichess y generar informes de texto por jugada.
- Integracion en pipelines de entrenamiento o evaluacion de ajedrez: el dataset joebos/second-chess-bench-1.1 y las 11 comprobaciones de Reward v3 permiten usar el modelo como referencia o como componente de un sistema mayor de analisis.
- Demostracion educativa de destilacion y RL con recompensas verificables: el pipeline (profesor 27B, destilacion de 6.087 filas, GRPO/GDPO) sirve como caso de estudio reproducible para investigadores que quieran aplicar RL sin juez LLM.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,88B con cuantizacion Q4_K_M, cabe en portatiles y equipos de escritorio modestos para explicar partidas sin conexion.

## Benchmarks y rendimiento

Resultados en el conjunto congelado testset-1.1 (320 elementos, Reward v3 y juez de rubrica gemini-3.8-flash con debiasing):

| Metrica | Second-1.1-0.8B (Fast) | Second-1.1-2B (Default) | Second-1.1-4B (Desktop) |
|---|---|---|---|
| Tasa de fallo grave (Reward v3) | 2,81% (9/320) | 2,81% (9/320) | 3,75% (12/320) |
| Recompensa media | 0,9519 | 0,9530 | 0,9418 |
| Precision de veredicto | 99,48% | 100,0% | 99,44% |
| Longitud en banda objetivo | 100,0% | 100,0% | 100,0% |
| Rubrica con debiasing (gemini-3.8-flash) | 3,54 / 5,0 | 3,60 / 5,0 | 3,75 / 5,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,88B de parametros, la cuantizacion Q4_K_M ocupa del orden de 1 a 1,5 GB, y los pesos en safetensors del repo suman 3,8 GB en total.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento del profesor 27B se hizo sobre una L4 de 24 GB, pero no se detallan requisitos de inferencia para el estudiante.
- Cabe en GPU de consumo: si, segun el tamano y la cuantizacion Q4_K_M; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-cli -hf joebos/Second-1.1-2B-GGUF --hf-file Second-1.1-2B-Q4_K_M.gguf -c 1024 --temp 0.0`), wllama en navegador, transformers (libreria declarada en el Hub), y vLLM se menciona en el pipeline de entrenamiento del profesor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en testset-1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B (Fast) | no disponible | no disponible | Recompensa media 0,9519; fallo grave 2,81% | no disponible | Hugging Face (familia Second) |
| Second-1.1-2B (Default) | 1,88B | no disponible | Recompensa media 0,9530; fallo grave 2,81% | Apache 2.0 | Hugging Face |
| Second-1.1-4B (Desktop) | no disponible | no disponible | Recompensa media 0,9418; fallo grave 3,75% | no disponible | Hugging Face (familia Second) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado para explicar jugadas de ajedrez a partir de hechos verificados; no se documentan capacidades generales de conversacion, codigo o matematicas.
- Solo ingles: el modelo no soporta castellano ni otros idiomas segun la informacion disponible.
- Riesgo de alucinacion: aunque el pipeline exige hechos verificados de Stockfish, el modelo puede generar explicaciones incorrectas si el prompt no sigue el formato estructurado documentado.
- Restriccion de uso: el proyecto Second es estrictamente para revision y estudio de partidas a posteriori; la extension falla en cerrado en partidas en vivo y puzzles (`extension/src/lock.ts`).
- Licencia Apache 2.0: permite uso comercial, pero no se documentan condiciones adicionales para el modelo en si.
- Longitud de contexto no documentada: el ejemplo de llama.cpp usa `-c 1024`, lo que sugiere ventanas cortas en el despliegue previsto; no se confirma el maximo soportado.
- Datos incompletos: no hay informacion sobre sesgos, cuantizaciones distintas de GGUF Q4_K_M, ni latencias de produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/joebos/Second-1.1-2B
- GGUF y shards para wllama: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo profesor Second-1.1-27B: https://huggingface.co/joebos/Second-1.1-27B
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension de Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Pagina del proyecto: https://kleinebossie.github.io/second
- Codigo fuente y informes de evaluacion: https://github.com/kleinebossie/second
- Informe de evaluacion del modelo: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-2B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md

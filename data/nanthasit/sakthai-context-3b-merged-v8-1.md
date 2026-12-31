# Nanthasit/sakthai-context-3b-merged-v8.1

## Resumen
SakThai Context 3B, merged v8.1 es un ajuste fino de Qwen2.5-3B-Instruct desarrollado por el usuario Nanthasit para especializarlo en llamadas a funciones (tool calling) y function calling en escenarios conversacionales de agentes. El modelo llega al publico en version fused (merged) a partir de adaptadores QLoRA entrenados sobre el dataset privado Nanthasit/sakthai-cycle-suite-v1, y se distribuye en float16 en el repositorio principal y en versiones GGUF cuantizadas en un repositorio hermano.

Su relevancia radica en la mejora especifica sobre la version base en la gestion de la "irrelevancia": cuando no procede invocar herramienta alguna, el modelo acierta en 78,8 puntos frente a los 64,6 de Qwen2.5-3B-Instruct original sobre BFCL v3, mientras que mantiene una puntuacion competitiva en llamadas correctas (86,5 frente a 84,1). Es un modelo pequeno (3B parametros) pensado para ejecutarse en equipos portatiles con cuantizacion, lo que lo hace practico para prototipos de agentes en local.

La licencia es Qwen Research, exclusivamente para uso no comercial, lo que condiciona fuertemente su encaje en produccion y lo limita a experimentacion, investigacion o entornos personales, tal como el propio autor advierte al recomendar Qwen3-4B-Instruct-2507 para proyectos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (aproximadamente 3.090 millones, segun base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | float16 en pesos completos; GGUF Q6_K y Q4_K_M en repositorio hermano |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (other), solo uso no comercial |
| Formato de pesos | safetensors (lite usually), GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con mecanismo de atencion estandar de la familia Qwen2.5. Sobre esta base se entrenaron adaptadores QLoRA que posteriormente se fusionaron (merged) con los pesos originales, dando lugar a la release v8.1. El proceso de entrenamiento emplea el dataset Nanthasit/sakthai-cycle-suite-v1, que segun la model card contiene ejemplos escritos especificamente para corregir habitos observados en las evaluaciones de la version v8, orientados a la seleccion de herramientas, la generacion de argumentos y la omision de llamadas cuando no corresponden.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de tecnicas de alineamiento como RLHF o DPO. La innovacion principal no es arquitectonica sino de datos y evaluacion: el autor define un conjunto de prueba propio (sakthai-bench-v2) y examina de forma critica la validez de BFCL como test independiente, admitiendo que parte de los ejemplos de entrenamiento se escribieron tras revisar errores de v8 sobre BFCL, aunque sin reutilizar preguntas del benchmark. El lanzamiento incluye versiones cuantizadas en GGUF (Q6_K y Q4_K_M) orientadas a ejecucion en portatiles, con una perdida acotada de precision respecto a los pesos completos.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantillas de chat compatibles con transformers y TGI.
- Tool calling y function calling con salida estructurada en formato AST evaluable (BFCL v3), incluyendo seleccion entre多条 herramientas.
- Gestion de la irrelevancia: capacidades destacadas para declarar que no procede invocar herramienta, con 78,8 puntos en BFCL v3 Irrelevance frente a 64,6 del base.
- Llamadas multiples y encadenadas a herramientas distintas (81,5 en las categorias de varias llamadas y varias herramientas segun el desglose publicado).
- Uso en flujos de agentes con prompts compatibles con el template de Qwen y despliegue via text-generation-inference (endpoints compatibles) y endpoints inference.
- Capacidades multilingues: declarado solo ingles (en).
- No se declaran capacidades de vision, audio, modo thinking explicito ni contextos extendidos mas alla del modelo base (datos no disponibles en la informacion proporcionada).

## Casos de uso
- Prototipado de agentes locales en portatil: con la version GGUF Q4_K_M (1,9 GB) o Q6_K (2,5 GB) puede ejecutarse en GPU de consumo o CPU, permitiendo experimentar con pipelines de tool calling sin coste de API.
- Agente conversacional que decide cuando NO invocar herramientas: su mejora en irrelevancia (78,8 frente a 64,6) lo hace adecuado para asistentes donde las llamadas innecesarias degradan la UX, como chatbots de soporte que solo deben escalar cuando falta informacion.
- Orquestacion de herramientas multiples en flujos de datos: puede encadenar varias llamadas a funciones distintas (categoria "varias herramientas" con 81,5), util para tareas de consulta combinada a APIs internas en scripts de automatizacion.
- Evaluacion comparativa de tecnicas QLoRA: el modelo, sus scripts de evaluacion y el benchmark sakthai-bench-v2 sirven como caso de estudio metodologico para investigadores que quieran replicar experimentos de fusion de adaptadores con analisis de significancia estadistica.
- Generacion de plantillas de llamadas a funciones para desarrollo: puede usarse para prototipar esquemas de tool calling en entornos de desarrollo antes de integrar un modelo mayor, dados los pesos ligeros y el formato safetensors/GGUF.
- Investigacion educativa sobre agentes: su tamano reducido y la documentacion exhaustiva del autor (incluyendo penalizaciones de repeticion y criterios de justicia del benchmark) permiten usarlo como material docente para ensenar evaluacion honesta de modelos de tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BFCL v3 (subconjunto Python, 1.240 filas), decodificacion greedy, float16, con el scorer propio SakThai:

| Modelo | Tool calls (AST) | No call needed (irrelevance) |
|---|---:|---:|
| **v8.1 (este modelo)** | 86,5 | 78,8 |
| SakThai v8 | 83,6 | 80,4 |
| Qwen2.5-3B-Instruct | 84,1 | 64,6 |
| SakThai v6 | 78,1 | 76,3 |
| xLAM-2-3b | 87,0 | 67,5 |
| Qwen3-4B-Instruct-2507 | 91,4 | 89,6 |

Desglose por tipo de pregunta (BFCL v3):

| Modelo | Una herramienta | Elegir herramienta | Varias llamadas misma herramienta | Varias herramientas |
|---|---:|---:|---:|---:|
| **v8.1** | 92,5 | 90,5 | 81,5 | 81,5 |
| SakThai v8 | 90,5 | 87,5 | 78,5 | 78,0 |
| Qwen2.5-3B-Instruct | 94,0 | 90,0 | 72,5 | 80,0 |
| Qwen3-4B-Instruct-2507 | 95,0 | 92,5 | 91,0 | 87,0 |

Con la penalizacion de repeticion desactivada: v8.1 obtiene 87,6 y 75,8; v8 obtiene 84,7 y 77,5; Qwen base obtiene 85,0 y 67,5. El checker oficial de BFCL reporta 87,1 para v8.1, 84,7 para Qwen2.5-3B y 92,3 para Qwen3-4B-Instruct-2507; el autor advierte que estas cifras no son comparables con la leaderboard publica de BFCL.

Conjunto de 62 preguntas manuales nuevas (46 de tool call, 16 de no call):

| Modelo | Aciertos tool call (46) | Aciertos no call (16) |
|---|---:|---:|
| **v8.1** | 38 | 15 |
| SakThai v8 | 24 | 15 |
| Qwen2.5-3B-Instruct | 25 | 14 |
| Qwen3-4B-Instruct-2507 | 37 | 16 |

sakthai-bench-v2 (500 preguntas, benchmark propio del proyecto):

| Modelo y prompt | Herramienta correcta (500) | Argumentos exactos (300) | Argumentos exactos, preguntas justas (87) |
|---|---:|---:|---:|
| **v8.1**, prompt de Qwen | 86,0 | 30,3 | 95,4 |
| **v8.1**, prompt SakThai | 88,0 | 30,0 | 95,4 |
| Qwen2.5-3B-Instruct, prompt propio | 83,4 | 27,0 | 86,2 |
| SakThai v6, prompt SakThai | 89,4 | 34,0 | 94,3 |

Advertencia del autor: parte de los ejemplos de entrenamiento se disenaron a partir de errores observados en v8 sobre BFCL, por lo que BFCL no constituye un test plenamente independiente para v8.1. La diferencia de v8.1 frente a Qwen base en la metrica de tool calls (86,5 vs 84,1) no tiene significancia estadistica probada (probabilidad de azar ~0,13).

## Requisitos de hardware
- VRAM estimada en float16 (pesos completos, 6,2 GB): alrededor de 8 GB de VRAM, adecuado para GPU de consumo tipo RTX 4090, RTX 4080 o superiores; tambien en A100 y H100 con amplio margen.
- GGUF Q6_K (2,5 GB): memoria usada de aproximadamente 3,5 a 4,2 GB, ejecutable en portatiles con GPU integrada o dedicadas de gama media, y en CPU con moderado rendimiento.
- GGUF Q4_K_M (1,9 GB): memoria usada de aproximadamente 3,5 a 4,2 GB, opcion mas ligera para equipos con poca VRAM; pierde 3 aciertos respecto a Q6_K en las 62 preguntas de validacion (51 frente a 53, y 54 en pesos completos).
- GPU recomendadas: RTX 4090, RTX 4080, A100, H100 para floats de pesos completos; cualquier GPU con 4-6 GB o superior para las versiones GGUF.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tags endpoints_compatible), llama.cpp y Ollama mediante los archivos GGUF del repositorio hermano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | BFCL v3 Irrelevance | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| **SakThai Context 3B v8.1** | 3B | no disponible | 86,5 | 78,8 | Qwen Research (no comercial) | HF |
| Qwen2.5-3B-Instruct | 3B | no disponible | 84,1 | 64,6 | Apache 2.0 | HF |
| xLAM-2-3b | 3B | no disponible | 87,0 | 67,5 | no disponible | HF |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | 91,4 | 89,6 | Apache 2.0 | HF |

El propio autor senala que Qwen3-4B-Instruct-2507 supera a este modelo en ambas metricas y permite uso comercial, mientras que xLAM-2-3b esta ligeramente por delante en tool calls pero muy por detras en irrelevancia.

## Limitaciones y advertencias
- Licencia Qwen Research: uso exclusivamente no comercial. Cualquier despliegue en produccion comercial requiere autorizacion expresa de Qwen.
- Solo soporta ingles declaradamente; no hay validacion multilingue publicada.
- La mejora en tool calls frente a Qwen2.5-3B-Instruct (86,5 vs 84,1) no tiene significancia estadistica demostrada segun el criterio del propio autor (~13% de probabilidad de azar).
- El BFCL no es un test completamente independiente para v8.1: los datos de entrenamiento se escribieron tras revisar errores de v8 sobre BFCL, aunque sin copiar preguntas.
- En exactitud de argumentos (benchmark propio) solo el 30,3% de las preguntas de 300 son reproducibles, y de esas 87 consideradas "justas" el modelo acierta el 95,4%; el resultado global es debil y no debe interpretarse como alta fidelidad en generacion de argumentos.
- Rendimiento inferior a modelos posteriores de tamano similar o solo ligeramente superior (Qwen3-4B-Instruct-2507), tanto en tool calls como en irrelevancia.
- Riesgo de alucinacion en argumentos de llamadas a funciones: no se publica evaluacion de toxicidad, sesgos ni robustez en dominios fuera de tool calling.
- El recuento de parametros no esta verificado por la plataforma; la asignacion de VRAM debe realizarse a partir de los tamanos de archivo indicados y no del recuento.
- Requiere plantilla de chat compatible con Qwen; el autor reporta diferencias segun prompt (prompt de Qwen frente a prompt SakThai) en el benchmark propio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluacion y justicia del benchmark: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bench-v2-fairness
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Alternativa recomendada por el autor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- BFCL (referencia del benchmark): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard

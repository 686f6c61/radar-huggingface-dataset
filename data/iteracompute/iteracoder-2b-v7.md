# IteraCompute/IteraCoder-2B-v7

## Resumen

IteraCoder-2B-v7 es un ajuste fino de 2.274 millones de parametros desarrollado por IteraCompute sobre Qwen/Qwen3.5-2B, entrenado especificamente para generacion de codigo, uso de herramientas (tool calling) y razonamiento. La receta de entrenamiento, denominada `hard_swe_distill_rlvr`, combina SFT, ORPO y RLVR con GRPO online sobre un pool de datos mixto, y se apoya en un modelo intermedio propio (IteraCoder-2B-v6). El modelo conserva integramente el codificador de vision (`model.visual.*`) y la cabeza de decodificacion especulativa MTP (`mtp.*`) heredados del modelo base, por lo que mantiene capacidades multimodal de imagen-a-texto.

Su relevancia reside en que consigue mejoras sustanciales frente al Qwen3.5-2B original en tareas de codigo con un presupuesto de contexto de inferencia muy reducido: en EvalPlus HumanEval+ pasa del 42,70% al 55,50% (+12,80 puntos), y en HumanEval base del 43,90% al 59,10% (+15,20 puntos), mientras reduce el numero medio de tokens de razonamiento de 2.128,5 a 565,9 (-73,4%) y eleva la tasa de cierre correcto de las etiquetas think del 57,9% al 95,1%. En BFCL v3 (tool-use) mantiene el 83,39% del modelo base con un 38,5% menos de tokens de razonamiento. Todo ello bajo licencia Apache 2.0 y con soporte de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) con codificador visual y cabeza MTP de decodificacion especulativa, derivado de Qwen/Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se publica en safetensors; el ecosistema del autor ofrece herramientas NVFP4/MXFP4/FP8, pero no se especifica compatibilidad para esta ficha) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta en dos etapas: primero a IteraCompute/IteraCoder-2B-v6 y despues a la version v7 mediante la receta `hard_swe_distill_rlvr`. Esta receta combina un conjunto de datos denominado `ds_v5_abstention_mix` con 1.525 ejemplos de SFT y 577 pares de ORPO (que incluyen 72 pares de abstencion de herramientas disjuntos de la evaluacion) junto con un pool de GRPO-RLVR online con regularizacion KL (v5). No se han publicado detalles sobre numero de tokens de entrenamiento, composicion completa del dataset ni procesos de RLHF adicionales.

La innovacion tecnica destacable es la preservacion bit-exacta de todos los tensores `model.visual.*` (codificador visual) y `mtp.*` (cabeza de prediccion multi-token para decodificacion especulativa), copiados sin modificar desde IteraCoder-2B-v6. Esto permite mantener las capacidades multimodal y de aceleracion por decodificacion especulativa del modelo base sin reentrenar esas partes. El entrenamiento por RLVR con GRPO online y el ajuste por ORPO sobre pares de abstencion tienen como objetivo reducir la verbosidad del modo de razonamiento (etiquetas think) y mejorar la fiabilidad en el cierre de esas etiquetas.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con mejora medida en EvalPlus HumanEval y HumanEval+.
- Razonamiento explicito en modo thinking (etiquetas think) configurable, activado por defecto.
- Tool calling y function calling, evaluado en BFCL v3 (splits simple, multiple, parallel, parallel_multiple e irrelevance).
- Abstencion de herramientas en casos irrelevantes, entrenada explicitamente con pares de abstencion.
- Capacidades de imagen-a-texto (pipeline `image-text-to-text`) gracias al codificador visual heredado.
- Decodificacion especulativa mediante cabeza MTP.
- Soporte conversacional multi-turno (tag `conversational`).
- Multilingue limitado a ingles y chino.
- Compatibilidad con vLLM y endpoints compatibles.

## Casos de uso

- **Asistente de programacion en IDE**: el modelo puede integrarse como backend de autocompletado y generacion de funciones con bajo coste de razonamiento (565,9 tokens medios en HumanEval+), lo que reduce latencia y consumo de contexto en bucles de edicion.
- **Agente con acceso a herramientas**: su puntuacion del 83,39% en BFCL v3 y su entrenamiento en abstencion lo hacen util en agentes que deben decidir cuando llamar a una funcion y cuando no, reduciendo llamadas erroneas en pipelines de automatizacion.
- **Generacion de codigo en produccion con CI/CD**: puede orquestarse mediante vLLM para generar parches o tests bajo demanda, con decodificacion greedy determinista y evaluacion reproducible con EvalPlus.
- **Asistencia multimodal en documentacion tecnica**: al conservar el codificador visual, puede procesar capturas de pantalla de errores o diagramas de arquitectura y generar explicaciones o fragmentos de codigo asociados.
- **Chat de soporte tecnico para desarrolladores**: con idiomas ingles y chino, cubre consultas de depuracion y explicacion de codigo en mercados anglosajon y chino, con respuestas mas concisas gracias a la reduccion de tokens think.
- **Sintesis de llamadas a API en entornos de bajo presupuesto**: su tamano de 2,27B permite desplegarlo en una sola GPU consumer para generar llamadas estructuradas y validar esquemas en aplicaciones internas.
- **Filtrado y clasificacion de peticiones tecnicas**: el split de irrelevancia de BFCL (81,2%) sugiere utilidad para detectar peticiones que no requieren herramientas ni generacion de codigo.

## Benchmarks y rendimiento

Evaluados por el autor bajo decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`, `vllm_bfloat16` en NVIDIA A100-SXM4-80GB, `enable_thinking=True`):

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v7 | Delta | Tokens think (base -> cand) | Cierre de etiqueta think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70% | 55,50% | +12,80 pp | 2128,5 -> 565,9 (-73,4%) | 57,9% -> 95,1% |
| EvalPlus HumanEval | 164 | 43,90% | 59,10% | +15,20 pp | No disponible | No disponible |
| BFCL v3 (Tool-Use AST) | 1240 | 83,39% | 83,39% | +0,00 pp | 167,0 -> 102,7 (-38,5%) | 99,7% -> 99,9% |

Desglose de BFCL v3 por split (base -> candidato): `simple` 86,8% -> 85,2% (-1,5 pp); `multiple` 90,5% -> 88,0% (-2,5 pp); `parallel` 80,5% -> 83,0% (+2,5 pp); `parallel_multiple` 78,0% -> 78,0% (+0,0 pp); `irrelevance` 78,8% -> 81,2% (+2,5 pp).

No hay datos publicados de MMLU, GSM8K ni de los splits multi-turno de BFCL v3 ni de LiveCodeBench, segun el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos (2,27B parametros, repo de 4,6 GB), en bfloat16 se situaria en torno a 4,5-5 GB de pesos mas la cache KV (estimacion orientativa, no publicada).
- GPU recomendadas: el autor reporta evaluacion en NVIDIA A100-SXM4-80GB, ampliamente sobredimensionada para un 2B; no se publican recomendaciones concretas para esta version.
- Compatibilidad con GPU consumer: presumiblemente cabe en GPUs de 8-16 GB en cuantizacion, pero no hay datos del autor.
- Opciones de despliegue: vLLM (mencionado en la model card y en los scripts de reproduccion), transformers; no se indica soporte explicito de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce la reduccion de tokens de razonamiento (73,4% en HumanEval+, 38,5% en BFCL) como proxy de ahorro computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Notas |
|---|---|---|---|---|---|---|
| IteraCoder-2B-v7 | 2,27B | No disponible | 55,50% | 83,39% | Apache 2.0 | Ajuste sobre Qwen3.5-2B con RLVR y preservacion multimodal |
| Qwen/Qwen3.5-2B | ~2B | No disponible | 42,70% | 83,39% | Apache 2.0 | Modelo base; mucha mas verbosidad en etiquetas think |
| IteraCoder-2B-v6 | ~2,27B | No disponible | No disponible | No disponible | Apache 2.0 | Modelo intermedio del mismo autor; origen de pesos visuales y MTP |
| Otros modelos de 2B de codigo | No disponible | No disponible | No disponible | No disponible | No disponible | No hay datos disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion tipico de modelos de 2B en codigo y en llamadas a herramientas; los splits `simple` y `multiple` de BFCL empeoran ligeramente respecto al base (-1,5 y -2,5 pp).
- La longitud de contexto no esta publicada para esta version; no conviene asumir ventanas largas sin verificacion.
- Los benchmarks publicados por el autor incluyen unicamente HumanEval, HumanEval+ y splits single-turn de BFCL v3; no hay datos de evaluaciones multi-turno ni de LiveCodeBench, por lo que la generalizacion a agentes multi-paso no esta avalada por evidencia publica.
- La evaluacion multi-turno y los splits live de BFCL estan pendientes segun el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se publico el mismo dia de la consulta; no existe validacion independiente de terceros.
- El autor opera tambien una plataforma comercial de API y un ecosistema de productos propietarios, lo que conviene tener en cuenta al evaluar los resultados autoinformados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo hereda sesgos desconocidos del Qwen3.5-2B base que no se han auditado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v7
- Modelo intermedio: https://huggingface.co/IteraCompute/IteraCoder-2B-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/IteraCompute
- Plataforma y catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Repositorio del pipeline de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Herramientas de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Conjunto de skills para agentes: https://github.com/IteraCompute/agent-skills-mcp
- Aplicacion de escritorio IteraBot: https://iteracompute.com/harness/

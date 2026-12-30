# IteraCompute/IteraCoder-4B-v6-FP8

## Resumen

IteraCoder-4B-v6-FP8 es la version cuantizada en FP8 con bloques `[128x128]` del modelo IteraCoder-4B-v6 de IteraCompute, un modelo de 4,66 mil millones de parametros derivado de Qwen/Qwen3.5-4B y especializado en generacion de codigo y uso de herramientas (tool calling). El checkpoint mantiene la arquitectura multimodal de su modelo base (pipeline image-text-to-text) y se distribuye bajo licencia Apache 2.0 en formato safetensors.

La relevancia de esta version radica en su eficiencia de despliegue: ocupa 5,36 GiB en GPU, un 38,2 % menos que el checkpoint BF16 del que procede, con una calidad de cuantizacion medida en 31,55 dB de SQNR medio en pesos. Incluye soporte explicito para vLLM y SGLang, y el autor documenta mejoras sustanciales sobre el modelo base Qwen3.5-4B en benchmarks de codigo y tool use, con un modo de razonamiento (etiquetas think) que reduce su longitud media de forma notable.

El modelo esta orientado a entornos de desarrollo y agentes autonomos que necesitan un generador de codigo ligero, con capacidad de llamada a funciones y despliegue en hardware modesto, incluida una Tesla T4 segun la evaluacion publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`), con modulo de vision y MTP en BF16 |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con bloques `[128x128]` en pesos; Vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, con pipeline image-text-to-text, lo que implica un encoder de vision acoplado a un decoder de lenguaje. La cuantizacion FP8 se aplica con una estrategia blockwise de bloques `[128x128]`, manteniendo el modulo de vision y la cabeza MTP (multi-token prediction) en BF16 para preservar precision en esas componentes. El autor reporta un SQNR medio de pesos de 31,55 dB y una reduccion de tamano del 38,2 % frente a BF16 (5,36 GiB frente al checkpoint completo).

Segun la documentacion del ecosistema de IteraCompute, la familia IteraCoder se entrena con un pipeline de tres etapas: SFT, ORPO y KL-RLVR. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de datos sinteticos. El modelo incorpora un modo de razonamiento con etiquetas think activado por defecto (`enable_thinking=True` en la evaluacion), cuya longitud media se reduce drasticamente respecto al base: de 2185,8 a 631,7 tokens en HumanEval+ (-71,1 %), con una tasa de cierre de la etiqueta de apertura/cierre que pasa del 62,8 % al 97,0 %.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion (HumanEval+ del 87,80 % en el checkpoint BF16 padre).
- Tool calling y function calling con evaluacion en BFCL v3 (87,66 % en AST).
- Razonamiento multi-paso con modo think configurable y cierre fiable de etiquetas think.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints y despliegue en vLLM y SGLang.
- Capacidad de prediccion multi-token (MTP) integrada en BF16.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Asistente de programacion en IDE: el modelo completa y corrige codigo con un rendimiento alto en HumanEval+ y un modo think que acorta la latencia efectiva de respuesta al reducir los tokens de razonamiento a 631,7 de media.
- Agentes autonomos con herramientas: el 87,66 % en BFCL v3 y el 85,4 % en el split de irrelevancia permiten integrarlo en pipelines de agentes que deben decidir cuando invocar una funcion y cuando no.
- Automatizacion de CI/CD: generacion de parches, tests y scripts a partir de descripciones en lenguaje natural, con despliegue en vLLM y consumo de 5,36 GiB de VRAM.
- Atencion al cliente tecnica: conversaciones multi-turno con soporte de tool calling para consultar sistemas internos, aunque la longitud de contexto no esta documentada.
- Procesamiento de capturas y diagramas: al ser un modelo image-text-to-text, puede extraer informacion de imagenes de interfaz o diagramas tecnicos para generar codigo asociado.
- Despliegue en edge o en GPU de gama baja: la version FP8 cabe en una Tesla T4 (16 GB) segun la evaluacion del autor y permite servir el modelo en entornos con restricciones de memoria.
- Generacion de documentacion tecnica a partir de codigo fuente, aprovechando el modo think para estructurar explicaciones.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint BF16 padre (IteraCompute/IteraCoder-4B-v6), no a la version FP8, bajo decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`, vLLM en Tesla T4, `enable_thinking=True`).

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v6 | Delta | Tokens think (base -> cand) | Cierre de etiqueta think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66 % | 87,80 % | +34,14 pp | 2185,8 -> 631,7 (-71,1 %) | 62,8 % -> 97,0 % |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45 % | 87,66 % | +1,21 pp | 160,0 -> 127,6 (-20,3 %) | 99,8 % -> 99,8 % |

Desglose de BFCL v3 por split (base -> candidato): `simple` 90,2 % -> 89,8 % (-0,5 pp); `multiple` 92,0 % -> 92,0 % (0,0 pp); `parallel` 84,0 % -> 86,0 % (+2,0 pp); `parallel_multiple` 82,5 % -> 83,5 % (+1,0 pp); `irrelevance` 80,8 % -> 85,4 % (+4,6 pp).

No se han publicado resultados de benchmarks especificos para la version FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,36 GiB de pesos en FP8; el checkpoint completo BF16 del que deriva ocupa 5,8 GB de repo. Con overhead de KV cache y activaciones, se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: Tesla T4 (16 GB) fue la plataforma usada por el autor en la evaluacion; cualquier GPU Ampere o posterior con soporte FP8 nativo (L4, A10G, L40S, A100, H100) es adecuada. En GPU consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) ofrecen margen amplio; tarjetas de 8 GB pueden funcionar con contexto reducido.
- Capacidad en GPU consumer: si, la cuantizacion a 5,36 GiB permite ejecutarlo en GPU de 8 GB o incluso 6 GB con contextos cortos.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-4B-v6-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`) y SGLang, ambos mencionados en los tags y la model card. No se documenta compatibilidad con llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La reduccion del 71,1 % en tokens think en HumanEval+ implica una mejora de latencia efectiva de aproximadamente 2x respecto al base en esa tarea, segun los datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| IteraCoder-4B-v6-FP8 | 4,66 B | no disponible | HumanEval+ 87,80 % (padre BF16) | Apache 2.0 | Hugging Face, vLLM, SGLang |
| IteraCoder-4B-v6 (BF16) | 4,66 B | no disponible | HumanEval+ 87,80 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4 B | no disponible | HumanEval+ 53,66 %, BFCL v3 86,45 % | no disponible | Hugging Face |
| IteraCoder-4B-v4 | 4 B | no disponible | 100 % tight-budget tool-use; GGUF 2,62 GiB | Apache 2.0 | Hugging Face |
| IteraCoder-9B-v3 | 9 B | no disponible | 100 % tight-budget tool-use; GGUF 5,43 GiB | Apache 2.0 | Hugging Face |

La ventaja principal de la version v6 frente a v4 es el salto de 53,66 % a 87,80 % en HumanEval+ respecto al base Qwen3.5-4B, junto con la cuantizacion FP8 oficial que reduce el tamano un 38,2 %. No se dispone de datos comparativos directos entre v4 y v6 en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados miden el checkpoint BF16 padre, no la version FP8; el autor solo reporta 31,55 dB de SQNR medio como garantia de fidelidad de la cuantizacion, sin evaluacion de tareas sobre la version cuantizada.
- Reduccion de precision en pesos FP8: aunque el bloque `[128x128]` es una estrategia conservadora, la degradacion en tareas de codigo sensible a detalles numericos no esta cuantificada.
- Cierre de etiqueta think en HumanEval+ del 97,0 %, lo que implica un 3 % de generaciones donde el bloque de razonamiento no se cierra correctamente y puede afectar al parseo de la respuesta.
- Riesgo de alucinacion estandar en modelos de 4 B con generacion de codigo: se recomienda validacion de sintaxis y ejecucion de tests en produccion.
- El split `simple` de BFCL v3 retrocede 0,5 pp frente al base, y `irrelevance` se queda en 85,4 %, por lo que las decisiones de no invocar herramientas en entradas ambiguas siguen siendo imperfectas.
- Idiomas soportados no documentados; no se garantiza rendimiento fuera del ingles o castellano sin evaluacion previa.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegue para tareas de contexto largo.
- La seccion de la model card que promociona productos comerciales de IteraCompute (API, IteraBot) no debe interpretarse como parte de la ficha tecnica del modelo.
- Licencia Apache 2.0: uso comercial permitido con atribucion y aviso de cambios; el creador no impone restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v6-FP8
- Modelo base (BF16): https://huggingface.co/IteraCompute/IteraCoder-4B-v6
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- Repositorio del pipeline de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio del toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de agent skills: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot Releases: https://github.com/IteraCompute/IteraBot-Releases
- Documentacion de API: https://iteracompute.com/docs.html
- Dataset EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Benchmark BFCL v3: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- IteraCoder-9B-v3: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- IteraCoder-4B-v4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- IteraCoder-2B-v3: https://huggingface.co/IteraCompute/IteraCoder-2B-v3

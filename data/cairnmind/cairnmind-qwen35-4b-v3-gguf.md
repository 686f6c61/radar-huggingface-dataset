# cairnmind/cairnmind-qwen35-4b-v3-gguf

## Resumen

Cairnmind Qwen3.5-4B LoRA v3 (GGUF) es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por cairnmind y publicado en Hugging Face bajo licencia Apache-2.0. El modelo esta especializado en tareas de memoria de proyecto verificada y arbitraje MCP (Model Context Protocol) para agentes de codigo locales como Claude Code, Codex CLI, Cursor, Copilot, Cline y Zed.

El ajuste se realizo sobre 3.960 ejemplos de entrenamiento y 440 de validacion, disjuntos de los repositorios y benchmarks de evaluacion de Cairnmind, con el objetivo de cubrir cuatro roles concretos: Q&A con citas literales de fuentes (`ask`), extraccion de registros de transcripciones (`extract`), abstencion fundamentada (`unknown`) y verificacion de soporte. Se distribuye en dos cuantizaciones GGUF, `Q4_K_M` (2,7 GB) y `Q8_0` (4,5 GB), pensadas para ejecucion local en Ollama.

Su relevancia actual radica en que demuestra que un modelo de 4B ajustado con QLoRA puede igualar o superar en tareas especificas de recuperacion y citado a un modelo generalista de 9B (`qwen3.5:9b`), con un consumo de memoria sensiblemente menor y una velocidad entre 1,5x y 2,5x superior en el conjunto de evaluacion de Cairnmind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajuste QLoRA) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en `num_ctx` en los Modelfile de Ollama) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (2,7 GB) y `Q8_0` (4,5 GB) |
| Idiomas soportados | Ingles (en) y polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5, y se ajusta mediante QLoRA (cuantizacion de bajo rango) sobre 3.960 ejemplos de entrenamiento y 440 de validacion. Los conjuntos estan disenados para ser disjuntos de los repositorios de Cairnmind y de los holdouts de benchmark, de modo que las evaluaciones midan generalizacion real y no memorizacion.

El ajuste se orienta a cuatro roles operativos dentro del pipeline de Cairnmind: respuesta a preguntas con citas literales de fuentes, extraccion estructurada de registros a partir de transcripciones, abstencion cuando la informacion no esta respaldada por el contexto recuperado, y verificacion de soporte. La version v3 corrige la fragilidad de citado literal en Go y Ubuntu que presentaba la version v2 en cuantizacion `Q4_K_M`, de forma que `Q4_K_M` y `Q8_0` obtienen puntuaciones identicas en todas las suites de evaluacion. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a Q&A con citas literales y verificables de las fuentes recuperadas.
- Extraccion estructurada de registros a partir de transcripciones.
- Abstencion fundamentada: el modelo puede responder `unknown` cuando la evidencia recuperada no respalda una respuesta.
- Verificacion de soporte (support verification) como arbitro en flujos MCP.
- Integracion con el protocolo MCP (Model Context Protocol) mediante cliente stdio.
- Compatibilidad con agentes de codigo locales: Claude Code, Codex CLI, Cursor, Copilot, Cline y Zed.
- Memoria de proyecto verificada para agentes de programacion.
- Soporte multilingue limitado a ingles y polaco.
- Ejecucion local-first mediante Ollama y GGUF.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Memoria de proyecto para agentes de codigo: el modelo actua como arbitro local que responde preguntas sobre el repositorio con citas literales, integrándose en Claude Code o Cursor mediante MCP para que el agente consulte decisiones y contexto del proyecto sin salir a la nube.
- Q&A sobre documentacion tecnica con citas: en flujos de soporte interno, el modelo recupera fragmentos y responde citando textualmente la fuente, lo que permite auditar cada afirmacion en un repositorio de 1.228 archivos con un pico de RSS de 5.190 MB en `Q4_K_M`.
- Extraccion de registros de transcripciones: a partir de reuniones o sesiones de agente, el modelo extrae entradas estructuradas con cero duplicados de parafraseo en la suite `eval extraction`, lo que reduce el ruido en la base de conocimiento.
- Abstencion en sistemas de soporte: cuando la recuperacion no encuentra evidencia suficiente, el modelo devuelve `unknown` en lugar de alucinar, comportamiento clave para despliegues de atencion al cliente o asistentes internos con requisitos de trazabilidad.
- Arbitraje MCP en pipelines de CI/CD: el modelo puede verificar que las respuestas de un agente estan respaldadas por el codigo o la documentacion del repositorio antes de aceptar un cambio, ejecutandose en local con Ollama.
- Despliegue en portatiles y estaciones de trabajo: con `Q4_K_M` (2,7 GB) y un pico de 5.190 MB de RSS, el modelo cabe en equipos con 8-16 GB de memoria unificada, como el Apple M3 Pro de 18 GB usado en las evaluaciones, sin necesidad de GPU dedicada.
- Evaluacion de repositorios en Python, TypeScript y Go: el modelo supera las suites holdout en los tres lenguajes (24/24) con `Q4_K_M` y `Q8_0`, lo que lo hace adecuado para equipos con stacks heterogeneos.

## Benchmarks y rendimiento

Evaluado el 7 de diciembre de 2026 sobre Apple M3 Pro (18 GB de memoria unificada, macOS) con Ollama local (`num_ctx = 16384`, `temperature = 0`, `ask_timeout = 120 s`), `qwen3-embedding:0.6b` y ArcadeDB 26.11.1 aislado.

| Modelo | Tamano | `eval extraction` (3x) | Duplicados / ruido | `eval run` (20) | `eval memory` | `eval repository .` (20) | Holdout 3x (py/ts/go, 24) |
|---|---|---|---|---|---|---|---|
| `qwen3.5:4b` (sin ajuste) | 4,0 GB | fallo (13/15, errores de esquema) | 48,7% | fallo 84,2% | fallo (184,1 s) | no superado | fallo 16/24 |
| `qwen3.5:9b` (baseline v0.13.0) | 7,6 GB | superado 15/15 (241,4 s) | 21,7% | superado 20/20 (668,1 s) | superado (245,3 s) | superado 16/20 (1 incorrecta) | superado 24/24 (616,2 s) |
| `cairnmind-4b-lora-v2:q8_0` | 4,5 GB | fallo 14/15 (217,6 s) | 12,5% (1 dup) | superado 20/20 (454,9 s) | superado (111,7 s) | superado 17/20 (0 incorrectas) | superado 23/24 (357,1 s) |
| `v3:q8_0` | 4,5 GB | superado 15/15 (218,3 s) | 0 dups (11,8% rej) | superado 20/20 (429,9 s) | superado (106,6 s) | superado 17/20 (1 incorrecta, Q&A 464,0 s) | superado 24/24 (325,2 s) |
| `v3:q4_k_m` | 2,7 GB | superado 15/15 (213,5 s) | 0 dups (11,8% rej) | superado 20/20 (425,0 s) | superado (99,3 s) | superado 17/20 (1 incorrecta, Q&A 435,5 s) | superado 24/24 (301,2 s) |

Ambas cuantizaciones de v3 superan las 7/7 suites de evaluacion de Cairnmind. La unica respuesta incorrecta en `eval repository .` se debe a un distractor literal (`timeout=120` en `importers.py`) cuando la recuperacion no devolvio el valor correcto de `config.py` (`60.0`), el mismo fallo que presenta el baseline de 9B.

## Requisitos de hardware

- VRAM/RAM para inferencia: `Q4_K_M` ocupa 2,7 GB en disco y alcanza un pico de RSS de 5.190 MB en Q&A con embeddings sobre un repositorio de 1.228 archivos; `Q8_0` ocupa 4,5 GB en disco y 6.821 MB de pico de RSS.
- GPU recomendadas: no se documentan GPU dedicadas en la informacion disponible; el modelo se evaluo en Apple M3 Pro con memoria unificada de 18 GB.
- Cabe en GPU de consumo: por tamano de pesos (2,7-4,5 GB), es compatible con GPU de consumo con 8 GB o mas de VRAM, aunque no hay mediciones publicadas en esas plataformas.
- Opciones de despliegue: Ollama (via `ollama pull hf.co/cairnmind/cairnmind-qwen35-4b-v3-gguf:Q4_K_M` o creacion directa con `Modelfile.q4_k_m` / `Modelfile.q8_0`), y cualquier runtime compatible con GGUF. No se documentan despliegues con vLLM o TGI.
- Latencia y throughput: `eval run` en 425,0 s (`Q4_K_M`) y 429,9 s (`Q8_0`) frente a 668,1 s del baseline de 9B; `eval memory` en 99,3 s y 106,6 s frente a 245,3 s; holdout 24 en 301,2 s y 325,2 s frente a 616,2 s. El rendimiento en Windows/RTX no esta medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suites Cairnmind | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cairnmind-qwen35-4b-v3` (`Q4_K_M`) | 4B (base Qwen3.5-4B) | 16.384 | 7/7 suites, 0 duplicados, holdout 24/24 | Apache-2.0 | GGUF en HF, Ollama |
| `cairnmind-qwen35-4b-v3` (`Q8_0`) | 4B (base Qwen3.5-4B) | 16.384 | 7/7 suites, 0 duplicados, holdout 24/24 | Apache-2.0 | GGUF en HF, Ollama |
| `qwen3.5:4b` (sin ajuste) | 4B | no disponible | fallo en 4 suites, holdout 16/24 | Apache-2.0 (base) | Ollama |
| `qwen3.5:9b` (baseline) | 9B | no disponible | 7/7 suites, 21,7% ruido, holdout 24/24 | Apache-2.0 (base) | Ollama |
| `cairnmind-4b-lora-v2:q8_0` | 4B | 16.384 | fallo en `eval extraction` (14/15), holdout 23/24 | Apache-2.0 | GGUF en HF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo esta entrenado para abstenerse (`unknown`) cuando no hay evidencia, pero en `eval repository .` se observo una respuesta incorrecta por citar un distractor literal (`timeout=120`) en lugar del valor correcto (`60.0`).
- Limitaciones de contexto e idioma: la ventana configurada es de 16.384 tokens y los idiomas soportados son unicamente ingles y polaco; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Caveats para produccion: las evaluaciones son ejecuciones aisladas unicas en Apple M3 Pro; el rendimiento en Windows/RTX y el emparejamiento end-to-end con `cairnmind/cairnmind-nli-deberta-v3-base-v3` (`--verifier nli`) no estan medidos. El modelo esta especializado en tareas de Cairnmind y no debe usarse como modelo generalista sin validacion previa.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos.
- El modelo se distribuye como GGUF; no hay pesos en safetensors ni versiones para fine-tuning adicional en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cairnmind/cairnmind-qwen35-4b-v3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web de Cairnmind: https://cairnmind.dev
- Benchmarks: https://cairnmind.dev/benchmarks/
- GitHub: https://github.com/piotrwozn/cairnmind
- PyPI: https://pypi.org/project/cairnmind/
- Glama MCP: https://glama.ai/mcp/servers/piotrwozn/cairnmind

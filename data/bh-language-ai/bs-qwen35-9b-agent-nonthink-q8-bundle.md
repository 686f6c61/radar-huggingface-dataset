# BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un repositorio de archivo publicado por el equipo GAMA / BH-Language-AI que conserva el historial completo de 15 builds GGUF Q8_0 del modelo BH-AgentMujo-1-9B, un ajuste fino orientado a agentes y function calling sobre Qwen/Qwen3.5-9B. El modelo resuelve el problema de dotar a un LLM de 9.000 millones de parametros de capacidades fiables de invocacion de herramientas en bosnio (codigo ISO `bs`), un idioma con escasisima representacion en modelos ajustados para agentes. La relevancia actual reside en que el autor publica trazabilidad completa de cada iteracion de entrenamiento (SFT y DPO) con metricas de puerta reproducibles sobre un banco propio de 48 casos.

Arquitectura transformer densa (no MoE) heredada de Qwen3.5-9B, con 8.953.803.264 parametros reales verificados en safetensors, 32 capas, dimension oculta 4096 y vocabulario de 248.320 tokens. El repositorio ocupa 85,7 GB e incluye tanto los pesos en formato GGUF Q8_0 (aproximadamente 9,5 GB por fichero) como los pesos originales en safetensors. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Este repositorio concreto es un archivo historico, no la version recomendada para produccion: el propio autor redirige al repositorio `bh-agentmujo-1-9b` para despliegue, donde `model-Q8_0.gguf` corresponde a gold06 con refuerzo de pesos de las iteraciones gold01, gold02, gold04 y gold05. La version de lanzamiento v1.0 (gold06) alcanza 0,70 en la puerta de herramienta y 0,846 en la de argumentos sobre AgentMujo-Bench v0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos originales en safetensors |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors |
| Dimension oculta | 4096 |
| Numero de capas | 32 |
| Tamano de vocabulario | 248.320 |
| Tamano del repositorio | 85,7 GB (15 ficheros GGUF, ~143 GB segun model card; ~9,5 GB por fichero) |
| Modelo base | Qwen/Qwen3.5-9B (commit `c20223623`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 32 capas con dimension oculta 4096 y vocabulario de 248.320 tokens, bajo licencia Apache-2.0. Sobre esta base se aplico una cadena de ajuste fino supervisado (SFT) en dos fases de rango LoRA: primero r16 con las iteraciones jt01 a jt05 sobre una mezcla v0.35, despues r64 con r6401 a r6406, y finalmente las iteraciones gold01 a gold06 que constituyen la traza de lanzamiento. Existe ademas una rama DPO separada (dpo01) y builds experimentales v0.1 a v0.6.

La innovacion principal no es arquitectonica sino de proceso: el autor documenta cada iteracion con metricas de puerta sobre AgentMujo-Bench v0.5 (48 casos, margen de error de mas o menos 2,08 puntos porcentuales), lo que permite auditar que iteracion mejoro o degradó el comportamiento. La cuantizacion se realizo con `convert_hf_to_gguf.py --no-mtp` de llama.cpp en formato Q8_0. El perfil de razonamiento extendido (etiquetas think) no forma parte del lanzamiento: esta es la variante non-think. El entrenamiento se realizo con el framework `agentmujo-training` del propio equipo.

## Capacidades

- Generacion de texto conversacional en bosnio, con soporte de plantilla de chat (`apply_chat_template`).
- Function calling / tool calling: invocacion de herramientas con argumentos estructurados, evaluado especificamente en el banco AgentMujo-Bench.
- Razonamiento multi-paso orientado a agentes: cadenas de comprobacion antes de actuar (comportamiento check-then-ask intencional).
- Capacidades de agente para tareas de inventario, consulta de precios y verificacion de datos (segun el ejemplo de la model card).
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues limitadas al bosnio como idioma declarado.
- No incluye modo de razonamiento extendido (variante non-think); el perfil think no forma parte del lanzamiento.

## Casos de uso

- Atencion al cliente en bosnio: el modelo gestiona conversaciones multi-turno con function calling para consultar estado de pedidos, stock o precios, apoyandose en la plantilla de chat y en la invocacion estructurada de herramientas evaluada en el banco.
- Automatizacion de back-office con agentes: verificacion de inventario y precios (ejemplo literal de la model card: comprobar stock de un articulo y devolver su precio) mediante llamadas a herramientas con argumentos tipados.
- Despliegue en local con llama.cpp u Ollama: al estar en GGUF Q8_0 (~9,5 GB por fichero), puede servirse con `llama serve` u `ollama run` en hardware de gama alta de consumo o en servidores modestos.
- Pipelines de agentes con endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en infraestructuras que hablan el protocolo de la API de inferencia estandar.
- Prototipado de asistentes para el mercado bosnio: al ser uno de los pocos modelos ajustados para agentes en `bs`, sirve para validar flujos conversacionales antes de invertir en modelos mayores.
- Investigacion en SFT y DPO: el repositorio conserva la traza completa (gold01 a gold08, v0.1 a v0.6, dpo01) con metricas por iteracion, lo que lo convierte en material util para estudiar el efecto de la mezcla de datos y el rango LoRA en el comportamiento de agentes.
- Evaluacion de robustez de tool calling: el banco AgentMujo-Bench v0.5 con 48 casos y sus puertas de herramienta y argumentos permiten reproducir la evaluacion del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre AgentMujo-Bench v0.5 (48 casos, prompt de produccion por defecto, margen de mas o menos 2,08 pp):

| Fichero | Puerta herramienta | Puerta argumentos | Notas |
|---|---|---|---|
| `model-gold06-Q8_0.gguf` (release v1.0) | 0,70 | 0,846 | loop tool 0,833; strict 0,75; task 0,979 |
| `model-q8-gold05.gguf` | 0,667 | 0,808 | archivo |
| `model-q8-gold04.gguf` | mejor antes de gold06 | no disponible | archivo |
| `model-q8-gold03.gguf` | 0,50 | 0,50 | regresion por sesgo de listado |
| `model-q8-gold02.gguf` | 0,633 | 0,731 | archivo |
| `model-q8-gold01.gguf` | 0,60 | 0,654 | primer formato por defecto |
| `model-q8-gold07/08.gguf` | sin metricas de puerta | sin metricas de puerta | experimental |

Benchmark adicional del equipo (linea computer-use, no especifico de este modelo): ScreenSpot-Pro 1.355/1.581 = 85,71 % (DOI 10.5281/zenodo.24732632). No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 9,5 GB de pesos mas overhead de contexto y cache KV; en la practica, entre 11 y 14 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; A100 o H100 para despliegues concurrentes o contextos largos; RTX 3090 o 4080 (16-24 GB) validas para Q8_0 con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para Q8_0; con cuantizaciones menores (no incluidas en este repositorio) cabria en 8 GB.
- Opciones de despliegue: llama.cpp (`llama serve -hf ... --gguf-model model-gold06-Q8_0.gguf`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b`), y endpoints compatibles con la API estandar; vLLM o TGI requeririan los pesos safetensors incluidos en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B (este) | 8,95 B | no disponible | Agentes y tool calling en bosnio | Apache-2.0 | GGUF Q8_0 + safetensors |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista multilingue | Apache-2.0 | safetensors |
| bh-agentmujo-1-4b | ~4 B | no disponible | Agentes en bosnio, menor tamano | no disponible | GGUF |
| bh-agentmujo-1-2b | ~2 B | no disponible | Agentes en bosnio, despliegue ligero | no disponible | GGUF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~9 B | no disponible | Base bosnia sin ajuste de agente | no disponible | GGUF Q8 |

La comparativa con modelos de la misma categoria (agentes de ~9 B en idiomas de bajos recursos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un archivo historico de 15 builds; para produccion el autor recomienda el repositorio `bh-agentmujo-1-9b` con `model-Q8_0.gguf`, que incorpora refuerzo de pesos de iteraciones anteriores.
- Limitacion conocida de gold06: en escenarios sin herramienta disponible la puntuacion cae a 0,25-0,50; la capa de politica del sistema debe filtrar el exceso de invocaciones.
- Comportamiento check-then-ask en lugar de accion ciega: es intencional, pero puede ralentizar flujos que esperan ejecucion directa.
- El perfil de razonamiento extendido (etiquetas think) no forma parte del lanzamiento; es una variante non-think.
- Idioma declarado unicamente bosnio (`bs`); el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de 9 B, especialmente en argumentos de herramientas cuando el esquema no se proporciona explicitamente.
- Sesgos no documentados en la informacion disponible; el ajuste sobre un corpus bosnio puede introducir sesgos regionales o dialectales.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor advierte que las cuantizaciones GGUF de terceros pueden no estar actualizadas (menciona una correccion de tokenizer del 2026-12-05 que podria faltar en espejos).
- Los espejos en GitCode, AtomGit y CSDN no se actualizan; solo la version de Hugging Face es canonica.
- El banco de evaluacion tiene 48 casos, con margen de mas o menos 2,08 pp: las diferencias entre iteraciones cercanas pueden no ser estadisticamente significativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle
- Repositorio de produccion recomendado: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Repositorio 8q del mismo tamano: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Repositorio 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Repositorio 4B 8q: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Repositorio 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo fuente y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Organizacion: https://huggingface.co/BH-Language-AI
- Notas de evidencia y verificacion: https://gamai.io
- Benchmark computer-use (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI benchmark computer-use: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646

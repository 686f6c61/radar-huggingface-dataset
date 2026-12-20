# EryriLabs/Lightning-Herald-30B-A3B

## Resumen

Lightning-Herald-30B-A3B es un ajuste fino (QLoRA) del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, realizado por EryriLabs y orientado a uso agéntico con tool calling. El modelo conserva la arquitectura híbrida del original (Mamba-2, MoE y atención parcial) con 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite ejecutarlo en una única GPU de 24 GB con cuantización IQ4_XS.

El ajuste se realizó sobre 3.679 trayectorias de agente reales del dataset DJLougen/hermes-agent-traces-filtered, re-renderizadas al formato de chat y sintaxis de tool calls nativa de Nemotron. El objetivo es que el modelo funcione como agente local permanente bajo el harness Hermes Agent, mejorando la precisión en llamadas a herramientas multi-paso sin degradar tareas de terminal.

Su relevancia radica en que combina la eficiencia de un MoE con 3B activos (bajo coste de inferencia) con un entrenamiento específico para agentes, publicado bajo licencia OpenMDW-1.1 y con builds GGUF disponibles para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 + MoE + atención parcial (6 de 52 capas son de atención) |
| Parametros totales | 30B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 32.768 tokens (entrenamiento a 16.384; soporta hasta 65.536 en Q4 sobre 24 GB) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-3.5-Lightning-30B-A3B, una arquitectura híbrida que combina capas Mamba-2 (state space model) con bloques MoE y atención tradicional en solo 6 de sus 52 capas. Esta proporción reducida de atención implica un KV cache muy pequeño, lo que abarata las sesiones agénticas largas. El modelo incluye además una torre MTP (multi-token prediction) heredada del base.

El ajuste se realizó con Axolotl 0.18 mediante QLoRA: carga en 4 bits con `quantize_moe_experts` (expertos enrutados congelados en NF4), LoRA con r=32 y alpha=64 sin dropout, aplicado únicamente a las proyecciones q/k/v/o de atención y a las capas up/down del experto compartido siempre activo. El router, los mixers Mamba-2, los expertos enrutados y la torre MTP se dejaron congelados. La longitud de secuencia de entrenamiento fue de 16.384 tokens con context-parallel. Se entrenó sobre un subconjunto de 1.946 filas (aproximadamente 22 millones de tokens) durante unas pocas horas en dos RTX 3090.

Los datos provienen de 3.679 trayectorias de razonamiento de Hermes Agent (subconjunto de lambda/hermes-agent-reasoning-traces), grabadas originalmente con Kimi y GLM. Cada traza se parseó a un esquema neutro y se re-renderizó con el tokenizador y plantilla de chat de Nemotron: herramientas en formato estructural, razonamiento en etiquetas think y tool calls en XML nativo `<tool_call><function=...>`. Se validó que el 100 % de los tool calls re-parsearan con las reglas de llama.cpp antes de entrenar. El loss masking se aplicó solo a tokens del asistente.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con etiquetas think.
- Tool calling / function calling con sintaxis XML nativa de Nemotron, parseable por llama.cpp con `--jinja`.
- Ejecución de agentes en bucle con hasta 20 iteraciones por tarea.
- Tareas de terminal y CLI dentro de un loop agéntico real.
- Integración con harnesses compatibles con OpenAI API (Hermes Agent, etc.).
- Contexto largo eficiente gracias al KV cache reducido (solo 6 capas de atención).
- No se documentan capacidades de visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Agente local permanente en estación de trabajo: el modelo corre en una única RTX 3090 con IQ4_XS y puede mantenerse activo todo el día bajo un bucle de agente, ya que solo activa 3B parámetros por token y el KV cache es mínimo.
- Automatización de tareas de terminal: HeraldBench-Terminal evalúa 15 tareas CLI a través del loop real del agente con un 93,3 % de éxito, lo que lo hace adecuado para scripts de administración y operaciones repetitivas.
- Orquestación multi-herramienta: el ajuste mejora las llamadas a herramientas multi-paso de un 85,7 % a un 94,3 % en la suite Fox, por lo que es adecuado para flujos que encadenan varias APIs o comandos.
- Integración en pipelines CI/CD como agente de resolución de incidencias: al exponer una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, puede conectarse a orquestadores existentes sin cambios de código.
- Sesiones agénticas de contexto largo: con `-c 65536` en Q4 sobre 24 GB, puede mantener conversaciones y trazas extensas sin reentrenar ni recargar contexto.
- Prototipado de agentes con Hermes Agent: el repositorio incluye una configuración lista en `hermes-preset/`, lo que permite arrancar un agente funcional en minutos.
- Evaluación comparativa de ajustes agénticos: los scripts de evaluación y resultados por tarea están en la carpeta `eval/` del repo, útiles para reproducir y comparar recetas de fine-tuning.

## Benchmarks y rendimiento

| Suite | Stock Lightning | Lightning-Herald | Cambio |
|---|---|---|---|
| Fox agent suite, 25 tareas (media de 5 ejecuciones) | 86,4 % | 91,2 % | +4,8 pts |
| Multi-step tool-calling (7 tareas de Fox) | 85,7 % | 94,3 % | +8,6 pts |
| HeraldBench-Terminal, 15 tareas CLI | 93,3 % | 93,3 % | sin cambio |

Puntuaciones por ejecución (Fox): Stock 84, 88, 92, 84, 84; Herald 92, 92, 88, 88, 96. Terminal: Stock 100, 93, 93, 87, 93; Herald 93, 93, 93, 93, 93.

Modos de fallo contabilizados en 5 ejecuciones de cada suite:

| Modo de fallo | Stock | Herald |
|---|---|---|
| Llamadas a herramienta incorrectas o insuficientes | 5 | 2 |
| Declarar tarea completada sin estarlo | 2 | 1 |
| Alcanzar el límite de 20 iteraciones sin terminar | 3 | 5 |

Todas las mediciones se hicieron con IQ4_XS, mismo build de llama.cpp, temperatura 1.0 y top-p 0.95, mismo harness y mismo conjunto de tareas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS cabe en una GPU de 24 GB; Q4_K_M, Q5_K_M, Q6_K y Q8_0 requieren más memoria según el build.
- GPU recomendadas: RTX 3090 (24 GB) es la referencia usada por el autor; el entrenamiento se hizo en dos 3090. No se documentan requisitos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con IQ4_XS; con contexto de 65.536 tokens en Q4 también cabe en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 999`), cualquier servidor compatible con OpenAI API apuntando a `http://127.0.0.1:8080/v1`; builds GGUF en EryriLabs/Lightning-Herald-30B-A3B-GGUF.
- Latencia y throughput: no se publican cifras concretas; el autor indica que el modelo es "rápido" para un bucle de agente permanente, pero sin números medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lightning-Herald-30B-A3B | 30B totales / 3B activos | 32.768 (hasta 65.536 en Q4) | OpenMDW-1.1 | Ajuste QLoRA sobre Nemotron-3.5-Lightning; orientado a agentes y tool calling |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | 32.768 | OpenMDW-1.1 | Modelo base sin ajuste agéntico; 86,4 % en Fox y 93,3 % en Terminal |
| Modelos comparables de otros fabricantes | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Riesgo de alucinación inherente a modelos de 3B activos; el ajuste reduce llamadas incorrectas pero no elimina el problema.
- El modelo tiende a alcanzar el límite de 20 iteraciones sin terminar más a menudo que el base (5 frente a 3 en 5 ejecuciones de terminal), según el propio autor.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el autor la describe como "other" con enlace a openmdw.ai, por lo que conviene verificar las condiciones exactas.
- El ajuste se entrenó solo sobre 1.946 filas (unos 22 millones de tokens), un volumen reducido que puede limitar la generalización fuera de dominios similares a Hermes Agent.
- Los benchmarks publicados son propios del autor (Fox y HeraldBench-Terminal), no estándar, con 5 ejecuciones y alta varianza; no hay comparación con modelos externos.
- El uso de `--jinja` en llama.cpp es imprescindible para que la sintaxis nativa de tool calls se parsee correctamente.
- El tamaño del repo (65,9 GB) y el número de descargas (19) indican un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/Lightning-Herald-30B-A3B
- Builds GGUF: https://huggingface.co/EryriLabs/Lightning-Herald-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/DJLougen/hermes-agent-traces-filtered
- Dataset original de trazas: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Harness Hermes Agent: https://github.com/NousResearch/hermes-agent
- Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

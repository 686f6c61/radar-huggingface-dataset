# gizai/Ornith-1.5-9B-Gizlang-Q4

## Resumen

Ornith-1.5-9B-Gizlang-Q4 es una distribucion cuantizada del modelo multimodal Ornith-1.5-9B, desarrollado originalmente por ornith-ai y empaquetado por el usuario gizai en el formato propietario `gizlang.llm.2`. Se trata de un modelo de vision-lenguaje orientado a tareas de agente de codigo, construido sobre la familia arquitectonica qwen3_5, que incluye una torre de vision nativa y decodificacion especulativa mediante MTP (multi-token prediction). El paquete ocupa 7,43 GB y combina lineales de 4 bits con rotacion Hadamard y codebook, junto con una cabeza LM de 6 bits.

La relevancia de esta ficha radica en su propuesta de despliegue: segun la model card, el modelo completo mas una cache KV de 4 bits para 122.500 posiciones cabe en una unica GPU de portatil con 8 GB de VRAM (RTX 4060 Laptop), alcanzando 193 tok/s en decodificacion de un solo flujo y 409 tok/s en turnos de agente de codigo. El modelo base declara un 70,6% en SWE-bench Verified y un 47,0% en Terminal-Bench 2.1, cifras que la model card atribuye al modelo original, no a esta cuantizacion.

El punto critico es que la inferencia depende de un binario cerrado y gratuito (`@giz/llm`), mientras que el compilador, el runtime y el CLI son de codigo abierto bajo Apache-2.0. El modelo se distribuye con licencia MIT, soporta APIs compatibles con OpenAI y Anthropic (incluido Claude Code) y ofrece integracion MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia qwen3_5, con torre de vision nativa y MTP para decodificacion especulativa |
| Parametros totales | 5.425.826.960 (segun safetensors del repo); la nomenclatura comercial indica 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 131.072 posiciones segun configuracion de servido; 65.536 en configuracion recomendada para 8 GB |
| Tipos de cuantizacion | Q4 con rotacion Hadamard y codebook en lineales, cabeza LM en 6 bits, cache KV de 4 u 8 bits |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | `gizlang.llm.2` (paquete nativo, safetensors en el repo); no se ofrece GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia qwen3_5 con una torre de vision integrada, lo que habilita la pipeline image-text-to-text. La innovacion principal del paquete es la cuantizacion: lineales de 4 bits con rotacion Hadamard y codebook, cabeza LM de 6 bits y decodificacion especulativa nativa mediante MTP con una tasa de aceptacion declarada del 56%. Esto permite servir el modelo con un motor que no depende de Python, PyTorch ni el toolkit CUDA, con kernels propios para `sm_89` (NVIDIA) y `gfx1151` (AMD ROCm/HIP), ademas de soporte Metal en Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion y el rendimiento del runtime, no el entrenamiento del modelo original. Tampoco se detalla la dimension oculta, el numero de capas ni la configuracion de atencion.

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino, coreano y japones.
- Generacion y edicion de codigo, con orientacion explicita a agentes de codigo (coding-agent).
- Vision-lenguaje: procesamiento de entradas image-text-to-text mediante torre de vision nativa.
- Tool calling y function calling a traves de APIs compatibles con OpenAI Chat Completions.
- Compatibilidad con la API de Anthropic, lo que permite apuntar Claude Code al servidor local.
- Soporte de MCP (Model Context Protocol) para integracion con herramientas externas.
- Decodificacion especulativa MTP integrada, sin necesidad de modelo draft separado.
- Multiples flujos concurrentes mediante `--slots` (hasta 16 en GPUs de 12-24 GB).
- Capacidades multilingues declaradas como `multilingual`, sin detalle de cobertura adicional.

## Casos de uso

- Agente de codigo local en portatil: con 193 tok/s en un solo flujo y 409 tok/s en turnos de agente sobre una RTX 4060 Laptop de 8 GB, el modelo puede ejecutar bucles de edicion y verificacion de codigo sin conexion a la nube, manteniendo los datos en la maquina.
- Integracion con Claude Code: configurando `ANTHROPIC_BASE_URL` hacia el servidor local, el modelo actua como backend de un agente de terminal con contexto de 65K, util para equipos que no pueden enviar codigo a APIs externas.
- Procesamiento de documentacion tecnica con imagenes: gracias a la torre de vision y a la pipeline image-text-to-text, puede extraer y razonar sobre diagramas, capturas de pantalla y esquemas dentro de un flujo de documentacion.
- Automatizacion de tareas de terminal: el 47,0% declarado en Terminal-Bench 2.1 lo hace adecuado para agentes que ejecutan comandos, interpretan salidas de herramientas y corrigen errores de forma iterativa.
- Servicio multiusuario en GPU de gama media: con `--slots 16 --context 131072 --kv 8` en GPUs de 12-24 GB, puede atender varias sesiones concurrentes de asistencia tecnica con contexto largo.
- Despliegue en hardware AMD o Apple Silicon: los kernels ROCm/HIP y Metal permiten servir el modelo en Strix Halo (48 tok/s en decodificacion greedy) o en equipos Mac, ampliando el parque de hardware compatible.
- Prototipado de herramientas MCP: al soportar MCP y APIs compatibles con OpenAI, sirve para desarrollar y probar servidores de herramientas locales antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

Los datos de calidad corresponden al modelo base, segun cita la propia model card; no se han publicado mediciones de esta cuantizacion sobre los mismos benchmarks.

| Benchmark | Ornith-1.5-9B (base) |
|---|---|
| SWE-bench Verified | 70,6% |
| Terminal-Bench 2.1 (Claude Code) | 47,0% |

Rendimiento de inferencia medido por el autor del paquete:

| Hardware / carga | Configuracion | Decodificacion | Prefill | Capacidad KV |
|---|---|---|---|---|
| RTX 4060 Laptop 8 GB (`sm_89`) | 1 flujo, `--kv 4`, MTP 56% | 193 tok/s (3,8x frente a 51 tok/s sin draft) | 1.532 tok/s (1K) | 122.500 posiciones |
| RTX 4060 Laptop 8 GB | 2 flujos, `--slots 4` | 359 tok/s totales | 1.530 tok/s | 118.100 posiciones |
| RTX 4060 Laptop 8 GB | Agente de codigo de 6 turnos, 65K ctx | 409 tok/s por respuesta (1 agente); 314 tok/s (2 agentes) | TTFT de 3,3-3,6 s en turnos tardios | Sin OOM |
| AMD Radeon 8060S (Strix Halo, `gfx1151`) | ROCm/HIP, greedy | 48,0 tok/s | 886-895 tok/s (1K) | Contexto UMA completo |

## Requisitos de hardware

- VRAM estimada: 6,51 GB de pesos mas 912 MB de torre de vision bajo demanda; el paquete completo son 7,43 GB.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti y RTX 4070 Laptop para 8 GB con KV de 4 bits; GPUs de 12-24 GB para 16 slots y KV de 8 bits y contexto de 131K.
- Cabe en GPU de consumo: si, en GPUs de 8 GB como la RTX 4060 Laptop, con 1,47 GB de VRAM libre tras cargar pesos y cache.
- Opciones de despliegue: exclusivamente el runtime Gizlang (`giz serve`, instalable via `npm install -g @gizai/cli` o binario directo). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Plataformas: Linux x86-64, macOS (Apple Silicon e Intel) y Windows x64; kernels para NVIDIA `sm_89`, AMD `gfx1151` y Metal.
- Latencia y throughput: 193 tok/s en un flujo y 1.532 tok/s de prefill en RTX 4060 Laptop; 48 tok/s en decodificacion en Strix Halo; TTFT de 3,3-3,6 s en turnos tardios de agente con 3,7K tokens nuevos.
- Requisitos de software: cero dependencias de Python, PyTorch o CUDA toolkit; el binario se descarga verificado por SHA-256 en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Gizlang-Q4 | 5,43B (safetensors); 9B nominales | Hasta 131K | MIT (modelo); binario de inferencia cerrado | `gizlang.llm.2` / runtime Gizlang | Vision nativa, MTP, orientado a agentes de codigo |
| Ornith-1.5-9B (base) | 9B nominales | no disponible | MIT | safetensors | Modelo original sin cuantizar; 70,6% SWE-bench Verified |
| Alternativas de 7-9B para codigo en local | no disponible | no disponible | no disponible | GGUF, safetensors | No se dispone de datos verificables en la informacion proporcionada |

No se han proporcionado datos de benchmarks ni especificaciones de modelos alternativos comparables en la informacion disponible, por lo que la comparativa cuantitativa con otros modelos de la misma categoria no puede completarse.

## Limitaciones y advertencias

- La inferencia requiere un binario cerrado y gratuito (`@giz/llm`); aunque el modelo es MIT, la herramienta de ejecucion no es de codigo abierto, lo que limita la auditabilidad del stack completo.
- El formato `gizlang.llm.2` no es portable: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que ata el despliegue al runtime de Gizlang.
- Los benchmarks de calidad (SWE-bench Verified, Terminal-Bench 2.1) corresponden al modelo base sin cuantizar; el impacto de la cuantizacion Q4 en la precision no se ha medido en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni tasas de error factual para esta cuantizacion.
- Cobertura idiomatica limitada a en, zh, ko, ja y `multilingual` sin detalle; el rendimiento en castellano no esta documentado.
- Sesgos conocidos no documentados en la model card.
- La tasa de aceptacion MTP del 56% y las cifras de throughput son mediciones del autor en hardware concreto; pueden variar en otras configuraciones.
- El contexto maximo de 131K solo es viable en GPUs de 12-24 GB con KV de 8 bits; en 8 GB la configuracion practica es de 65K.
- El modelo declara cero telemetria, pero la verificacion depende del binario cerrado; el autor sugiere auditarlo con `strace` en Linux.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del toolchain (Apache-2.0): https://github.com/gizai/gizlang
- Servicio de inferencia: https://gizstack.com/inference
- Manifiestos de releases: https://gizstack.com/api/releases
- Paquetes firmados: https://gizstack.com/packages
- Instalador: https://gizstack.com/install
- Plataforma del autor: https://giz.ai

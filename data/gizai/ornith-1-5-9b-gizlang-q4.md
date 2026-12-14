# gizai/Ornith-1.5-9B-Gizlang-Q4

## Resumen

Ornith-1.5-9B-Gizlang-Q4 es un paquete de pesos cuantizados del modelo Ornith-1.5-9B, desarrollado por el usuario gizai sobre el modelo base de ornith-ai. Se distribuye en el formato propietario gizstack, disenado especificamente para el motor de inferencia Gizlang, y no es cargable por vLLM, Transformers ni llama.cpp. El modelo base es un transformer multimodal (image-text-to-text) de aproximadamente 9B parametros, orientado a tareas de agente de codigo, con vision nativa y decodificacion especulativa MTP integrada.

La relevancia de este paquete radica en su objetivo de ejecutar un agente de codigo de 9B parametros dentro de una unica GPU de consumo de 8 GB de VRAM, con un peso de 6,51 GB en lineales de 4 bits (codebook), cabeza LM de 6 bits y torre de vision de 912 MB cargada bajo demanda. El autor reporta 193 a 409 tok/s de decodificacion en una RTX 4060 Laptop mediante decodificacion especulativa MTP nativa con una tasa de aceptacion del 56 por ciento.

El modelo hereda las capacidades del base Ornith-1.5-9B, que segun la model card obtiene 70,6 por ciento en SWE-bench Verified y 47,0 por ciento en Terminal-Bench 2.1. La licencia del paquete es MIT, aunque el motor de inferencia necesario para cargarlo es un binario cerrado y gratuito bajo la GizStack Inference Free License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision tower y MTP para decodificacion especulativa; tag de arquitectura qwen3_5 |
| Parametros totales | 5.425.826.960 (pesos en metadatos del Hub); modelo base nominado como 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131.072 tokens (flag --context 131072); 65.536 en configuracion de 8 GB; capacidad KV reportada de 122.500 posiciones con KV de 4 bits en 8 GB |
| Tipos de cuantizacion | 4-bit codebook en lineales, 6-bit en LM head; KV cache de 4 u 8 bits |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | MIT (pesos); motor de inferencia bajo GizStack Inference Free License (binario cerrado); toolchain Apache-2.0 |
| Formato de pesos | gizstack (ramas cb4/main); no compatible con safetensors estandar, GGUF, NVFP4 ni FP8 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer multimodal con torre de vision nativa para entrada image-text-to-text y con decodificacion especulativa MTP (multi-token prediction) integrada en los pesos. El paquete gizstack aplica cuantizacion por codebook de 4 bits con transformada de Hadamard en las capas lineales y 6 bits en la cabeza de lenguaje; la torre de vision se mantiene en un modulo separado de 912 MB que se carga bajo demanda. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del paquete cuantizado no detalla el proceso de entrenamiento del modelo original.

La innovacion tecnica principal del paquete es el formato gizstack y su motor asociado, que incluye compilador, runtime, IR de kernels GPU y CLI de codigo abierto (Apache-2.0), mientras que el motor de inferencia @giz/llm es un binario cerrado gratuito. El motor implementa decodificacion especulativa MTP nativa, gestion de KV cache configurable (--kv 2/4/8), multiples slots concurrentes, soporte de API compatible con OpenAI y Anthropic, y soporte MCP. Tambien incluye un flag --script-guard para evitar filtraciones entre sistemas de escritura.

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino, coreano, japones y otros idiomas (multilingual).
- Generacion y edicion de codigo orientada a agentes (coding-agent), con soporte de flujos multi-paso.
- Vision: entrada de imagenes mediante torre de vision nativa; la version v0.2.2 anade soporte de video.
- Tool calling / function calling, con reporte de capacidades en /v1/models (tool_calling, vision, video, reasoning).
- Compatibilidad con API de OpenAI y de Anthropic, lo que permite apuntar clientes como Claude Code al servidor local.
- Soporte de MCP (Model Context Protocol) para integracion de herramientas.
- Decodificacion especulativa MTP nativa para acelerar la generacion.
- Modo de razonamiento (reasoning) reportado por el endpoint de capacidades.

## Casos de uso

- Agente de codigo local en portatil: con 6,51 GB de pesos y KV de 4 bits, el modelo cabe en una GPU de 8 GB y permite ejecutar agentes de codigo multi-turno con salidas de herramientas largas (1.500 palabras por turno) sin OOM, segun las mediciones del autor.
- Integracion con Claude Code: al exponer una API compatible con Anthropic en 127.0.0.1:8000, se puede apuntar Claude Code al modelo local para tareas de edicion y refactorizacion sin enviar codigo a la nube.
- Asistente de terminal y automatizacion de shell: el rendimiento reportado en Terminal-Bench 2.1 (47,0 por ciento) lo hace adecuado para tareas de linea de comandos guiadas por agente.
- Procesamiento de documentacion con imagenes: la torre de vision permite tareas image-text-to-text como extraccion de informacion de capturas, diagramas o documentos escaneados.
- Servicio multiusuario ligero: con --slots 16 y --context 131072 en GPUs de 12 a 24 GB se puede atender concurrencia moderada con KV de 8 bits.
- Automatizacion de CI/CD con tool calling: el soporte de function calling y MCP permite integrar el modelo en pipelines que invocan herramientas externas (tests, linters, despliegues).
- Despliegue en hardware AMD o Apple Silicon: el motor soporta ROCm/HIP y Metal, con 48 tok/s reportados en Radeon 8060S (Strix Halo).

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor (RTX 4060 Laptop 8 GB, temperatura 0, mismos pesos Hadamard Q4/Q6):

| Hardware / carga | Configuracion | Decodificacion | Prefill | KV en VRAM |
|---|---|---:|---:|---|
| RTX 4060 Laptop 8 GB | 1 stream, --kv 4, MTP 56% aceptacion | 193 tok/s (3,8x vs 51 tok/s sin draft) | 1.532 tok/s (1K) | 122,5K posiciones |
| RTX 4060 Laptop 8 GB | 2 streams, --slots 4 | 359 tok/s total | 1.530 tok/s | 118,1K posiciones |
| RTX 4060 Laptop 8 GB | agente 6 turnos, 65K ctx | 409 tok/s (1 agente), 314 tok/s (2 agentes) | TTFT 3,3-3,6 s en turnos tardios | sin OOM |
| Radeon 8060S (Strix Halo) | ROCm/HIP, greedy | 48,0 tok/s | 886-895 tok/s (1K) | contexto UMA completo |

Calidad del modelo base (citada de ornith-ai/Ornith-1.5-9B, no medida sobre el cuantizado):

| Benchmark | Resultado |
|---|---:|
| SWE-bench Verified | 70,6% |
| Terminal-Bench 2.1 (Claude Code) | 47,0% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para este paquete.

## Requisitos de hardware

- VRAM estimada: 6,51 GB de pesos mas 912 MB de torre de vision bajo demanda; con KV de 4 bits cabe en 8 GB dejando 1,47 GB libres en el escenario medido.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop (8 GB); para mayor concurrencia y KV de 8 bits, GPUs de 12 a 24 GB o superiores.
- Cabe en GPU de consumo: si, en GPUs de 8 GB; tambien en AMD Radeon 8060S (Strix Halo) y Apple Silicon via Metal.
- Opciones de despliegue: exclusivamente el motor Gizlang (giz serve), instalable via npm (@gizai/cli) o binario directo. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 193 tok/s en un stream y 409 tok/s en agente de 6 turnos en RTX 4060 Laptop; TTFT de 3,3-3,6 s en turnos tardios con 3,7K tokens nuevos; prefill de 1.532 tok/s a 1K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Gizlang-Q4 | ~5,4B (metadatos) / 9B nominal | hasta 131K | gizstack / Gizlang (cerrado) | MIT pesos | 70,6% SWE-bench Verified (base); 8 GB VRAM |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | safetensors / estandar | no disponible | Modelo base sin cuantizar; requiere mas VRAM |
| gizai/Qwen4-35B-A3B-Gizlang-NV4 | 35B (MoE, A3B) | no disponible | gizstack / Gizlang | no disponible | Alternativa MoE mayor del mismo autor para GPUs con mas VRAM |

La comparativa con alternativas fuera del ecosistema Gizlang no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es cargable por vLLM, Transformers ni llama.cpp; depende de un motor de inferencia cerrado y gratuito, lo que limita la portabilidad y la auditoria del runtime.
- El formato gizstack es propietario; migrar a otro stack exige reconvertir desde el modelo base.
- Los benchmarks de calidad (SWE-bench, Terminal-Bench) corresponden al modelo base sin cuantizar; el impacto de la cuantizacion Q4/Q6 en la calidad no se cuantifica en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 9B en tareas de codigo y agentes; no se documentan evaluaciones de robustez.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados limitados a en, zh, ko, ja y multilingual; el castellano no figura explicitamente, por lo que el rendimiento en espanol es incierto.
- La licencia MIT aplica a los pesos, pero el uso en produccion requiere aceptar la GizStack Inference Free License del binario de inferencia.
- El modelo base se distribuye como base_model quantized; no se detalla el proceso de entrenamiento ni los datos, lo que dificulta evaluar procedencia y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Documentacion de formatos gizstack: https://gizstack.com/docs/platform/llm-formats
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Alternativa MoE: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Instalador: https://gizstack.com/install
- Servicio giz.ai: https://giz.ai

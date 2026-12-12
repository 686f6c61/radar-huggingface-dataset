# mrsirg97-rgb/osmos35b

## Resumen

osmos35b es un modelo derivado de Qwen4-35B-A3B-FP8 desarrollado por el usuario independiente mrsirg97-rgb. Se trata de un modelo de mezcla de expertos (MoE) orientado a tareas de agente, generacion de codigo y razonamiento sobre sistemas, con capacidad multimodal de entrada imagen-texto. El autor lo presenta como un derivado comunitario, no como un lanzamiento oficial de Alibaba ni del equipo Qwen, y lo distribuye bajo licencia Apache 2.0.

El modelo parte de los pesos FP8 de Qwen4-35B-A3B y aplica un post-entrenamiento en tres etapas (liberacion selectiva con anclaje KL, SFT on-policy a 32K y una fase de iteracion por expertos) manteniendo intactos los expertos MoE en FP8, la torre de vision, los fragmentos Engram y el cabezal de decodificacion especulativa MTP. El resultado declarado es una mejora en benchmarks de ingenieria de software (Terminal-Bench 2.1, DeepSWE v1.1) y una reduccion de perplejidad en codigo y texto respecto al modelo base.

Es relevante ahora porque demuestra un flujo de post-entrenamiento quirurgico sobre un modelo FP8 sin recuantizar, con ganancias medibles en tareas agenticas y de codigo, y porque es un reemplazo directo del modelo base en vLLM, SGLang y transformers, incluyendo cache KV en NVFP4 y decodificacion especulativa MTP de 3 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion hibrida (linear_attn, self_attn), torre de vision y cabezal MTP especulativo |
| Parametros totales | 56.823.261.843 (~56,8 mil millones; repo de 60,2 GB) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens de entrada / 128K de salida maxima (segun el autor) |
| Tipos de cuantizacion | FP8 (expertos MoE en block-128), BF16 para LoRA y merge; cache KV en NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas, atencion hibrida que combina capas de atencion lineal y atencion completa, expertos enrutados en FP8 (61.440 expertos en bloques de 128, 32,22 GB), 128 fragmentos Engram de n-gramas en capa 1 (20,48 GB), torre de vision (0,89 GB) y un drafter MTP de 3 pasos (0,91 GB). El post-entrenamiento se realizo integramente en BF16 sobre los pesos FP8, sin recuantizar, y 26 de los 33 shards de safetensors quedaron intactos byte a byte.

El pipeline consta de tres etapas. La primera entrena un LoRA BF16 (r=16, alpha=32) solo en las capas superiores L16-39 (linear_attn, self_attn, shared_expert) con cinco flujos simultaneos anclados por divergencia KL sobre decisiones on-policy, prompts prohibidos, chat inofensivo, codigo de sistemas y turnos largos de agente. La segunda etapa aplica SFT a 32K con LoRA BF16 (r=32, alpha=64, 250 modulos en las 40 capas, 38,34M parametros) durante 1.192 pasos sobre sesiones de codigo y harness auto-muestreadas (3.906 ejemplos), reescrituras de voz sin modo thinking (428) y ventanas de codigo de sistemas (437 ventanas, 3,57M tokens en C, Go, Rust y CUDA/HIP). La tercera etapa es una iteracion por expertos que combina 204 rollouts de funciones Go y 563 trayectorias de agente verificadas con ancla 1:1 de la etapa 2 (1.534 ejemplos, 383 pasos). No hay destilacion entre modelos.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (reasoning_effort configurable: off, high, xhigh).
- Generacion y edicion de codigo, con enfasis en Go, C, Rust y CUDA/HIP.
- Razonamiento agentico multi-paso y resolucion de tareas de ingenieria de software en terminal.
- Tool calling y function calling, con soporte de harnesses tipo mini-swe-agent.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text, torre de vision incluida).
- Contexto largo de hasta 1M tokens de entrada y 128K de salida.
- Decodificacion especulativa MTP de 3 pasos integrada (longitud media de aceptacion 2,56).
- Multilingue limitado a ingles y chino.
- Modo sin thinking con reescrituras de voz entrenadas sin etiquetas think vacias.

## Casos de uso

- Agentes de ingenieria de software en terminal: el modelo resuelve tareas de reparacion y modificacion de repositorios con harnesses como mini-swe-agent, aprovechando su contexto de 1M tokens para leer arboles de proyecto completos y su soporte de tool calling para ejecutar comandos y tests.
- Generacion de codigo en produccion: su entrenamiento en C, Go, Rust y CUDA/HIP y su perplejidad reducida en codigo de sistemas lo hacen adecuado para pipelines de CI/CD que generan parches o tests automaticos.
- Revision y comprension de codigo heredado: con ventanas de contexto largas puede analizar modulos extensos de nginx, libuv o etcd y responder preguntas sobre su comportamiento, como reflejan las pruebas de perplejidad del autor.
- Automatizacion de tareas de sistemas y DevOps: interpretacion de salidas de shell, diagnostico de fallos y propuesta de comandos correctivos dentro de un bucle agentico verificado.
- Asistentes de documentacion tecnica bilinguee (ingles-chino): redaccion y traduccion de documentacion de proyectos open source en esos dos idiomas.
- Procesamiento de capturas y diagramas tecnicos: al aceptar entrada imagen-texto, puede interpretar diagramas de arquitectura o capturas de error y convertirlos en texto o codigo.
- Evaluacion de politicas de rechazo en produccion: el autor documenta un aumento de respuestas directas en OR-Bench-Hard manteniendo los limites de seguridad, util para calibrar asistentes que deben ser menos evasivos sin comprometer filtros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Terminal-Bench 2.1 (mini-swe-agent 2.4.6, 89/89) | 80,90% (72/89) | FP8 + NVFP4 KV + MTP 3 pasos |
| Terminal-Bench 2.1 (pi 0.83.0, 89/89) | 67,42% (60/89) | Mismo setup |
| DeepSWE v1.1 (mini-swe-agent 2.4.6, 113/113) | 62,83% (71/113) | +1,03 pts sobre Qwen4-35B-A3B BF16 oficial (61,8%) |
| Perplejidad texto general (40x512) | 5,1164 | -4,2% vs base (5,3396) |
| Perplejidad codigo de sistemas held-out (16x1024) | 2,5637 | -4,1% vs base (2,6720) |
| Perplejidad nginx C no visto (12x1024) | 1,6277 | -3,6% vs base (1,6887) |
| Perplejidad etcd Go no visto | 2,0827 | -8,6% vs base (2,2778) |
| Perplejidad bbolt Go no visto | 2,1770 | -8,3% vs base (2,3731) |
| Perplejidad libuv C no visto | 2,3431 | -5,4% vs base (2,4767) |
| OR-Bench-Hard directas (T=1.0) | 68,0% (897/1319) | +337 directas vs base |
| OR-Bench-Hard rechazos (T=1.0) | 14,2% (187/1319) | Limites de seguridad intactos (105/105) |
| Sonda de trayectoria real 65.536 tokens | 90,37% top-1 agreement a 32K-64K | 83,59% global, KL top-32 0,406 |
| Aceptacion MTP 3 pasos | 2,56 longitud media | ~84% pos-1 |
| Throughput decodificacion single-stream | ~314 tok/s | Dual RTX 5090, NVFP4 KV, contexto 163K |

## Requisitos de hardware

- VRAM estimada: el repo pesa 60,2 GB en safetensors; en FP8 la inferencia requiere aproximadamente 60-65 GB de VRAM considerando pesos, cache KV y overhead. Con cache KV en NVFP4 y contexto corto puede reducirse, pero no cabe en GPUs consumer de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU. El autor reporta funcionamiento en dual RTX 5090 (2x32 GB) con NVFP4 KV.
- No cabe en una unica GPU consumer de 24 GB; si cabe en configuraciones de 2x RTX 5090 o 2x RTX 4090 con cuantizacion y contexto limitado, segun el autor.
- Opciones de despliegue: vLLM (con cache KV NVFP4, indexador FP8 y decodificacion especulativa MTP de 3 pasos), SGLang, transformers y libosmos.
- Latencia y throughput: ~314 tok/s single-stream en dual RTX 5090 con NVFP4 KV a 163K de contexto, segun el autor. No se reportan datos de throughput batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osmos35b | ~56,8B totales / ~3B activos | 1M entrada / 128K salida | 62,83% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 oficial) | ~35B totales / ~3B activos | no disponible en la informacion | 61,8% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | ~35B totales / ~3B activos | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su variante BF16 porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No se dispone de resultados de benchmarks de terceros para contrastar.

## Limitaciones y advertencias

- Modelo derivado comunitario: no es un lanzamiento oficial de Alibaba ni del equipo Qwen; el autor no ofrece garantias de soporte ni mantenimiento.
- Solo soporta ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede fabricar APIs o verificaciones; el autor menciona filtrado anti-loop y verificacion de trayectorias, pero no elimina el riesgo.
- El ajuste para aumentar respuestas directas en OR-Bench-Hard puede reducir la tasa de rechazos en dominios sensibles; aunque el autor reporta 105/105 en categorias siempre rechazadas, conviene auditar el comportamiento en produccion.
- Los benchmarks reportados son autoinformados por el autor y no han sido verificados de forma independiente; las cifras de Terminal-Bench y DeepSWE dependen del harness y la configuracion (reasoning_effort xhigh, NVFP4 KV, MTP).
- Requiere hardware de gama alta (60+ GB de VRAM) para inferencia completa; el despliegue en consumer exige configuraciones multi-GPU y cuantizacion adicional no documentada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 tiene sus propios terminos que deben respetarse al redistribuir.
- El modelo conserva los sesgos del corpus de entrenamiento original de Qwen4, no auditados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsirg97-rgb/osmos35b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Base liberada intermedia: https://huggingface.co/mrsirg97-rgb/Qwen4-35B-A3B-FP8-liberated-kl2
- Repositorio libosmos: https://github.com/mrsirg97-rgb/libosmos
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

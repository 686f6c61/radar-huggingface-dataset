# Natebots/qwen4-35b-a3b-hermes-rl-112e-mlx

## Resumen

Natebots/qwen4-35b-a3b-hermes-rl-112e-mlx es un artefacto derivado del modelo Qwen4-35B-A3B con ajuste fino por refuerzo orientado a agentes Hermes, publicado por el usuario Natebots. No se trata de un nuevo entrenamiento, sino de un transplante de máscara de expertos: se toman los pesos ya ajustados por RL de rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx y se les aplica la máscara de poda REAP-112 procedente de baytizzel/Qwen4-35B-A3B-Coder-112E-MLX sobre las 40 capas MoE del backbone. El objetivo es reducir el peso residente del modelo para que quepa y deje margen de trabajo en una máquina Apple de 32 GB.

El modelo conserva la arquitectura MoE original de Qwen4 con 256 expertos enrutados por capa, pero la máscara reduce el número de expertos activos por capa de 256 a 112, manteniendo intactos el torre de visión, la tabla PLE de n-gramas, la cabeza MTP (256 expertos) y los expertos compartidos. El checkpoint resultante ocupa 25 GB en el repositorio y proyecta unos 13 GB de footprint físico en inferencia con la tabla PLE descargada a SSD.

Es relevante para desarrolladores que quieran ejecutar un modelo tipo agente con capacidades de código y tool calling en hardware Apple Silicon de gama alta, sin depender de GPUs dedicadas. La licencia Apache-2.0 y el formato MLX lo sitúan en el ecosistema de Apple, no en el de vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), 40 capas backbone con expertos enrutados, torre de visión, tabla PLE de n-gramas y cabeza MTP |
| Parametros totales | 38.692.072.083 (38,7 B) |
| Parametros activos | No disponible con precision; la mascara reduce de 256 a 112 expertos por capa en el backbone |
| Longitud de contexto | 65.536 tokens (64K) configurados en oMLX |
| Tipos de cuantizacion | 4 bits (oQ4e, cuantizacion del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 40 capas de backbone que contienen expertos enrutados, una torre de visión, una tabla PLE (n-gram) y una cabeza MTP (multi-token prediction) con 256 expertos. Sobre esta base, el autor aplica una cirugía de máscara: para cada una de las 40 capas del backbone se recortan el router y las tres proyecciones switch_mlp (pesos, escalas y sesgos) sobre el eje de expertos, lo que suma 400 tensores modificados. La configuración resultante fija `text_config.num_experts` de 256 a 112 y mantiene `mtp_num_experts` en 256.

No hubo reentrenamiento tras la poda. Los pesos provienen del ajuste RL de rdsm (commit f8866ccb) y la máscara del modelo Coder-112E de baytizzel (commit 8fb5d757, con manifiesto de poda verificado por SHA-256). La base de calibración de la máscara es mlx-community/Qwen4-35B-A3B-oQ4e-mtp. El autor advierte explícitamente que el ajuste RL no fue validado por su autor original después de la poda, por lo que debe tratarse como un artefacto derivado y no como un release oficial del modelo de rdsm.

## Capacidades

- Generación de texto y razonamiento general en modo instruct.
- Generación de código: HumanEval pass@1 de 143/164 (87,2%) en la evaluación del autor.
- Tool calling y disciplina de herramientas: el ajuste Hermes está orientado a agentes y el autor reporta un pequeño rubric de tool-call evaluado.
- Razonamiento multi-paso y uso como agente: el modelo está tuneado para el arnés Hermes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: la torre de visión se conserva tras la poda, pero el autor indica que no ha sido probada después de la cirugía.
- Modo thinking: no se menciona en la model card; no disponible.
- Predicción multi-token (MTP) habilitada en la configuración de despliegue.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo alcanza 87,2% en HumanEval completo y un footprint de 13 GB, por lo que puede ejecutarse en un Mac de 32 GB con contexto de 64K para autocompletar, explicar y refactorizar código sin salir del equipo.
- Agente de terminal con tool calling: el ajuste Hermes y la disciplina de herramientas permiten encadenar llamadas a funciones en flujos de automatización de shell, lectura de ficheros y ejecución controlada, con la ventaja de que el modelo cabe en memoria junto al resto del stack.
- Automatización de tareas de oficina con contexto largo: los 64K tokens de ventana permiten procesar documentos extensos, resumir hilos de correo o analizar logs completos en una sola pasada.
- Prototipado de agentes multi-paso en Apple Silicon: sirve como banco de pruebas para arneses Hermes y pipelines de razonamiento encadenado antes de migrar a GPUs dedicadas, gracias a su licencia Apache-2.0 y a la paridad de comportamiento con el modelo base.
- Evaluación de estrategias de poda de expertos: investigadores pueden usar este checkpoint como referencia para medir el impacto de REAP-112 sobre un modelo ajustado por RL, comparando contra el modelo base sin podar.
- Generación de código en pipelines de CI/CD locales: con HumanEval de 87,2% y latencia media de 11,5 s por muestra de 537 tokens en M5, es viable integrarlo en tareas de generación de tests o parches en un runner Mac.
- Análisis de documentos con componente visual: la torre de visión se conserva, aunque el autor no la ha validado tras la poda; puede usarse en prototipos de OCR o descripción de imágenes con cautela.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval pass@1 (instruct, 164 completos) | 143/164 (87,2%) | Temperatura 0, mismo prompt y extracción |
| HumanEval pass@1 (n=32) | 29/32 (90,6%) | Muestra de 32 |
| Tokens de salida medios (n=32) | 537 | — |
| Tiempo medio de pared (n=32) | 11,5 s | Apple M5, 32 GB, oMLX 0.8.5 |
| GSM8K | 55% | Debilidad aritmética reconocida por el autor |
| MBPP | Evaluado (30 problemas) | Sin cifra publicada en la información disponible |
| Needle-in-a-haystack | Evaluado a 32K y 60K | Sin cifra publicada en la información disponible |
| SWE-bench | No evaluado | — |
| Trayectorias agénticas largas | No evaluado | — |

Mediciones realizadas en una sola máquina Apple M5 de 32 GB con oMLX 0.8.5, PLE en SSD y contexto de 64K. El autor advierte que no sustituyen a una evaluación propia del arnés del usuario.

## Requisitos de hardware

- VRAM/footprint estimado: 13 GB de phys_footprint en Apple M5 de 32 GB con PLE descargada a SSD y contexto de 64K.
- Sin la descarga de PLE a SSD (`qwen4_ple_ssd_offload`), el checkpoint proyecta unos 26 GB y no cabe en 32 GB.
- GPU recomendadas: Apple Silicon de gama alta (M5 de 32 GB validado por el autor); no hay datos para A100, H100 ni RTX 4090 porque el modelo es MLX-only.
- Cabe en consumer GPU: solo en Apple Silicon con memoria unificada suficiente (32 GB o más); no es compatible con CUDA.
- Opciones de despliegue: oMLX 0.8.5 con `trust_remote_code`, `mtp_enabled`, `qwen4_ple_ssd_offload` y `max_context_window` a 65536. No es GGUF ni vLLM.
- Latencia y throughput: 11,5 s de media por muestra de 537 tokens en HumanEval n=32 sobre M5; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Natebots/qwen4-35b-a3b-hermes-rl-112e-mlx | 38,7 B (MoE, 112 expertos por capa) | 64K | MLX safetensors 4-bit | Apache-2.0 | Poda REAP-112 sobre ajuste RL Hermes; HumanEval 87,2% |
| rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx | 38,7 B (MoE, 256 expertos) | No disponible | MLX | Apache-2.0 | Modelo base sin podar; ~20 GB residentes, no cabe cómodo en 32 GB |
| baytizzel/Qwen4-35B-A3B-Coder-112E-MLX | 38,7 B (MoE, 112 expertos) | No disponible | MLX | No disponible | Fuente de la máscara REAP-112; orientado a código |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 38,7 B (MoE, 256 expertos) | No disponible | MLX | No disponible | Base de calibración de la máscara; referencia sin ajuste Hermes |

## Limitaciones y advertencias

- El ajuste RL no fue validado por su autor original tras la poda; las métricas propias del tune (`frontier_20`, `sec_audit_12`, `blind_30`) no se transfieren y no se reclaman.
- Aritmética débil: GSM8K 55%, muy por debajo de lo que sugiere el número de parámetros. No es un modelo matemático.
- Solo MLX: no hay GGUF ni soporte vLLM, lo que limita el despliegue a ecosistema Apple.
- La torre de visión se conserva pero no ha sido probada tras la poda; su comportamiento es incierto.
- Validación limitada: HumanEval, GSM8K, MBPP, needle-in-a-haystack a 32K/60K y un rubric pequeño de tool-call. Sin SWE-bench ni trayectorias agénticas largas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del inglés.
- La descarga de PLE a SSD es obligatoria en 32 GB; sin ella el checkpoint no cabe.
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto derivado conviene revisar `LICENSE` y `build_meta.json` del repositorio.
- El modelo tiene 142 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Natebots/qwen4-35b-a3b-hermes-rl-112e-mlx
- Modelo base (ajuste RL): https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Fuente de la máscara REAP-112: https://huggingface.co/baytizzel/Qwen4-35B-A3B-Coder-112E-MLX
- Base de calibración de la máscara: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Protocolo de evaluación y lista de fallos: `EVAL.md` en el repositorio del modelo
- Metadatos de construcción: `build_meta.json` en el repositorio del modelo

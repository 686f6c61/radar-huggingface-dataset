# henryen/OriGent-RL

## Resumen

OriGent-RL es un modelo de pesos abiertos especializado en ingenieria de hardware, desarrollado por henryen (Fan Cui, Kexing Zhou y Youwei Zhuo segun la cita del paper) y publicado bajo licencia Apache 2.0. Se obtiene mediante post-entrenamiento de Qwen3.6-35B-A3B: primero con un ajuste fino supervisado de contexto largo (OriGent-SFT) y despues con 51 actualizaciones sincronas de GRPO sobre 2.163 tareas de ingenieria de hardware a nivel de repositorio. El modelo opera dentro de arneses de herramientas de shell y contenedores (como OpenCode 1.18.22) para tareas de diseno RTL e IP, DSL de hardware, software EDA, simulacion y verificacion, y firmware embebido.

La arquitectura es un transformer MoE hibrido (Qwen3_5MoeForConditionalGeneration) con 40 capas que combinan atencion lineal y atencion completa, 256 expertos y un vocabulario de 248.320 tokens. Cuenta con 35.951.822.704 parametros totales en BF16, con los 352 tensores visuales y MTP congelados preservados. Su ventana de contexto alcanza los 262.144 tokens, lo que lo hace adecuado para tareas de agente que requieren manipular repositorios completos y sesiones largas de depuracion.

Su relevancia actual radica en que es uno de los primeros modelos abiertos orientados especificamente a agentes de ingenieria de hardware, un dominio tradicionalmente cubierto por modelos propietarios o por LLMs generalistas sin entrenamiento especifico. En el benchmark HWE-Bench v1.1 (417 tareas) pasa del 40,8% del modelo base al 74,2%, una mejora de 33,4 puntos porcentuales, lo que lo situa como referencia para pipelines de automatizacion de EDA y verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE hibrido, 40 capas con atencion lineal + completa) |
| Parametros totales | 35.951.822.704 (35,95 B) |
| Parametros activos | no disponible (MoE con 256 expertos; numero de expertos activos no indicado) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (hereda la de Qwen/Qwen3.6-35B-A3B) |
| Formato de pesos | safetensors (34 shards de ~2 GiB, 67 GiB en total) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE con 40 capas que alternan atencion lineal y atencion completa, 256 expertos y un vocabulario de 248.320 tokens. Los pesos se distribuyen en 34 shards safetensors de aproximadamente 2 GiB (67 GiB en total) en BF16, y se preservan los 352 tensores visuales y MTP congelados. El repositorio completo ocupa 71,9 GB.

El post-entrenamiento consta de dos etapas. La primera es un SFT de contexto largo: 3 epocas (906 actualizaciones, batch de 32) sobre 8.444 tareas verificadas de ingenieria de hardware (9.664 segmentos: 9.054 de interaccion y 610 de resumen de compactacion) extraidas de 61 repositorios de un pool de 8.861 tareas y 62 repositorios, disjunto del RL y de la evaluacion, con ventana de 256K y enmascaramiento de perdida de razonamiento a nivel de turno de 8K. La segunda etapa es RL online con GRPO: 51 actualizaciones sincronas (64 grupos x 8 rollouts, GBS = 512, LR constante 1e-6, kl = 0, entropy = 0, sin normalizacion estandar de GRPO, perdida de tokens por media de prompt) sobre 2.163 tareas filtradas por dificultad de 23 repositorios reservados, usando Miles + SGLang + Harbor con Token-In-Token-Out (TITO), Rollout Routing Replay (R^3), supervision conjunta de compactacion y pesos del router MoE congelados.

## Capacidades

- Generacion de codigo y razonamiento tecnico en el dominio de ingenieria de hardware: diseno RTL e IP, DSL de hardware, firmware embebido.
- Uso de software EDA y flujos de simulacion y verificacion dentro de arneses de herramientas.
- Tool calling y function calling: compatible con los parsers `qwen3_coder` en SGLang y vLLM.
- Operacion como agente multi-paso dentro de shells y contenedores (OpenCode 1.18.22), con preservacion de bloques de razonamiento entre llamadas a herramientas mediante `interleaved` sobre `reasoning_content`.
- Modo de razonamiento (thinking) con etiquetas think y soporte de razonamiento multi-turno.
- Compactacion de contexto supervisada durante el entrenamiento (reserva de 73.728 tokens en OpenCode, `auto = true`, `prune = false`).
- Capacidades multilingues limitadas al ingles.
- Capacidad de imagen-texto declarada en los tags (`image-text-to-text`), aunque los tensores visuales se mantienen congelados; el entrenamiento descrito es de texto.

## Casos de uso

- Diseno y refactorizacion de RTL: el modelo puede navegar un repositorio de hardware, leer modulos Verilog/SystemVerilog y proponer cambios coherentes con las interfaces existentes, apoyandose en la ventana de 256K para mantener el contexto de varios ficheros.
- Depuracion de fallos en simulacion y verificacion: dado un log de simulacion y el banco de pruebas, el agente puede ejecutar comandos en un contenedor, localizar la causa y parchear el RTL o el testbench.
- Automatizacion de flujos EDA: integracion en pipelines que invocan herramientas de sintesis o place-and-route mediante tool calling, interpretando salidas y corrigiendo scripts de flujo.
- Generacion de firmware embebido: escritura de drivers y rutinas de bajo nivel a partir de especificaciones de registros y documentacion de IP, con verificacion iterativa dentro de un harness de compilacion.
- Asistente de agente en OpenCode para equipos de hardware: configurado con razonamiento intercalado y compactacion automatica, sirve como agente de larga duracion (hasta 6 horas por tarea en la evaluacion) para tareas de repositorio completo.
- Migracion y auditoria de repositorios de hardware: revision de un repositorio completo para detectar inconsistencias entre especificacion, RTL y verificacion, aprovechando el contexto de 262.144 tokens.
- Generacion de bancos de pruebas: produccion de testbenches y aserciones a partir de la especificacion funcional de un modulo IP.

## Benchmarks y rendimiento

Evaluado en HWE-Bench v1.1 (417 tareas) con OpenCode 1.18.22, ventana de 256K, 64K tokens maximos de salida por turno, presupuesto de 6 horas por tarea, `temperature = 1.0`, `top_p = 1.0`, `top_k = -1`:

| Modelo | HWE-Bench v1.1 (media / 417) | Tareas resueltas por ejecucion | Ganancia vs. base |
|---|---:|---|---:|
| Qwen3.6-35B-A3B (base) | 40,8% (170,0) | 170 | — |
| OriGent-SFT | 66,8% (278,7) | 272 / 285 / 279 | +26,0 pp |
| OriGent-RL | 74,2% (309,3) | 311 / 312 / 305 | +33,4 pp |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 72 GB solo para pesos, mas cache KV y overhead; en la practica requiere multiples GPU.
- Cuantizaciones de 8 bits o 4 bits reduciran el requisito, pero no se publican artefactos GGUF ni AWQ/GPTQ en la informacion disponible.
- GPU recomendadas: el ejemplo oficial usa `--tp 4`, lo que encaja en 4 x A100 80 GB, 4 x H100 80 GB o 4 x H200; con cuantizacion podria plantearse configuraciones menores, aunque no esta documentado.
- No cabe en una GPU de consumo individual (RTX 4090 de 24 GB) en BF16; se requeriria cuantizacion agresiva y aun asi seria ajustado.
- Despliegue: SGLang (recomendado para OpenCode) y vLLM, ambos con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HWE-Bench v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OriGent-RL | 35,95 B (MoE, 256 expertos) | 262.144 | 74,2% | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35,95 B (MoE) | no disponible | 40,8% | Apache 2.0 | Hugging Face |
| OriGent-SFT | 35,95 B (MoE) | 262.144 (entrenado) | 66,8% | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de otros modelos de agentes de hardware comparables; la comparativa se limita a la familia OriGent y su modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Dominio muy especializado (hardware, RTL, EDA, firmware); su rendimiento en tareas generales de codigo o conversacion puede degradarse respecto al modelo base.
- Riesgo de alucinacion en APIs de herramientas EDA, sintaxis de DSL o especificaciones de registros; requiere verificacion en simulacion real.
- Los resultados de HWE-Bench se obtuvieron con una configuracion concreta (OpenCode 1.18.22, presupuesto de 6 horas, temperatura 1.0); variaciones en el harness pueden alterar el rendimiento.
- El `generation_config.json` heredado fija `top_k = 20`; es necesario sobrescribirlo con `top_k = -1` para reproducir la configuracion recomendada.
- Los tensores visuales y MTP estan congelados: la capacidad de imagen-texto no ha sido entrenada en este post-entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base Qwen3.6-35B-A3B.
- El modelo se publico en noviembre de 2026 y acumula pocas descargas (345) y ningun like, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryen/OriGent-RL
- Modelo SFT: https://huggingface.co/henryen/OriGent-SFT
- Dataset SFT: https://huggingface.co/datasets/henryen/OriGent-SFT-Data
- Dataset RL: https://huggingface.co/datasets/henryen/OriGent-RL-Data
- Paper (arXiv): https://arxiv.org/abs/2611.38637
- Web del proyecto: https://henry-jessie.github.io/origent/
- Repositorio GitHub: https://github.com/Henry-Jessie/origent
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B

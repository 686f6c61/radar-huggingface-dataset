# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step21

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step21` es un checkpoint experimental del modelo Qwen3-30B-A3B en su variante "thinking", subido por el usuario mseo3 y orientado a un ajuste fino muy especifico: el formateo de planes de razonamiento ("planfmt") dentro de un proceso de aprendizaje por refuerzo con recompensas a nivel de paso (step-level RL). Se trata de una copia en bf16 de un guardado fp32 de verl, por lo que reproduce exactamente el cast `.to(bfloat16)` del checkpoint original. El problema que aborda es el control de la estructura del plan intermedio del modelo en tareas de matematicas (DAPO-Math) mediante contraste de planes alternativos (propio, SKIP y ALT).

El modelo hereda la arquitectura Qwen3-MoE con 30.532.122.624 parametros totales (~30B) y 3B activos (denominacion "a3b" del nombre), y su contexto de entrenamiento declarado en la receta es de 30463 tokens de presupuesto de respuesta. El checkpooint se encuentra en el paso global 21 de un ciclo de RL que continua un entrenamiento previo (paso 21 de una ejecucion con lr 5e-6 sobre un guardado de DPO v2 s188). Es relevante porque documenta una tecnica concreta de RL a nivel de paso con tokens forzados de plan y evaluacion por jueces G1, con penalizacion KL de 0.001 y lr de 5e-6.

No hay informacion disponible sobre licencia, idiomas o pipeline declarados en el Hub; el repositorio pesa 61.1 GB y contiene los pesos en safetensors junto con un `MANIFEST.md5` que lista el resto de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (tag `qwen3_moe`), transformer con mezcla de expertos y modo thinking |
| Parametros totales | 30.532.122.624 (~30B) |
| Parametros activos | ~3B (denominacion "a3b") |
| Longitud de contexto | No disponible; presupuesto de respuesta de entrenamiento 30463 tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene bf16); los Qwen3-30B-A3B admiten cuantizacion a 8/6/4 bits en formatos GGUF/AWQ/GPTQ de terceros |
| Idiomas soportados | No disponibles de forma explicita; el modelo base Qwen3 es multilingue |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16, cast exacto de un guardado fp32 de verl) |

## Arquitectura y entrenamiento

Arquitectura Qwen3-MoE de 30B parametros totales y ~3B activos por token, con cabezales de atencion y especialistas por expertos. El checkpoint no parte de cero: es un cast a bf16 de un guardado fp32 de verl tras un ciclo de aprendizaje por refuerzo "teacher plan-swap point RL" documentado como receta "centralia" (2026-12). El punto de partida es `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`, que era el paso 21 de una ejecucion con lr 5e-6 iniciada desde el guardado de DPO v2 s188. Este repositorio continua esa ejecucion con 4 de 8 muestras continuadas (en lugar de 2), de modo que su paso N corresponde al paso global 21+N; las filas de entrenamiento de los pasos 1 a 21 quedan excluidas. La referencia de KL/anchor de cierre sigue siendo el guardado de DPO v2 s188, no el propio inicio, y el optimizador se reinicia.

Los datos de entrenamiento son las propias rollouts de TRAIN de DAPO-Math del modelo teacher, con un plan forzado que puede ser el propio, SKIP (sin plan) o ALT (otro plan valido sobre el mismo problema, con etiquetas METHOD / GOAL / NARROWER / WIDER), sin filas FOREIGN. Cada punto de entrenamiento consta de 8 muestras, con 4 de 8 continuadas hasta el final dentro de un presupuesto de 30463 tokens de respuesta. La recompensa por paso se calcula sobre el cuerpo del paso forzado: cumplimiento x etiqueta de fin de paso (juez G1 con la enmienda "OVER-line" de la receta v12), con DONE = 1, UNDER = 0.5, OVER = 0.5 y OFF = 0; ademas se mide el resultado final (terminado + respuesta en caja = ground truth de DAPO) sobre los tokens de continuacion, con penalizacion por repeticion, el KL de 0.001 frente al inicio, lr 5e-6 y 32 puntos por paso. El paso global es 21. Innovaciones destacables: contraste de planes forzados para explorar estructuras de plan alternativas, evaluacion step-level con juez, y mezcla exacta de bf16/fp32 para reproducibilidad del checkpoint.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), heredado de Qwen3-30B-A3B-thinking.
- Razonamiento matematico orientado a problemas tipo competicion (DAPO-Math) con planes explicito de metodologia, objetivo, acotacion y ampliacion.
- Formateo y control de planes de razonamiento por pasos (formato "planfmt"), incluyendo la capacidad de saltar el plan (SKIP) o adoptar un plan alternativo (ALT).
- Generacion de codigo y matematica como capacidades genericas del modelo base, no reevaluadas en este checkpoint.
- Capacidades multilingues del modelo base Qwen3, no documentadas en este repositorio.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible; aunque el modelo base Qwen3-30B-A3B las soporta en parte, este checkpoint no las valida.

## Casos de uso

- Investigacion en RL a nivel de paso: como referencia reproducible del paso global 21 de la receta "teacher plan-swap" para reproducir el pipeline DAPO-Math con 8 muestras por punto y 4/8 continuadas.
- Estudio de formateo de planes: analizar como el modelo diferencia entre planes propios, SKIP y alternativos en tareas de matematicas y extraer patrones de estructura de plan.
- Evaluacion de jueces G1: usar los planes forzados y las etiquetas DONE/UNDER/OVER/OFF como conjunto de validacion de evaluadores automaticos de calidad step-level.
- Destilacion a modelos menores: aprovechar el teacher de 30B con ~3B activos para generar rollouts y continuaciones que entrenen alumnos mas pequeños en tareas matematicas con control de plan.
- Investigacion sobre penalizacion KL y anclaje a checkpoint DPO: el repositorio documenta la referencia anchor v2 s188 y el lr 5e-6, util para estudios de estabilidad de RL desde puntos DPO.
- Estudio de presupuesto de tokens: las continuaciones con 30463 tokens permiten analizar trade-offs de longitud y repeticion en razonamiento largo.
- Generacion de datos sinteticos para DAPO-Math: filas TRAIN del propio modelo con planes controlados para aumentar la diversidad de entrenamientos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el proceso de entrenamiento (paso global 21, lr 5e-6, KL 0.001, 8 muestras, 4/8 continuadas, 30463 tokens de presupuesto de respuesta) y no reporta metricas de evaluacion tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia en bf16: con 30.532.122.624 parametros, el peso bruto en bf16 ronda los 61.1 GB del repositorio (coincide con el tamano registrado), por lo que requiere ~61 GB de VRAM mas activaciones y cache KV. Encaja en una H100 80GB, en A100 80GB y en un par de RTX 4090 24GB solo via reparto por capas o cuantizacion.
- Cuantizacion: no se publican cuantizaciones propias; asumiendo ~4 bits (GGUF Q4_K_M) el peso baja a ~18-20 GB, lo que permite ejecucion en una RTX 4090 24GB, RTX 3090 24GB o RTX 4090 con contexto moderado; en 8 bits el peso seria ~32 GB, propio de A100 40GB o dos 4090.
- GPU recomendadas: H100 80GB y A100 80GB para bf16; L40S 48GB para cuantizacion a 6-8 bits; RTX 4090/3090 24GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM (recomendado para MoE en bf16 en A100/H100), TGI; llama.cpp/Ollama para cuantizaciones GGUF si el checkpoint se convierte; el modelo base Qwen3-30B-A3B es compatible con esos runtimes, aunque este derivado experimental no viene con configuracion de produccion verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con ~3B activos, la latencia esperada es la de un modelo 3B activo con memoria de 30B, sin datos medidos aqui.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (mseo3/qwen3-30b-a3b...-step21) | 30.532.122.624 / ~3B | No disponible (presupuesto de respuesta 30463) | Sin benchmarks publicados; receta RL step 21 documentada | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen3-30B-A3B Thinking (base/ oficial) | ~30B / ~3B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21` (punto de partida) | ~30B / ~3B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |
| Guardado DPO v2 s188 (referencia anchor) | ~30B / ~3B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (referenciado en la model card) |

La comparativa se basa en los datos de la model card; no se han encontrado resultados de benchmarks de ninguno de los checkpoint citados en la informacion disponible.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede asumir uso comercial sin confirmar la licencia del modelo base Qwen3-30B-A3B correspondiente (en la informacion disponible figura como "no disponible").
- Checkpoint experimental de investigacion: es el paso global 21 de una receta de RL propia ("centralia", 2026-12), con estabilidad y calidad no validadas fuera del pipeline de DAPO-Math.
- Fuerte especializacion en tareas de planificacion y matematicas (DAPO-Math): no hay garantias de rendimiento conservado en dialogo general, codigo ni idiomas distintos de los del entrenamiento.
- Riesgo de alucinacion y de deriva de formato: el entrenamiento con planes forzados y juez G1 puede favorecer planes muy estructurados incluso cuando no son necesarios; el modelo puede emitir etiquetas think y planes con formato estricto que no siempre encajan en aplicaciones generales.
- Idiomas no documentados: la model card no lista idiomas; aunque el base sea multilingue, el ajuste solo toca datos de matematicas en su mayoria en ingles.
- No hay resultados de benchmarks ni evaluaciones de seguridad, sesgos o toxicidad publicados.
- El repositorio incluye `MANIFEST.md5` para verificar integridad; ignore ficheros no listados en el manifiesto por seguridad.
- El uso en produccion requiere probar estabilidad de generacion con presupuestos de contexto largos (hasta ~30463 tokens de respuesta) y verificar requisitos de memoria reales en bf16 (~61 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step21
- Checkpoint de partida: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (referencia commit `31345f2c`, citada en la model card)
- Repositorio de pesos completos: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step21/tree/main (incluye `MANIFEST.md5`)
- Referencias del modelo base Qwen3-30B-A3B: no disponibles en la informacion proporcionada; enlaces a papers, blogs, repos y demos adicionales tampoco estan disponibles.

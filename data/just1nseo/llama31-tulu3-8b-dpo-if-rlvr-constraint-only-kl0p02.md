# just1nseo/llama31-tulu3-8b-dpo-if-rlvr-constraint-only-kl0p02

## Resumen

`llama31-tulu3-8b-dpo-if-rlvr-constraint-only-kl0p02` es un conjunto de checkpoints de ajuste fino derivados de `allenai/Llama-3.1-Tulu-3-8B-DPO`, publicados por el usuario just1nseo en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una serie de instantaneas (carpetas `global_step_<N>/`) generadas durante un entrenamiento con GRPO (Group Relative Policy Optimization) mediante la libreria verl, orientado a mejorar el seguimiento de instrucciones (instruction-following) con recompensas verificables (RLVR, Reinforcement Learning with Verifiable Rewards).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens, sobre la que AllenAI aplico su pipeline Tulu 3 (SFT, DPO y RLVR). Este repositorio anade una etapa adicional de GRPO con una penalizacion KL de 0,02 respecto al modelo de referencia y una restriccion centrada exclusivamente en el cumplimiento de restricciones ("constraint only"), sin modo de razonamiento explicito (non-think).

Es relevante para investigadores interesados en reproducir o inspeccionar el efecto del RLVR sobre el seguimiento de instrucciones en modelos de 8B, asi como para quienes quieran evaluar checkpoints intermedios de un entrenamiento GRPO. El repositorio tiene 128,5 GB porque contiene multiples pasos completos en bfloat16, no un unico modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en bfloat16) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y varios idiomas, sin confirmacion en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU, RoPE y ventana de contexto de 128.000 tokens. Sobre esa base, AllenAI entreno Tulu 3 8B DPO, que combina ajuste supervisado sobre datasets de instrucciones curados y una etapa de DPO (Direct Preference Optimization) para alinear preferencias.

Este repositorio parte de ese checkpoint DPO y aplica una etapa adicional de GRPO con verl. Segun la model card, el entrenamiento usa recompensas verificables (RLVR) centradas en restricciones de instrucciones ("constraint only") y una penalizacion KL de 0,02 frente al modelo de referencia. La configuracion indicada en el nombre (`b1024_c1_kl0p02`) sugiere un tamano de batch de 1024 y una generacion por prompt (c1). El entrenamiento opera en modo "non-think", es decir, sin forzar cadenas de razonamiento explicitas. Cada carpeta `global_step_<N>/` contiene un modelo completo en bfloat16 exportado al terminar ese paso, lo que permite inspeccionar la evolucion del entrenamiento paso a paso.

## Capacidades

- Generacion de texto en ingles (y potencialmente otros idiomas del modelo base, sin confirmacion).
- Seguimiento de instrucciones con restricciones explicitas, reforzado mediante RLVR en esta etapa.
- Razonamiento multi-paso basico heredado del modelo base, sin modo de pensamiento explicito.
- Generacion de codigo y resolucion de problemas matematicos dentro de las capacidades del modelo base.
- Soporte de tool calling / function calling heredado de Llama 3.1 y Tulu 3 (no verificado en estos checkpoints).
- Capacidades multilingues limitadas a las del modelo base (no documentadas en esta ficha).
- No incluye vision ni audio.

## Casos de uso

- Investigacion sobre RLVR: comparar checkpoints intermedios (`global_step_91`, etc.) para medir como evoluciona el cumplimiento de restricciones durante el entrenamiento GRPO.
- Evaluacion de seguimiento de instrucciones: usar el modelo para tareas con restricciones de formato estrictas (longitud, campos obligatorios, tono) y medir la tasa de cumplimiento frente al checkpoint DPO original.
- Reproduccion de experimentos: servir de referencia para replicar entrenamientos GRPO con verl sobre modelos de 8B.
- Generacion de texto controlada: redaccion de respuestas con restricciones de estilo o estructura en pipelines internos de evaluacion.
- Fine-tuning posterior: usar el checkpoint como punto de partida para experimentos de alineacion adicionales.
- Analisis de divergencia KL: estudiar el efecto de la penalizacion KL 0,02 sobre la distribucion de salidas respecto al modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 16 GB de VRAM solo para pesos, mas KV cache; se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: en torno a 8-9 GB de VRAM.
- Cuantizacion a 4 bits: en torno a 5-6 GB de VRAM.
- GPU consumer: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado; en RTX 3090/4080 con cuantizacion.
- GPU profesional: A100 40/80 GB, H100, L40S para contexto largo o serving de alta concurrencia.
- Despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (GRPO sobre Tulu 3 DPO) | 8B | 128k | no disponible | Multiples pasos intermedios, uso experimental |
| allenai/Llama-3.1-Tulu-3-8B-DPO | 8B | 128k | Llama 3.1 Community License | Modelo base de referencia, alineado con DPO |
| Meta-Llama-3.1-8B-Instruct | 8B | 128k | Llama 3.1 Community License | Alternativa generalista de Meta |
| Qwen2.5-7B-Instruct | 7B | 128k | Apache 2.0 | Alternativa con licencia permisiva |

## Limitaciones y advertencias

- Repositorio experimental sin model card detallada: no hay datos de evaluacion ni de rendimiento.
- Licencia no indicada: verificar los terminos del modelo base (Llama 3.1 Community License) antes de cualquier uso comercial.
- Al ser checkpoints intermedios de un entrenamiento GRPO, la calidad puede variar entre pasos y no representar un modelo final pulido.
- Riesgo de alucinacion inherente a los modelos de 8B, sin mitigaciones documentadas.
- El entrenamiento se centra en restricciones de instrucciones en modo non-think; no se espera mejora en razonamiento profundo.
- Idiomas soportados no documentados; el modelo base esta optimizado principalmente para ingles.
- Sin datos sobre sesgos; se heredan los del modelo base y los del dataset de RLVR.
- Tamano del repositorio (128,5 GB) por los multiples checkpoints: descargar solo la subcarpeta del paso deseado.

## Enlaces

- Hugging Face: https://huggingface.co/just1nseo/llama31-tulu3-8b-dpo-if-rlvr-constraint-only-kl0p02
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Libreria verl: https://github.com/volcengine/verl

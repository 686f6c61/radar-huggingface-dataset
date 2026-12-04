# mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s50

## Resumen

klear8b-planswap-pcdpo-h256-bcall-v1-s50 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, a su vez derivado de la familia Qwen3, publicado por el usuario mseo3 en Hugging Face. Se trata de un experimento de alineacion mediante DPO (Direct Preference Optimization) con un enfoque particular: en lugar de optimizar preferencias sobre respuestas completas, se optimiza sobre el span de los primeros 256 tokens del cuerpo de la respuesta condicionado por un "plan" previo, comparando el mismo cuerpo verificado por un juez bajo el plan correcto (chosen) frente a un plan de contraste (rejected).

El modelo tiene 8.190.735.360 parametros en formato safetensors bf16 (16,4 GB de repositorio) y hereda la arquitectura transformer de Qwen3. El entrenamiento se realizo con 5.427 pares de preferencia generados a partir de un dataset privado, con beta 2.0, learning rate constante de 1e-6, 32 pares por paso y una epoca (169 pasos), sobre 4 GPU H200. La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion de un pipeline de RL/DPO sobre formato de planes, no de un modelo de proposito general listo para produccion.

La publicacion incluye un MANIFEST.md5 con la verificacion de integridad de todos los ficheros, lo que sugiere un enfasis en la reproducibilidad del experimento. No obstante, la model card es extremadamente escueta en cuanto a capacidades, idiomas y evaluacion, y no aporta resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint base de la familia Qwen3 con aproximadamente 8.190 millones de parametros, por lo que la arquitectura subyacente es un transformer decoder-only con atencion por causalidad. El ajuste realizado es un DPO con una variante denominada "plan-contrast DPO" (pcdpo): la loss se calcula sobre el span de los primeros 256 tokens del cuerpo de la respuesta que siguen a la cabecera del plan. Los pares de preferencia se construyen manteniendo fijo el mismo cuerpo y (segun el autor) verificado por un juez, y variando el plan que lo precede: el plan correcto es el elegido y un plan de contraste es el rechazado.

Los hiperparametros documentados son: beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, una epoca equivalente a 169 pasos y 5.427 pares totales. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 en la configuracion brewster, y los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto. El checkpoint inicial y de referencia es el s800 del autor (commit aecf3caa).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3 de 8B.
- Seguimiento de instrucciones condicionadas por un "plan" explicito en la cabecera de la respuesta, que es precisamente el eje del ajuste DPO.
- Generacion de cuerpo de respuesta coherente con el plan precedente (objetivo declarado del entrenamiento).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion con DPO: el checkpoint sirve como referencia para estudiar como varia la preferencia de un modelo cuando se condiciona la respuesta a un plan explicito, comparando con el checkpoint s800 de partida.
- Experimentos de plan-conditioned generation: util para pipelines donde se genera primero un plan estructurado y despues el cuerpo de la respuesta, y se quiere penalizar cuerpos incoherentes con el plan.
- Reproduccion de experimentos de RL/DPO: el autor documenta commits, hiperparametros y checksums (MANIFEST.md5), lo que permite replicar el entrenamiento en un entorno con 4 GPU H200.
- Evaluacion de robustez frente a planes de contraste: util para medir si un modelo 8B detecta y corrige planes incorrectos en la fase inicial de la respuesta.
- Base para posteriores etapas de SFT o RL: al ser un checkpoint intermedio de un pipeline (s50), puede servir como punto de partida para etapas posteriores del mismo autor.
- Estudio de formatos de respuesta con cabecera de plan: interesante para quien disene esquemas de prompting estructurado y quiera un modelo ya expuesto a ese formato durante el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, mas overhead.
- GPU recomendadas para bf16: A100 40/80 GB, H100/H200, L40S o RTX 4090 (24 GB, justo para contexto corto).
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB o menos solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo publica safetensors bf16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bcall-v1-s50 | 8,19B | no disponible | apache-2.0 | Hugging Face (28 descargas) | Checkpoint de investigacion DPO sobre plan |
| Qwen3 8B (modelo base de la familia) | ~8B | no disponible | apache-2.0 | Hugging Face | Modelo generalista de referencia |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8B | no disponible | apache-2.0 | Hugging Face | Checkpoint inicial y de referencia del DPO |

La comparacion con alternativas de la misma categoria no puede completarse con datos de rendimiento porque no se han publicado benchmarks para este checkpoint ni para su modelo base en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint intermedio (paso 50) de un pipeline de DPO, no un modelo afinado para uso general.
- Sin evaluacion publicada: no hay benchmarks, por lo que no se puede afirmar su calidad frente al modelo base.
- Idiomas no declarados: la model card no especifica idiomas soportados; no se debe asumir un comportamiento multilingue.
- Contexto no declarado: se desconoce la longitud de contexto efectiva; conviene no superar los limites tipicos de Qwen3 sin verificacion.
- Riesgo de alucinacion: inherente a los modelos de 8B; el ajuste DPO sobre planes no elimina este riesgo.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset privado de pares de preferencia.
- Dataset privado: los pares de entrenamiento provienen de un dataset privado (mseo3/klear8b-planfmt-revmask-sft), lo que limita la auditoria externa del proceso.
- Licencia apache-2.0: permite uso comercial, pero al ser un checkpoint experimental sin evaluacion, no se recomienda su despliegue en produccion sin una validacion propia.
- Formato unico: solo se publican pesos safetensors bf16; para cuantizacion hay que convertir a GGUF u otro formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bcall-v1-s50
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de referencia (privado, mencionado en la model card): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.

# mseo3/klear8b-planswap-pcdpo-r1big-v1-s100

## Resumen

klear8b-planswap-pcdpo-r1big-v1-s100 es un ajuste fino por preferencias del modelo klear8b, un transformer de 8.190.735.360 parametros (aproximadamente 8,19 mil millones) construido sobre la familia Qwen3. Lo desarrolla el usuario mseo3 y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo parte de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 como checkpoint de referencia e inicializacion, y aplica sobre el una fase de DPO con contraste de planes (plan-contrast DPO, abreviado pcdpo).

El objetivo del entrenamiento es alinear la generacion de "cuerpos" de respuesta (el contenido de la respuesta sin el plan que lo precede) con el plan correcto que deben seguir. Para ello se construyen pares de preferencia en los que un mismo cuerpo verificado por un juez aparece como respuesta elegida bajo el plan que efectivamente sigue, y como respuesta rechazada bajo un plan de contraste. El entrenamiento se realiza en el paso 100 de un run mayor, con 5.427 pares y una perdida calculada sobre todo el cuerpo mas su marcador de fin.

Es un modelo de nicho, orientado a investigacion sobre formateo de planes y alineacion condicionada por plan, no un modelo generalista de proposito comercial. La informacion publica disponible es muy limitada: la model card describe el proceso de entrenamiento pero no documenta capacidades, idiomas, benchmarks ni detalles de la arquitectura mas alla de la pertenencia a Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de la familia Qwen3 con aproximadamente 8,19 mil millones de parametros, segun los tags del repositorio y el recuento real de tensores en safetensors. El checkpoint se inicializa desde mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que actua tanto como modelo inicial como de referencia para el DPO (init = ref). El entrenamiento se ejecuta con el codigo mopdRL (commit 8d0c8da5), mediante el script train_plan_format_grpo.sh en modo de replay de agente con respuesta fija, sobre 4 GPU H200 en el cluster brewster.

La fase de alineacion es un DPO con contraste de planes: se generan 5.427 pares de preferencia a partir del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d). En cada par, el cuerpo de respuesta verificado por un juez se empareja con el plan que lo sigue (elegido) frente a un plan de contraste (rechazado). La perdida cubre el cuerpo completo mas su marcador de fin (train_pcdpo.parquet). Hiperparametros: beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, tokens de DPO sobre la respuesta completa, KL desactivado, 32 pares por paso y 1 epoca equivalente a 169 pasos. Los pesos se fusionan de FSDP a Hugging Face en CPU con verl.model_merger en bf16 exacto, y se publica un MANIFEST.md5 con el md5 de cada fichero.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3 de 8B.
- Formateo de planes: el modelo esta especificamente entrenado para producir cuerpos de respuesta coherentes con un plan dado (capacidad central del ajuste pcdpo).
- Razonamiento multi-paso potencial, derivado del modelo base, aunque no documentado en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible; el entrenamiento usa replay de agente con respuesta fija, pero no se documenta un modo agente en inferencia.
- Capacidades multilingues: no disponibles.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Investigacion sobre alineacion condicionada por plan: el modelo sirve como artefacto de estudio para medir como un DPO con contraste de planes modifica la fidelidad del cuerpo de respuesta respecto al plan. Es adecuado porque su entrenamiento esta disenado exactamente para ese eje.
- Evaluacion de robustez frente a planes erroneos: al haberse entrenado con planes de contraste como rechazados, permite analizar si el modelo detecta y corrige inconsistencias entre plan y cuerpo en pipelines de evaluacion.
- Reproduccion de experimentos de DPO: con hiperparametros documentados (beta 2.0, lr 1e-6, 169 pasos, 5.427 pares), sirve para replicar el run y comparar variantes.
- Generacion de respuestas estructuradas en entornos controlados: en prototipos donde se proporciona un plan explicito y se espera un cuerpo que lo siga, el modelo puede usarse como generador de referencia, siempre con validacion humana.
- Baseline en comparativas de formateo: util como punto de comparacion frente al checkpoint s800 y a otros ajustes de la misma familia klear8b en estudios de formateo de planes.
- Estudio de degradacion por sobreajuste a formato: con solo 1 epoca y 169 pasos, es un caso practico para analizar el equilibrio entre alineacion y preservacion de capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo de pesos (tamano del repo), mas overhead de activaciones y cache KV; se recomienda al menos 20-24 GB de VRAM para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: H200 o A100 para el entrenamiento (el run original uso 4x H200); para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB) o L40S en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en bf16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, y transformers con safetensors. No se documenta compatibilidad verificada con ninguna de ellas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-r1big-v1-s100 | 8,19B | no disponible | Apache 2.0 | Hugging Face (26 descargas) | Ajuste DPO con contraste de planes |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19B (presumible) | no disponible | no disponible | Hugging Face | Checkpoint base e inicial del anterior |
| Qwen3 8B (familia base) | ~8B | no disponible en esta ficha | Apache 2.0 (segun familia) | Hugging Face | Modelo generalista del que deriva la arquitectura |

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas ni evaluaciones de calidad; no hay evidencia publica de su comportamiento fuera del eje de formateo de planes.
- Riesgo de alucinacion: no evaluado; al ser un ajuste DPO de nicho, puede degradar capacidades generales del modelo base.
- El entrenamiento se realizo con KL desactivado y solo 169 pasos, lo que puede provocar deriva respecto a la distribucion del modelo de referencia.
- El dataset de pares es privado (mseo3/klear8b-planfmt-revmask-sft), por lo que la reproducibilidad completa del entrenamiento no es posible sin acceso a el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion ni para tareas generales.
- No se dispone de informacion sobre contexto maximo, tokenizador especifico ni idiomas; conviene verificar estos datos en el repositorio antes de desplegarlo.
- Con 26 descargas y 0 likes, no existe comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-r1big-v1-s100
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh); no se proporciona URL publica en la informacion disponible.
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.

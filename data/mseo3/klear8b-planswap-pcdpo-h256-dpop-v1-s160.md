# mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s160

## Resumen

klear8b-planswap-pcdpo-h256-dpop-v1-s160 es un ajuste fino (fine-tuning) del modelo mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez deriva de la familia Qwen3. Lo desarrolla el usuario mseo3 y se distribuye bajo licencia Apache 2.0. El modelo tiene 8.190.735.360 parametros (aproximadamente 8,19 mil millones) y se publica en formato safetensors con pesos en bf16.

El modelo se ha entrenado con una variante de DPO (Direct Preference Optimization) denominada "plan-contrast DPO" (pcdpo). La innovacion consiste en emparejar la misma respuesta (body) verificada por un juez bajo dos planes distintos: el plan que realmente la precede (elegido) frente a un plan de contraste (rechazado). Asi, el ajuste empuja al modelo a alinear el plan generado con el cuerpo de respuesta que lo sigue, en lugar de optimizar solo la calidad del texto final.

Este checkpoint corresponde al paso 160 de entrenamiento, brazo h256, con una ventana de perdida de 256 tokens del cuerpo tras la cabecera del plan. Es un modelo de investigacion muy especifico, orientado a estudiar el formateo de planes y la coherencia plan-respuesta en agentes, no un modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3; detalles exactos no disponibles) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint base de la familia Qwen3 (etiqueta qwen3 en Hugging Face) afinado previamente por el mismo autor. La arquitectura subyacente es un transformer decoder-only, aunque la model card no detalla configuracion de capas, cabezas de atencion ni ventana de contexto. El entrenamiento se realizo con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a formato Hugging Face mediante verl.model_merger en CPU.

La fase de entrenamiento documentada es Plan-contrast DPO v1 (pcdpo), paso 160, brazo h256: la perdida se calcula sobre los primeros 256 tokens del cuerpo de respuesta que siguen a la cabecera del plan. Se construyeron 5.427 pares a partir de datos privados (mseo3/klear8b-planfmt-revmask-sft, ruta plan_swap_points_v1/pcdpo_v1): en cada par, el mismo cuerpo verificado por un juez aparece bajo el plan que lo precede (elegido) y bajo un plan de contraste (rechazado). Hiperparametros: beta 2.0, learning rate 1e-6 constante, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca (169 pasos). El checkpoint de inicializacion y referencia es el A s800 (aecf3caa). Se incluye un MANIFEST.md5 con el md5 de cada fichero, subido en ultimo lugar.

## Capacidades

- Generacion de texto y razonamiento basico heredados del modelo base Qwen3 de 8 B.
- Formateo estructurado de planes: el ajuste especifico entrena la coherencia entre la cabecera del plan y el cuerpo de respuesta que le sigue.
- Alineacion plan-respuesta mediante preferencias contrastadas (plan correcto frente a plan de contraste).
- Razonamiento multi-paso y ejecucion de agentes: el pipeline de entrenamiento usa replay de agente de respuesta fija, lo que sugiere soporte para flujos con pasos intermedios.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (probable por herencia de Qwen3, pero no documentado).
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados.

## Casos de uso

- Investigacion sobre alineacion de planes en agentes: el modelo permite estudiar como la eleccion del plan condiciona el cuerpo de respuesta, usando los pares plan/contraste como referencia experimental.
- Generacion de planes estructurados en pipelines de agentes: se puede emplear para producir cabeceras de plan que luego un ejecutor consume, gracias al entrenamiento especifico en formato de plan.
- Evaluacion de DPO contrastado: sirve como checkpoint de referencia (paso 160) para comparar variantes de pcdpo en experimentos academicos.
- Reproduccion de experimentos: el MANIFEST.md5 y los hiperparametros documentados permiten replicar el ajuste sobre el mismo dataset privado si se dispone de acceso.
- Generacion de codigo asistida: al derivar de Qwen3 de 8 B, puede usarse en tareas de codigo moderadas, aunque sin garantias especificas de este ajuste.
- Prototipado de asistentes con razonamiento multi-paso: util en entornos de investigacion donde se prioriza la coherencia del plan sobre la latencia o el coste.
- Base para nuevos ajustes: punto de partida para fine-tunings posteriores que requieran un modelo ya alineado en formato de plan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 4-5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: H200 (usadas en entrenamiento), A100 40/80 GB, H100; para inferencia basta una GPU con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16; en 16 GB solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas); transformers con safetensors de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-dpop-v1-s160 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (25 descargas) | Ajuste DPO contrastado para formato de plan |
| Qwen3 8B (base de la familia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista original |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8 B | no disponible | Apache 2.0 | Hugging Face | Checkpoint base de este ajuste |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion muy especifico: su entrenamiento se centra en formato de plan y coherencia plan-respuesta, no en calidad general.
- Riesgo de alucinacion: como cualquier modelo de 8 B sin datos de evaluacion publicados, no hay garantias de fiabilidad factual.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen3 y los del dataset privado de preferencias.
- Idiomas y contexto: no se especifican, lo que impide garantizar su comportamiento fuera del ingles o de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el dataset de entrenamiento es privado y no se detalla su procedencia, lo que puede afectar a la trazabilidad.
- Sin benchmarks publicados: no se puede comparar objetivamente con alternativas.
- Dependencia de un pipeline concreto (mopdRL, replay de agente): puede requerir prompts con el formato de plan exacto para funcionar como se espera.
- Fecha de creacion futura (2026-12-01) en los metadatos: conviene verificar la integridad de los ficheros con MANIFEST.md5 antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s160
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): mseo3/klear8b-planfmt-revmask-sft (ruta plan_swap_points_v1/pcdpo_v1)
- Codigo: mopdRL, commit 8d0c8da5 (repositorio no enlazado en la informacion disponible)

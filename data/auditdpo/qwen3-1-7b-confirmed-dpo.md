# auditdpo/qwen3-1.7b-confirmed-dpo

## Resumen

auditdpo/qwen3-1.7b-confirmed-dpo es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3 de 1.700 millones de parametros, publicado por el autor auditdpo como parte del proyecto Audit DPO. Se obtiene a partir del checkpoint SFT auditdpo/qwen3-1.7b-sft y se entrena sobre el conjunto de datos auditdpo/train, con 39.591 pares de preferencia etiquetados como "confirmed_dpo".

El objetivo del proyecto es auditar el efecto real del DPO sobre las respuestas: los pares dificiles solo se incluyen cuando tres jueces (entre ellos Llama 3.3 70B) coinciden en preferir la respuesta elegida. El checkpoint resultante mantiene la licencia Apache-2.0 y los pesos de Qwen3, sin que se haya incorporado texto generado por Llama al entrenamiento.

Es relevante porque documenta de forma transparente las metricas de evaluacion del DPO (perdida, precision de recompensa, tasa de descarte de respuestas elegidas y brecha por verbosidad), lo que permite evaluar con criterio si el ajuste de preferencias mejora el comportamiento o solo alarga las respuestas. Su tamano de 1,7B lo hace apto para GPU de consumo y despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), ajuste por DPO sobre checkpoint SFT; detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (~1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion aproximable a 8/4 bits por herramientas externas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 de ~1,72B de parametros en su variante causal de solo texto y le aplica un ajuste fino de dos etapas: primero SFT (checkpoint auditdpo/qwen3-1.7b-sft @ 416063e281b929eddc7b53f4b3b2fe2b355c4eda) y despues DPO (checkpoint confirmed_dpo) sobre el dataset auditdpo/train @ bc22e074a8bb084f78ab90e1bf8745c876ea10a4.

El DPO se realizo con beta=0.01, learning rate=8e-07, batch efectivo de 128, semilla 42 y 39.591 pares de entrenamiento. La perdida media de entrenamiento fue 0.475234. En validacion: perdida DPO 0.620279, precision de recompensa 0.6845, precision normalizada por longitud 0.682, perplejidad de la respuesta elegida 4.446781, tasa de descarte de la respuesta elegida 0.901 y brecha de precision por verbosidad de 0.043165. La inclusión de pares se filtra por consenso de tres jueces (Llama 3.3 70B entre ellos) sobre la mitad mas dura segun el orden de Selective DPO (Qwen2.5-7B); no hay texto de Llama en los datos de entrenamiento.

## Capacidades

- Generacion de texto en el dominio de Qwen3 base (razonamiento general y conversacion), bajo las capacidades heredadas del checkpoint SFT.
- Ajuste de preferencias orientado a respuestas elegidas por consenso de jueces; no se documentos otras capacidades especializadas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Modo pensamiento (etiquetas think): no disponible en la informacion.

## Casos de uso

- Evaluacion de metodos DPO: sirve como punto de comparacion reproducible frente al checkpoint SFT (auditdpo/qwen3-1.7b-sft) usando las metricas publicadas (perdida DPO, precision de recompensa, perplejidad de la elegida).
- Investigacion sobre verbosidad: permite analizar si el ajuste de preferencias alarga las respuestas mediante la brecha de precision por verbosidad (0.043165) y la tasa de descarte (0.901).
- Generacion de texto local en GPU de consumo: con 1,72B de parametros y pesos safetensors, se puede ejecutar en una RTX 4090 o incluso tarjetas de gama media con cuantizacion.
- Prototipado de asistentes conversacionales: como checkpoint base para construir chatbots o asistentes de bajo coste en entornos de desarrollo.
- Filtrado y mejora de respuestas en pipelines de investigacion: reutilizar el criterio de consenso de jueces para generar nuevos pares de preferencia.
- Docencia y divulgacion de alineamiento: ilustra el flujo SFT -> DPO con resultados cuantitativos y criterios de seleccion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas publicadas son de entrenamiento y validacion del DPO:

| Metrica | Valor |
|---|---|
| Pares de entrenamiento | 39.591 |
| Perdida media de entrenamiento | 0.475234 |
| Perdida DPO de validacion | 0.620279 |
| Precision de recompensa (val) | 0.6845 |
| Precision normalizada por longitud (val) | 0.682 |
| Perplejidad de la respuesta elegida (val) | 4.446781 |
| Tasa de descarte de la elegida (val) | 0.901 |
| Brecha de precision por verbosidad (val) | 0.043165 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB en FP16/BF16 (1,72B x 2 bytes) mas overhead de contexto; ~1,8 GB en 8 bits; ~1 GB en 4 bits.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, 4080 o 3090 para inferencia local sin cuantizar.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4-8 GB de VRAM si se cuantiza; en FP16 requiere ~4 GB.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), vLLM, llama.cpp, Ollama y TGI son compatibles con arquitecturas Qwen3 y formatos safetensors/GGUF derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-1.7b-confirmed-dpo | 1,72B | No disponible | Apache-2.0 | DPO sobre Qwen3, 39.591 pares, metricas publicadas |
| auditdpo/qwen3-1.7b-sft | 1,72B | No disponible | Apache-2.0 | Checkpoint SFT base del anterior |
| Qwen3 (1.7B base) | 1,72B | No disponible | Apache-2.0 | Modelo base upstream, sin DPO |
| Qwen2.5-7B (referencia de Selective DPO) | 7B | No disponible | Apache-2.0 | Citado como ordenador de dificultad, no como modelo comparable directo |

Los modelos comparables directos (mismo tamano y misma tarea) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al heredar Qwen3, es previsible que arrastre los sesgos del modelo base, pero no hay informacion especifica.
- Riesgo de alucinacion: no se evalua en la model card; no hay datos de benchmarks que lo acoten.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan disponibles, lo que limita su uso en produccion sin verificar.
- Restriccion de licencia: Apache-2.0, sin restricciones conocidas para uso comercial; nota del autor sobre la licencia de Llama 3.3 (los datos solo usan salida de Llama como etiqueta de juicio, no como texto de entrenamiento).
- Caveats para produccion: el checkpoint tiene 0 descargas y 7 likes (muy poca adopcion), se publico el 2026-12-29 y las metricas de validacion muestran una tasa de descarte de la respuesta elegida de 0.901, lo que indica que la alineacion es imperfecta en el conjunto de validacion.
- No existen datos de evaluacion independiente ni de comportamiento fuera del conjunto de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-confirmed-dpo
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset: https://huggingface.co/datasets/auditdpo/train
- Licencia de Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE

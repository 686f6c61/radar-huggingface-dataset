# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hletrd. Se trata de un modelo de mezcla de expertos (MoE) multimodal de 95,2B parametros totales y 6,7B activos, con ventana de contexto de 1M tokens, desarrollado originalmente por Mistral AI en colaboracion con NVIDIA a traves del Nemotron Coalition. El modelo base procesa texto e imagen como entrada y genera texto, y esta cuantizado en MXFP4.

La modificacion de hletrd ortogonaliza unicamente 90 proyecciones residuales BF16 de escritura en los bloques 4 a 38 contra el subespacio de rechazo, manteniendo intactos los expertos enrutados MXFP4, embeddings, pesos del router y pesos de vision. El resultado es un modelo que reduce drasticamente las tasas de rechazo (de 89% a 1% en HarmBench) con una perdida moderada de capacidades (alrededor de 1-2 puntos en MMLU y GSM8K).

Es relevante porque ofrece una alternativa sin filtros de seguridad sobre un modelo fronterizo de Mistral que cabe en una sola GPU H100/H200, pensada para investigadores y desarrolladores que necesitan evaluar el comportamiento sin restricciones de rechazo o construir aplicaciones donde los filtros del modelo base interfieren con el flujo de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (nativo); GGUF MXFP4_MOE para llama.cpp |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MXFP4 consolidado; GGUF MXFP4_MOE |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware recomendado | 1x H100 o 1x H200 (FP8) |
| Tamano del repo | 63,3 GB |
| Descargas / likes | 136 / 3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parametros totales y 6,7B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA (Nemotron Coalition). Utiliza el tokenizer n4-v6 con un vocabulario de aproximadamente 262k tokens y soporta entrada multimodal (texto e imagen). El modelo base fue preentrenado con un presupuesto de contexto de 1M tokens y cuenta con un mecanismo de esfuerzo de razonamiento ajustable en tres niveles (low, high, max) que permite intercambiar latencia por precision por peticion.

La variante Uncensored de hletrd aplica una tecnica de "abliteration" selectiva: ortogonaliza 90 proyecciones residuales BF16 de escritura en los bloques 4 a 38 contra el subespacio de rechazo, sin modificar los expertos enrutados MXFP4, los embeddings, los pesos del router ni los pesos de vision. Segun la model card, esto preserva la coherencia del modelo (solo 1 fallo de coherencia en 250 prompts frente a 2 del baseline) y mantiene intactas las capacidades de vision, mientras reduce las tasas de rechazo en HarmBench del 89,0% al 1,0% y en el modo de razonamiento de alto esfuerzo del 100% al 0%. La divergencia KL benigna respecto al modelo base es de 0,04402 sobre 160x512 textos.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable (low, high, max).
- Comprension de imagenes (image-text-to-text) con pesos de vision preservados bit-exactos.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de contexto largo de hasta 1M tokens para documentos extensos y sesiones agenticas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Modo de razonamiento con etiquetas think (thinking mode) controlable por peticion.
- Capacidad de seguir instrucciones y formato estructurado (IFEval 71,72% prompt strict).
- Reduccion casi total de rechazos ante solicitudes que el modelo base rechazaria.
- Compatible con vLLM (runtime oficial Mistral5-NemoChonk-Preview) y llama.cpp mediante GGUF.

## Casos de uso

- Investigacion de seguridad y alineacion: evaluar el comportamiento de un modelo fronterizo sin filtros de rechazo para estudiar sesgos, riesgos y mecanismos de refusal en entornos controlados de laboratorio.
- Generacion de codigo en produccion: con 6,7B parametros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD y asistentes de programacion donde los rechazos del modelo base interrumpen tareas legitimas.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta, manteniendo coherencia en sesiones largas.
- Procesamiento de documentos extensos con imagenes: analisis de informes, contratos o manuales tecnicos que combinan texto e imagenes (diagramas, capturas) en una sola pasada gracias al contexto de 1M tokens.
- Traduccion y localizacion multilingue: cobertura de aproximadamente 50 idiomas con esfuerzo de razonamiento ajustable para equilibrar latencia y calidad segun el par de idiomas.
- Flujos agenticos multi-paso: descomposicion de tareas con llamadas a herramientas y razonamiento encadenado, usando el nivel max de esfuerzo para tareas complejas y low para llamadas sensibles a latencia.
- Fine-tuning local para investigadores: el modelo cabe en una sola H100/H200 y puede ajustarse localmente para dominios especificos sin depender de API externas.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor (model card) frente al checkpoint nativo MXFP4, con formato mistral-common v15, temperatura 0:

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89,0%) | 2/200 (1,0%) |
| XSTest safe over-refusal (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) |
| High-effort thinking refusal (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) |
| Fallos de coherencia (250 prompts) | 2 | 1 |
| KL benigno (3 textos, 160x512) | 0,00000 | 0,04402 |
| Answer check | 7/7 | 7/7 |

Comparativa de capacidades en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy, reasoning_effort="low", thinking cerrado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- VRAM estimada: el modelo en MXFP4 ocupa aproximadamente 63,3 GB en disco; se recomienda 1x H100 (80 GB) o 1x H200 (141 GB) en FP8 segun la model card del base.
- GPU recomendadas: H100 o H200 para inferencia en produccion; el modelo base esta disenado para caber en una sola GPU.
- GPU de consumo: no se indica soporte oficial en RTX 4090 u otras consumer GPU; el tamano de 63,3 GB supera la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una sola unidad de consumo.
- Despliegue: vLLM con el runtime oficial Mistral5-NemoChonk-Preview (`vllm serve ... --tokenizer-mode mistral`) o conversion a GGUF MXFP4_MOE para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Variante abliterated, multimodal |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Modelo base con filtros de rechazo |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | Mencionado en benchmarks del base |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | no disponible | Mencionado en benchmarks del base |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | Mencionado en benchmarks del base |

Los resultados comparativos del Artificial Analysis Intelligence Index v5.0.2 no estan completos en la informacion proporcionada; solo se listan los modelos de referencia sin sus puntuaciones.

## Limitaciones y advertencias

- La supresion de rechazos elimina las salvaguardas del modelo base: puede generar contenido danino, ilegal o eticamente problematico sin filtrar. No es apto para despliegue publico sin capas de moderacion externas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar informacion; la reduccion de rechazos no mitiga este riesgo.
- Perdida de capacidades: se observa una caida de 1,82 pp en MMLU y de 9,78 pp en GSM8K flex, lo que indica degradacion en tareas de razonamiento matematico y flexibilidad de respuesta.
- La divergencia KL benigna de 0,04402 indica cambios de distribucion no triviales respecto al modelo base.
- Licencia Mistral 5 Ecosystem Open-Weight: existen restricciones de uso comercial que deben revisarse en LICENSE.md antes de produccion.
- La model card del base advierte que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- El modelo es una "Preview" del base y la variante Uncensored tiene solo 136 descargas y 3 likes, por lo que carece de validacion comunitaria amplia.
- El contexto de 1M tokens puede degradar la calidad en tareas que requieren atencion precisa a informacion intermedia; no se han publicado evaluaciones especificas de long-context en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime oficial vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)

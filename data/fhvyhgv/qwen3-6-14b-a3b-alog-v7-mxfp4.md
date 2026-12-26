# fhvyhgv/Qwen3.6-14B-A3B-ALog-v7-MXFP4

## Resumen

Qwen3.6-14B-A3B-ALog-v7-MXFP4 es un fine-tune del modelo base tvall43/Qwen3.6-14B-A3B-FableVibes publicado por el usuario fhvyhgv y distribuido en formato GGUF cuantizado en MXFP4. Se trata de una variante derivada de la familia Qwen3.6-14B-A3B, una arquitectura MoE (mixture of experts) con 13.759.378.048 parametros totales segun los metadatos del Hub, orientada a tareas de programacion, ciberseguridad y finanzas segun las etiquetas del autor. El modelo esta liberado bajo licencia MIT.

El problema que resuelve es el de ofrecer una version cuantizada a 4 bits (MXFP4) de un modelo MoE de 14B, pensada para ejecutarse en equipos con recursos modestos: el propio autor documento el ajuste fino en una NVIDIA GeForce RTX 4060 Laptop GPU con 8 GB de VRAM, Ryzen 7 7840HS y 16 GB de RAM DDR5, en un tiempo de 3 horas, 16 minutos y 50 segundos. El repositorio ocupa 8,6 GB y el archivo GGUF principal pesa 8,05 GiB.

Es relevante ahora porque combina un formato de cuantizacion moderno (MXFP4, bloque de 4 bits con escala compartida), un modelo de tipo MoE con expertos activos parciales (el sufijo A3B sugiere ~3B activos) y resultados de evaluacion publicados por el autor en codigo, ciberseguridad y finanzas. La ficha no dispone de datos de contexto, idiomas ni configuracion de atencion, que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), deriva de la familia Qwen3.6-14B-A3B (detalles de atencion no disponibles) |
| Parametros totales | 13.759.378.048 |
| Parametros activos | no disponible (el sufijo del nombre sugiere ~3B, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo Qwen3.6-14B-A3B-Trained-v7-MXFP4.gguf, 8,05 GiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint tvall43/Qwen3.6-14B-A3B-FableVibes. Por los tags y el nombre se infiere una arquitectura MoE propia de la familia Qwen3.6-14B-A3B, con un total de 13.759.378.048 parametros, aunque la informacion disponible no detalla el numero de capas, dimensiones ni el numero exacto de expertos activos por token. No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si se emplearon tecnicas de RLHF, DPO o SFT adicionales.

Si se documenta el entorno de entrenamiento: NVIDIA GeForce RTX 4060 Laptop GPU (8 GB VRAM), CPU AMD Ryzen 7 7840HS, 16 GB DDR5, con un tiempo de 3 h 16 min 50 s. El modelo se publica cuantizado en MXFP4, un formato de bloque de 4 bits que reduce el peso del repositorio a 8,05 GiB en GGUF. La model card menciona el uso de etiquetas think en las pruebas (las evaluaciones se realizaron con `enable_thinking=False`), lo que indica soporte de un modo de razonamiento integrado en el formato de chat. No se describe ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional (`conversational`, `endpoints_compatible` en los tags).
- Programacion: evaluado con HumanEval y MBPP, con 85,37 % y 76,00 % respectivamente.
- Ciberseguridad: evaluado con CyberBench en cinco subtareas (secmmlu, cyquiz, cyner, cynews, cve).
- Finanzas: evaluado con Finance MMLU (5 subjetivos, 61 %).
- Modo de razonamiento con etiquetas think, que puede desactivarse en la plantilla de chat (en los benchmarks se uso `enable_thinking=False`).
- Formato de chat ChatML (mencionado en la model card).
- Comportamiento como modelo base paristemente ajustable (se puede usar como teacher o estudiante).
- Tool calling, function calling y capacidades de agente: no disponibles (no documentados).
- Multilingue: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programacion local: con un GGUF MXFP4 de 8,05 GiB, sirve para autocompletar y generar codigo en un portatil con 8 GB de VRAM (el autor lo entreno en una RTX 4060 Laptop), usando llama.cpp o llama-server con la plantilla ChatML.
- Revision de codigo en flujos de desarrollo: su resultado en HumanEval (85,37 %) permite proponer parches, refactorizaciones y pruebas unitarias sin depender de APIs de terceros, manteniendo los datos en local.
- Analisis de seguridad y triaje de CVE: los resultados en CyberBench (secmmlu 81 %, cyquiz 74 %) son utiles para tareas de clasificacion de vulnerabilidades y respuesta a alertas, con la advertencia de que la precision en extraccion de entidades CVE es baja (F1 macro 21,34 %).
- Asistente financiero de apoyo: con un 61 % en Finance MMLU, el modelo puede servir como soporte en consultas sobre conceptos financieros y categorizacion de documentos, siempre con revision humana.
- Resumen y clasificacion de noticias tecnicas de seguridad: el modelo obtiene ROUGE-1 39,57 % y ROUGE-L 35,14 % en el subset cynews, cifras coherentes con resumen extractivo en un modelo de este tamano.
- Evaluacion comparativa de modelos: al publicar el autor los JSON de evaluacion (`eval_results/*_v7.json`), el modelo sirve como referencia en pipelines de evaluacion locales, replicables en una sola GPU de consumo.
- Prototipado de asistentes conversacionales: con su compatibilidad con `endpoints_compatible`, puede desplegarse tras una API compatible con OpenAI y usarse en pruebas de integracion de agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecutados con `llama-server` y ChatML con `enable_thinking=False`):

| Benchmark | Split / Subset | Resultado |
|---|---|---|
| HumanEval | n=164 | 85,37 % (140/164) |
| MBPP | sanitized/test[:100] | 76,00 % (76/100) |
| CyberBench secmmlu | n=100 | 81,00 % |
| CyberBench cyquiz | n=50 | 74,00 % |
| CyberBench cyner | n=30 (F1) | 67,77 % |
| CyberBench cynews | n=20 (ROUGE-1/ROUGE-L) | 39,57 % / 35,14 % |
| CyberBench cve | n=50 (Acc/Macro-F1) | 34,00 % / 21,34 % |
| Finance MMLU | n=100 (5 subjects) | 61,00 % (61/100) |

La model card incluye referencias orientativas a modelos frontera (por ejemplo, ~90 %+ en HumanEval, ~85-90 % en MBPP, ~69,5 % en Finance Agent v2.1), pero no realiza comparaciones directas con modelos de la misma clase (mismo tamano o cuantizacion). No se han proporcionado resultados de MMLU general, GSM8K, contexto largo ni evaluaciones multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-10 GB con el archivo GGUF MXFP4 de 8,05 GiB, mas overhead de contexto y KV cache; margen mayor si se activa el modo think con contextos largos.
- GPU recomendadas: RTX 4060 Laptop 8 GB (con la que se entreno), RTX 4060 Ti 16 GB, RTX 4070 y superiores, A10G, L4, A100, H100.
- Uso en GPU de consumo: si, cabe en GPU de 8-12 GB en MXFP4 siempre que la longitud de contexto sea moderada; en 8 GB puede requerir offload parcial o reduccion de contexto.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (importando el GGUF), LM Studio, vLLM si se convierte/adapta a su formato nativo (no anunciado por el autor), TGI no disponible.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de velocidad.
- Otros requisitos: CPU con AVX2 recomendada, 16 GB de RAM DDR5 en el caso documentado del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-14B-A3B-ALog-v7-MXFP4 (este) | 13,76 B totales (MoE) | no disponible | HumanEval 85,37 %; MBPP 76 %; Finance MMLU 61 % | MIT | GGUF MXFP4 en HF |
| tvall43/Qwen3.6-14B-A3B-FableVibes (base) | no disponible | no disponible | no disponible | no disponible | HF |
| Modelos frontera (Claude/OpenAI) citados por el autor | no disponibles | no disponibles | ~90 %+ HumanEval; ~85-90 % MBPP; ~69,5 % Finance | propietaria | API |
| Otros Qwen3.6-14B-A3B en GGUF | 13,76 B totales (MoE) | no disponible | no disponible en esta informacion | segun autor | HF |

No se dispone de datos de otros modelos comparables de la misma familia ni de otros fine-tunes con evaluaciones propias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tune de terceros sobre un modelo base tambien de terceros; el autor documenta el proceso de entrenamiento pero no se especifica el dataset ni posibles sesgos, por lo que el sesgo no esta evaluado.
- Riesgo de alulcinacion: alto al ser un modelo de ~14B parametros con cuantizacion de 4 bits; los resultados en tareas de extraccion estructurada (cyner F1 67,77 %, cve F1 macro 21,34 %) indican fiabilidad limitada en tareas de extraccion de entidades.
- No hay resultados publicados de MMLU, GSM8K, contexto largo o evaluaciones multilingues que permitan estimar su comportamiento general fuera de codigo, ciberseguridad y finanzas.
- Longitud de contexto no disponible; precaucion al desplegar en tareas que requieran ventanas largas, porque la cuantizacion MXFP4 puede degradar el rendimiento en atencion sobre contextos extensos.
- Licencia MIT: permite uso comercial, pero el modelo base y el finetune intermedio tienen sus propias condiciones que conviene verificar antes de distribuir derivados.
- El benchmark HumanEval se evaluo con `enable_thinking=False`; activar el modo think puede alterar formato y rendimiento en produccion.
- Repositorio con un solo autor y un solo "like"; no hay un historial amplio de validacion independiente.
- El modelo entrenado en hardware de consumo (RTX 4060 Laptop) no debe asumirse equivalente en calidad a un checkpoint entrenado con mayores recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fhvyhgv/Qwen3.6-14B-A3B-ALog-v7-MXFP4
- Modelo base: https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes
- Archivo de pesos: `Qwen3.6-14B-A3B-Trained-v7-MXFP4.gguf` (8,05 GiB)
- Resultados de evaluacion: `eval_results/*_v7.json` en el repositorio
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.

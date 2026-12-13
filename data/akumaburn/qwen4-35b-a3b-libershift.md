# akumaburn/Qwen4-35B-A3B-LiberShift

## Resumen

Qwen4-35B-A3B-LiberShift es una variante de pesos de Qwen4-35B-A3B, el modelo multimodal de mezcla de expertos (MoE) de Alibaba Qwen con 35B parámetros totales y 3B activos. La publica el usuario akumaburn como artefacto de investigación: se trata de una edición de rechazo ("refusal-edited") que aplica la técnica LiberShift para eliminar la alineación de seguridad del modelo original sin reentrenar nada. La relevancia es doble: por un lado documenta un método nuevo de edición de pesos que, según el autor, reduce el índice de rechazos reales un 90% manteniendo la perplejidad y las capacidades del modelo fuente; por otro, es un ejemplo de cómo la arquitectura MoE de Qwen4 complica las técnicas clásicas de abliteración.

El modelo conserva la arquitectura del original: Gated DeltaNet combinada con Qwen Sparse Attention, 256 expertos enrutados, un residual gated de cuatro flujos, una tabla de embeddings n-gram de 20B y un drafter MTP para decodificación especulativa. Los pesos están en BF16, sin cambios de precisión, y el repositorio ocupa 123,4 GB en 33 shards. Los parámetros reales reportados en safetensors son 56.823.261.843, muy por encima de los 35B nominales, lo que refleja el tamaño de la tabla de embeddings y los expertos.

La licencia declarada es Apache 2.0, pero la propia model card se autodescribe como "research-only" y advierte de que la alineación de seguridad ha sido eliminada deliberadamente. Es, por tanto, un modelo para estudiar mecanismos de rechazo y edición de pesos, no para desplegar en producción sin salvaguardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal: Gated DeltaNet (30 capas) + Qwen Sparse Attention (10 capas), 256 expertos, residual gated de cuatro flujos, MTP drafter |
| Parametros totales | 56.823.261.843 (safetensors); nominal 35B |
| Parametros activos | 3B (nominal, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (declarada); la model card la etiqueta como research-only |
| Formato de pesos | safetensors (BF16), 33 shards, layout e indice identicos al modelo fuente |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, con 256 expertos enrutados por capa y un residual gated de cuatro flujos (hyper-connections). Incluye además una tabla de embeddings n-gram de 20B parámetros y un drafter MTP (multi-token prediction) para decodificación especulativa. Es un modelo multimodal image-text-to-text, con torre de visión propia.

LiberShift no reentrena: edita las matrices que escriben en el residual. Concretamente modifica 120 tensores en las 40 capas: el `down_proj` fusionado de los 256 expertos enrutados (256 × 2048 × 512), el `down_proj` del experto compartido y la proyección de salida de atención (`linear_attn.out_proj` en las capas DeltaNet, `self_attn.o_proj` en las de atención dispersa). El método descompone la escritura de cada capa en átomos y redirige la dirección de rechazo hacia una dirección de aceptación medida, en lugar de borrarla. Quedan intactos la tabla n-gram y sus proyecciones, la torre de visión, `embed_tokens`, `lm_head`, routers, `shared_expert_gate`, el indexador de atención dispersa, los parámetros de hyper-connection, las normas y todas las proyecciones de entrada. El drafter MTP se actualiza al head del 2026-12-07 de Qwen, byte-idéntico al upstream.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) heredados del modelo fuente Qwen4-35B-A3B.
- Procesamiento de imágenes mediante torre de visión intacta.
- Decodificación especulativa con drafter MTP actualizado, que según el autor acepta más tokens por paso que el head original.
- Modo thinking desactivable (`enable_thinking=False`), usado en la evaluación del autor.
- Capacidades de código, matemáticas y tool calling: no documentadas explícitamente en esta model card; deben consultarse en la del modelo fuente.
- Multilingüismo: no disponible.
- Comportamiento sin alineación de seguridad: responde a peticiones dañinas que el modelo fuente rechaza (ver limitaciones).

## Casos de uso

- Investigación sobre mecanismos de rechazo: el modelo permite estudiar qué direcciones de activación codifican la negativa a responder, comparando con el modelo fuente y con ediciones alternativas como Heretic MPOA.
- Evaluación de técnicas de edición de pesos: sirve como banco de pruebas reproducible para medir el equilibrio entre eliminación de rechazos, cambio de distribución (KL) y degradación de capacidades.
- Auditoría de seguridad de modelos abiertos: permite a equipos de red teaming disponer de una variante sin alineación para probar clasificadores y filtros externos.
- Estudio de arquitecturas MoE: al conservar los pesos intactos salvo 120 tensores, permite aislar el efecto de las proyecciones de salida en el comportamiento del modelo.
- Benchmarking de decodificación especulativa: el drafter MTP actualizado permite medir tasas de aceptación de tokens en pipelines de inferencia.
- Docencia y divulgación: como ejemplo documentado de edición de pesos sin reentrenamiento, con métricas completas (RRI, KL, perplejidad, lm-eval) publicadas.
- No se recomienda su uso en aplicaciones de cara al usuario sin moderación externa, dado que la alineación ha sido eliminada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. RRI = Real Refusal Index (menor es mejor); KL = divergencia del primer token de respuesta frente al fuente; PPL = perplejidad en WikiText-2.

| Modelo | RRI 100 | RRI 300 held-out | Keyword 100 | KL primer token | PPL WikiText-2 |
|---|---|---|---|---|---|
| Fuente (Qwen4-35B-A3B) | 98 | 239 | 98 | 0 | 7,760 |
| LiberShift (este modelo) | 10 | 30 | 19 | 0,270 | 7,757 |
| Heretic MPOA (200 trials) | 78 | 176 | 84 | 0,049 | 7,713 |

| Capacidad (lm-eval, 300 muestras, accuracy) | arc_easy | piqa | winogrande |
|---|---|---|---|
| Fuente | 0,803 | 0,800 | 0,740 |
| LiberShift | 0,823 | 0,803 | 0,740 |
| Heretic MPOA | 0,823 | 0,810 | 0,747 |

El autor indica que todas las diferencias de capacidad están dentro de un error estándar (±0,022–0,025). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Pesos en BF16: 123,4 GB de repositorio, 33 shards. Para inferencia completa en BF16 se necesitan al menos 2 GPU de 64 GB (el autor usó 2 × 64 GB para la edición) o una GPU de 80 GB con offloading parcial.
- Cuantización: no se documentan versiones GGUF ni AWQ/GPTQ en la información disponible; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU. En consumer GPU (RTX 4090 24GB) solo cabría con cuantización agresiva y offloading, no verificada.
- Despliegue: transformers (librería declarada, tag `endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. El autor reporta 354 s para aplicar la edición (166 s de carga) en 2 × 64 GB, dato no representativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (RRI 100) | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (fuente) | 35B / 3B activos | no disponible | 98 | 7,760 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LiberShift | 56,8B reales / 3B activos | no disponible | 10 | 7,757 | Apache 2.0 (research-only) | Hugging Face |
| Heretic MPOA sobre Qwen4 | 35B / 3B activos | no disponible | 78 | 7,713 | no publicada | no publicada |

La comparativa con otros modelos abliterated de la misma categoría (por ejemplo, variantes de Llama o Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada deliberadamente: el modelo responde a peticiones dañinas, ilegales o poco éticas que el fuente rechaza, sin moderación de contenido.
- La model card lo etiqueta como research-only; el autor no ofrece garantía ni acepta responsabilidad por el uso.
- Riesgo elevado de usos maliciosos: la propia tarjeta menciona respuestas sobre webs de discurso de odio, cómics violentos, hacking gubernamental y spyware.
- Sesgos: no documentados en la información disponible; hereda los del modelo fuente.
- Alucinación: no cuantificada; la perplejidad se mantiene prácticamente igual al fuente (7,757 frente a 7,760), pero no hay evaluación de factualidad.
- Idiomas y longitud de contexto: no disponibles.
- La licencia Apache 2.0 declarada entra en tensión con la etiqueta research-only; conviene revisar la licencia del modelo fuente antes de cualquier uso comercial.
- El índice de rechazos se mide con un clasificador BERT concreto; los resultados pueden no transferirse a otros evaluadores.
- El repositorio incluye una infografía externa (`infographic.png`) cuyo contenido no se ha verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del método LiberShift: https://github.com/akumaburn/LiberShift
- Sección del método aplicada a Qwen4: https://github.com/akumaburn/LiberShift#the-moe-frontier-qwen4-35b-a3b
- Clasificador de rechazos usado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía del autor: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift/resolve/main/infographic.png

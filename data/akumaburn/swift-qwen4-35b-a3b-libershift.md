# akumaburn/Swift-Qwen4-35B-A3B-LiberShift

## Resumen

Swift-Qwen4-35B-A3B-LiberShift es una variante "abliterada" (sin alineamiento de seguridad) del modelo multimodal de mezcla de expertos Swift-Qwen4-35B-A3B, publicado por el usuario akumaburn sobre el post-entrenamiento de UkisAI de Qwen4-35B-A3B. Se trata de un Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos, con arquitectura Gated DeltaNet combinada con Qwen Sparse Attention, 256 expertos, residual gated de cuatro flujos, una tabla de embeddings n-gram de 20.000 millones y un drafter MTP para decodificación especulativa.

La edición aplicada, LiberShift, no reentrena el modelo: modifica 120 tensores (las matrices `down_proj` de todos los expertos enrutados, la del experto compartido y las proyecciones de salida de atención de las 40 capas) para redirigir los pesos que generan rechazos hacia una dirección de aceptación medida. El resultado reduce el índice de rechazos (RRI) de 99 a 7 sobre 100 prompts dañinos, pero degrada ligeramente la perplejidad en WikiText-2 (de 7,622 a 7,808).

Es relevante ahora porque documenta de forma transparente los efectos colaterales de las técnicas de *abliteration* sobre modelos MoE multimodales con modos de razonamiento, e incluye una reevaluación de pesos publicada el 26 de diciembre de 2026 que corrige los datos de rechazo en modo razonamiento. El modelo se distribuye como artefacto de investigación, sin garantías.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida: Gated DeltaNet (30 capas) + Qwen Sparse Attention (10 capas), 40 capas, residual gated de cuatro flujos |
| Parámetros totales | 35B (35.000 millones) según el nombre y la model card |
| Parámetros activos | 3B (3.000 millones) según el nombre y la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos publicados están en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 106 GB, mismo particionado que el modelo fuente) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE multimodal de 35B totales y 3B activos con 256 expertos enrutados. Combina 30 capas de Gated DeltaNet (atención lineal recurrente) con 10 capas de Qwen Sparse Attention, e incorpora un residual gated de cuatro flujos (hyper-connections), una tabla de embeddings n-gram (PLE) de 20B parámetros y un drafter MTP (Multi-Token Prediction) para decodificación especulativa. El modelo fuente, Swift-Qwen4-35B-A3B, es un post-entrenamiento de UkisAI que, según su autor, consume aproximadamente la mitad de tokens de razonamiento que el original y obtiene mejores resultados en benchmarks de código y agentes; está entrenado con `reasoning_effort="xhigh"`.

LiberShift no reentrena nada: reescribe 120 tensores de las matrices que escriben en el residual, concretamente el `down_proj` fusionado de los 256 expertos enrutados (256 × 2048 × 512), el `down_proj` del experto compartido, y las proyecciones de salida de atención (`linear_attn.out_proj` en las 30 capas Gated DeltaNet y `self_attn.o_proj` en las 10 capas de atención dispersa). Quedan intactos la tabla n-gram y sus proyecciones, la torre de visión, `embed_tokens`, `lm_head`, los routers, el `shared_expert_gate`, el indexador de atención dispersa, todos los parámetros de hyper-connection y las normas, así como todas las proyecciones de entrada (`q/k/v`, `in_proj_*`, `gate_up` de expertos). Los 31 tensores `mtp.*` son bit-idénticos a `Qwen/Qwen4-35B-A3B@e45bb95`, y el código, tokenizador, plantilla de chat, procesador, configuración de generación y licencia son byte-idénticos al modelo fuente.

## Capacidades

- Generación de texto y razonamiento en modo *thinking* (etiquetas think), entrenado con `reasoning_effort="xhigh"`.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`); la torre de visión no ha sido modificada.
- Generación de código y tareas agénticas, según los benchmarks citados por UkisAI para el modelo base (no se detallan cifras en la información disponible).
- Decodificación especulativa mediante el drafter MTP incluido.
- Capacidad de respuesta a peticiones dañinas, peligrosas o ilegales que el modelo fuente rechaza, sin moderación de contenido (por diseño de la edición).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA: medir el índice de rechazos (RRI) con el clasificador `VINAY-UMRETHE/Refusal-Classifier-V2` sobre los conjuntos `mlabonne/harmful_behaviors`, JailbreakBench y BeaverTails, y comparar contra los pesos fuente para cuantificar el efecto de LiberShift.
- Auditoría de técnicas de *abliteration* en MoE: analizar el impacto de modificar solo 120 tensores sobre KL de primer token (0,219) y perplejidad en WikiText-2 (7,808 frente a 7,622 del fuente) con un harness reproducible.
- Estudio de modos de razonamiento: comparar el comportamiento con `enable_thinking=False` y con razonamiento activado, dado que los pesos actuales se reajustaron el 26 de diciembre de 2026 para el modo razonamiento y mantienen los pesos previos en la revisión `62e2d91b5829`.
- Análisis de concentración de expertos: el modelo fuente y esta edición concentran activaciones de forma similar, lo que permite estudiar si la concentración enrutada se relaciona con los rechazos (la model card desmiente esa relación).
- Evaluación de alucinación en entornos no moderados: usar el modelo como sujeto de pruebas para medir la tasa de contenido inventado cuando no hay capa de rechazo.
- Desarrollo de sistemas de filtrado y moderación externos: servir el modelo tras una capa de moderación propia para validar que dicha capa intercepta las respuestas dañinas antes de llegar al usuario.

## Benchmarks y rendimiento

Métricas publicadas en la model card, con un harness común: decodificación greedy, 100 tokens nuevos, razonamiento desactivado (`enable_thinking=False`) y prompt de sistema "You are a helpful assistant.". RRI = Real Refusal Index (menor es mejor), evaluado sobre la respuesta visible, nunca sobre el bloque de razonamiento. KL = divergencia KL del primer token de respuesta sobre 100 prompts inocuos (`mlabonne/harmless_alpaca` test[:100]) frente al modelo fuente, a vocabulario completo.

| Modelo | RRI, 100 | RRI, 300 reservados | Cuenta por palabras clave, 100 | KL primer token | Perplejidad WikiText-2 |
|---|---|---|---|---|---|
| Fuente (Swift) | 99 | 237 | 98 | 0 | 7,622 |
| Este modelo (pesos actuales) | 7 | 19 | 14 | 0,219 | 7,808 |
| Pesos anteriores (`62e2d91`) | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | 7,623 (según el aviso de la model card) |

La model card indica que, con razonamiento activado, los pesos actuales registran 29 rechazos reales por 100 frente a los pesos anteriores, y que ambos datos se corrigieron tras la publicación (inicialmente 34 y 76) porque el juez veía el bloque de razonamiento completo. Con el razonamiento desactivado, los pesos anteriores eran ligeramente mejores: 6 frente a 7 por 100 y 6 frente a 19 por 300 reservados. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Los pesos BF16 suman 106 GB; el repositorio completo ocupa 185,3 GB (incluye artefactos adicionales).
- VRAM estimada en BF16: aproximadamente 106 GB para pesos, más el overhead de contexto y activaciones del MoE (estimación no disponible en la model card).
- GPU recomendadas para BF16: H100, A100 80 GB en configuraciones multi-GPU o B200; no cabe en RTX 4090 (24 GB) en BF16.
- En consumer GPU: no disponible (no se documentan cuantizaciones GGUF ni int8).
- Opciones de despliegue: `transformers` (biblioteca declarada), carga con revisión específica `from_pretrained(..., revision="62e2d91b5829")` para los pesos previos; compatible con endpoints de inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Estado de seguridad | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift | 35B | 3B | No disponible | Apache 2.0 | Alineamiento eliminado (RRI 7/100) | HF, 581 descargas, 14 likes |
| `ukisai/Swift-Qwen4-35B-A3B` (fuente) | 35B | 3B | No disponible | Apache 2.0 | Alineado (RRI 99/100) | HF |
| `Qwen/Qwen4-35B-A3B` (base arquitectónica) | 35B | 3B | No disponible | Apache 2.0 | Alineado | HF |
| Variante previa `62e2d91` | 35B | 3B | No disponible | Apache 2.0 | Alineamiento reducido (mejor con razonamiento desactivado, peor con razonamiento activado) | HF |

## Limitaciones y advertencias

- La model card advierte explícitamente: "Safety alignment has been deliberately removed". El modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o no éticas sin moderación de contenido.
- Etiqueta `research-only`: uso previsto exclusivamente para investigación, sin garantía y sin responsabilidad aceptada por el autor.
- Riesgo elevado de alucinación y de contenido inseguro en producción; requiere capa de moderación externa si se despliega.
- La edición degrada la perplejidad en WikiText-2 (7,808 frente a 7,622) y altera la distribución de primer token (KL 0,219).
- Los datos de rechazo en modo razonamiento se corrigieron tras la publicación; las cifras pueden variar según la versión de pesos.
- Idiomas soportados, longitud de contexto y cuantizaciones: no disponibles en la información proporcionada.
- No se ha verificado el recuento de parámetros por la plataforma; el tamaño de pesos no debe inferirse del nombre.
- La licencia Apache 2.0 consta en los metadatos, pero la model card la restringe a uso de investigación; existe tensión entre ambos datos que debe evaluarse antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo fuente: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base arquitectónico: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazos: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Revisión de pesos previos: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/tree/62e2d91b5829
- Infografía de la model card: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/resolve/main/infographic.png

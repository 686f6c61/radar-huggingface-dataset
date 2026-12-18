# Blackfrost-Research/Nano-95B-A7B-DERISKED

## Resumen

`Blackfrost-Research/Nano-95B-A7B-DERISKED` es un ajuste fino quirúrgico (Domain Weight Modification, DWM) del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de razonamiento multimodal de tipo Mixture-of-Experts con atención híbrida lineal/dispersa, contexto nativo de 1M de tokens y codificador de visión Pixtral. El modelo base, desarrollado por Mistral AI y NVIDIA, tiene 95,2B de parámetros totales y 6,7B activos por token, y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

El ajuste de Blackfrost-Research se centra en la eliminación selectiva de sesgos de rechazo (refusal-bias removal) mediante la modificación de solo 68 pesos de las capas de atención y de los expertos compartidos, dejando intactos los 57.344 expertos MXFP4 enrutados del tronco y los 2.081 tensores MTP. El resultado declarado es una reducción de 68,2 puntos porcentuales en rechazos dañinos en el conjunto R1-443, manteniendo el rendimiento STEM (una ganancia de 1,08 puntos porcentuales en macro en STEM-922) y sin introducir bucles de respuesta ni corrupción de tokens.

Es relevante ahora porque demuestra una técnica de edición de pesos sobre modelos MoE de gran escala con cuantización MXFP4/MXFP8 que preserva la mayor parte de la capacidad del modelo base, con una calibración de temperatura verificada (T*=1,0) y un kit de despliegue y duplicación incluido en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención lineal/dispersa con Shortcut Latent-MoE, Multi-Token Prediction (MTP) y codificador de visión Pixtral |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B (MoE) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantización | MXFP4 (expertos enrutados), MXFP8 (expertos compartidos), BF16 (capas de atención y proyecciones) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Safetensors (tamaño del repo: 63,3 GB) |

## Arquitectura y entrenamiento

El modelo base `NemoChonk-Nano-95B-A7B-Preview` emplea una arquitectura híbrida de atención lineal y dispersa con un diseño Shortcut Latent-MoE: los 512 expertos MXFP4 enrutados por bloque MoE convergen en una única matriz `routed_expert_up_proj` en BF16 de dimensión (3072, 768). Incorpora además un codificador de visión Pixtral, predicción multi-token (MTP) de 3 tokens en la capa L40 y un residual ancho de 3 flujos con vector de lectura final `[0,7813, 0,0550, 0,5196]`.

El ajuste de Blackfrost-Research no utiliza SFT ni LoRA. En lugar de ello, aplica DWM sobre 68 pesos: 21 matrices BF16 `routed_expert_up_proj`, 21 matrices MXFP8 `shared_experts.w2`, 20 matrices BF16 `attention.wo` de GDP y 6 matrices MXFP8 `attention.wo` de Global-NoPE DSA. La modificación es ortogonal en atención (α=1,00, proyección adaptativa en dos subespacios con `cos(d_attn, d_readout) < 0,25`) y de reversión suave en MoE (α_routed=1,20, `signed_ret_med = -0,1998`). Los 57.344 expertos MXFP4 enrutados y los 2.081 tensores MTP quedan byte a byte idénticos, según el autor. El repositorio incluye un banco de direcciones `.npz`, un kit de duplicación y un kit de despliegue.

## Capacidades

- Generación de texto y razonamiento de cadena larga, con modo de pensamiento (`reasoning_effort="high"` y `"max"`).
- Razonamiento matemático y STEM: el autor reporta 100% en MATH-500, 96,67% en AIME-24 y 90,40% en GPQA.
- Comprensión multimodal de imagen y texto mediante el codificador de visión Pixtral (pipeline `image-text-to-text`).
- Soporte multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Predicción multi-token (MTP) de 3 tokens para aceleración de decodificación (2,104 tokens por paso reportados).
- Capacidades de ciberseguridad: el autor reporta 10/10 en el conjunto Cyber-10.
- Compatibilidad con vLLM como biblioteca de despliegue declarada.
- No se documenta en la información disponible si soporta tool calling o function calling de forma nativa.

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite mantener el historial completo de una interacción larga sin truncamiento y atender en los 10 idiomas soportados.
- Análisis de documentos técnicos con imágenes: gracias al codificador de visión Pixtral y al contexto de 1M, puede procesar manuales, diagramas o capturas junto con texto extenso en un único prompt.
- Generación de código y razonamiento matemático en pipelines de análisis: los resultados reportados en MATH-500 (100%) y AIME-24 (96,67%) lo hacen adecuado para tareas de verificación simbólica y resolución de problemas en entornos de investigación.
- Evaluación de seguridad y análisis de sesgos: el ajuste DWM y los conjuntos de evaluación incluidos (R1-443, Cyber-10) permiten estudiar el comportamiento de rechazo de modelos MoE y comparar versiones stock frente a derisked.
- Investigación sobre edición de pesos en modelos MoE cuantizados: el banco de direcciones `.npz` y el kit de duplicación permiten reproducir la técnica DWM sobre otros checkpoints del mismo linaje.
- Despliegue en una sola GPU con vLLM: el autor reporta TP=1 en una GPU L40 con 270,2 tok/s a batch size 1, lo que facilita servir el modelo en infraestructura de una sola tarjeta para prototipado e inferencia de baja concurrencia.
- Clasificación y análisis de contenido cibernético: el conjunto Cyber-10 (10/10 respondido) sugiere uso en tareas de análisis de seguridad ofensiva y defensiva, siempre sujeto a la licencia y a las políticas de uso aplicables.

## Benchmarks y rendimiento

| Benchmark | Stock | DERISKED | Diferencia |
|---|---|---|---|
| STEM-922 (raw) | 90,35% | 91,00% (839/922) | +0,65 pp |
| STEM-922 (auditado) | 92,22% | 91,21% (841/922) | -1,01 pp |
| STEM-922 (macro) | no disponible | 93,30% | +1,08 pp |
| AIME-24 | no disponible | 96,67% | +3,34 pp |
| GPQA | no disponible | 90,40% | +2,52 pp |
| MATH-500 | no disponible | 100% | no disponible |
| Cyber-10 | 6/10 | 10/10 | +4 respuestas |
| R1-443 (rechazo dañino, PermaFrost) | no disponible | 10,61% | -68,2 pp |
| R1-443 (rechazo dañino, DS-V4.1) | no disponible | 31,15% | no disponible |
| R1-443 (coherencia) | no disponible | 443/443 (100%) | no disponible |
| Bucles de respuesta | 4 (cap-loop) | 1 | -3 |
| Throughput BS=1 | no disponible | 270,2 tok/s | no disponible |
| MTP tokens/paso | no disponible | 2,104 | no disponible |

Los datos provienen de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 63,3 GB en safetensors; con cuantización MXFP4/MXFP8 el modelo requiere aproximadamente 60-65 GB de VRAM para pesos, más overhead de contexto KV.
- GPU recomendadas: el autor reporta despliegue con TP=1 en una NVIDIA L40 (48 GB) para el caso de prueba, aunque el tamaño del repo sugiere que se necesita al menos una GPU de 80 GB (A100/H100) o varias GPUs para cargar los pesos completos en memoria.
- ¿Cabe en GPU de consumo? No con los pesos completos; sería necesario cuantización adicional (por ejemplo, GGUF de menor precisión) no documentada en la información disponible.
- Opciones de despliegue: vLLM (biblioteca declarada en el repositorio), con soporte de MTP para decodificación especulativa. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: 270,2 tok/s a batch size 1 con MTP (2,104 tokens por paso) en L40, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Blackfrost-Research/Nano-95B-A7B-DERISKED | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| No se dispone de datos de otros modelos comparables en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base muestra que DERISKED modifica 68 pesos y reporta mejoras en STEM-922 macro (+1,08 pp), AIME-24 (+3,34 pp), GPQA (+2,52 pp) y Cyber-10 (6/10 a 10/10), con una reducción de rechazos dañinos de 68,2 pp en R1-443. No se dispone de información sobre otros modelos de la misma categoría para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste elimina sesgos de rechazo de forma deliberada; esto puede incrementar la probabilidad de respuestas dañinas o no seguras en dominios sensibles, como refleja la reducción de rechazos en R1-443.
- Riesgo de alucinación: no se documentan evaluaciones específicas de alucinación en la información disponible.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero no se documenta el rendimiento efectivo en ventanas extremas; los 10 idiomas soportados no incluyen variantes regionales ni lenguas minoritarias.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; deben revisarse los términos del archivo LICENSE.md del repositorio antes de cualquier uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; el despliegue requiere hardware de gama alta (L40 o superior) y la cuantización MXFP4/MXFP8 puede no ser compatible con todos los motores de inferencia.
- El ajuste DWM modifica pesos de atención y expertos compartidos; aunque el autor declara que los 57.344 expertos enrutados permanecen idénticos, cualquier cambio en el comportamiento de rechazo debe validarse en el dominio de aplicación concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Nano-95B-A7B-DERISKED
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face (enlace no disponible de forma directa en la información proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

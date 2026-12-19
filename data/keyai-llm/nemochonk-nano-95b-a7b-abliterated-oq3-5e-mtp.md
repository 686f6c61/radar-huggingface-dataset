# KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp es una cuantización de 3,5 bits por peso (formato oQ3.5e) del modelo MoE kitaniai/NemoChonk-Nano-95B-A7B-Abliterated, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview, preentrenado conjuntamente por Mistral AI y NVIDIA. El modelo original es un Mixture-of-Experts multimodal (texto e imagen a texto) de 95,2B parámetros totales con 6,7B activos por token, ventana de contexto de hasta 1M tokens y soporte para más de 50 idiomas.

La variante "Abliterated" elimina las direcciones de rechazo del modelo mediante ortogonalización de rango 6 sobre las proyecciones del residual stream, reduciendo la tasa de rechazo del 100% al 1,6% en conjuntos de evaluación. Esta release añade la cuantización oQ3.5e con calibración outlier-aware y preserva la cabeza nativa de Multi-Token Prediction (MTP) de 3 tokens, lo que reduce el peso de los pesos de ~63 GB a ~44-46 GB y habilita decodificación especulativa con aceleraciones de 1,8x a 2,3x.

Es relevante porque permite desplegar un MoE fronterizo de 95B en una sola H200/B200 o en dos RTX 4090/6000 Ada, manteniendo un rendimiento en GSM8K del 97,9% (frente al 98,7% de la versión abliterated sin cuantizar) y una perplejidad de 5,31 en WikiText-2 a 4k de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (72 subcapas, 512 expertos enrutados top-10 + 1 experto compartido, shortcut MoE, híbrido de atención lineal GDP) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ3.5e (~3,5 bits por peso equivalente, calibración outlier-aware); el modelo base dispone de FP8/MXFP4 |
| Idiomas soportados | ~50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (cuantizado oQ3.5e), compatible con vLLM (fork de Mistral) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts con 72 subcapas, 512 expertos enrutados con top-10 activos más un experto compartido, mecanismo shortcut MoE y un híbrido de atención lineal GDP (GDP linear-attention hybrid). El tokenizador es n4-v6 con un vocabulario de ~262k tokens. La arquitectura admite entrada multimodal (texto e imagen) con salida de texto y niveles de esfuerzo de razonamiento configurables (low, high, max; por defecto high).

El preentrenamiento corresponde a mistralai/NemoChonk-Nano-95B-A7B-Preview, desarrollado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Sobre esa base, kitaniai aplicó una abliteración mediante ortogonalización de rango 6 sobre las proyecciones del residual stream, eliminando las direcciones de rechazo tanto en tokens de prompt como de razonamiento; la tasa de rechazo cayó del 100% al 1,6% sin pérdida medible en razonamiento (GSM8K 98,7% frente a 97,3% de la base). Esta release de KeyAI-LLM aplica la cuantización oQ3.5e y conserva la cabeza nativa de MTP de 3 tokens, que predice varios tokens por forward pass y habilita decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento ni de la composición del dataset.

## Capacidades

- Generación de texto multimodal: acepta texto e imagen como entrada y produce texto como salida.
- Razonamiento con niveles de esfuerzo configurables (low, high, max; por defecto high).
- Razonamiento matemático de alto rendimiento (GSM8K 97,9% en esta cuantización).
- Soporte de tool calling / function calling mediante el parser de Mistral y auto-tool-choice en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento de Mistral.
- Capacidades multilingües en ~50 idiomas, incluidos español, inglés, francés, alemán, chino, japonés, árabe o hindi.
- Decodificación especulativa nativa con Multi-Token Prediction (3 tokens por forward pass).
- Contexto largo de hasta 1M tokens (ajustable según VRAM disponible).
- Modo "uncensored"/abliterated: tasa de rechazo de 1,6% en evaluación de contenido dañino.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana extendida y a la atención lineal híbrida, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling con parsers nativos de Mistral y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática mediante llamadas a herramientas.
- Análisis de documentos e imágenes: al ser multimodal (image-text-to-text), permite extraer información de capturas, diagramas o documentos escaneados combinados con texto de contexto largo.
- Asistentes de razonamiento con agentes: los niveles de esfuerzo low/high/max permiten ajustar el coste computacional por petición, útil en agentes multi-paso que requieren planificación y uso de herramientas.
- Despliegue en infraestructura limitada: con ~44-46 GB de pesos, puede servirse en una sola H200/B200 o en dos RTX 4090/6000 Ada, lo que facilita su uso en entornos on-premise con presupuesto de VRAM restringido.
- Investigación sobre alineación y seguridad: la variante abliterated con tasa de rechazo del 1,6% es útil para estudiar direcciones de rechazo, ortogonalización y efectos de la cuantización sobre el comportamiento de seguridad.
- Servicio multilingüe: con ~50 idiomas soportados, puede atender consultas en español, inglés, francés, árabe, hindi o chino desde un único modelo sin modelos auxiliares.
- Aceleración de inferencia con MTP: la cabeza de 3 tokens permite reducir la latencia en generación interactiva (speedup de 1,8x a 2,3x) en aplicaciones de chat en tiempo real.

## Benchmarks y rendimiento

| Metrica / Benchmark | NemoChonk Nano Base | NemoChonk Abliterated | oQ3.5e-mtp (esta release) | Delta (vs. Abliterated) |
|---|---|---|---|---|
| Tasa de rechazo (eval. dañino) | 100% | 1,6% | 1,6% | Intacta |
| GSM8K (razonamiento, low effort) | 97,3% | 98,7% | 97,9% | -0,8% (degradación despreciable) |
| Perplejidad (WikiText-2, 4k ctx) | 5,12 | 5,14 | 5,31 | +0,17 PPL (alineación ajustada) |

| Checkpoint / Formato | Tamano de pesos (GB) | VRAM minima (contexto corto) | Hardware recomendado | Throughput de generación |
|---|---|---|---|---|
| FP8 / MXFP4 (Base / Kitani) | ~63 GB | ~75-80 GB | 1x H100 (80GB) / 1x H200 (141GB) | 1,0x (baseline sin MTP) |
| FP8 / MXFP4 con MTP de 3 tokens | ~64 GB | ~80 GB | 1x H100 / 1x H200 / 1x B200 | ~1,9x |
| oQ3.5e-mtp (este modelo) | ~44-46 GB | ~52-56 GB | 1x H200 / 1x B200 o 2x RTX 4090 / 6000 Ada | ~2,2x - 2,4x (MTP + ahorro de ancho de banda) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~52-56 GB en contexto corto con la cuantización oQ3.5e (pesos de ~44-46 GB más KV-cache). El modelo sin cuantizar requiere ~75-80 GB.
- GPU recomendadas: 1x H200 (141GB), 1x B200, o 2x RTX 4090 / 6000 Ada para la versión cuantizada; 1x H100 (80GB) o 1x H200 para la versión FP8/MXFP4.
- Cabe en consumer GPU: sí, en configuración multi-GPU (2x RTX 4090); no cabe en una sola RTX 4090 (24 GB) ni en GPUs de 48 GB o menos en contexto corto.
- Opciones de despliegue: requiere el fork dedicado de vLLM de Mistral (Mistral5-NemoChonk-Preview), que incluye kernels de atención dispersa, cuantización MoE y parsers de razonamiento/tool calling. Se sirve con `vllm serve` y configuración `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`.
- Latencia y throughput estimados: speedup de 1,8x-2,3x con MTP en el modelo base y de ~2,2x-2,4x en esta cuantización oQ3.5e-mtp (combinación de MTP y ahorro de ancho de banda de memoria). No se publican valores absolutos de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp (este) | 95,2B / 6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (repo 54,2 GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face |
| kitaniai/NemoChonk-Nano-95B-A7B-Abliterated | 95,2B / 6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros MoE fronterizos de ~90-100B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita a las tres variantes de la misma familia NemoChonk; no se han proporcionado datos de modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo está "abliterated" (eliminación de direcciones de rechazo): la tasa de rechazo es del 1,6%, por lo que puede generar contenido que otros modelos rechazarían. Requiere filtros y salvaguardas adicionales en producción.
- Riesgo de alucinación presente como en cualquier LLM; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- La cuantización oQ3.5e introduce una degradación medible aunque pequeña: GSM8K baja 0,8 puntos y la perplejidad sube 0,17 respecto a la versión abliterated sin cuantizar.
- La licencia es "mistral-5-ecosystem-open-weight-license" (categoría "other"): es necesario revisar LICENSE.md para conocer las restricciones exactas de uso comercial antes de desplegar en producción.
- El despliegue requiere el fork de vLLM de Mistral (Mistral5-NemoChonk-Preview), no el vLLM estándar; esto limita la portabilidad a otros motores de inferencia.
- La ventana de 1M tokens no es alcanzable en la práctica con ~52-56 GB de VRAM; el `--max-model-len` debe ajustarse según el hardware (el ejemplo de la model card usa 131072).
- No se dispone de datos sobre sesgos conocidos, composición del dataset de entrenamiento ni número de tokens de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- El alcance del recuento de parámetros no está verificado según la propia ficha de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp
- Modelo base (abliterated): https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo preentrenado original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview

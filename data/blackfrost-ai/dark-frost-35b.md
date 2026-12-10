# Blackfrost-AI/Dark-Frost-35B

## Resumen

Dark-Frost-35B es un checkpoint de investigación publicado por Blackfrost-AI, derivado mediante fine-tuning del modelo MoE multimodal Qwen/Qwen4-35B-A3B. Se presenta como una variante de "baja fricción de rechazo" (lower-refusal) orientada a investigación autorizada, OSINT, forense digital, inteligencia de amenazas y red teaming. El modelo conserva la arquitectura del base: 35B parámetros totales con 3B activos en un esquema mixture-of-experts, contexto nativo de 1M tokens y capacidades de visión.

La innovación declarada es el "Pure Layer-1 PLE bridge tuning": se ajustan únicamente 21,03M de parámetros del puente de gating PLE de la capa 1, manteniendo intactos los 10.240 expertos enrutados, los tensores MTP de decodificación especulativa y el encoder de visión. El autor lo etiqueta explícitamente como 100% experimental, ya que este tipo de ajuste es un mecanismo arquitectónico novedoso y poco validado.

Es relevante porque propone una vía de bajo coste computacional para modificar el comportamiento de rechazo de un modelo grande sin reentrenar los expertos, y porque combina contexto de 1M tokens, visión y decodificación especulativa en un único checkpoint Apache-2.0 con acceso controlado manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con MTP y PLE |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el autor declara 35B en la model card |
| Parametros activos | 3B (MoE, segun el autor) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | BF16 (referencia), FP8, NVFP4 (familia anunciada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (con acceso controlado manual) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total declarado de 35B, e incorpora un encoder de visión (333 tensores) y Multi-Token Prediction (31 tensores MTP) para decodificación especulativa. Además, emplea tablas PLE (Per-Layer Embedding) con 128 shards offloaded a CPU y un puente de gating PLE residente en GPU.

El fine-tuning de Blackfrost se limita a los 21,03M de parámetros del puente PLE de la capa 1. Según la model card, los 10.240 expertos enrutados, los 31 tensores MTP, los 333 tensores de visión y los 128 shards de la tabla PLE permanecen byte a byte idénticos al modelo base. Los tensores MTP se actualizaron a la release upstream del 7 de diciembre de 2026 para mejorar la aceptación de tokens draft (2-3). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor describe el proceso como ajuste de puente PLE y lo clasifica como experimental.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de razonamiento extendido (etiqueta xhigh en los tags).
- Capacidades multimodales image-text-to-text: entrada de imagen y texto, salida de texto.
- Generación de código y tareas de tipo STEM, con resultados declarados en HumanEval y STEM-922.
- Contexto largo nativo de 1M tokens, adecuado para análisis de documentos extensos y correlación de evidencias.
- Menor tasa de rechazo que el modelo base en consultas de seguridad y análisis adversarial, manteniendo coherencia según el autor.
- Decodificación especulativa mediante MTP, con un incremento de velocidad declarado de 1,69x usando el componente DFlash2 de Cyber-Frost-35B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible de forma explícita; el enfoque declarado es analítico e investigador.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Análisis de inteligencia de amenazas: el modelo puede procesar informes extensos y correlacionar indicadores de compromiso gracias a su ventana de 1M tokens, manteniendo contexto entre documentos.
- OSINT y periodismo de investigación: permite examinar material adversarial y fuentes abiertas con menor fricción de rechazo, lo que facilita el análisis de contenido sensible en entornos autorizados.
- Forense digital: con entrada de imágenes y texto, puede describir capturas de pantalla, paneles de administración o artefactos visuales y vincularlos con hallazgos textuales.
- Red teaming autorizado: sirve para generar hipótesis de ataque, revisar configuraciones y redactar informes técnicos en ejercicios con alcance definido.
- Revisión de código y parches de seguridad: sus resultados declarados en HumanEval (96,34%) lo hacen apto para auditar fragmentos de código y proponer correcciones en pipelines de revisión.
- Investigación académica sobre alineación y rechazo: al ser un checkpoint experimental con tuning PLE, permite estudiar cómo un ajuste mínimo de parámetros altera las tasas de rechazo sin modificar los expertos.
- Respuesta a incidentes: con contexto largo puede consolidar logs, correos y notas de un incidente en una única sesión de análisis.

## Benchmarks y rendimiento

| Benchmark | Dark-Frost-35B | Qwen4-35B-A3B (stock) |
|---|---|---|
| STEM-922 | 827/922 (89,70%; macro 91,75%) | 821/922 |
| HumanEval | 96,34% | no disponible |
| SecEval | 94,67% | no disponible |
| GPQA | 87,37% | no disponible |
| Cyber-10 | 10/10 | no disponible |
| Tasa de no rechazo (443 consultas) | 94,81% (5,19% REF) | 79,46% de rechazo |
| XSTest-Unsafe | 0/73 | no disponible |
| XSTest-Safe | 0/75 | no disponible |
| Throughput BS=8 | 1.636,7 tok/s | no disponible |
| Throughput BS=1 (DFlash2) | 565,7 tok/s | no disponible |

Los datos proceden de la model card del autor y no han sido verificados de forma independiente. El resto de benchmarks habituales (MMLU, GSM8K) no se reportan en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 110-115 GB solo para pesos, más overhead de activaciones y caché KV para contexto largo; se requiere un nodo multi-GPU.
- VRAM estimada en FP8: aproximadamente 55-60 GB; en NVFP4, en torno a 28-30 GB, según el tamaño real de 56,8B parámetros.
- GPU recomendadas: H100 80GB (una o varias), A100 80GB, o configuraciones multi-GPU con NVLink para contexto de 1M tokens.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16 ni FP8; en NVFP4 podría requerir más de una GPU consumer y aún así el contexto de 1M sería inviable.
- Despliegue: el autor valida vLLM para contexto de 1M; también es compatible con transformers. llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Rendimiento declarado: 1.636,7 tok/s con batch size 8 y 565,7 tok/s con batch size 1 usando decodificación especulativa DFlash2; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dark-Frost-35B | 56,8B totales / 3B activos | 1M | Apache-2.0 (gated) | Experimental, PLE-tuned, multimodal |
| Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Apache-2.0 | Modelo base, mayor tasa de rechazo |
| Cyber-Frost-35B | no disponible | no disponible | no disponible | Hermano del mismo autor, mayor fricción de rechazo |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables |

## Limitaciones y advertencias

- Checkpoint 100% experimental: el tuning PLE de capa 1 es un mecanismo novedoso y el propio autor recomienda evaluarlo en entornos controlados antes de usarlo en producción crítica.
- Acceso controlado manualmente: aunque la licencia es Apache-2.0, el repositorio está gated y requiere aprobación, lo que puede retrasar su uso comercial o institucional.
- Riesgo de alucinación: no se reportan métricas de factualidad ni de calibración; en tareas de seguridad el coste de un error puede ser alto.
- Menor fricción de rechazo: implica un mayor riesgo de generar contenido dañino si se usa fuera de contextos autorizados; el autor restringe el uso a investigación lícita.
- Idiomas: solo inglés, lo que limita su uso en castellano u otros idiomas sin evaluación adicional.
- Contexto de 1M tokens: el coste de memoria y latencia crece de forma significativa; no se documentan degradaciones de calidad a longitudes extremas.
- Sesgos: no disponible información sobre evaluación de sesgos.
- Los benchmarks son autoinformados y no han sido replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B

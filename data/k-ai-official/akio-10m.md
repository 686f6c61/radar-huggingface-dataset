# K-Ai-Official/AKIO-10M

## Resumen

AKIO-10M es un modelo de lenguaje causal de 10.081.536 parámetros desarrollado por K-Ai (Kortex AI) como la primera generación de su familia AKIO, denominada Haru. Se trata de un transformer decoder-only entrenado desde inicialización aleatoria, sin reutilizar pesos de otros modelos, sobre textos en indonesio, inglés y japonés. Su propósito declarado es la investigación y la experimentación educativa con modelos multilingües pequeños y nativos.

La arquitectura emplea pre-norm RMSNorm, RoPE, SwiGLU y embeddings compartidos, con 10 capas, dimensión oculta de 256, 4 cabezas de atención y FFN de 704. La longitud de contexto es de 512 tokens y usa un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback. El entrenamiento se realizó con 47.125.334 tokens de corpus (Wikipedia en id/en/ja, TinyStories y GSM8K) en precisión mixta FP16 sobre una Tesla T4.

Su relevancia es acotada: no es un asistente conversacional ni está listo para producción, sino un artefacto reproducible (semilla 1337, notebook de Colab) que documenta el entrenamiento completo de un LM multilingüe desde cero con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings compartidos, sin sesgos |
| Parametros totales | 10.081.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | indonesio (id), inglés (en), japonés (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors) + tokenizador akio_sp.model (SentencePiece) |
| Capas / hidden / cabezas / FFN | 10 / 256 / 4 / 704 |
| Tokenizador | SentencePiece BPE, 8000 piezas, byte-fallback |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalización pre-norm mediante RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU en la FFN y embeddings de entrada/salida compartidos, sin términos de sesgo. La configuración concreta es de 10 capas, 256 dimensiones ocultas, 4 cabezas de atención y 704 unidades en la FFN, lo que da los 10.081.536 parámetros verificados programáticamente.

El entrenamiento consistió en modelado de lenguaje causal con entropía cruzada next-token, optimizador AdamW, warmup con decaimiento coseno y clipping de gradiente. Se ejecutó el modo `small` durante 3000 pasos de optimizador con lotes de 32 × 1 acumulación × 512 tokens, sobre un corpus de 47.125.334 tokens en FP16 mixto en una Tesla T4. Las fuentes de datos fueron Wikipedia (configs 20231101.id/en/ja), TinyStories (inglés) y GSM8K (inglés, usado también como evaluación held-out). No se emplearon datos privados ni fases de RLHF/DPO; no hay ajuste de instrucciones.

## Capacidades

- Continuación de texto en indonesio, inglés y japonés (modelado causal next-token).
- Generación autoregresiva con muestreo configurable (temperatura, top-k, top-p, eos).
- Capacidad multilingüe básica limitada a los tres idiomas declarados, con tokenizador byte-fallback.
- No es un modelo de chat: no sigue instrucciones ni tiene ajuste de seguridad.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento, visión, audio ni etiquetas think.
- Capacidades matemáticas, de comprensión lectora y de código mínimas y no evaluadas.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: reproducir el pipeline completo (notebook de Colab, semilla 1337) para estudiar cómo evoluciona la pérdida y la perplejidad en un LM pequeño multilingüe.
- Estudio de tokenizadores multilingües: analizar el comportamiento del SentencePiece BPE de 8000 piezas con byte-fallback frente a idiomas como el indonesio y el japonés en un contexto de 512 tokens.
- Experimentos de normalización y arquitectura: usar la configuración concreta (RMSNorm pre-norm, RoPE, SwiGLU, embeddings compartidos) como línea base controlada para comparar ablaciones a escala de ~10M parámetros.
- Generación de texto sintético de baja fidelidad para pruebas de pipelines: validar infraestructura de inferencia (carga de safetensors, decodificación SentencePiece) antes de escalar a modelos mayores.
- Benchmarks de referencia en entornos docentes: medir pérdida de validación (3,169) y perplejidad por token (23,778) como ejemplo reproducible de evaluación en modelos pequeños.
- Prototipado de demos de continuación de texto: mostrar en clase la generación con temperatura 0,8, top-k 40 y top-p 0,9, incluyendo sus fallos factuales y de coherencia como material didáctico.
- Análisis de licencias y procedencia de datasets: el repositorio incluye `dataset_manifest.json` y `license_report.md` para estudiar el impacto de licencias CC-BY-SA y CDLA-Sharing en modelos derivados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (todos los idiomas) | 3,169 |
| Perplejidad de validacion (por token) | 23,778 |
| Perdida de texto en GSM8K-test held-out | 2,174 |

Nota de la model card: las ventanas son de 512 tokens y la métrica es pérdida media next-token; la perplejidad por token depende del tokenizador y no debe compararse con otros modelos. No se evaluaron benchmarks de comprensión lectora, código ni seguimiento de instrucciones.

## Requisitos de hardware

- Inferencia en FP16: el modelo ocupa aproximadamente 20 MB en pesos (10,08M parámetros × 2 bytes), por lo que cabe holgadamente en cualquier GPU consumer, incluso en iGPU o CPU.
- Entrenamiento: la model card documenta ejecución en Tesla T4; no se indican requisitos adicionales.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM; se recomienda A100/H100 solo si se desea escalar el tamaño de lote o ejecutar entrenamientos prolongados.
- Cabida en consumer GPU: sí, en RTX 4090, RTX 3060, GTX 1650 y similares, así como en CPU.
- Despliegue: arquitectura personalizada (no `transformers`); se requiere descargar el repositorio y usar `akio_model.py` con `safetensors` y `sentencepiece`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AKIO-10M | 10,08M | 512 | CC-BY-SA-4.0 | Hugging Face (arquitectura propia) | Base LM multilingüe id/en/ja, no ajustado a instrucciones |
| AKIO-30M | no disponible | no disponible | no disponible | Mencionado como hermano en la model card | Misma familia Haru |
| AKIO-60M | no disponible | no disponible | no disponible | Mencionado como hermano en la model card | Misma familia Haru |

No se dispone de datos comparativos de rendimiento con otros modelos de escala similar en la información proporcionada.

## Limitaciones y advertencias

- Con ~10M parámetros el conocimiento factual es muy débil y son frecuentes los errores, repeticiones e incoherencias.
- No está ajustado a instrucciones: continúa texto en lugar de obedecer peticiones; no hay ajuste de seguridad.
- Corpus de entrenamiento pequeño (47,1M tokens) con cobertura limitada de indonesio y japonés; puede reproducir sesgos de los datos.
- Capacidades matemáticas, de comprensión lectora y de código mínimas y sin benchmark.
- La licencia CC-BY-SA-4.0 impone atribución y share-alike; las licencias de los datasets (CC-BY-SA-3.0, GFDL, CDLA-Sharing-1.0, MIT) pueden afectar a la redistribución.
- Arquitectura personalizada sin integración con `transformers`: requiere código propio para cargar y servir el modelo.
- No debe usarse para decisiones que afecten a personas ni como asistente en producción.
- La perplejidad publicada no es comparable con la de otros modelos al depender del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-10M
- Modelo hermano AKIO-30M: https://huggingface.co/K-Ai-Official/AKIO-30M
- Modelo hermano AKIO-60M: https://huggingface.co/K-Ai-Official/AKIO-60M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio/notebook de reproducibilidad: `AKIO_10M_GPU_T4.ipynb`, `akio_model.py`, `dataset_manifest.json`, `license_report.md` y `evaluation_report.json` incluidos en el repositorio del modelo.

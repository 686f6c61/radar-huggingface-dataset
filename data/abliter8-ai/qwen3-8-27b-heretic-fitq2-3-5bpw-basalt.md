# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT

## Resumen
Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT es un paquete cuantizado publicado por abliter8-ai (región US) que deriva del checkpoint Qwen3.8-27B-Heretic-FITQ2-3.5bpw. Se distribuye en formato BASALT y agrupa tensores en una mezcla heterogénea de codificaciones (BF16, F32, F8_E4M3, Q8_0 y NVFP4_PLANES). El sufijo 3.5bpw indica la asignación de bits por peso heredada del modelo padre.

Su peso principal son los 22,6 GB del repositorio; los pesos nativos ocupan 21,039 GiB, a los que hay que añadir buffers de ejecución y caché KV. Es un artefacto orientado a despliegues con presupuesto de memoria restringido sobre GPUs compatibles con FP4 a nivel de hardware (NVFP4).

La model card únicamente documenta la estructura del contenedor y los controles de integridad; no aporta datos de rendimiento, licencia ni idiomas. Su relevancia actual es la disponibilidad de una versión reducida de un modelo de 27B, verificable criptográficamente mediante SHA256SUMS.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parámetros totales | No disponible (nombre del checkpoint: 27B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta: BF16, F32, F8_E4M3, Q8_0 y NVFP4_PLANES (3.5 bpw) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | BASALT (contenedor nativo, con checksums integrados) |

Desglose del contenedor documentado: 97 tensores BF16, 553 F32, 1 F8_E4M3, 192 NVFP4_PLANES y 216 Q8_0.

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo padre, por lo que no se puede confirmar si utiliza transformer denso, mezcla de expertos u otra familia. El nombre del checkpoint sugiere un tamaño de 27B parámetros y un ajuste de tipo "abliterated" (variante modificada por el autor, presumiblemente un modelo misaligned/uncensored, aunque no se documenta en el paquete).

Lo que sí está documentado es la composición del contenedor BASALT: una cuantización híbrida con 192 tensores en NVFP4_PLANES (formato FP4 nativo de NVIDIA Blackwell), 216 tensores en Q8_0, 97 en BF16, 553 en FP32 y un tensor en F8_E4M3. Esta mezcla indica una asignación selectiva de precisión según la sensibilidad de cada tensor, pero no se especifica la metodología de entrenamiento (datos, tokens, RLHF/DPO, etc.).

La model card advierte explícitamente que la codificación nativa puede alterar la calidad y que las métricas de perplexity y KL del checkpoint padre (Qwen3.8-27B-Heretic-FITQ2-3.5bpw) solo aplican a ese checkpoint, no a este paquete. Basalt verificó los metadatos y los checksums de secciones, pero la generación y la velocidad sobre GPU no han sido medidas por el autor.

## Capacidades
- No se documentan capacidades específicas en la información disponible.
- El modelo padre es presumiblemente un Qwen3.x de 27B con soporte de razonamiento y etiquetas think, pero no se confirma.
- No hay evidencia documentada de tool calling, agentes, visión, audio o modos de pensamiento.
- No se especifican capacidades multilingües.

## Casos de uso
- Inferencia en GPUs con presupuesto de memoria reducido: el empaquetado en NVFP4 + Q8_0 permite cargar un modelo de 27B en entornos Blackwell con menos VRAM que una versión BF16 completa, siempre que el runtime soporte BASALT.
- Verificación de integridad en distribución corporativa: el contenedor incluye SHA256SUMS por archivo y checksums por sección, factible de integrar en pipelines de artefactos internos antes de su despliegue.
- Experimentación con cuantizaciones híbridas: útil para investigadores que comparan FP4 planes con Q8_0 en capas específicas, dado el desglose granular documentado.
- Evaluación de calidad tras cuantización: el paquete permite medir perplexity y KL sobre datos propios y contrastar con el checkpoint padre, ya que el autor advierte de la posible pérdida.
- Prototipado de asistentes en servidores sin GPU de gama alta: con 21,039 GiB de pesos, encaja en nodos con VRAM moderada si existe soporte de runtime para la mezcla BF16/F32/FP8/FP4.
- Cacheado de modelos en CI/CD: la verificación SHA256SUMS permite automatizar la validación de descargas en pipelines de MLOps sin inspección manual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la generación y la velocidad sobre la GPU objetivo "remain unmeasured".

## Requisitos de hardware
- VRAM mínima por pesos: 21,039 GiB en el formato nativo, más buffers de runtime y caché KV (no cuantificado en la documentación).
- VRAM realista para inferencia: no disponible de forma oficial; considerando overhead habitual, planificar al menos 24-28 GB de VRAM libre para una ventana de contexto moderada.
- GPUs compatibles con NVFP4: se requiere hardware con soporte nativo de FP4 a nivel de tensor cores (familia NVIDIA Blackwell). Sin soporte de FP4, los tensores NVFP4_PLANES tendrían que decodificarse, con impacto en velocidad.
- GPU consumer: no confirmado. Una RTX 4090 (24 GB) podría quedarse justa para pesos + KV cache; RTX 5090 (32 GB) sería el mínimo consumer razonable.
- GPUs de datacenter: H100 no dispone de FP4 nativo (sí int8/fp8); B100/B200 o RTX Blackwell sí lo soportan para NVFP4.
- Motores de despliegue: el formato BASALT requiere un lector nativo del contenedor. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI en la información aportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT (este) | 27B (nombre) | BASALT híbrido 3.5 bpw | 21,039 GiB | No disponible | HF, abliter8-ai |
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw (padre) | 27B (nombre) | FITQ2 3.5 bpw | No disponible en la info | No disponible | HF, abliter8-ai |

No se dispone de información sobre otros modelos comparables (por ejemplo, otras cuantizaciones del mismo Qwen3.8-27B o familias 27B alternativas). No disponible.

## Limitaciones y advertencias
- La model card desconoce el impacto real de la cuantización: la codificación nativa "can change quality" y no se han medido generación ni velocidad.
- Las métricas del checkpoint padre (perplexity, KL) no son válidas para este paquete BASALT.
- Requiere compatible con NVFP4 para aprovechar el formato; sin hardware Blackwell, la mezcla de precisiones puede no ser ejecutable en la práctica.
- No se documenta licencia ni términos de uso comercial; el propietario del modelo base (Qwen/Qwen3.8) determinaría las restricciones, no disponibles.
- No se confirma el cumplimiento de la tarjeta del modelo base (abliterated) con políticas de contenido; los modelos derivados con modificaciones de este tipo pueden presentar sesgos o respuestas inadecuadas.
- No hay datos de idiomas, contexto ni capacidades; cualquier caso de uso requiere validación empírica contra el checkpoint padre.
- El paquete solo ha sido verificado en integridad (checksums); no existe evidencia de calidad de inferencia publicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT
- Modelo padre: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- No se han encontrado papers, blogs, repos, demos u otros enlaces adicionales en la información proporcionada.

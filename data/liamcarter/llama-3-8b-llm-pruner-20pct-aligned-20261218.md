# LiamCarter/Llama-3-8B-LLM-Pruner-20pct-aligned-20261218

## Resumen

Llama-3-8B-LLM-Pruner-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se le ha aplicado una poda estructurada del 20 % mediante la técnica LLM-Pruner. El modelo resultante conserva 6.424.088.576 parámetros (frente a los 8.030 millones del original), lo que reduce el peso del checkpoint a 12,8 GB en FP16. Lo publica el usuario de Hugging Face LiamCarter bajo la licencia Llama 3 y se distribuye como diccionario de estados por capas en safetensors.

El interés de este checkpoint es que permite evaluar el impacto real de una poda estructurada del 20 % sobre un modelo de referencia ampliamente conocido, manteniendo la arquitectura transformer decoder-only de Llama 3 y su tokenizador original. La poda afecta a las dimensiones de las cabezas de atención (query, key y value) y a los anchos de las capas feed-forward, por lo que no es un simple recorte de pesos: requiere reconstruir la topología por capa con los metadatos incluidos en el repositorio antes de cargar el state dict.

No hay información sobre el proceso de alineamiento posterior a la poda (el sufijo "aligned" del nombre no se detalla en la model card), ni sobre el dataset o el método de recuperación de capacidades empleado. Tampoco se han publicado resultados de benchmarks ni evaluación de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con poda estructurada por capa |
| Parámetros totales | 6.424.088.576 (reducción del 20,0015 % respecto a los 8.030 M del base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; hereda la del base (8.192 tokens según la ficha oficial de Llama 3 8B, no confirmado aquí) |
| Tipos de cuantización | no disponible (pesos en FP16; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | safetensors (state dict por capas en FP16, 291 tensores) |
| Modelo base | meta-llama/Meta-Llama-3-8B |
| Método de poda | LLM-Pruner (structured pruning) |
| Configuración nativa | native_ratio=0,29109 |
| Tamaño del repo | 12,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Llama 3 8B, un transformer decoder-only con atención de múltiples cabezas agrupada (GQA), normalización RMSNorm y activación SwiGLU en las capas feed-forward. Sobre esa arquitectura se aplica LLM-Pruner, una técnica de poda estructurada que identifica grupos de parámetros redundantes (canales de proyección de query, key, value y anchos intermedios de la FFN) y los elimina de forma consistente en todas las capas afectadas. La model card indica que la poda se realizó con un objetivo del 20 % y que se verificaron byte a byte los 291 tensores FP16 del state dict frente al modelo nativo de LLM-Pruner.

La carga no es directa: el usuario debe reconstruir las cabezas query, key y value y los anchos FFN de cada capa a partir de `meta.json`, cargar `pruned_state_dict.safetensors` en modo estricto y ejecutar `model.half().eval()`. No se documenta qué datos se usaron para el proceso de recuperación o alineamiento posterior a la poda, ni si hubo fine-tuning, destilación o calibración con un conjunto concreto. Tampoco se especifica el número de tokens de entrenamiento ni si se aplicó RLHF o DPO tras la poda.

## Capacidades

- Generación de texto autoregresiva en el estilo de Llama 3 8B, con las capacidades heredadas del modelo base (razonamiento, código, matemáticas básicas, resumen).
- Soporte de conversación multi-turno mediante plantilla de chat de Llama 3 (no confirmado explícitamente en la model card).
- Capacidad multilingüe heredada del base (no disponible el detalle de idiomas).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de visión, audio ni otras modalidades.
- No se documenta capacidad de agentes ni razonamiento multi-paso más allá de lo que permita el modelo base.

## Casos de uso

- Evaluación de técnicas de poda estructurada: este checkpoint sirve como referencia reproducible para medir la degradación de calidad de LLM-Pruner al 20 % sobre Llama 3 8B, comparando perplejidad y tareas downstream frente al modelo original.
- Investigación en compresión de modelos: permite estudiar la relación entre reducción de parámetros (20 %) y pérdida de rendimiento en tareas de razonamiento, código y matemáticas, con un checkpoint verificado byte a byte.
- Despliegue en entornos con restricciones de memoria: al reducir el peso a 12,8 GB en FP16, puede ejecutarse en GPUs con 16 GB de VRAM (por ejemplo RTX 4080/4090) con cuantización adicional, aunque no se publican variantes GGUF ni cuantizadas.
- Generación de texto en pipelines de investigación: útil como baseline en experimentos de destilación o recuperación de capacidades tras poda, comparando contra el Llama 3 8B completo.
- Estudio de la topología podada: el repositorio incluye `meta.json` con las dimensiones por capa, lo que permite analizar qué cabezas y anchos FFN fueron eliminados y su impacto en la representación.
- Reproducibilidad de experimentos: los checksums SHA256 y el `provenance.json` permiten verificar la integridad del checkpoint en estudios comparativos entre variantes de poda (20 %, 30 %, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 12,8 GB solo para pesos, más overhead de activaciones y KV cache; en torno a 14-16 GB en total para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 4080 (16 GB) para inferencia local en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 4080 con FP16; en GPUs de 12 GB requeriría cuantización a 8 bits o 4 bits (no se publican variantes cuantizadas, habría que generarlas).
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en principio con arquitecturas Llama 3, pero la topología podada requiere reconstruir las dimensiones por capa desde `meta.json`; la carga directa con `AutoModelForCausalLM` no funcionará sin ese paso previo.
- Latencia y throughput estimados: no disponibles; al tener un 20 % menos de parámetros que Llama 3 8B, se espera una reducción proporcional en coste de cómputo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3-8B-LLM-Pruner-20pct-aligned-20261218 | 6.424 M | no disponible (base: 8.192) | llama3 | Hugging Face (0 descargas) |
| meta-llama/Meta-Llama-3-8B | 8.030 M | 8.192 | llama3 | Hugging Face (oficial) |
| Llama-3-8B-Instruct | 8.030 M | 8.192 | llama3 | Hugging Face (oficial) |
| Modelos podados equivalentes (p. ej. variantes LLM-Pruner de Llama 2) | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La poda estructurada del 20 % degrada previsiblemente la calidad respecto al Llama 3 8B original; no se han publicado métricas que cuantifiquen esa pérdida.
- El sufijo "aligned" del nombre no está documentado: no se especifica qué alineamiento se aplicó ni con qué datos, por lo que no se puede asumir que el modelo sea seguro o esté alineado con instrucciones.
- La carga requiere reconstruir la topología por capa con `meta.json`; no es un checkpoint estándar de `AutoModelForCausalLM` y puede fallar en herramientas que asuman dimensiones fijas de Llama 3.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en GPUs de menos de 16 GB.
- Licencia llama3: restricciones de uso comercial según la política de Meta Llama 3; el repositorio incluye `LICENSE`, `Notice` y `USE_POLICY.md` que deben revisarse antes de uso en producción.
- Riesgo de alucinación y sesgos heredados del modelo base; no se ha evaluado el impacto de la poda en sesgos.
- Idiomas soportados no documentados; se asume el multilingüismo del base, pero sin confirmación.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-LLM-Pruner-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Metadatos del checkpoint: ./provenance.json (en el repositorio)
- Checksums: ./SHA256SUMS (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
- Política de uso aceptable: ./USE_POLICY.md (en el repositorio)
- Aviso legal: ./Notice (en el repositorio)

# liodon-ai/kitsune-qwen3-0.6b-diverse-nothink-r16-FP8

## Resumen

kitsune-qwen3-0.6b-diverse-nothink-r16-FP8 es una cuantización en FP8 dinámico del modelo denjiharumi2/kitsune-qwen3-0.6b-diverse-nothink-r16, un modelo de generación de texto de 0,6 mil millones de parámetros derivado de la familia Qwen3. La publicación corre a cargo de Liodon AI, que actúa como cuantizador y no como autor del modelo base. El resultado ocupa 0,8 GB en disco frente a los 1,2 GB del original, lo que facilita el despliegue en GPUs con aceleración FP8.

La relevancia de esta ficha radica en que muestra el flujo típico de cuantización con llm-compressor usando el esquema `FP8_DYNAMIC`, pensado para servir con vLLM, TGI o SGLang sobre hardware Ada/Hopper/Blackwell. El modelo base prescinde de modo razonamiento (nothink) y está ajustado con LoRA de rango 16, según se deduce del nombre.

No se dispone de datos sobre idiomas, contexto, benchmarks ni detalles de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 dinámico (ESQUEMA `FP8_DYNAMIC`: pesos FP8 E4M3 per-channel, activaciones FP8 per-token en inferencia) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es una adaptación de Qwen3 de 0,6 mil millones de parámetros, ajustada mediante LoRA de rango 16 según indica el identificador (`r16`) y variante sin modo de razonamiento (`nothink`). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

La cuantización se realizó con llm-compressor aplicando el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (formato E4M3) por canal de forma previa, y las activaciones se cuantizan dinámicamente por token durante la inferencia. Este esquema no requiere conjunto de calibración, por lo que los pesos cuantizados son una conversión directa de los originales sin sesgo asociado al set de calibración. La capa `lm_head` queda sin cuantizar, práctica habitual por su escaso impacto en tamaño y su mayor sensibilidad en calidad.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Funcionamiento sin modo de razonamiento: la variante `nothink` omite las etiquetas think en la generación.
- Compatible con endpoints y librerías estándar de Hugging Face (transformers, text-generation-inference, endpoints compatibles).
- Soporte de inferencia optimizada en vLLM, TGI y SGLang.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio: no disponibles en la información proporcionada.

## Casos de uso

- Chat conversacional ligero en entornos con recursos limitados: el modelo de 0,6B en FP8 ocupa 0,8 GB, por lo que puede servirse en una única GPU consumer compatible con FP8 (p. ej. RTX 40-series) con baja latencia.
- Generación de texto en APIs de bajo coste: desplegado con vLLM o TGI, permite atender cargas moderadas con una sola GPU y costes de memoria mínimos.
- Prototipado de pipelines de generación con herramientas estándar de Hugging Face: la librería transformers puede cargar el formato safetensors/compressed-tensors directamente.
- Evaluación de cuantizaciones FP8 en producción: sirve como caso de referencia para medir la degradación de calidad al aplicar `FP8_DYNAMIC` frente al modelo base no cuantizado.
- Aplicaciones embebidas o edge con GPU compatible Ada: el tamaño reducido permite integrarlo en servicios con presupuesto de VRAM muy ajustado.
- Servicio multi-modelo en una misma GPU: el bajo consumo de memoria facilita co-hospedar este modelo junto a otros en un servidor con H100, L40S o L4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~1 GB para los pesos en FP8, más el overhead de KV cache y buffers de activación (no disponible el detalle exacto).
- GPU recomendadas con soporte FP8 nativo (compute capability ≥ 8.9): RTX 40-series, L4/L40S, H100/H200, B100/B200/GB10.
- En GPUs anteriores a Ada, vLLM/TGI descomprimen a un formato superior y se pierde la ventaja de memoria y velocidad del FP8.
- Cabe holgadamente en cualquier GPU consumer con FP8 (RTX 4090, RTX 4070, etc.); en GPUs sin FP8 se ejecuta tras descompresión.
- Opciones de despliegue documentadas: vLLM, Text Generation Inference (TGI), SGLang y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitsune-qwen3-0.6b-diverse-nothink-r16-FP8 | 596 M | no disponible | FP8 dinámico | other | Hugging Face (liodon-ai) |
| denjiharumi2/kitsune-qwen3-0.6b-diverse-nothink-r16 (base) | 596 M | no disponible | no cuantizado | other | Hugging Face |
| Qwen3 0.6B original | ~0,6 B | no disponible en esta ficha | no cuantizado | no disponible en esta ficha | Hugging Face / Qwen |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia del modelo es "other", lo que exige revisar los términos completos del autor antes de cualquier uso comercial.
- Al ser una cuantización FP8 dinámica, puede existir degradación numérica de calidad frente al modelo base, no cuantificada en los datos disponibles.
- Requiere GPU con compute capability ≥ 8.9 para aprovechar FP8; en hardware anterior se ejecuta tras descompresión y pierde las ventajas.
- No hay información sobre sesgos, idiomas soportados, contexto máximo ni riesgos de alucinación específicos del modelo base.
- El modelo base está ajustado con LoRA de rango 16 y sin modo razonamiento, lo que limita tareas que requieran cadenas de razonamiento largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de adopción ni validación comunitaria.
- No se incluye en la información un dataset de evaluación ni resultados que permitan estimar riesgos de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-diverse-nothink-r16-FP8
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-diverse-nothink-r16
- Perfil del cuantizador: https://huggingface.co/liodon-ai
- Repositorio de llm-compressor: https://github.com/vllm-project/llm-compressor

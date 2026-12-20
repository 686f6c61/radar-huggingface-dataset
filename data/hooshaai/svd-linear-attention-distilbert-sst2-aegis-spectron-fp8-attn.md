# Hooshaai/svd-linear-attention-distilbert-sst2-aegis-spectron-fp8-attn

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-sst2-aegis-spectron-fp8-attn` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, afinado sobre el conjunto de datos SST-2 (análisis de sentimiento binario) y posteriormente comprimido mediante una combinación de descomposición en valores singulares (SVD), atención lineal y un módulo denominado `aegis_spectron_fp8_attn`. Lo publica el usuario Hooshaai en Hugging Face bajo licencia MIT, con un tamaño de repositorio de aproximadamente 0,1 GB.

El interés del modelo no reside en su capacidad general, sino en su perfil de eficiencia: reduce el número de parámetros de 66.955.010 a 59.315.036 (una tasa de compresión de 1,1288x, equivalente a un 11,41 % menos de parámetros) manteniendo una precisión del 88,30 % y un F1 de 0,8872 en SST-2, con un pico de VRAM de 484,53 MB y un throughput declarado de 66.732,14 tokens por segundo. Es, por tanto, una pieza de investigación sobre compresión de modelos transformer pequeña orientada a despliegues con recursos muy limitados.

La relevancia actual es acotada pero clara: sirve como referencia reproducible de una tubería de compresión (SVD de rango 256 sobre capas de atención, con recuperación mediante LoRA de rango 32 y ajuste de la cabeza de clasificación) aplicada a un modelo BERT destilado, un patrón cada vez más habitual para llevar clasificadores a entornos de borde o a servicios con requisitos estrictos de latencia y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con atención lineal y capas factorizadas mediante SVD |
| Parametros totales | 59.315.036 (comprimidos); 66.955.010 en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la configuración de evaluación usa `seq_len` de 128 |
| Tipos de cuantizacion | El nombre indica FP8 en el módulo de atención; no se detallan otros formatos |
| Idiomas soportados | No disponible (el modelo base es `distilbert-base-uncased`, orientado a inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch / `transformers` (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parámetros, y aplica sobre él una tubería de compresión que factoriza 6 capas (todas las de atención, según el campo `Factorized Layers: 6`) con SVD de rango 256 y un módulo de atención lineal denominado `aegis_spectron_fp8_attn`. La configuración de evaluación indica `model_family: bert`, `rank: 256`, `asvd_dynamic_rank: true` con umbral de energía 0,95 y umbral de error 0,2, y `aasvd_target_attention_only: true`, lo que confirma que la compresión se restringe a las proyecciones de atención. No hay capas de reserva (`Fallback Layers: 0`), es decir, todas las capas objetivo se factorizaron correctamente.

El ajuste posterior se realizó sobre SST-2 con `finetune_mode: head` y 200 pasos de fine-tuning, más 50 pasos de recuperación (`recovery_steps: 50`), usando AdamW con learning rate 2e-4, weight decay 0,01, batch size 16 y precisión fp16. Se configuró LoRA con rango 16 y alpha 32 sobre `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, aunque el modo de ajuste es solo de cabeza, por lo que el alcance efectivo de LoRA en este checkpoint no queda claro en la documentación. No se aplicó destilación KL (`kl_distill: false`) ni checkpointing de gradientes. El error medio de reconstrucción se registra como `None`, lo que impide evaluar la fidelidad de la factorización.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre secuencias en inglés, con salida de etiqueta y puntuación de confianza.
- Extracción de representaciones contextuales mediante el encoder DistilBERT subyacente, aprovechable para tareas descendentes con fine-tuning adicional.
- Inferencia de baja latencia y bajo consumo de memoria gracias a la compresión SVD y al módulo de atención en FP8.
- Compatible con `transformers` y con Text Embeddings Inference (`text-embeddings-inference` en las etiquetas), lo que facilita su despliegue como endpoint.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe: no disponible; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Análisis de sentimiento en tiempo real sobre reseñas de producto o comentarios de usuarios: el modelo clasifica polaridad binaria con 88,30 % de precisión y un throughput declarado de 66.732 tokens/s, adecuado para procesar flujos continuos de texto corto en un servicio HTTP.
- Filtrado previo en pipelines de moderación de contenido: al ocupar menos de 500 MB de VRAM en inferencia, puede desplegarse como primera etapa de cribado que descarta o marca mensajes negativos antes de pasar a modelos más costosos.
- Clasificación en dispositivos de borde o entornos sin GPU dedicada: la reducción del 11,41 % de parámetros y el uso de FP8 permiten ejecutarlo en CPU o en GPU consumer de gama baja con latencias muy contenidas.
- Servicio de inferencia con Text Embeddings Inference: las etiquetas `text-embeddings-inference` y `endpoints_compatible` indican que puede exponerse directamente como endpoint compatible con el ecosistema de Hugging Face, simplificando la integración en arquitecturas de microservicios.
- Investigación sobre compresión de modelos: el checkpoint sirve como caso reproducible para comparar técnicas de factorización SVD, atención lineal y cuantización FP8 frente al DistilBERT original en una tarea estándar como SST-2.
- Clasificación de titulares o tuits en estudios de opinión a gran escala: el bajo coste por inferencia permite procesar corpus de millones de documentos en lotes con recursos modestos.
- Componente auxiliar en sistemas de enrutamiento de consultas: puede etiquetar la polaridad de una consulta entrante para decidir si se deriva a un agente humano o a un flujo automatizado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 88,30 % |
| F1 | 0,8872 |
| Precision | 0,8837 |
| Recall | 0,8827 |
| Validation Loss | 0,3401 |
| Estado de verificación | PASS |
| Fecha de evaluación | 2026-09-23 |
| Parametros originales | 66.955.010 |
| Parametros comprimidos | 59.315.036 |
| Tasa de compresión | 1,1288x (11,41 %) |
| Reducción de FLOPs | 0,0 % |
| Pico de VRAM | 484,53 MB |
| Throughput de inferencia | 66.732,14 tokens/s |

No se han publicado resultados comparativos frente a otros modelos en la información disponible; los datos anteriores corresponden únicamente a la evaluación del propio checkpoint sobre SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 484,53 MB en el pico registrado durante la evaluación, con precisión fp16 y el módulo de atención en FP8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para su tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (librería declarada), Text Embeddings Inference (etiqueta `text-embeddings-inference`), y endpoints compatibles con Hugging Face (`endpoints_compatible`). No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: 66.732,14 tokens/s según la evaluación del autor; la latencia por petición no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-aegis-spectron-fp8-attn | 59,3 M (comprimido) | No disponible (seq_len 128 en evaluación) | 88,30 % | MIT | Hugging Face |
| distilbert/distilbert-base-uncased (base) | 66,9 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| Modelos BERT-base afinados en SST-2 | ~110 M | 512 tokens | No disponible en la información | Apache 2.0 (BERT) | Hugging Face |

La comparativa se limita al modelo base y a la familia BERT porque la información proporcionada no incluye resultados de benchmarks de alternativas concretas. El checkpoint comprimido mantiene una precisión de 88,30 % en SST-2 con un 11,41 % menos de parámetros que su base, si bien no se dispone de la métrica del DistilBERT original afinado en SST-2 para cuantificar la pérdida exacta por compresión.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de `distilbert-base-uncased` y de SST-2 (reseñas de películas en inglés), por lo que su comportamiento fuera de ese dominio no está garantizado.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio; la precisión del 88,30 % implica un 11,70 % de error.
- Limitaciones de contexto e idioma: no se documenta la longitud máxima de contexto soportada tras la compresión; la evaluación se hizo con `seq_len` de 128, y el modelo está orientado a inglés.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribución; no obstante, el modelo base DistilBERT se distribuye bajo Apache 2.0, por lo que conviene verificar el cumplimiento de ambas.
- Caveats para producción: el campo `Avg Reconstruction Error` es `None`, lo que impide auditar la fidelidad de la factorización SVD; la reducción de FLOPs es del 0,0 %, de modo que la ganancia de eficiencia proviene de la reducción de parámetros y del uso de FP8, no de un menor coste computacional por token; el número de descargas (3) y likes (0) indica que es un checkpoint de investigación sin validación comunitaria; el nombre del módulo (`aegis_spectron_fp8_attn`) sugiere una implementación personalizada que puede no ser compatible con versiones estándar de `transformers` sin código adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-aegis-spectron-fp8-attn
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Conjunto de datos SST-2: https://huggingface.co/datasets/glue (configuración `sst2` del benchmark GLUE)
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference

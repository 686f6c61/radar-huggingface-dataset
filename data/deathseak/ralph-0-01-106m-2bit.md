# DeathSeak/Ralph-0.01-106M-2bit

## Resumen

Ralph-0.01-106M (2-Bit Native) es un modelo de lenguaje causal de 106,4 millones de parametros desarrollado por DeathSeak (Debmalya Pyne) y entrenado desde cero con un presupuesto de computo de solo 1.500 millones de tokens en Google Cloud TPU v6e-4 con JAX. Su particularidad es que las capas lineales no de embedding se entrenaron nativamente a 2,00 bits por peso, en lugar de cuantizarse a posteriori, y aun asi iguala el rendimiento de un control entrenado en BF16 de 16 bits en la suite zero-shot de 7 tareas de EleutherAI lm-eval (43,27 % frente a 43,00 % de media).

La relevancia del modelo es metodologica: demuestra que el entrenamiento de precision ultra baja desde el inicio (native low-bit training) puede ser competitivo con el entrenamiento estandar en un regimen de datos muy limitado (1.500 millones de tokens) y con hardware especializado. Los pesos se exportan en FP16 dequantizado (212,8 MB en `model.safetensors`) junto a un wrapper minimo de PyTorch para `transformers`, lo que facilita su evaluacion y reproduccion.

Es un modelo pequeno, monoidioma (ingles), con 2.048 tokens de contexto y licencia AGPL-3.0, orientado a investigacion en cuantizacion y eficiencia de entrenamiento, no a despliegues de produccion generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (RalphForCausalLM) con GQA 12Q/4KV, SWA-RoPE/Global-NoPE 3:1, SubLN-ReGLU², AttnRes y convs causales depthwise |
| Parametros totales | 106.390.320 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | 2,00 bits/peso nativo en capas lineales no de embedding; pesos exportados en FP16 dequantizado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors`, FP16, 212,8 MB); requiere `trust_remote_code=True` |
| Capas / Hidden / FFN | L=12 (3x4 macro-bloques) / H=768 / I=1536 |
| Vocabulario | 49.152 tokens |
| Hardware de entrenamiento | Google Cloud TPU v6e-4 (JAX puro) |
| Evaluacion | EleutherAI lm-evaluation-harness (zero-shot, max-batch-size 256) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de 12 capas organizadas en 3 macro-bloques de 4 capas, con dimension oculta de 768 y FFN de 1536. Introduce varias innovaciones de diseno: atencion con Grouped Query Attention (12 cabezas de consulta y 4 de clave/valor, head_dim=64), alternancia 3:1 entre atencion con ventana deslizante y RoPE (W=512) y atencion global sin posicionamiento (Global-NoPE); atencion con output gating (OGA); QK-RMSNorm; SubLN; residuales de bloque AttnRes y SkipV1 de valores; convoluciones causales depthwise de 4 taps (Canon-ABC); y FFN con SubLN-ReGLU² (`ffn_type="reglu2"`).

El entrenamiento se realizo nativamente a 2,00 bits por peso en las proyecciones lineales no de embedding, usando 1.500 millones de tokens con licencia abierta y secuencias de 1.024 tokens (batch global 256, 5.723 pasos). No se informa de fases de RLHF, DPO o ajuste fino posterior en la model card. El autor compara el modelo con un control identico entrenado en BF16 bajo el mismo presupuesto de tokens, obteniendo resultados practicamente equivalentes en la suite zero-shot de lm-eval.

## Capacidades

- Generacion de texto autoregresiva con modelado de lenguaje causal (window de 2.048 tokens).
- Razonamiento y sentido comun basicos: evaluado en tareas zero-shot de eleccion multiple (PIQA, ARC-E, ARC-C, HellaSwag, WinoGrande, OBQA, BoolQ).
- Inferencia en ingles exclusivamente.
- Ejecucion ligera via `transformers` con `trust_remote_code=True` y interfaz `AutoModelForCausalLM`.
- Soporte de generacion con sampling configurable (temperatura, max_new_tokens) segun el ejemplo de la model card.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en cuantizacion y entrenamiento low-bit: el modelo sirve como referencia reproducible de entrenamiento nativo a 2 bits con comparacion directa frente a un control BF16, util para validar tecnicas de cuantizacion en laboratorios con recursos limitados.
- Benchmarking de frameworks: al exportarse en FP16 con wrapper PyTorch y requerir `trust_remote_code=True`, permite probar integracion con distintos entornos (PyTorch CPU/GPU, conversiones a otros formatos) en tareas de evaluacion comparativa.
- Educacion y demos de modelos de lenguaje: su tamano reducido (212,8 MB) y el script de ejemplo de 15 lineas permiten ejecutarlo en portatiles y Colab para ilustrar el funcionamiento de un transformer causal o la generacion de texto con `transformers`.
- Estudio de tecnicas de atencion: la combinacion de SWA-RoPE, Global-NoPE, OGA, QK-RMSNorm y convoluciones depthwise lo convierte en un sujeto de analisis para investigar el efecto de estas componentes en modelos pequenos.
- Pruebas de pipelines de inferencia con contexto corto: generacion de continuaciones o textos breves en ingles para validar scripts de carga, tokenizacion y decodificacion sin consumir recursos significativos.
- Experimento de scaling laws: dado su presupuesto de entrenamiento documentado (1.500M tokens, 5.723 pasos), permite comparar curvas de aprendizaje y recipes de datos en estudios sobre eficiencia de preentrenamiento.

## Benchmarks y rendimiento

Evaluacion zero-shot con `lm-evaluation-harness` (budget de 1.500M tokens, seq_len=1024, batch global 256, 5.723 pasos):

| Modelo | bpw | PIQA | ARC-E | ARC-C | HellaSwag | WinoGrande | OBQA | BoolQ | 6 tareas (excl. BoolQ) | Media 7 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ralph-0.01-106M (2-bit nativo) | 2,00 | 60,12 | 44,57 | 25,09 | 29,50 | 52,25 | 30,80 | 60,55 | 40,39 % | 43,27 % |
| Ralph-0.01-106M (control BF16) | 16,00 | 61,26 | 44,87 | 25,60 | 30,40 | 49,57 | 30,60 | 58,69 | 40,38 % | 43,00 % |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 250-400 MB en FP16 (pesos de 212,8 MB mas activaciones y KV cache para contexto de 2.048), segun la implementacion.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) y tambien se ejecuta en CPU; no se publican requisitos especificos de A100 o H100.
- Cabe en GPU consumer: si, sin restricciones practicas; tambien en entornos sin GPU por su tamano.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (camino documentado por el autor, con `torch.float16` y `device_map="auto"`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; al no publicarse formato GGUF, el despliegue en llama.cpp requeriria conversion previa y adaptar el codigo custom.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Comparativa con modelos de tamano y proposito cercanos; los datos de Ralph provienen de su model card y los del resto son valores tipicos de sus model cards publicas (no incluidos en la informacion proporcionada para esta ficha, por lo que se trata como no disponible).

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ralph-0.01-106M (2-bit nativo) | 106,4M | 2.048 | AGPL-3.0 | Entrenamiento nativo a 2 bits en TPU |
| GPT-2 small | 124M | 1.024 | MIT | Transformer clasico BF16 |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | Modelo pequeno multilingue |
| Llama-3.2-1B | 1.240M | 131.072 | Llama 3.2 Community | Modelo pequeno de produccion |

No hay datos de benchmarks comparativos publicados para los modelos alternativos en la informacion disponible; la unica comparacion directa documentada es la del control BF16 del propio autor.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluidas sobre uso en red (SaaS); puede no ser apta para productos comerciales cerrados.
- Entrenado con solo 1.500 millones de tokens: conocimiento del mundo muy limitado, alto riesgo de alucinacion y de mala generalizacion fuera de dominio.
- Monoidioma (ingles): no soporta castellano u otros idiomas de forma fiable.
- Contexto de 2.048 tokens: no apto para tareas de contexto largo, RAG extenso ni conversaciones multi-turno largas.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del autor; revisar el codigo antes de desplegar.
- Pesos exportados en FP16 dequantizado: el ahorro de memoria y la eficiencia del formato 2-bit no estan disponibles directamente en inferencia sin herramientas de cuantizacion adicionales.
- Innovaciones arquitectonicas no estandar (AttnRes, Canon-ABC, OGA) sin amplia validacion externa; el soporte en ecosistemas (vLLM, llama.cpp, TGI) no esta garantizado.
- Repo con 123 descargas y 1 like: sin comunidad de usuarios ni mantenimiento a largo plazo demostrados.
- Los resultados de benchmarks son zero-shot sobre 7 tareas con modelos de ~100M: no extrapolables a tareas generativas abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/DeathSeak/Ralph-0.01-106M-2bit
- Licencia AGPL-3.0 del repositorio: https://huggingface.co/DeathSeak/Ralph-0.01-106M-2bit/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.

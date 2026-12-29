# Ghostgim/GhostLM-base-2b

## Resumen
GhostLM-base-2b es un modelo de lenguaje de tipo decoder-only, entrenado desde cero en PyTorch por Ghostgim, con un enfoque tematico en ciberseguridad y conocimiento general. A pesar de la nomenclatura "2b" de su identificador, el modelo cuenta con 348,8 millones de parametros entrenables (397,5 millones segun los metadatos del Hub), lo que lo situa en la categoria de modelos pequeños.

Se trata de un modelo base preentrenado exclusivamente con objetivo de prediccion de siguiente token, sin ajuste por instrucciones, sin entrenamiento conversacional y sin alineamiento. Su relevancia radica en que documenta de forma transparente un entrenamiento completo desde cero en una unica GPU Tesla T4 gratuita, con decisiones arquitectonicas modernas (GQA, RoPE, SwiGLU, RMSNorm y QK-norm) y una ventana de contexto de 1024 tokens.

Su valor practico es fundamentalmente de investigacion y experimentacion: sirve como base para fine-tuning posterior y como referencia reproducible de entrenamiento de bajo presupuesto en un dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (no MoE) |
| Parametros totales | 348,8 M entrenables (embedding atado contado una vez); 397.520.130 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), codigo PyTorch |
| Capas | 30 |
| Dimension del modelo | 960 |
| Cabezas de atencion | 15 query / 5 key-value (GQA) |
| Dimension feed-forward | 3936 (SwiGLU) |
| Vocabulario | 50.264 (50257 BPE GPT-2 + 7 tokens especiales) |
| Codificacion posicional | RoPE (base 10000) |
| Normalizacion | RMSNorm + QK-norm por cabeza |
| Otros | puerta sigmoide de atencion por cabeza, residual de valor en primera capa, mascara de atencion intra-documento |
| Precisión de pesos | float32 |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal con 30 capas, dimension 960 y atencion grouped-query (15 cabezas de consulta y 5 de clave-valor), con codificacion posicional RoPE de base 10000. Incorpora SwiGLU en la capa feed-forward (dimension 3936), RMSNorm y QK-norm sobre consultas y claves por cabeza, una puerta sigmoide de atencion por cabeza, un residual de valor en la primera capa y mascara de atencion intra-documento. El vocabulario se basa en BPE tipo GPT-2 mediante tiktoken (50257 tokens) al que se anaden siete tokens especiales.

El entrenamiento se realizo con objetivo de modelado de lenguaje causal, 30000 pasos con un lote efectivo de 262.144 tokens (lote 4, acumulacion de gradientes 64, contexto 1024), lo que supone aproximadamente 7.900 millones de tokens procesados sobre un corpus curricular de unos 2000 millones de tokens (web general, web diversa, matematicas y texto de conocimiento). El optimizador fue normuon (Muon con normalizacion por neurona en matrices ocultas y AdamW en embeddings, normas y sesgos), con tasa de aprendizaje 3e-4, weight decay 0.1 y recorte de gradiente 1.0. El plan fue warmup-stable-decay (2000 pasos de warmup y decaimiento lineal final del 20 % hasta 1e-5), en precision float16 con gradient scaler y gradient checkpointing, sobre una unica GPU Tesla T4. La perdida de validacion final fue de 3,8658 (perplejidad aproximada de 47,7).

## Capacidades
- Generacion de texto autoregresiva con objetivo causal (completado, continuacion y prediccion de siguiente token).
- Base util para fine-tuning supervisado en tareas especificas, incluido el dominio de ciberseguridad.
- Procesamiento de contexto hasta 1024 tokens.
- Capacidad multilingue: solo ingles.
- No soporta tool calling ni function calling (modelo base sin ajuste).
- No dispone de modo pensamiento ni de capacidades de vision o audio.
- No esta entrenado para seguimiento de instrucciones ni para conversacion multi-turno.

## Casos de uso
- Investigacion sobre entrenamiento desde cero: el modelo permite reproducir y experimentar con arquitecturas modernas (GQA, RoPE, SwiGLU, QK-norm) en un presupuesto muy reducido, usando el codigo publico de `ghostlm`.
- Base para fine-tuning en ciberseguridad: puede ajustarse con datos de divulgacion sobre vulnerabilidades para ayudar a redactar notas tecnicas o inventarios de CVE, dado su enfoque tematico.
- Experimentos de analisis de atencion y escalado: su tamano (348,8 M) facilita estudiar el efecto de la mascara intra-documento y de la puerta sigmoide de atencion en un entorno de una sola GPU.
- Generacion de texto en entornos de recursos muy limitados: el modelo puede ejecutarse en hardware modesto para tareas de completado offline y pruebas unitarias.
- Evaluacion comparativa de optimizadores: su uso de normuon (Muon con normalizacion por neurona) lo hace adecuado para estudios de entrenamiento sin depender de una gran infraestructura.
- Docencia y formacion: como ejemplo practico de ciclo completo de entrenamiento de un LLM en una T4 con curriculum y plan de learning rate.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente una perdida de validacion final de 3,8658 (perplejidad aproximada de 47,7); no se han publicado metricas de MMLU, HumanEval, GSM8K ni similares. La model card indica que se actualizara cuando se ejecuten esos benchmarks.

## Requisitos de hardware
- VRAM estimada en float32: alrededor de 1,6 GB para pesos y del orden de 2 a 3 GB considerando estado de activaciones segun implementacion.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,8 GB; en cuantizacion de 4 bits, aproximadamente 0,4 GB (no hay artefactos GGUF publicados, requeriria conversion propia).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, por ejemplo Tesla T4 (utilizada en el entrenamiento), RTX 3060, RTX 4090 o A100.
- Si cabe en consumer GPU: si, en cualquier GPU consumer con 4 GB o mas de VRAM, incluida una RTX 3050 o una Radeon equivalente.
- Opciones de despliegue: inferencia mediante el paquete `ghostlm` con PyTorch; no es compatible directamente con `transformers` AutoModel al ser una arquitectura personalizada. No se indica soporte nativo en vLLM, llama.cpp o Ollama, y para usarlos habria que exportar el modelo a esos formatos.
- Latencia y throughput estimados: no disponible. El autor menciona `use_flash_attention=True` para coincidir con la ruta de entrenamiento cuando haya una compilacion de FlashAttention disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmark | Disponibilidad |
|---|---|---|---|---|---|---|
| GhostLM-base-2b | 348,8 M | 1024 | Ingles | Apache-2.0 | no disponible | safetensors + codigo PyTorch |
| GPT-2 medium (por tamano) | 355 M | 1024 | Ingles | MIT/OpenAI | no comparable con datos de la ficha | `transformers`, amplia popularidad |
| Pythia-410M (por tamano) | 410 M | 2048 | Ingles | Apache-2.0 | no disponible en esta ficha | `transformers` |
| La ficha no incluye modelos comparables de dominio ciberseguridad | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un modelo base sin alineamiento ni ajuste por instrucciones, no apto como asistente conversacional sin fine-tuning previo.
- Solo ingles y contexto de 1024 tokens: inadecuado para tareas que requieran contexto largo o multilingue.
- La ventana de contexto reducida limita tareas de recuperacion y razonamiento sobre documentos extensos.
- Entrenado sobre un corpus modesto (unos 2000 millones de tokens y 7.900 millones vistos), con el consiguiente riesgo de inexactitud factica y alucinaciones.
- Puede generar texto sesgado, incorrecto o inseguro; el autor desaconseja explicitamente su uso en produccion.
- No debe emplearse como fuente de asesoramiento en seguridad sin revision de expertos.
- Riesgo de fuga de datos o memorizacion por sobreentrenamiento en un corpus pequeno, ya que el run recorre el corpus varias veces bajo ponderacion curricular.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion, aunque el autor recomienda limitarlo a investigacion y experimentacion.
- Al ser una arquitectura personalizada, la integracion con herramientas estandar como `transformers`, `vLLM` o `llama.cpp` requiere portar el codigo o convertir los pesos, lo que anade coste de ingenieria.

## Enlaces
- Hugging Face: https://huggingface.co/Ghostgim/GhostLM-base-2b
- Codigo del modelo y del entrenamiento: https://github.com/joemunene-by/GhostLM

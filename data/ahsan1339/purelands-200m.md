# ahsan1339/PureLands-200M

## Resumen

PureLands-200M es un modelo de lenguaje base de 201 millones de parámetros desarrollado por ahsan1339 y entrenado desde cero sobre 2.270 millones de tokens del corpus FineWeb-Edu. Se trata de un transformer decoder-only de estilo Llama con 16 capas, anchura 896 y ventana de contexto de 1.024 tokens, entrenado con un presupuesto de aproximadamente 10 dólares de tiempo de GPU en una única NVIDIA H200 durante unas 2,1 horas. El objetivo declarado es demostrar que un modelo pequeño, entrenado con un presupuesto mínimo y un optimizador Muon, puede superar a GPT-2 small en HellaSwag con menos de una cuarta parte de los tokens de entrenamiento.

El modelo es relevante para la comunidad por su carácter didáctico y reproducible: el autor publica el código de entrenamiento, la receta de optimización y las decisiones de diseño (Muon para matrices de pesos, AdamW para embeddings y normas, QK-norm, logit soft-cap). No es un modelo de producción ni un asistente: es un modelo base que continúa texto y no sigue instrucciones. Para uso conversacional existe una variante separada, PureLands-200M-Chat.

La arquitectura es un transformer decoder-only con RoPE, SwiGLU, RMSNorm pre-norm, QK-norm y embeddings atados. La licencia es Apache-2.0 para pesos y código, y los datos de entrenamiento (FineWeb-Edu) están bajo ODC-BY. El modelo solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (16 capas, anchura 896, 14 cabezas de atención de tamaño 64, SwiGLU con hidden 2.432, RMSNorm pre-norm, QK-norm, RoPE base 10.000, embeddings atados, logit soft-cap 30, sin biases) |
| Parámetros totales | 201.079.680 (201M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (el repo solo contiene safetensors en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos y código); datos de entrenamiento FineWeb-Edu bajo ODC-BY |
| Formato de pesos | safetensors (con código remoto `modeling_purelands.py`; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de un transformer decoder-only de estilo Llama. Consta de 16 capas con anchura 896, 14 cabezas de atención de tamaño 64, MLP SwiGLU con hidden size 2.432, normalización RMSNorm en configuración pre-norm y QK-norm aplicada a queries y keys. Usa RoPE con base 10.000 para posiciones, embeddings de entrada y salida atados, un logit soft-cap de 30 y ningún término de bias. El vocabulario es GPT-2 BPE (50.257 tokens, ampliado a 50.304) y el contexto máximo es de 1.024 tokens.

El entrenamiento se realizó sobre 2.270 millones de tokens de FineWeb-Edu `sample-10BT`, eliminando los documentos de validación (10M tokens) por hash. Se usaron dos optimizadores: Muon (learning rate 0,01, momentum Nesterov 0,95) para todas las matrices de pesos y AdamW (learning rate 6e-3, betas 0,9/0,95) para embeddings y normas, con las tasas elegidas mediante un barrido sobre un modelo proxy de 73M de parámetros. El schedule fue warmup-stable-decay: 100 pasos de warmup y caída lineal a cero en el último 20% de los pasos. El batch fue de 524.288 tokens por paso durante 4.324 pasos, con una única NVIDIA H200 en bf16 y `torch.compile`, alcanzando unos 298.000 tokens por segundo (42% del pico de cómputo de la GPU) en aproximadamente 2,1 horas. La pérdida de validación final fue 3,002.

## Capacidades

- Generación de texto en inglés: continúa texto de estilo educativo y prosa fluida, propio del corpus FineWeb-Edu.
- Modelo base sin instrucciones: no sigue órdenes ni mantiene formatos conversacionales; requiere un prompt de continuación.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Capacidad multilingüe limitada al inglés; no se ha entrenado en otros idiomas.
- No tiene visión, audio ni modo de razonamiento extendido (thinking).
- Formato de prompt: los prompts deben comenzar con el token `<|endoftext|>`, que el modelo vio antes de cada documento de entrenamiento.

## Casos de uso

- Investigación y docencia sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el efecto de Muon frente a AdamW, el uso de QK-norm y el logit soft-cap en modelos pequeños, con una receta completa y un coste de ~10 dólares por ejecución.
- Generación de texto educativo de relleno: puede producir párrafos con estilo de artículo divulgativo para prototipos de interfaz o pruebas de carga, siempre que no se dependa de la veracidad del contenido.
- Baseline para comparativas de modelos pequeños: útil como referencia de 201M parámetros en experimentos de escalado, ablaciones de optimizador o evaluación de técnicas de decodificación.
- Pruebas de pipelines de inferencia con `transformers`: el modelo permite validar integraciones de `AutoModelForCausalLM`, `trust_remote_code` y decodificación autoregresiva en entornos de desarrollo sin coste de GPU significativo.
- Fine-tuning ligero para tareas de dominio: al ser un modelo base pequeño con licencia Apache-2.0, puede servir de punto de partida para ajuste supervisado en tareas de generación de texto acotadas (clasificación de texto vía generación, resumen de frases cortas) en hardware de consumo.
- Experimentos de cuantización y eficiencia: su tamaño (201M, ~0,8 GB en bf16) permite probar técnicas de cuantización, decodificación especulativa o destilación en una sola GPU consumer.
- Generación de texto en entornos con restricciones de memoria: cabe en GPUs de gama baja y en CPU, lo que permite desplegarlo en prototipos locales o entornos embebidos donde no se dispone de hardware de datacenter.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Parámetros | Tokens de entrenamiento | HellaSwag acc | HellaSwag acc_norm |
|---|---|---|---|---|
| PureLands-200M | 201M | 2,27B | 29,70 | 32,05 |
| GPT-2 small | 124M | ~10B | 28,56 | 29,75 |

Ambos modelos se evaluaron con el mismo código sobre el conjunto completo de validación de HellaSwag (10.042 ejemplos). No se han publicado otros resultados de benchmarks (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en bf16 (tamaño del repo), alrededor de 0,4 GB en fp16 y menos de 0,3 GB en cuantización de 8 bits; el loader actual no incluye KV cache, por lo que la memoria crece con la longitud generada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes. En datacenter, una A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para generación de baja latencia.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial). No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. No hay soporte documentado para vLLM ni TGI, y el loader carece de KV cache y de batches con padding.
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se alcanzaron ~298.000 tokens por segundo en una H200 con bf16 y `torch.compile`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag acc_norm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PureLands-200M | 201M | 1.024 | 32,05 | Apache-2.0 | Hugging Face, código en GitHub |
| GPT-2 small | 124M | 1.024 | 29,75 | MIT | Hugging Face, ampliamente soportado |
| SmolLM-135M | 135M | 2.048 | No disponible en la información | Apache-2.0 | Hugging Face |
| Pythia-160M | 160M | 2.048 | No disponible en la información | Apache-2.0 | Hugging Face |

La comparación directa con GPT-2 small es la única con datos en la información proporcionada. Frente a alternativas como SmolLM-135M o Pythia-160M no se dispone de resultados comparables en esta ficha; se citan por categoría y tamaño, no por rendimiento verificado.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue órdenes ni mantiene diálogos; para uso conversacional debe usarse la variante PureLands-200M-Chat.
- Alucinación factual: el autor advierte que, aunque escribe prosa fluida, con frecuencia afirma hechos falsos; no debe usarse como fuente de información.
- Repeticiones: puede entrar en bucles de repetición durante la generación.
- Sin tuning de seguridad: no se ha aplicado RLHF, DPO ni filtros de seguridad, por lo que puede producir texto sesgado o inapropiado.
- Contexto limitado a 1.024 tokens y solo inglés; no soporta otros idiomas ni tareas multilingües.
- Loader con limitaciones técnicas: sin KV cache (recomputa el contexto en cada paso), sin batches con padding y con código remoto que requiere `trust_remote_code=True`.
- Licencia Apache-2.0 permite uso comercial de pesos y código, pero los datos de entrenamiento (FineWeb-Edu) están bajo ODC-BY, con obligación de atribución sobre el corpus.
- Sin versiones cuantizadas publicadas: el despliegue en llama.cpp, Ollama o vLLM requeriría conversión manual y verificación del código de arquitectura personalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahsan1339/PureLands-200M
- Variante chat: https://huggingface.co/ahsan1339/PureLands-200M-Chat
- Código y write-up: https://github.com/ahsantauqeer/purelands
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag

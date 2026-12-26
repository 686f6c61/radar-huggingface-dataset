# mangaba-ai/Mangaba-Base-91M

## Resumen

Mangaba-Base-91M es un modelo de lenguaje de 91.250.176 parámetros entrenado desde cero (pesos iniciales aleatorios y tokenizador propio) por Mangaba AI, una iniciativa brasileña de IA soberana. Está especializado en portugués de Brasil y resuelve el problema de disponer de un modelo base pequeño, ligero y de código abierto para la investigación y el desarrollo de modelos preentrenados en este idioma, sin depender de pesos de terceros.

Su arquitectura es un decoder transformer estándar al estilo de Qwen3 y Llama, con 14 capas, dimensión oculta de 768, FFN SwiGLU de 2.048, atención con 12 cabezas de query y 4 de key/value (GQA) con QK-norm, RoPE y RMSNorm. La ventana de contexto es de 512 tokens y el vocabulario BPE byte-level es de solo 4.096 tokens. Se entrenó con 2.520 millones de tokens de GigaVerbo-v2 y GigaVerbo-v2-synth en una única NVIDIA L40S en 4 horas y 52 minutos.

Su relevancia actual reside en que sirve como referencia reproducible de preentrenamiento desde cero en portugués (código de entrenamiento incluido), como modelo profesor para la destilación de modelos más pequeños de la misma familia y como banco de pruebas de bajo coste para técnicas de entrenamiento como el optimizador Muon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (estilo Qwen3/Llama), implementado con Qwen3ForCausalLM |
| Parametros totales | 91.250.176 (3.145.728 de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 y Q8_0 (archivos GGUF); el modelo en bf16/fp32 según el checkpoint safetensors |
| Idiomas soportados | pt (portugués, con foco en portugués de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Capas | 14 |
| Dimension oculta | 768 |
| FFN (SwiGLU) | 2.048 |
| Atencion | 12 cabezas de query, 4 de key/value (GQA), head_dim 64, QK-norm |
| Posicion | RoPE (theta = 10.000) |
| Normalizacion | RMSNorm pre-capa |
| Embeddings | compartidos entre entrada y salida |
| Vocabulario | 4.096 tokens (BPE byte-level entrenado desde cero) |
| Tokens de entrenamiento | 2,52 mil millones |
| Repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseño de decoder estándar actual, el mismo que emplean Qwen3 y Llama, y se carga con la clase `Qwen3ForCausalLM` de Transformers. Según la model card, esto es solo la implementación del diseño: no se usó ningún peso de Qwen, por lo que el `config.json` muestra `model_type: qwen3`. Sobre 14 capas con dimensión oculta de 768 y FFN SwiGLU de 2.048, la atención usa GQA (12 cabezas de query y 4 de key/value, head_dim 64) con QK-norm, RoPE con theta de 10.000 y RMSNorm pre-capa. Los embeddings están atados entre entrada y salida y el tokenizador es un BPE byte-level de 4.096 tokens entrenado también desde cero, compartido con Mangaba-Nano-1M.

El entrenamiento partió de pesos aleatorios y se realizó en una NVIDIA L40S, en bf16 con `torch.compile`, durante 4 horas y 52 minutos a unos 145.000 tokens por segundo. Se usó el optimizador Muon (Newton-Schulz con momentum de Nesterov, LR 0,02 en las matrices internas) combinado con AdamW (LR 0,006) para embeddings y normas, y una agenda Warmup-Stable-Decay con enfriamiento 1−√t en el último 25%. El lote fue de 262.144 tokens por paso durante 9.621 pasos, lo que suma 2,52 mil millones de tokens. Los datos provienen de GigaVerbo-v2 (subconjunto `edu_high`) y GigaVerbo-v2-synth, con muestreo proporcional al tamaño de cada archivo (aproximadamente un 24% sintético). La validación de GigaVerbo-v2 es separada y nunca entró en el entrenamiento. El código de entrenamiento (`train2.py`) está incluido en el repositorio.

## Capacidades

- Generación de texto en portugués de Brasil con fluidez gramatical y coherencia temática local.
- Modelo base: no tiene ajuste de instrucción ni alineamiento, por lo que no está orientado a seguir órdenes ni a responder preguntas.
- Capacidad de continuación de texto y completado de párrafos.
- Evaluación en tareas de modelado de lenguaje (bits por byte) y en prueba de conocimiento del portugués brasileño (CALAME-PT).
- Evaluación en razonamiento narrativo (Story Cloze PT, 57,8% de acierto).
- No soporta tool calling, function calling ni agentes: no se mencionan en la información disponible.
- No tiene modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Investigación y reproducción de preentrenamiento en portugués: el repositorio incluye `train2.py` y pesos propios, lo que permite reproducir o modificar el proceso de entrenamiento desde cero para estudiar optimización, tokenización o mezcla de datos.
- Modelo profesor para destilación: la model card indica que actúa como profesor para destilar Mangaba-Nano-1M, un modelo de 1,41 millones de parámetros; es un caso de uso real de destilación de conocimiento en idiomas de bajos recursos.
- Desarrollo de tokenizadores y evaluación de tokenización: con un vocabulario BPE byte-level de 4.096 tokens (≈3,5 caracteres por token), sirve para medir el impacto de un vocabulario pequeño en tareas de portugués frente a tokenizadores estándar.
- Prototipado de generación de texto en portugués de Brasil: para experimentos de continuación de texto, generación condicionada o evaluación lingüística, con un modelo que cabe y se ejecuta en CPU en cuantización Q8_0 o F16.
- Investigación sobre eficiencia en entrenamiento: el uso de Muon con Newton-Schulz y la agenda Warmup-Stable-Decay documentadas permiten estudiar el coste-beneficio de optimizadores alternativos a AdamW en modelos de ~100M.
- Evaluación de sesgos y calidad en corpus web en portugués: al heredar los sesgos del texto web, puede usarse como instrumento de diagnóstico de sesgos en datos como GigaVerbo-v2.
- Aplicaciones de bajo coste con requisitos mínimos de contexto: en entornos con restricciones de VRAM, para tareas de generación de texto cortas (512 tokens) que no requieran fiabilidad factual ni seguimiento de instrucciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Se rodaron en CPU con float32 sobre la misma suite (`bench.py`) que el modelo Mangaba-Nano.

| Modelo | Parámetros | Tokens de entrenamiento | BPB GigaVerbo ↓ | BPB Wikipedia PT ↓ | CALAME-PT ↑ | Story Cloze PT ↑ |
|---|---:|---:|---:|---:|---:|---:|
| **Mangaba-Base-91M** | 91M | 2,5B | 0,886 | 1,091 | 45,7% | 57,8% |
| Tucano-160m | 162M | no disponible | 0,929 | 0,955 | 45,6% | 61,7% |
| Mangaba-Nano-1M | 1,41M | 2,85B | 1,282 | 1,593 | 17,1% | 56,2% |

El BPB (bits por byte) es independiente del tokenizador. GigaVerbo es la validación separada del corpus de entrenamiento; Wikipedia PT son 400 artículos fuera de ese dominio. Según el autor, Mangaba-Base-91M supera a Tucano-160m (1,8 veces mayor) en el dominio de entrenamiento y empata en CALAME-PT, pero queda por detrás en Wikipedia y en Story Cloze porque vio solo 2,5B de tokens y de menos fuentes.

## Requisitos de hardware

- VRAM estimada: en fp32, alrededor de 365 MB; en bf16/fp16, unos 182 MB; en Q8_0, aproximadamente 91 MB. Con la caché KV para 512 tokens, el consumo total añade un margen reducido.
- GPU recomendadas: no se especifica una GPU recomendada; el modelo se entrenó en una NVIDIA L40S y la evaluación se ejecutó en CPU con float32.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp mediante los archivos GGUF F16 y Q8_0; la model card no menciona soporte explícito de vLLM, Ollama o TGI, aunque el formato estándar de Transformers y safetensors es el habitual en esos motores.
- Latencia y throughput: durante el entrenamiento se alcanzaron ~145.000 tokens/s en una L40S; no hay datos de latencia o throughput de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPB GigaVerbo ↓ | CALAME-PT ↑ | Story Cloze PT ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| **Mangaba-Base-91M** | 91M | 512 | 0,886 | 45,7% | 57,8% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Tucano-160m | 162M | no disponible | 0,929 | 45,6% | 61,7% | no disponible | Hugging Face (TucanoBR/Tucano-160m) |
| Mangaba-Nano-1M | 1,41M | no disponible | 1,282 | 17,1% | 56,2% | no disponible | Hugging Face (Mangaba AI) |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucción ni alineamiento: no debe usarse para responder preguntas factuales ni para tareas de seguimiento de instrucciones.
- Riesgo alto de alucinación y errores factuales: los ejemplos de la model card muestran texto fluente pero incorrecto (por ejemplo, un error sobre la química de la fotosíntesis).
- Ventana de contexto máxima de 512 tokens, muy corta para aplicaciones de conversación o documentos extensos.
- Vocabulario muy pequeño (4.096 tokens, ≈3,5 caracteres por token), lo que encarece computacionalmente la representación de texto por token y limita la capacidad de generalización fuera del dominio.
- Hereda los sesgos del texto web en portugués de Brasil que compone el corpus de entrenamiento.
- Solo cubre portugués (con énfasis en variante brasileña); no hay evaluación ni garantía de rendimiento en otros idiomas.
- Licencia Apache-2.0 para pesos, tokenizador y código; los datos de entrenamiento quedan sujetos a las licencias de las fuentes de GigaVerbo-v2, por lo que hay que revisar esas condiciones antes de usos derivados.
- La model card indica que los pesos y el card son propiedad intelectual de Mangaba AI (en constitución, titularidad registrada a nombre del fundador, Dheiver Santos, hasta la apertura del CNPJ), lo que puede afectar la gestión de derechos en producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Base-91M
- Informe técnico: https://huggingface.co/spaces/mangaba-ai/mangaba-base-91m-artigo
- Colección "Modelos base do zero": https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Mangaba-Nano-1M: https://huggingface.co/mangaba-ai/Mangaba-Nano-1M
- Tucano-160m: https://huggingface.co/TucanoBR/Tucano-160m
- Dataset GigaVerbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset GigaVerbo-v2-synth: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-synth
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web: https://mangaba.ia.br

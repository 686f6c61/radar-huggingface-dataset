# AlmostNobody/Pronghorn-35M-V5

## Resumen
Pronghorn-35M-V5 es un modelo de lenguaje causal de tipo decoder-only, con arquitectura Llama, desarrollado por AlmostNobody y entrenado desde cero sobre un corpus específicamente filosófico en inglés. Cuenta con 36.580.224 parámetros totales y una ventana de contexto de 1.024 tokens, y se distribuye como modelo base preentrenado, sin ajuste por instrucciones ni por preferencias humanas.

El modelo se entrenó con 729,4 millones de tokens procedentes de una mezcla 3:1 de subconjunto filosófico de FineFineWeb y PhiloText, integrados en el corpus AlmostNobody/QUALIA-2B. El entrenamiento se realizó durante unas 8 horas en 2 × NVIDIA Tesla T4 con DDP, usando Muon para las matrices de pesos ocultas y AdamW para embeddings y normas, hasta alcanzar una pérdida de validación de 3,3932 (perplejidad 29,76).

Su relevancia es experimental: sirve como referencia reproducible de preentrenamiento desde cero en hardware de consumo, publicado bajo licencia MIT y con pesos en safetensors compatibles con transformers. No obstante, por tamaño y datos, su utilidad práctica se limita a investigación sobre preentrenamiento y experimentos de continuación de texto en el dominio filosófico en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (LlamaForCausalLM) |
| Parámetros totales | 36.580.224 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (los pesos se publican en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la estructura estándar de `LlamaForCausalLM`: 14 capas, tamaño oculto de 384, tamaño intermedio de 1.536 y feed-forward SwiGLU. La atención es grouped-query attention con 6 cabezas de consulta, 2 cabezas clave-valor y dimensión de cabeza 64. Las posiciones usan RoPE con theta 10.000, la normalización es RMSNorm con epsilon 1e-5, no hay sesgos y los embeddings de entrada y salida están compartidos (6.291.456 parámetros). El tokenizador es ByteLevel BPE con vocabulario de 16.384 tokens y tokens especiales pad, bos, eos y unk.

El entrenamiento consumió 729,4 millones de tokens (unos 20 tokens por parámetro) en 11.130 pasos de 65.536 tokens cada uno, con precisión fp16 y GradScaler. Se usó Muon (momentum 0,95, weight decay 0,05) para las matrices de pesos ocultas y AdamW (betas 0,9 y 0,95; weight decay 0,1 en embeddings y 0 en normas) para el resto, con tasa base de 3e-4, warmup de 200 pasos, decaimiento coseno hasta el 10 %, recorte de gradiente de 1,0 y semilla 1234. El rendimiento aproximado fue de 24.900 tokens por segundo en 2 × Tesla T4 mediante DDP. Los datos se intercalaron 3:1 en cada paso para mantener la proporción de fuentes a lo largo del entrenamiento; los pesos con mejor validación corresponden al paso 11.000.

## Capacidades
- Continuación de texto en inglés en el dominio filosófico y de humanidades.
- Generación causal autoregresiva con muestreo configurable (temperatura, top-p).
- Modelo base sin ajuste por instrucciones: no ejecuta instrucciones ni mantiene formato conversacional.
- No se documenta soporte de tool calling ni de function calling.
- No se documentan capacidades de razonamiento multietapa, agentes, visión, audio ni modo de pensamiento.
- Multilingüe limitado: solo se declara inglés; se espera comportamiento débil fuera de ese idioma.

## Casos de uso
- Investigación en preentrenamiento desde cero: reproduce un pipeline completo (Muon + AdamW, DDP, fp16) en dos T4, útil para validar recetas de entrenamiento con presupuesto reducido.
- Experimentos de tokenización: permite evaluar el impacto de un vocabulario ByteLevel BPE de 16.384 tokens en un modelo pequeño y además publicar los pesos para replicar análisis.
- Medición de leyes de escala y curvas de pérdida: la model card documenta pérdida de entrenamiento y validación cada 500 pasos, lo que facilita la comparación con modelos de tamaño similar.
- Generación de texto de dominio filosófico para cribado de corpus: útil para muestrear continuaciones de resúmenes o pasajes de Filosofía y detectar patrones léxicos o estructuras recurrentes.
- Baseline en benchmarking académico de modelos pequeños (SLM): sirve como referencia de perplejidad (29,76) frente a otros modelos preentrenados de ~35M parámetros.
- Pruebas de ajuste fino (fine-tuning) posterior: al ser un base model con licencia MIT y pesos safetensors, sirve como inicialización para tareas de clasificación de texto filosófico o adaptación a subdominios concretos.
- Educación e investigación didáctica: el código de ejemplo con `AutoModelForCausalLM` y `AutoTokenizer` permite demostrar a estudiantes el funcionamiento interno de un LLaMA mínimo sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdida de entrenamiento y validación. Los mejores valores registrados son pérdida de entrenamiento 3,4772 y pérdida de validación 3,3932 (perplejidad 29,76) en el paso 11.000; en el paso 11.130 son 3,4814 y 3,3937.

## Requisitos de hardware
- VRAM estimada en fp16: el modelo tiene 36,6M de parámetros, lo que equivale a unos 73 MB solo en pesos, más estado de activaciones y caché KV para 1.024 tokens; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: NVIDIA Tesla T4 (fue el hardware de entrenamiento), RTX 3060, RTX 4090, A100 y H100; cualquier GPU moderna con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo sin problemas, incluso en GPU integradas con memoria compartida suficiente.
- Opciones de despliegue: transformers (biblioteca de referencia), text-generation-inference por los tags del Hub (endpoints_compatible) y llama.cpp/Ollama si se convierte a GGUF, aunque no se publican pesos GGUF oficiales.
- Latencia y throughput: no se documentan datos de inferencia; solo se indica ~24.900 tokens/s durante el entrenamiento en 2 × T4, que no equivale a throughput de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Pronghorn-35M-V5 | 36,6M | 1.024 | MIT | en | Base model, entrenado desde cero en datos filosóficos; perplejidad de validación 29,76 |
| Modelos tipo GPT-2 small (~124M) | 124M | 1.024 | MIT | en | No disponible en la información proporcionada; citado como referencia de categoría |
| SmolLM-135M | ~135M | no disponible en la información proporcionada | Apache 2.0 (no verificable en esta ficha) | en | No disponible en la información proporcionada; citado como referencia de categoría |
| TinyLlama-1.1B | 1,1B | no disponible en la información proporcionada | Apache 2.0 (no verificable en esta ficha) | en | No disponible en la información proporcionada; citado como referencia de categoría |

Nota: los datos de comparación con modelos alternativos no están incluidos en la información proporcionada; la tabla recoge solo referencias de categoría sin cifras verificadas.

## Limitaciones y advertencias
- Al ser un modelo base sin ajuste, no sigue instrucciones ni responde en formato de chat.
- Puede inventar contenido, repetirse y argumentar de forma circular; no debe usarse como fuente de autoridad en filosofía.
- La ventana de contexto es de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extendidas.
- Entrenado exclusivamente con texto filosófico en inglés: el rendimiento fuera de ese dominio y fuera del inglés es débil.
- Sesgos potenciales derivados de los corpus FineFineWeb y PhiloText, que no han sido evaluados en la model card.
- Riesgo de alucinación alto por tamaño y ausencia de RLHF/DPO.
- No se documenta ningún proceso de alineación de seguridad ni de mitigación de contenido dañino.
- Para uso comercial, la licencia MIT permite uso, modificación y redistribución, pero la calidad del modelo no está garantizada para producción.
- El registro del Hub indica un tamaño de repositorio de 9,2 GB, coherente con pesos y posibles archivos de entrenamiento; conviene revisar qué se incluye antes de descargar.

## Enlaces
- Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-35M-V5
- Dataset QUALIA-2B: https://huggingface.co/datasets/AlmostNobody/QUALIA-2B
- Dataset FineFineWeb: https://huggingface.co/datasets/m-a-p/FineFineWeb
- Dataset PhiloText: https://huggingface.co/datasets/gustavecortal/PhiloText
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.

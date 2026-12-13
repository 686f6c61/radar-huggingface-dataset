# FINAL-Bench/Darwin-4B-Genesis

## Resumen

Darwin-4B-Genesis es un modelo de lenguaje de 7.518 millones de parámetros (según los pesos en safetensors, aunque se comercializa como "4B") desarrollado por FINAL-Bench, un laboratorio centrado en técnicas de fusión evolutiva de modelos. Se trata de la tercera generación de la familia Darwin y, según sus autores, el primer modelo que cruza capas FFN entre arquitecturas distintas: Transformer (Gemma4) y Mamba (Qwen3.5 con GatedDeltaNet), mediante optimización evolutiva con CMA-ES sobre un genoma de 42 dimensiones.

El modelo se construye sin entrenamiento adicional (training-free), fusionando los pesos de Darwin-4B-David (generación 2, basada en Gemma4) y Qwen3.5-4B (basado en Mamba). Las capas de atención del "padre" Transformer se preservan al 100%, mientras que el conocimiento FFN de la "madre" Mamba se trasplanta con ratios óptimos por capa descubiertos automáticamente. El resultado declarado es un modelo que supera a ambos progenitores en razonamiento y comprensión cultural coreana.

Es relevante porque demuestra que la fusión cross-architecture puede producir "vigor híbrido" sin coste de entrenamiento, con licencia Apache 2.0 y soporte para siete idiomas (coreano, inglés, chino, japonés, alemán, francés y español). El modelo está orientado a razonamiento multi-paso y comprensión cultural, con resultados declarados de 92% en CLIcK y 70% en MuSR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer (Gemma4) + Mamba (Qwen3.5 GatedDeltaNet), fusión FFN cross-architecture |
| Parámetros totales | 7.518.069.034 (según safetensors) |
| Parámetros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo en safetensors; no se listan GGUF oficiales para este modelo) |
| Idiomas soportados | ko, en, zh, ja, de, fr, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Darwin-4B-Genesis no se entrena desde cero: es el producto de una fusión evolutiva (evolutionary merge) entre Darwin-4B-David (generación 2, arquitectura Transformer basada en Gemma4) y Qwen3.5-4B (arquitectura Mamba con GatedDeltaNet). La innovación central es el cruce de capas FFN entre arquitecturas distintas: las capas de atención del progenitor Transformer se conservan íntegras, mientras que los FFN del progenitor Mamba se injertan con ratios por capa optimizados mediante CMA-ES (estrategia de evolución adaptativa de matriz de covarianza) sobre un genoma de 42 dimensiones. El proceso se describe como "MRI-Trust-Weighted Evolutionary Merging", una técnica de escalado de razonamiento sin entrenamiento (training-free).

La model card menciona también "Hybrid Vigor demonstrated" y etiquetas como "model-mri", "ffn-crossbreed" y "hybrid-vigor", que describen el pipeline de selección de capas y pesos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO, ya que el modelo no se entrena sino que se fusiona. La arquitectura resultante es híbrida Transformer-Mamba, lo que combina atención completa con mecanismos de estado recurrente (GatedDeltaNet) para eficiencia en secuencias largas.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (resultado declarado de 70% en MuSR).
- Comprensión cultural coreana (92% en CLIcK), con foco explícito en conocimiento cultural de Corea.
- Soporte multilingüe en siete idiomas: coreano, inglés, chino, japonés, alemán, francés y español.
- Razonamiento de tipo GPQA (etiqueta "gpqa" en la model card; no se aportan resultados numéricos en la información disponible).
- Capacidades de fusión cross-architecture que, según el autor, permiten al modelo superar a ambos progenitores.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes, visión o audio, aunque la etiqueta "image-text-to-text" aparece en los tags de Hugging Face (posible herencia del pipeline; no confirmado en la model card).

## Casos de uso

- Atención al cliente en coreano: el modelo declara un 92% en CLIcK, lo que lo hace adecuado para asistentes que deban manejar matices culturales coreanos (formas de cortesía, referencias culturales, contexto local) en conversaciones multi-turno.
- Razonamiento multi-paso en entornos educativos: con un 70% en MuSR, puede emplearse en tutores automáticos que resuelvan problemas de lógica y comprensión lectora que requieran cadenas de inferencia.
- Traducción y localización entre los siete idiomas soportados: útil para equipos que necesiten un modelo ligero (7.5B) que cubra coreano, chino, japonés y lenguas europeas en un solo checkpoint.
- Investigación en fusión de modelos: sirve como referencia reproducible para estudiar técnicas de evolutionary merge y cross-architecture FFN breeding, dado que el paper está disponible en arXiv (2605.14386).
- Prototipado de asistentes multilingües en producción con licencia Apache 2.0: al no tener restricciones comerciales, puede integrarse en productos SaaS sin negociación de licencia.
- Análisis de documentos y resumen en coreano e inglés: aunque no se especifica la longitud de contexto, el modelo puede emplearse para tareas de extracción y síntesis en ambos idiomas.
- Evaluación comparativa de arquitecturas híbridas: como caso de estudio de Transformer-Mamba, útil para equipos que evalúen si migrar a arquitecturas con estado recurrente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Tarea | Métrica | Valor |
|---|---|---|---|
| CLIcK | Comprensión cultural coreana | Accuracy | 92,0 |
| MuSR | Razonamiento multi-paso | Accuracy | 70,0 |

La model card afirma que el modelo "supera a ambos progenitores" y que "un modelo de 4B supera a uno de 27B", pero no se aportan en la información disponible las tablas comparativas completas ni los resultados de los progenitores. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni GPQA numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15 GB (7.518M parámetros × 2 bytes), coherente con el tamaño del repo de 15,1 GB.
- En cuantización de 8 bits: en torno a 7,5-8 GB de VRAM; en 4 bits: en torno a 4-5 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 sin offload; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantización 4-8 bits (si se generan GGUF, no listados oficialmente para este modelo).
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si soportan la arquitectura híbrida; llama.cpp/Ollama solo si se publican GGUF compatibles (no disponibles en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks declarados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-4B-Genesis | 7,518B | No disponible | CLIcK 92,0; MuSR 70,0 | Apache 2.0 | Hugging Face (238 descargas, 70 likes) |
| Qwen3.5-4B (progenitor) | ~4B | No disponible | No disponible en la información | No disponible | Hugging Face |
| Darwin-4B-David (progenitor) | No disponible | No disponible | No disponible | Apache 2.0 (según familia) | Hugging Face |

No se dispone en la información proporcionada de resultados numéricos de los progenitores ni de otros modelos de la misma categoría (p. ej. Gemma 3 4B, Qwen 3 4B, Llama 3.2 3B) para establecer una comparación cuantitativa rigurosa. La comparativa se limita a los datos declarados por el autor.

## Limitaciones y advertencias

- Los benchmarks (CLIcK 92%, MuSR 70%) están marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- La model card contiene afirmaciones de marketing ("world's first", "supera a un 27B") que no se acompañan de tablas comparativas completas en la información disponible.
- El número de parámetros real (7.518B) contradice la denominación comercial "4B"; conviene verificar el tamaño efectivo antes de planificar el despliegue.
- Al ser una fusión training-free, el modelo puede heredar sesgos y limitaciones de ambos progenitores (Gemma4 y Qwen3.5), no documentados en la información disponible.
- Riesgo de alucinación no cuantificado; no se aportan tasas de error ni evaluaciones de factualidad.
- Longitud de contexto no especificada, lo que impide garantizar conversaciones multi-turno largas o análisis de documentos extensos.
- Soporte multilingüe declarado en siete idiomas, pero solo se aportan métricas para coreano (CLIcK); el rendimiento en español, francés, alemán, japonés y chino no está cuantificado.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la arquitectura híbrida Transformer-Mamba puede no estar soportada por todos los runners (vLLM, TGI, llama.cpp) sin adaptaciones.
- No hay GGUF oficiales listados para este modelo concreto en la información disponible, lo que limita el despliegue en CPU o GPUs de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Paper (arXiv 2605.14386): https://huggingface.co/papers/2605.14386
- Progenitor Gen2 Darwin-4B-David: https://huggingface.co/FINAL-Bench/Darwin-4B-David
- Progenitor Gen1 Darwin-4B-Opus: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Demo CPU POCKET-35B (familia relacionada): https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6

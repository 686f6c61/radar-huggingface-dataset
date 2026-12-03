# FWKV/SoLMo-100M-PR

## Resumen

SoLMo-100M es un modelo de lenguaje base bilingüe (inglés y rumano) de aproximadamente 100 millones de parámetros, desarrollado por el proyecto FWKV en colaboración con FlameF0X. Se trata de un modelo causal decoder-only preentrenado, no ajustado por instrucciones ni para chat, pensado fundamentalmente para investigación sobre arquitecturas de lenguaje no basadas en atención. Esta pre-release se publica con un presupuesto de entrenamiento objetivo de 5.000 millones de tokens y un contexto de 1.024 tokens.

Su principal singularidad es arquitectónica: SoLMo no es un Transformer. No contiene self-attention, ni cabezas de atención, ni embeddings posicionales. Cada bloque combina un SSM recurrente diagonal causal (con estado por canal actualizado mediante `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`) y una red feed-forward SwiGLU, con pre-normalización RMSNorm y conexiones residuales. El modelo tiene 29 capas, anchura 512 y anchura feed-forward de 1.536, con embeddings de entrada y salida atados.

Es relevante ahora por dos motivos: por un lado, explora una familia de arquitecturas recurrentes que evitan el coste cuadrático de la atención y no necesitan KV cache, lo que abre líneas de investigación sobre eficiencia en inferencia; por otro, el autor advierte explícitamente de que el modelo está subentrenado, no ha recibido RLHF ni alineamiento alguno, y puede generar texto dañino o incorrecto. La licencia es Apache-2.0 sobre los pesos, aunque los términos de los datos upstream (Common Crawl, FineWeb, código) deben revisarse antes de cualquier uso comercial o redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM recurrente diagonal causal + SwiGLU feed-forward, decoder-only, sin atención ni embeddings posicionales |
| Parametros totales | 99.617.792 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés y rumano (más código) |
| Licencia | Apache-2.0 (pesos); términos de datos upstream aplicables |
| Formato de pesos | safetensors (y `model.pt` según la model card) |

## Arquitectura y entrenamiento

SoLMo sustituye la atención por un SSM recurrente diagonal causal: cada canal mantiene un estado actualizado como `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`, con una escala temporal aprendida por canal. Durante el entrenamiento se usa una formulación exacta de convolución por FFT de esa recurrencia; en generación se emplea un camino recurrente paso a paso con memoria constante por token. Cada bloque añade una red SwiGLU, RMSNorm de pre-normalización y conexiones residuales. Al ser recurrente, el modelo no tiene KV cache y su memoria de inferencia no crece con la longitud de contexto como en los modelos de atención. Las dimensiones son 29 capas, anchura 512, anchura feed-forward 1.536 y embeddings de entrada/salida atados.

El preentrenamiento usa predicción del siguiente token con secuencias de 1.024 tokens, AdamW (β = 0,9 y 0,95), weight decay 0,10, learning rate pico de 3e-4 con warmup lineal sobre 50M tokens y decaimiento coseno hasta el 10 % del pico, batch efectivo de unas 16K tokens por paso de optimizador y precisión mixta FP16 con gradient scaler (FFT en FP32). El presupuesto objetivo es de 5.000 millones de tokens, repartidos por cuota: 1,30B de FineWeb (sample-10BT) en inglés general, 0,55B de FineWeb-Edu, 0,40B de FineMath (finemath-4plus), 2,25B de FineWeb-2 (ron_Latn) en rumano y 0,50B de Stack v2 edu filtrado como suplemento de código (10 %). El filtrado incluye heurísticas de calidad a nivel de carácter, requisito de score educativo ≥ 3 en FineWeb-Edu, licencias permisivas en registros de código y deduplicación exacta sobre una ventana acotada en memoria. El entrenamiento está pensado para ejecutarse en una única NVIDIA T4, con checkpoints reanudables cada 1.000 pasos.

## Capacidades

- Generación de texto y continuación/completado de texto en inglés y rumano.
- Modelo base preentrenado: no está ajustado por instrucciones ni para diálogo.
- Capacidad de generación de código como subproducto del 10 % de datos de código en el preentrenamiento.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidades multilingües limitadas a inglés y rumano.
- No tiene modo thinking, visión ni audio.
- Inferencia con memoria constante por token gracias a su naturaleza recurrente (sin KV cache).

## Casos de uso

- Investigación en arquitecturas no basadas en atención: sirve como banco de pruebas para estudiar SSM recurrentes frente a Transformers en tareas de modelado de lenguaje, con un coste de cómputo y memoria muy contenido.
- Continuación de texto en inglés: adecuado para experimentos de generación libre y evaluación de perplejidad sobre corpus en inglés, dado su contexto de 1.024 tokens.
- Investigación bilingüe inglés-rumano: permite analizar el comportamiento de un modelo pequeño entrenado con cuotas equilibradas de ambos idiomas (2,25B tokens por idioma) en tareas de modelado y completado.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache-2.0, puede servir de punto de partida para ajustes supervisados o tareas específicas de dominio, siempre con evaluación de seguridad propia.
- Experimentos de eficiencia en inferencia: su recurrencia sin KV cache y su memoria constante por token lo hacen útil para medir latencia y consumo en hardware modesto como una T4.
- Prototipado educativo y de docencia: su tamaño (~100M parámetros, repo de 0,8 GB) permite cargarlo y ejecutarlo en entornos con recursos limitados para demostrar el funcionamiento de SSM y SwiGLU.
- Evaluación de generación de código a pequeña escala: el 10 % de datos de código permite estudiar el comportamiento de modelos pequeños en completado de código, sin expectativas de calidad de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de evaluación, pero no se proporcionan cifras numéricas de MMLU, HumanEval, GSM8K ni de otras tareas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP16 para los ~100M de parámetros (0,2 GB en FP32 serían ~0,4 GB; el repo ocupa 0,8 GB incluyendo tokenizer y metadatos), más el estado recurrente por token, que es constante y no crece con el contexto.
- GPU recomendadas: el autor indica como objetivo de entrenamiento una única NVIDIA T4 (Volta o superior); para inferencia basta con cualquier GPU con al menos ~1 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 o superior, RTX 2060/3060/4090, etc.), dado el reducido tamaño del modelo.
- Opciones de despliegue: `transformers` (versión 4.49.0 según la model card) con `trust_remote_code=True` y definición de modelo propia; `AutoModelForCausalLM` estándar no funciona. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| SoLMo-100M | ~99,6M | 1.024 | SSM recurrente + SwiGLU | Apache-2.0 | en, ro, código |
| GPT-2 small | 124M | 1.024 | Transformer decoder-only | MIT | en |
| SmolLM-135M | 135M | 2.048 | Transformer decoder-only | Apache-2.0 | en (principalmente) |
| Mamba-130M | 130M | no disponible | SSM selectivo | Apache-2.0 | en |

La comparación se ofrece a nivel de categoría (modelos pequeños de ~100M parámetros); no se dispone de datos de benchmarks de SoLMo que permitan comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Modelo subentrenado: el autor advierte explícitamente de que puede comportarse de forma errática y que los pesos finales se publicarán al terminar el entrenamiento.
- Sin alineamiento: no ha recibido RLHF, DPO ni ningún ajuste posterior al preentrenamiento, por lo que puede generar texto dañino.
- Riesgo de alucinación y errores factuales: entrenado sobre texto web a gran escala, los outputs pueden contener inexactitudes y sesgos.
- No apto para preguntas factuales sin verificación, decisiones críticas de seguridad ni uso como asistente conversacional sin fine-tuning y evaluación de seguridad adicionales.
- Contexto limitado a 1.024 tokens, lo que restringe tareas que requieran ventanas largas.
- Cobertura lingüística limitada a inglés y rumano (más código); no se documenta soporte de castellano.
- Licencia de datos: aunque los pesos son Apache-2.0, los términos de Common Crawl y los derechos de los registros upstream siguen aplicándose; la metadata de licencia del código puede ser inexacta. Revisar antes de redistribuir o usar comercialmente.
- Carga no estándar: requiere `trust_remote_code=True` y la definición de modelo del código de entrenamiento; no funciona con `AutoModelForCausalLM`.
- No se documentan cuantizaciones (GGUF, etc.) ni soporte en motores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-PR
- Perfil del autor FWKV: https://huggingface.co/FWKV
- Perfil de FlameF0X: https://huggingface.co/FlameF0X
- Tokenizer base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-2 (ron_Latn): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Stack v2 edu filtrado: https://huggingface.co/datasets/common-pile/stackv2_edu_filtered

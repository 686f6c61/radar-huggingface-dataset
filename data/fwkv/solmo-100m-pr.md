# FWKV/SoLMo-100M-PR

## Resumen

SoLMo-100M-PR es un modelo de lenguaje base bilingüe (inglés y rumano) de aproximadamente 100M de parámetros, desarrollado por FWKV Project y FlameF0X bajo el nombre de proyecto SoLMo. Se trata de una pre-release, es decir, una versión intermedia cuyos pesos finales se publicarán cuando concluya el entrenamiento. El modelo está diseñado para investigación sobre arquitecturas de lenguaje sin atención y para servir como base de fine-tuning en contextos bilingües inglés-rumano.

Su principal singularidad es que no es un Transformer: carece de self-attention, de cabezas de atención y de embeddings posicionales. En su lugar emplea un SSM recurrente diagonal causal por bloque, combinado con feed-forward SwiGLU y pre-normalización RMSNorm. Esta arquitectura recurrente implica que el modelo no mantiene KV cache y que su memoria de inferencia no crece con la longitud de contexto como en los modelos de atención.

El modelo se distribuye con licencia Apache-2.0, tiene una longitud de contexto de 1.024 tokens y un presupuesto de preentrenamiento objetivo de 5B de tokens de entrada. En el momento de la publicación solo se había entrenado aproximadamente el 7,5% de ese presupuesto (377M de tokens), por lo que se trata de un modelo claramente infraentrenado y no alineado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SSM recurrente diagonal causal + SwiGLU feed-forward, sin atención ni embeddings posicionales |
| Parámetros totales | 99.617.792 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, rumano, más código |
| Licencia | Apache-2.0 (pesos); términos upstream de los datos aplicables |
| Formato de pesos | safetensors (repo de 1,6 GB) |
| Capas | 29 |
| Anchura del modelo | 512 |
| Anchura feed-forward | 1.536 |
| Tokenizer | IvmeLabs/Ivme-Conversate-v3.1-Base extendido con tokens especiales SoLMo |
| Presupuesto de preentrenamiento | 5B tokens de entrada (objetivo) |

## Arquitectura y entrenamiento

SoLMo sustituye la atención por un SSM recurrente diagonal causal. Cada canal mantiene un estado actualizado según `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`, con una escala temporal aprendida por canal. Durante el entrenamiento se usa una formulación exacta de convolución por FFT de esta recurrencia; en generación se emplea una ruta recurrente paso a paso con memoria constante por token. Cada bloque combina este SSM con una red feed-forward SwiGLU, pre-normalización RMSNorm y conexiones residuales. Los embeddings de entrada y salida están atados.

El entrenamiento es de predicción del siguiente token con longitud de secuencia de 1.024, optimizador AdamW (β = 0,9 y 0,95), weight decay 0,10, learning rate pico de 3e-4 con warmup lineal sobre 50M tokens y decaimiento coseno hasta el 10% del pico. El batch efectivo es de aproximadamente 16K tokens por paso de optimizador. Se usa precisión mixta FP16 con gradient scaler y FFT en FP32, con gradient clipping MAI-2. El hardware objetivo es una única NVIDIA T4 (Volta o superior). Los datos provienen de FineWeb (1,30B tokens en inglés general), FineWeb-Edu (0,55B), FineMath (0,40B), FineWeb-2 en rumano (2,25B) y Stack v2 filtrado (0,50B de código), con filtrado por longitud, heurísticas de calidad y licencias permisivas para el código. No hay RLHF, DPO ni alineamiento de ningún tipo.

## Capacidades

- Generación y continuación de texto en inglés y rumano.
- Generación de código como capacidad secundaria (10% del presupuesto de datos).
- Razonamiento matemático básico, reforzado por el subconjunto FineMath.
- Modelo base: no soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso de forma fiable sin fine-tuning.
- Capacidad multilingüe limitada a inglés y rumano.
- Sin modo thinking, sin visión ni audio.
- Inferencia con memoria constante por token gracias a su naturaleza recurrente.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como banco de pruebas reproducible para estudiar SSM recurrentes frente a Transformers en tareas de modelado de lenguaje, dado su bajo coste de entrenamiento en una sola T4.
- Fine-tuning para continuación de texto bilingüe inglés-rumano: su nature base y su contexto de 1.024 tokens lo hacen adecuado como punto de partida para adaptar a dominios concretos con datasets pequeños.
- Generación de texto en rumano para experimentos académicos: el reparto equilibrado de 2,25B tokens por idioma permite estudiar el comportamiento de un SSM en una lengua de recursos medios.
- Prototipado de modelos de código de bajo coste: el 10% de datos de código permite experimentar con autocompletado simple en entornos de investigación, siempre con validación humana.
- Estudio de eficiencia de inferencia: al no tener KV cache, es útil para medir latencia y memoria en despliegues con recursos muy limitados frente a Transformers equivalentes.
- Base para experimentos de destilación o comparación de tokenizers: al emplear un tokenizer externo extendido, permite analizar el impacto del vocabulario en modelos pequeños.
- Docencia y formación: su tamaño reducido y su entrenamiento en hardware consumer lo convierten en un ejemplo didáctico de pipeline completo de preentrenamiento.

## Benchmarks y rendimiento

La model card incluye una imagen de evaluación con resultados tras 377.159.680 de 5.000.000.000 de tokens (23.020 de 305.175 pasos), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~100M parámetros; en FP16 ocupa aproximadamente 200 MB de pesos, y en FP32 unos 400 MB. La memoria adicional depende del runtime y del estado recurrente, que es constante por token.
- GPU recomendadas: cualquier GPU Volta o superior; el entrenamiento se diseñó para una única NVIDIA T4.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la arquitectura es personalizada y requiere `trust_remote_code=True` con la definición del modelo del código de entrenamiento. No se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI sin portar la arquitectura. El uso documentado es mediante `transformers` (versión 4.49.0) con `pipeline`.
- Latencia y throughput: no disponibles. Al ser recurrente y sin KV cache, la generación es paso a paso y no se beneficia de optimizaciones de atención.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| SoLMo-100M-PR | ~100M | 1.024 | SSM recurrente + SwiGLU | Apache-2.0 | Pre-release, infraentrenado |
| GPT-2 small | 124M | 1.024 | Transformer decoder | MIT | Completado |
| Mamba-130M | 130M | 2.048 | SSM selectivo | Apache-2.0 | Completado |
| Pythia-160M | 160M | 2.048 | Transformer decoder | Apache-2.0 | Completado |

La comparación con GPT-2 small, Mamba-130M y Pythia-160M es orientativa por tamaño y categoría; no se dispone de resultados de benchmarks de SoLMo para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo infraentrenado: solo se completó aproximadamente el 7,5% del presupuesto de 5B tokens, por lo que puede generar texto incoherente o errático.
- Sin alineamiento: no hay RLHF, DPO ni filtros de seguridad; puede producir contenido dañino.
- No es un modelo de chat ni de instrucciones: no debe usarse como asistente sin fine-tuning y evaluación de seguridad previas.
- Riesgo elevado de alucinación en preguntas factuales; no apto para decisiones críticas.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a inglés y rumano; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache-2.0 en los pesos, pero los términos de Common Crawl y los derechos de los registros upstream aplican a los datos; la metadata de licencia del código puede ser inexacta, por lo que conviene revisar los términos antes de redistribuir o usar comercialmente.
- Arquitectura personalizada: requiere `trust_remote_code=True` y la definición del modelo del código de entrenamiento; no hay soporte estándar en runtimes de inferencia populares.
- Los pesos pueden actualizarse en el futuro; la versión actual es una pre-release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-PR
- Perfil del autor FWKV: https://huggingface.co/FWKV
- Perfil de FlameF0X: https://huggingface.co/FlameF0X
- Tokenizer base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Paper de referencia (arXiv:2111.00396): https://arxiv.org/abs/2111.00396
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Stack v2 filtrado: https://huggingface.co/datasets/common-pile/stackv2_edu_filtered

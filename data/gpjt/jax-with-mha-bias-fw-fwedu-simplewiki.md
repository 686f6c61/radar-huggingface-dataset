# gpjt/jax-with-mha-bias-fw-fwedu-simplewiki

## Resumen

gpjt/jax-with-mha-bias-fw-fwedu-simplewiki es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por Giles Thomas (gpjt), basado en la implementación didáctica de Sebastian Raschka en su libro "Build a Large Language Model (from Scratch)". El entrenamiento se realizó en JAX mediante una reimplementación de caja negra del código original en PyTorch, aunque los pesos publicados en safetensors se han convertido a un formato compatible con PyTorch para facilitar su uso con transformers. Se trata, por tanto, de un experimento de investigación y aprendizaje, no de un modelo orientado a producción.

El modelo sigue la arquitectura GPT-2 small: 12 capas, 768 dimensiones de embedding, 12 cabezas de atención multi-cabeza y una longitud de contexto de 1.024 tokens. Cuenta con aproximadamente 163 millones de parámetros según la model card (175.592.448 según los safetensors publicados) y fue entrenado con unos 3.260 millones de tokens, una cantidad cercana al óptimo de Chinchilla (unas 20 veces el número de parámetros).

Su relevancia es fundamentalmente metodológica: forma parte de una serie de experimentos del autor para entender por qué los pesos originales de GPT-2 de OpenAI superan a los de modelos entrenados desde cero, en este caso centrándose en la calidad de los datos. El conjunto de entrenamiento combina FineWeb-Edu (45%), FineWeb (45%) y Simplewiki (10%, con sobremuestreo aproximado de 2x), lo que lo diferencia de las versiones anteriores del autor entrenadas únicamente con FineWeb.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT-2 (12 capas, 768 dims, 12 cabezas MHA) |
| Parametros totales | 163.009.536 según model card; 175.592.448 según safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con corpus mayoritariamente en inglés: FineWeb, FineWeb-Edu, Simplewiki) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con PyTorch mediante custom code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la configuración clásica de GPT-2 small: 12 capas, dimensión de embedding de 768, 12 cabezas de atención multi-cabeza, sin sesgo en las proyecciones QKV (QKV bias: False) y sin weight tying entre la matriz de embedding y la capa de salida. La longitud de contexto es de 1.024 tokens. El código de inferencia requiere `trust_remote_code=True` porque utiliza una implementación personalizada registrada en transformers, aunque los pesos se ejecutan en PyTorch.

El entrenamiento se llevó a cabo en una máquina local con una RTX 3090, lo que da una idea de la escala modesta del proyecto. Se procesaron 3.260.190.720 tokens del dataset gpjt/fw-fwedu-simplewiki-gpt2-tokens, con un micro-batch de 6, batch global de 96, dropout de 0.0, gradient clipping de 3.5, learning rate de 0.0014 con schedule, weight decay de 0.01 y sin fases documentadas de RLHF o DPO. La composición del corpus (45% FineWeb-Edu, 45% FineWeb, 10% Simplewiki sobremuestreado) es la innovación principal de esta iteración respecto a modelos previos del autor, orientada a estudiar el impacto de la calidad y curaduría de datos.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad limitada por el tamaño y la cantidad de tokens de entrenamiento.
- Razonamiento básico y conocimiento factual muy restringido; el propio autor lo describe como "dumb and ignorant".
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el corpus de entrenamiento es predominantemente anglófono.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.
- Admite fine-tuning mediante el notebook de ejemplo del repositorio del autor.
- Compatible con `AutoTokenizer`, `AutoModel` y `AutoModelForCausalLM` de transformers, y con el pipeline de text-generation.

## Casos de uso

- Experimentación educativa con LLMs: sirve para estudiar el pipeline completo de entrenamiento desde cero (tokenización, dataset, entrenamiento en JAX, conversión de pesos) en un entorno reproducible con una sola GPU de consumo.
- Investigación sobre calidad de datos: permite replicar y extender los experimentos del autor sobre cómo la mezcla FineWeb-Edu/FineWeb/Simplewiki afecta al rendimiento frente a GPT-2 de OpenAI, comparando curvas de pérdida y generaciones.
- Fine-tuning de dominio específico: al ser un modelo pequeño y con licencia Apache 2.0, se puede ajustar en tareas acotadas (clasificación de texto, generación de plantillas, resúmenes de frases cortas) con recursos limitados.
- Base para ablaciones arquitectónicas: su código personalizado y su configuración GPT-2 estándar permiten modificar número de capas, cabezas o sesgos QKV y medir el impacto con un coste de entrenamiento bajo.
- Generación de texto creativo de baja exigencia: con temperatura alta (1.4) y top_k 25, como en el ejemplo de la model card, puede producir continuaciones de texto para demos y pruebas de interfaz.
- Docencia y formación técnica: útil en cursos y talleres para ilustrar el funcionamiento interno de un transformer causal, la tokenización BPE y el entrenamiento con batches globales pequeños.
- Pruebas de integración de pipelines: sirve como modelo "dummy" ligero para validar infraestructura de serving (transformers, endpoints, conversión de formatos) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos, más overhead de activaciones y caché KV para 1.024 tokens; en la práctica cabe holgadamente en GPUs de 4-8 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,35 GB de pesos, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 3090, RTX 4090) o incluso CPU para inferencia puntual; el autor entrenó el modelo en una RTX 3090.
- Cabe en GPU consumer sin problema, incluidas GPUs de gama baja con 4 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soporte oficial documentado); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la presencia de custom code dificulta su uso en algunos runners.
- Latencia y throughput estimados: no disponibles; por el tamaño (163M parámetros) se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpjt/jax-with-mha-bias-fw-fwedu-simplewiki | 163M (175M en safetensors) | 1.024 | 3,26B tokens, mezcla FineWeb/FineWeb-Edu/Simplewiki | Apache 2.0 | Hugging Face, custom code |
| GPT-2 small (OpenAI) | 124M | 1.024 | WebText, ~40 GB de texto | MIT | Hugging Face, ampliamente soportado |
| Modelos previos del autor (serie gpjt) | ~163M | 1.024 | FineWeb únicamente | Apache 2.0 | Hugging Face |
| Modelos pequeños tipo Qwen (referencia del autor) | variable | variable | no disponible en esta ficha | variable | Hugging Face |

La comparación directa con GPT-2 small es la más pertinente: misma familia arquitectónica y contexto, aunque este modelo tiene más parámetros y un corpus más curado y reducido. No se dispone de métricas comparativas publicadas para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Conocimiento factual muy limitado y alta propensión a errores: el propio autor advierte que el modelo es "dumb and ignorant" y que no debe usarse para trabajo serio.
- Riesgo elevado de alucinación, especialmente en preguntas factuales o generaciones largas.
- Ventana de contexto corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas no documentados; el entrenamiento es mayoritariamente en inglés, por lo que el rendimiento en castellano será previsiblemente pobre.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en entornos sensibles.
- Discrepancia entre el número de parámetros de la model card (163.009.536) y el de los safetensors (175.592.448); conviene verificarlo antes de planificar recursos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción; no hay garantías de calidad, seguridad ni sesgo controlado.
- No se documentan evaluaciones de sesgo, seguridad ni robustez.
- El soporte de herramientas de serving (vLLM, llama.cpp, Ollama, TGI) no está documentado y puede requerir trabajo adicional por el custom code.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-simplewiki
- Dataset de entrenamiento: https://huggingface.co/datasets/gpjt/fw-fwedu-simplewiki-gpt2-tokens
- Repositorio de código de entrenamiento (JAX): https://github.com/gpjt/jax-gpt2-from-scratch
- Repositorio de ejecución y fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch
- Notebook de fine-tuning: https://github.com/gpjt/ddp-base-model-from-scratch/blob/main/hf_train.ipynb
- Blog del autor (entrada sobre calidad de datos, anunciada): https://www.gilesthomas.com/2026/09/why-do-openai-gpt2-weights-beat-mine-5-data-quality
- Artículo relacionado del autor: https://www.gilesthomas.com/2026/01/llm-from-scratch-30-digging-into-llm-as-a-judge
- Perfil del autor: https://huggingface.co/gpjt
- Perfil de Sebastian Raschka: https://huggingface.co/rasbt
- Libro "Build a Large Language Model (from Scratch)": https://www.manning.com/books/build-a-large-language-model-from-scratch
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Simplewiki: https://huggingface.co/datasets/answerdotai/simplewiki

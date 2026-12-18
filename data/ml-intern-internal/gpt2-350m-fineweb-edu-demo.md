# ml-intern-internal/gpt2-350m-fineweb-edu-demo

## Resumen

`gpt2-350m-fineweb-edu-demo` es un modelo de lenguaje de tipo GPT-2-medium, con aproximadamente 355 millones de parametros, desarrollado por el autor `ml-intern-internal` dentro del programa ML Intern. Se trata de un entrenamiento desde cero (from-scratch) sobre el corpus FineWeb-Edu en su configuracion `sample-10BT`, empaquetado como un unico script reproducible de entrenamiento.

El modelo es relevante no por su rendimiento, sino como andamiaje (scaffold) reproducible y de bajo coste: la model card indica explicitamente que el run es de escala demostracion, con unos 500 millones de tokens de entrenamiento, aproximadamente el 1-2 % del presupuesto Chinchilla-optimal (~7B tokens) para este tamano. El autor advierte que la perdida de validacion final esperada ronda 3,3-3,8 y que las puntuaciones en benchmarks seran cercanas al azar.

La arquitectura, el pipeline de datos y la receta son los mismos que se escalarian a un run completo de 20B tokens; solo se reduce el presupuesto de tokens para caber en un presupuesto de computo de 3 dolares. En el momento de la ultima actualizacion (2026-12-18) el repositorio figura en estado de andamiaje, a la espera de que los pesos se publiquen al completarse el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2-medium (24 capas, d=1024, 16 cabezas, embeddings atados) |
| Parametros totales | ~355M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | ODC-BY |
| Formato de pesos | safetensors (bf16), con `config.json` y tokenizer |

## Arquitectura y entrenamiento

El modelo sigue la forma GPT-2-medium: 24 capas, dimension de modelo 1024, 16 cabezas de atencion, embeddings atados y vocabulario de 50257 tokens. Usa atencion causal SDPA, autocast en bf16 sin GradScaler y, de forma opcional, `torch.compile` para mejorar el rendimiento.

Los datos provienen de `HuggingFaceFW/fineweb-edu` (configuracion `sample-10BT`), en streaming, tokenizados con el tokenizador de GPT-2 y empaquetados con EOS en un memmap uint16, con un 2 % reservado para validacion. El optimizador es AdamW fusionado con betas (0,9, 0,95), weight decay 0,1 solo en parametros 2D y clipping de gradiente 1,0. El regimen de learning rate es 3e-4 de pico, con 200 pasos de warmup lineal y decaimiento coseno hasta el 10 %. El batch efectivo es de 262 000 tokens por paso (8 x 16 de micro-acumulacion x 2048). El run de demostracion consume unos 500M tokens, lo que corresponde a aproximadamente 1,05e18 FLOPs y unas 1,2 horas de A100, frente a las 60+ horas de A100 que requeriria el run completo de 20B tokens.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada a un prompt.
- Modelado de lenguaje y calculo de perplejidad, util para evaluar la receta de entrenamiento.
- Capacidad de completar secuencias dentro de la ventana de 2048 tokens.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking mode), vision, audio ni capacidades multimodales.
- Capacidades multilingues: no disponibles; el tokenizador de GPT-2 y el corpus FineWeb-Edu estan orientados principalmente al ingles.

## Casos de uso

- Validacion de recetas de preentrenamiento: el script permite reproducir el pipeline completo (`--smoke`, `--max-tokens`, `--compile`) para comprobar que la arquitectura, el empaquetado de datos y el optimizador funcionan de extremo a extremo antes de lanzar runs mayores.
- Estimacion de coste y throughput: el script imprime tok/s tras el paso 20, lo que permite extrapolar tiempo y coste en el hardware propio antes de comprometer un presupuesto de entrenamiento.
- Docencia e investigacion sobre scaling laws: el modelo sirve como punto de partida para estudiar la relacion entre tokens vistos, perdida de validacion y presupuesto computacional en un tamano de 355M parametros.
- Generacion de texto de baja exigencia en entornos de pruebas: puede usarse para probar pipelines de inferencia (tokenizacion, generacion, decodificacion) sin depender de modelos grandes, asumiendo calidad de texto muy limitada.
- Base para experimentos de ajuste fino controlados: al ser pequeno y de licencia permisiva, permite probar tecnicas de fine-tuning o cuantizacion en un entorno reproducible.
- Referencia de comparacion en estudios de datos: permite contrastar el efecto de distintos subconjuntos de FineWeb-Edu manteniendo arquitectura y receta fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones esperadas seran cercanas al azar y que la perdida de validacion final estimada se situa en el rango 3,3-3,8.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 0,7 GB de pesos mas el estado de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits (no documentada oficialmente) cabria en GPUs consumer modestas.
- GPU recomendadas para entrenamiento: A100-80GB (unas 1,2 horas para el run de 500M tokens) o L4-24GB (unas 4-5 horas segun la model card).
- GPU para inferencia: cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM, como RTX 3060 o superiores, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato publicado es safetensors y el codigo de entrenamiento usa PyTorch, `datasets`, `transformers` y `safetensors`.
- Latencia y throughput: no disponibles para inferencia; para entrenamiento la model card menciona que el script imprime tok/s medidos tras el paso 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpt2-350m-fineweb-edu-demo | ~355M | 2048 | ODC-BY | Repositorio en estado de andamiaje | Entrenado desde cero sobre FineWeb-Edu, run de demo |
| GPT-2 medium (OpenAI) | 355M | 1024 | MIT | Pesos publicos | Referencia clasica; entrenado sobre WebText |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos publicos | Suite de estudio de scaling con checkpoints intermedios |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Pesos publicos | Entrenado sobre corpus curado en multiples etapas |

La comparacion se basa en datos publicos de esos modelos; no se dispone de resultados de benchmarks del modelo descrito para contrastar rendimiento.

## Limitaciones y advertencias

- El repositorio esta en estado de andamiaje: los pesos solo se publicaran cuando finalice el entrenamiento, por lo que puede no haber artefactos utilizables en el momento de la consulta.
- El run es de escala demostracion (~500M tokens, 1-2 % del presupuesto Chinchilla-optimal), por lo que la calidad del texto generado sera muy baja y las puntuaciones en benchmarks cercanas al azar.
- Perdida de validacion esperada de 3,3-3,8, lo que implica un modelo practicamente no util para tareas reales de generacion.
- Sesgos conocidos: no documentados; al entrenarse sobre FineWeb-Edu, heredara los sesgos del corpus y del filtrado educativo.
- Riesgo de alucinacion: alto, dado el bajo presupuesto de entrenamiento.
- Limitaciones de idioma: no se documentan idiomas soportados; el tokenizador de GPT-2 y el corpus estan orientados al ingles.
- Restricciones de licencia: ODC-BY permite uso comercial con atribucion; debe conservarse la atribucion a FineWeb-Edu y a los autores del dataset.
- Caveat de produccion: los hiperparametros de learning rate, warmup y batch estan escalados para 355M y no estan verificados contra el paper de FineWeb; la propia model card lo advierte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/gpt2-350m-fineweb-edu-demo
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb: https://arxiv.org/abs/2406.17557
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern

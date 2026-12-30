# ml-intern-internal/gpt-fineweb-edu-50m

## Resumen

gpt-fineweb-edu-50m es un modelo de lenguaje pequeño de tipo GPT decoder-only, entrenado desde cero por el usuario ml-intern-internal sobre la configuración `sample-10BT` del conjunto de datos HuggingFaceFW/fineweb-edu, con tokenizador GPT-2 BPE. Se trata de la ejecución reducida de una petición original de preentrenar un GPT de 350M de parámetros sobre 20B de tokens: dado que el presupuesto disponible no cubría el coste completo (unos 4,2e19 FLOPs, aproximadamente 11 horas en 8×A100), el mismo pipeline se ejecutó a unos 50M de parámetros sobre unos 100M de tokens.

El modelo sigue una arquitectura transformer clásica de 8 capas, dimensión de modelo 512, 8 cabezas de atención y MLP de 4×, con embeddings atados, normalización pre-LN y atención SDPA. Su ventana de contexto es de 1024 tokens y el vocabulario de 50257 tokens. Es relevante como ejemplo reproducible de un pipeline de preentrenamiento completo (script `train.py`, registro con Trackio, publicación automática del checkpoint) más que como modelo competitivo en tareas reales.

Advertencia importante: según la propia model card, el repositorio contiene de momento únicamente los scripts de entrenamiento; no hay pesos entrenados publicados hasta que finalice una ejecución. El repositorio registra 0 descargas y 0 likes, y no cuenta con pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only, pre-LN, embeddings atados, atención SDPA |
| Parametros totales | Aproximadamente 50M (8 capas, d_model 512, 8 cabezas, MLP 4×) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador GPT-2 BPE, 50257 tokens) |
| Licencia | Apache-2.0 (pesos); datos FineWeb-Edu bajo ODC-BY |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`), aún no publicados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalización pre-LN, embeddings de entrada y salida atados (`head.weight` se omite porque comparte tensor con `wte.weight`) y atención implementada mediante SDPA. Consta de 8 capas, dimensión 512, 8 cabezas y una expansión MLP de 4×, lo que suma aproximadamente 50M de parámetros. El vocabulario es de 50257 tokens con BPE de GPT-2 y la ventana de contexto es de 1024 tokens. El script `train.py` admite los argumentos `--tokens`, `--d-model`, `--n-layer`, `--n-head` y `--ctx` para escalar la ejecución.

El entrenamiento se realizó sobre el flujo `sample-10BT` de FineWeb-Edu (`train`), con documentos empaquetados en bloques de 1024 tokens separados por EOS. Como conjunto de validación se reservaron los primeros 2000 documentos del flujo (unos 2M de tokens), nunca usados en entrenamiento. El optimizador es AdamW con beta 0,9/0,95, weight decay 0,1 sobre matrices, pico de learning rate 6e-4, 50 pasos de warmup y decaimiento coseno hasta el 10%. El batch efectivo es de 32 × 4 acumulaciones × 1024 tokens = 131072 tokens por paso, en precisión bf16 con autocast. No se menciona ningún tipo de ajuste posterior (RLHF, DPO) ni innovaciones técnicas destacables más allá del propio pipeline reproducible.

## Capacidades

- Generación de texto autoregresiva limitada a una ventana de 1024 tokens.
- Capacidad emergente de completar texto en inglés, dado el origen del corpus FineWeb-Edu (documentos educativos en inglés filtrados por el modelo de FineWeb-Edu).
- No hay soporte documentado de tool calling, function calling ni uso como agente.
- No hay modo de razonamiento explícito ni etiquetas think.
- No hay capacidades multimodales (visión, audio) ni de código especializadas.
- El tamaño de 50M y el volumen de 100M tokens de entrenamiento limitan severamente la coherencia y el conocimiento factual del modelo.

## Casos de uso

- Validación de pipelines de preentrenamiento: el script `train.py` permite ejecutar en una sola GPU una prueba end-to-end del flujo (tokenización, empaquetado, entrenamiento, registro y publicación del checkpoint) antes de lanzar ejecuciones mayores.
- Reproducción académica de bajo coste: sirve como base didáctica para mostrar el efecto de la escala en modelos GPT, comparando métricas a 50M/100M tokens frente a la especificación completa de 350M/20B tokens.
- Pruebas de integración con Trackio: el entrenamiento publica métricas en un dashboard de Trackio, útil para validar herramientas de observabilidad de entrenamientos con un modelo cuyo coste por ejecución es reducido.
- Experimentación con configuraciones de arquitectura: los flags de línea de comandos permiten variar d_model, número de capas, cabezas y contexto para estudiar ablaciones sin presupuesto relevante.
- Fine-tuning de demostración sobre textos propios: el tamaño de 50M permite ajustar el modelo completo en una única GPU consumer para prototipos de imitación de estilo o generación de texto en dominios estrechos.
- Generación de texto de baja latencia en entornos de prueba: al rondar 50M de parámetros, es viable como juguete de benchmarks de latencia y de despliegue en formatos de inferencia locales, con la caveat de su baja calidad.
- Investigación sobre el impacto de la calidad del corpus: al entrenarse exclusivamente con FineWeb-Edu, puede usarse para estudiar cómo afecta el filtrado educativo al comportamiento de un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de perplejidad, MMLU, HumanEval, GSM8K ni de ningún otro benchmark, y el repositorio no contiene pesos entrenados en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: con 50M de parámetros, un modelo en bf16 ocupa aproximadamente 100 MB, más el vocabulario (50257 × 512 ≈ 25,7M de parámetros adicionales atados, ya contados). El uso total con KV cache para 1024 tokens es de unos cientos de MB, por lo que cabe en cualquier GPU consumer, CPU o incluso en memoria compartida.
- GPU recomendadas para entrenamiento: la model card especifica una GPU de ~24 GB (A10G o superior) en bf16 para la configuración por defecto (≈100M tokens, ~760 pasos). Para reproducir el objetivo original (350M/20B) se requerirían 8 GPU de clase A100, según la propia model card.
- Compatibilidad con consumer GPU: sí, cualquier RTX con más de ~2 GB puede cargar y ejecutar el modelo en inferencia; para entrenar la configuración de 50M, una RTX 4090 (24 GB) es suficiente.
- Opciones de despliegue: el checkpoint, cuando exista, se carga con safetensors y el script `train.py`, por lo que la inferencia documentada es mediante PyTorch/Transformers personalizado. No hay conversiones publicadas a GGUF, ONNX, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-fineweb-edu-50m | ~50M | 1024 | no disponible | Apache-2.0 (pesos) | Scripts sí, pesos no publicados |
| GPT-2 small | 124M | 1024 | Perplejidad publicada en el paper | Apache-2.0 | Pesos disponibles |
| SmolLM2-135M | 135M | 8192 | Benchmarks publicados por Hugging Face | Apache-2.0 | Pesos disponibles |
| Qwen2.5-0.5B | 494M | 32768 | Benchmarks publicados | Apache-2.0 | Pesos disponibles |

No existen benchmarks publicados para gpt-fineweb-edu-50m, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. Frente a GPT-2 small o SmolLM2-135M, el modelo aquí descrito tiene menos del 40% de parámetros y un contexto de 1024 tokens frente a los 8192 de SmolLM2-135M, además de no tener pesos distribuidos.

## Limitaciones y advertencias

- No hay pesos entrenados publicados en el repositorio: la model card indica que el checkpoint se sube al final de una ejecución y que, hasta entonces, solo contiene scripts.
- El modelo ha visto aproximadamente 100M tokens frente a los 20B de la especificación original, por lo que su calidad esperada es muy inferior a la del modelo objetivo.
- Sesgos: al entrenarse con un subconjunto filtrado de FineWeb-Edu (texto educativo en inglés), es probable el sesgo anglocéntrico y la infrarrepresentación de otros idiomas y dominios, aunque no se documentan análisis al respecto.
- Riesgo elevado de alucinación y de incoherencia gramatical por la escala reducida y la ventana de 1024 tokens.
- Idiomas soportados no declarados; el tokenizador BPE de GPT-2 y el corpus en inglés apuntan a inglés como único idioma con comportamiento mínimamente utilizable.
- Licencia mixta: los pesos son Apache-2.0, pero los datos de entrenamiento FineWeb-Edu son ODC-BY y los datos subyacentes de Common Crawl tienen sus propios términos, que deben respetarse en caso de redistribución.
- No hay soporte de cuantización, tool calling ni despliegue en motores de producción (vLLM, llama.cpp) documentado.
- El código de entrenamiento publicado no dispone de soporte multi-GPU, por lo que escalar al objetivo de 350M/20B exige modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/gpt-fineweb-edu-50m
- Paper de FineWeb: https://arxiv.org/abs/2406.17557
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dashboard de entrenamiento en Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/gpt-fineweb-edu-pretrain-trackio
- Common Crawl: https://commoncrawl.org/
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern

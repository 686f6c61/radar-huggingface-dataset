# c1cc10/slm-italiano

## Resumen

SLM-italiano es un modelo de lenguaje de tipo decoder-only Transformer construido desde cero en Python/PyTorch por el desarrollador independiente c1cc10. Se trata de un proyecto educativo y de investigación cuyo objetivo es comprender cada componente de un modelo de lenguaje (atención, tokenizador BPE-SPM, bucle de entrenamiento con AdamW, pipeline de corpus y despliegue vía GGUF) antes de pasar al siguiente. El modelo está especializado exclusivamente en italiano y se publica en formato GGUF para su uso con llama.cpp.

Con aproximadamente 46 millones de parámetros en su configuración declarada (el repositorio de Hugging Face reporta 54.214.656 parámetros en safetensors), el modelo se sitúa en la categoría de pequeños modelos de lenguaje (SLM). El mejor checkpoint publicado, correspondiente a la ejecución número 7, alcanza una pérdida de validación de 2,8165 (perplejidad aproximada de 16,7) sobre un corpus de Wikipedia en italiano de unos 210 millones de tokens, complementado con datos de CulturaX IT filtrados.

Su relevancia radica en que es un ejemplo completo y reproducible de entrenamiento de un modelo desde cero con recursos mínimos: el archivo cuantizado Q8_0 ocupa solo 56 MB y puede ejecutarse en CPU sin GPU. No está pensado para competición con modelos de gran escala, sino como referencia didáctica y como base para experimentación en italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-norm, RoPE) |
| Parametros totales | 45.997.056 (~46M) segun model card; 54.214.656 segun safetensors del repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa seq-len 512, pero no se especifica la ventana maxima de inferencia) |
| Tipos de cuantizacion | Q8_0 (GGUF); fp16 en la conversion original; fp32 en PyTorch |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), PyTorch checkpoint (.pt), SentencePiece (.model) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con normalización previa (pre-norm) y embeddings posicionales rotatorios (RoPE). La atención es de producto escalar escalado con múltiples cabezas, implementada manualmente en `attention.py`. La capa feed-forward usa activación GELU y el modelo emplea weight tying entre la capa de embedding y la de salida. El tokenizador es un BPE-SPM de SentencePiece con un vocabulario de 16.000 tokens, entrenado específicamente para italiano.

El corpus de entrenamiento combina Wikipedia en italiano (unos 47,8 millones de tokens, ~200 MB) con CulturaX IT filtrado mediante un pipeline de cuatro etapas: filtro heurístico, clasificador fastText, deduplicación MD5 y filtrado por perplejidad (percentil 95) usando un checkpoint previo como scorer. El corpus total declarado es de aproximadamente 210 millones de tokens. El entrenamiento usa AdamW con un schedule de learning rate, checkpoints reanudables y un preset "medium" de 45,9M de parámetros con 30.000 pasos, batch de 32 y longitud de secuencia de 512. También existe un script de SFT (`train_sft.py`) que trabaja con pares prompt/completion en JSONL y pérdida enmascarada, aunque no se detalla si el checkpoint publicado incorpora esta fase.

## Capacidades

- Generación de texto en italiano: completado de frases y generación libre a partir de un prompt.
- Continuación de texto con temperatura configurable (por ejemplo, `--temp 0.8`) y control de longitud de salida.
- Modelo base sin ajuste por instrucciones: no se documenta soporte de chat, tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al italiano; no se declaran otros idiomas.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Inferencia en CPU sin GPU mediante llama.cpp, lo que lo hace desplegable en prácticamente cualquier máquina.

## Casos de uso

- Experimentación educativa: sirve para estudiar el funcionamiento interno de un Transformer completo (atención, RoPE, tokenizador, bucle de entrenamiento) sin necesidad de infraestructura de gran escala, ya que todo el código está en Python/PyTorch y es legible.
- Generación de texto italiano de bajo coste en el borde (edge): con solo 56 MB en Q8_0, puede ejecutarse en dispositivos con recursos limitados para completar frases o generar texto corto en italiano sin conexión.
- Pruebas de pipelines de datos: el repositorio incluye herramientas de filtrado de corpus (heurístico, fastText, deduplicación, PPL) que pueden reutilizarse para preparar datasets en italiano para otros modelos.
- Base para fine-tuning: al ser un modelo pequeño con licencia MIT, es adecuado como punto de partida para ajuste supervisado en dominios concretos (por ejemplo, texto literario o documentación técnica) con recursos mínimos.
- Evaluación de tokenizadores: el tokenizador BPE-SPM de 16.000 tokens permite comparar estrategias de segmentación para italiano frente a tokenizadores multilingües más grandes.
- Docencia y demostraciones: su reducido tamaño y su despliegue con llama.cpp lo hacen idóneo para talleres donde se explique cómo funciona un modelo de lenguaje de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El único dato de rendimiento declarado es la pérdida de validación del mejor checkpoint (Run #7 shard 3): 2,8165, equivalente a una perplejidad aproximada de 16,7. El checkpoint de la ejecución número 4 tenía una pérdida de validación de 3,5861.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el archivo Q8_0 ocupa 56 MB y en fp32 el modelo ronda los 175 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU con llama.cpp. Cualquier GPU moderna (incluso integradas) puede ejecutarlo.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada; también en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: llama.cpp (recomendado, binarios para Windows, macOS y Linux), Python con PyTorch y SentencePiece para cargar el checkpoint `.pt`.
- Latencia y throughput: no se publican datos concretos; por el tamaño del modelo, la generación en CPU es viable para textos cortos (200 tokens en segundos), aunque no se dispone de cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SLM-italiano (c1cc10) | ~46M | no disponible | Italiano | MIT | GGUF, .pt |
| SmolLM-135M (HuggingFace) | 135M | 2.048 tokens | Ingles (principalmente) | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1.100M | 2.048 tokens | Ingles (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Multilingue (incluye italiano) | Apache 2.0 | safetensors, GGUF |

Los modelos comparables de la tabla son de mayor tamaño y están entrenados con volúmenes de datos muy superiores; SLM-italiano no pretende competir con ellos en calidad, sino ofrecer un ejemplo reproducible y ligero centrado en italiano. No se dispone de datos de benchmarks comparativos publicados para SLM-italiano.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable; está pensado para continuación de texto.
- Riesgo elevado de alucinación y de generar texto incoherente, dado su tamaño reducido y su perplejidad de validación (~16,7).
- Ventana de contexto limitada: el entrenamiento usa secuencias de 512 tokens y no se documenta la longitud máxima soportada en inferencia.
- Entrenado exclusivamente en italiano; no se garantiza un comportamiento correcto en otros idiomas.
- Posibles sesgos heredados de Wikipedia y CulturaX IT, sin que se documenten procesos de mitigación.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la calidad o idoneidad del modelo para producción.
- El corpus y los checkpoints están en evolución (ejecuciones #4, #5, #7); los resultados pueden variar entre versiones.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/c1cc10/slm-italiano
- Documentación del proyecto: https://c1cc10.github.io/slm/
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp/releases
- PyTorch (instalación): https://pytorch.org/get-started/locally/
- Python: https://www.python.org/downloads/

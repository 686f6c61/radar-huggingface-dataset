# apple/dStreamer

## Resumen

DStreamer es un conjunto de checkpoints "drafter" publicados por Apple (Apple AIML Research) para su método de decodificación especulativa basada en difusión, presentado en el artículo *DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR*. No es un modelo generativo autónomo: es un adaptador ligero que se acopla al modelo objetivo Qwen/Qwen3-4B y que lee su caché KV para proponer una ventana completa de tokens en una sola pasada, sin necesidad de un modelo borrador separado ni de una caché KV propia del borrador.

El repositorio incluye dos variantes: `qwen3-4b-k4`, un adaptador de 8 capas con ventana de 4 tokens orientado a vLLM y decodificación en PyTorch, y `qwen3-4b-gru-k16`, un adaptador de 4 capas con cabeza de borrador GRU y ventana de 16 tokens orientado a MLX sobre Apple silicon. El entrenamiento se realiza en tres etapas (inicialización por difusión, destilación de consistencia y RL alineado con la aceptación), y la salida es idéntica a la que produciría el modelo objetivo por sí mismo, es decir, la decodificación es sin pérdida.

Su relevancia es doble: por un lado ataca el coste de latencia en serving de LLM sin sacrificar exactitud; por otro, introduce un mecanismo de RLVR (reinforcement learning with verifiable rewards) en línea que permite seguir entrenando el borrador durante el servicio. El tamaño del repositorio es de 0,7 GB y la licencia es específica de Apple (apple-amlr), no estándar de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificación especulativa basada en difusión sobre un transformer objetivo (Qwen3-4B); variante con cabeza GRU en el checkpoint k16 |
| Parametros totales | No disponible (el repositorio pesa 0,7 GB e incluye dos adaptadores; no se desglosa el número de parámetros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el modelo objetivo es Qwen3-4B (contexto nativo de Qwen3-4B, no especificado en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen como `adapter.pt` y `head.pt` en PyTorch; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (heredados del modelo objetivo Qwen3-4B, no declarados en la model card) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr); el código del repositorio usa Apple Sample Code License |
| Formato de pesos | PyTorch (`adapter.pt`, `head.pt`) y `config.json`; integración con vLLM y MLX |

## Arquitectura y entrenamiento

DStreamer es un método de decodificación especulativa sin pérdida basado en difusión. En lugar de entrenar un modelo borrador independiente (como en EAGLE o Medusa), entrena un adaptador pequeño que consume la caché KV del modelo objetivo y genera una ventana completa de tokens candidatos en una sola pasada. Esto elimina la necesidad de mantener una segunda caché KV y reduce el coste de memoria asociado a los esquemas clásicos de speculative decoding. El checkpoint `qwen3-4b-k4` usa un adaptador de 8 capas con ventana de 4 tokens; el `qwen3-4b-gru-k16` usa un adaptador de 4 capas con cabeza GRU y ventana de 16 tokens, pensado para MLX en Apple silicon.

El entrenamiento consta de tres etapas: (1) inicialización por difusión, (2) destilación de consistencia y (3) aprendizaje por refuerzo alineado con la aceptación, que recompensa los borradores que el modelo objetivo acepta. El artículo menciona además RLVR en modo `frozen` y `online`, lo que permite ajustar el borrador contra recompensas verificables durante el servicio. La garantía clave es que la salida final coincide exactamente con la del modelo objetivo: el borrador solo acelera, no altera la distribución. El formato de chat indicado es el de Qwen3-4B en modo no-thinking.

## Capacidades

- Aceleración de decodificación sin pérdida sobre Qwen/Qwen3-4B: la salida es idéntica a la del modelo objetivo.
- Borrador de ventana completa (4 tokens en `k4`, 16 tokens en `gru-k16`) en una sola pasada, leyendo la caché KV del objetivo.
- Integración con vLLM para serving en GPU (script `run_dstreamer_vllm.sh` con soporte de CUDA graphs).
- Integración con MLX para inferencia en Apple silicon (script `benchmark_rnn_head.py`).
- Soporte de RLVR en modo `frozen` y `online` para seguir entrenando el borrador.
- No aporta capacidades generativas propias: hereda las del modelo objetivo Qwen3-4B (texto, razonamiento, código, matemáticas, multilingüismo, tool calling), pero no se documentan en esta model card.
- No se declaran capacidades de visión, audio ni thinking mode en el adaptador.

## Casos de uso

- Serving de alta throughput con vLLM: desplegar Qwen3-4B con el adaptador `qwen3-4b-k4` para reducir la latencia por token en cargas de chat, manteniendo exactamente la misma salida que el modelo base.
- Inferencia local en Mac con Apple silicon: usar `qwen3-4b-gru-k16` con MLX para acelerar la generación en portátiles y equipos de sobremesa Apple, donde el coste de un modelo borrador adicional sería prohibitivo.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye scripts de benchmark (`benchmark_rnn_head.py`) y prompts de ejemplo (GSM8K) para comparar velocidad frente a decodificación autoregresiva estándar.
- Investigación en RL para decodificación: el modo RLVR `online` permite experimentar con ajuste del borrador durante el servicio, útil para estudiar alineación de aceptación en producción.
- Reducción de coste en pipelines de generación de código o matemáticas: al heredar el comportamiento de Qwen3-4B y acelerar la decodificación, encaja en tareas de generación larga donde la latencia domina el coste.
- Prototipado de sistemas de agentes con Qwen3-4B: el adaptador acelera las llamadas multi-turno sin cambiar el comportamiento del modelo objetivo, lo que simplifica la validación frente a esquemas con borradores separados.
- Despliegue en entornos con restricciones de memoria: al no requerir una segunda caché KV, el adaptador reduce la huella de memoria frente a speculative decoding clásico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub para benchmarks y experimentos, pero no incluye cifras de throughput, latencia ni tasas de aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo objetivo Qwen3-4B y del backend (vLLM o MLX).
- GPU recomendadas: no especificadas. El adaptador `k4` está pensado para vLLM con CUDA graphs, lo que sugiere GPUs NVIDIA (A100, H100, L40S, RTX 4090, etc.), pero no se confirma.
- Compatibilidad con GPU de consumo: probable para Qwen3-4B en cuantización adecuada, pero el adaptador se distribuye en PyTorch sin cuantizaciones documentadas; no confirmado.
- Apple silicon: el checkpoint `qwen3-4b-gru-k16` está diseñado para MLX, por lo que requiere un Mac con chip Apple (M1 o posterior) y `mlx`/`mlx-lm`.
- Opciones de despliegue: vLLM (script `vllm-port/scripts/run_dstreamer_vllm.sh`) y MLX (`mlx_port/inference/benchmark_rnn_head.py`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apple/dStreamer (k4 y gru-k16) | Adaptador de decodificación especulativa para Qwen3-4B | No disponible (repo 0,7 GB) | No disponible | apple-amlr | Hugging Face + GitHub |
| EAGLE / EAGLE-2 | Decodificación especulativa con borrador entrenado | Depende del modelo base | Depende del modelo base | Varía por implementación | Repositorios de investigación |
| Medusa | Cabezas de decodificación especulativa | Depende del modelo base | Depende del modelo base | Varía por implementación | Repositorios de investigación |
| Qwen/Qwen3-4B (modelo base) | LLM transformer denso | 4B | No disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a tipo de técnica, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen/Qwen3-4B como modelo objetivo y el código del repositorio `apple-aiml-research/ml-dStreamer` para funcionar.
- La licencia apple-amlr es específica de Apple y no es una licencia de código abierto estándar; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- Solo se documenta el formato de chat no-thinking de Qwen3-4B; no se garantiza compatibilidad con el modo thinking.
- No se documentan idiomas soportados, sesgos ni tasas de alucinación del adaptador; estos dependen íntegramente del modelo objetivo.
- El checkpoint `gru-k16` está orientado a MLX/Apple silicon; el `k4` a vLLM/PyTorch. Usar el checkpoint equivocado con el backend equivocado no está soportado por la documentación.
- No se publican benchmarks ni cifras de latencia/throughput, por lo que la ganancia real de velocidad debe medirse en cada despliegue.
- El artículo asociado aparece como "link to follow": la referencia bibliográfica completa no está disponible todavía.
- La licencia del código (Apple Sample Code License) y la de los pesos (apple-amlr) son distintas; hay que cumplir ambas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apple/dStreamer
- Repositorio de código: https://github.com/apple-aiml-research/ml-dStreamer
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: *DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR* (enlace pendiente de publicación según la model card)
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face

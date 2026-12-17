# apple/dStreamer

## Resumen

dStreamer es un método de decodificación especulativa basada en difusión desarrollado por Apple, publicado como adaptador sobre el modelo Qwen/Qwen3-4B. Su drafter es un adaptador pequeño que lee la caché KV del modelo objetivo y redacta una ventana completa de tokens en una sola pasada, sin necesidad de mantener una caché KV propia para el drafter. La decodificación es sin pérdida: la salida es idéntica a la que produciría el modelo objetivo por sí solo.

El adaptador se entrena mediante inicialización por difusión, destilación de consistencia y aprendizaje por refuerzo alineado con la aceptación (acceptance-aligned RL). Además del modo congelado para servir, la variante DStreamer++ actualiza el drafter en línea durante el entrenamiento con RLVR, manteniendo la exactitud de las muestras de la política y logrando una aceleración de extremo a extremo de 1,93–2,15× sobre Qwen3-4B, 8B y 14B.

Es relevante porque propone una alternativa a métodos como EAGLE-3 o DFlash que elimina la caché KV del drafter y ofrece hasta 3,8× de rendimiento agregado bajo vLLM con batching continuo en GSM8K, manteniendo la distribución de salida del modelo objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de difusión sobre Qwen3-4B (target); 8 capas para la variante k4, 4 capas con cabeza GRU para la variante k16 |
| Parámetros totales | No disponible (el repo ocupa 0,7 GB; el modelo base Qwen3-4B tiene ~4B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Qwen3-4B) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apple-amlr (Apple Machine Learning Research Model License); código bajo Apple Sample Code License |
| Formato de pesos | `adapter.pt`, `head.pt` y `config.json` (PyTorch); inferencia vía vLLM y MLX |

## Arquitectura y entrenamiento

dStreamer es un método de decodificación especulativa sin pérdida basado en difusión. El drafter es un adaptador que lee la caché KV del modelo objetivo y propone una ventana de tokens en una sola pasada, por lo que no requiere una caché KV propia del drafter. Se ofrecen dos checkpoints: `qwen3-4b-k4` (adaptador de 8 capas, ventana de 4 tokens, para vLLM/PyTorch/RLVR) y `qwen3-4b-gru-k16` (adaptador de 4 capas con cabeza GRU, ventana de 16 tokens, para MLX en Apple silicon).

El entrenamiento combina inicialización por difusión, destilación de consistencia y aprendizaje por refuerzo alineado con la aceptación. La variante DStreamer++ actualiza el drafter en línea durante el RLVR sobre los mismos rollouts, de modo que las muestras siguen siendo exactas respecto a la política actual y el rendimiento de la política final se preserva. El modelo objetivo es Qwen/Qwen3-4B en formato de chat no-thinking.

## Capacidades

- Decodificación especulativa sin pérdida: la salida es idéntica a la del modelo objetivo Qwen3-4B.
- Aceleración de serving con vLLM y batching continuo (hasta 3,8× de rendimiento agregado en GSM8K).
- Aceleración de entrenamiento RLVR en línea (1,93–2,15× de extremo a extremo en Qwen3-4B, 8B y 14B).
- Soporte en Apple silicon mediante MLX (variante con cabeza GRU y ventana de 16 tokens).
- Integración con PyTorch para decodificación e investigación.
- Modos de entrenamiento `--mode ar | frozen | online` para RLVR.
- Capacidades heredadas del modelo objetivo Qwen3-4B (generación de texto, razonamiento, código, matemáticas), aunque la model card no las detalla explícitamente.

## Casos de uso

- Serving de alta concurrencia con vLLM: el adaptador se acopla al modelo objetivo para reducir la latencia por petición manteniendo la distribución de salida exacta, útil en entornos con concurrencias de 64 a 1024.
- Entrenamiento RLVR en línea: DStreamer++ actualiza el drafter durante el entrenamiento para mantener la aceleración a medida que la política cambia, con 1,93–2,15× de mejora de extremo a extremo.
- Investigación en decodificación especulativa: sirve como banco de pruebas para comparar frente a EAGLE-3 y DFlash en términos de frontera de rendimiento.
- Inferencia en Apple silicon: la variante `qwen3-4b-gru-k16` permite acelerar la decodificación en chips M-series mediante MLX.
- Evaluación de métodos de difusión para LLM: el checkpoint k4 con ventana de 4 tokens permite estudiar el compromiso entre tamaño de ventana y tasa de aceptación.
- Pipelines de generación de código o matemáticas: al acelerar la decodificación sobre Qwen3-4B sin alterar la salida, es adecuado para tareas donde la exactitud de la distribución importa.

## Benchmarks y rendimiento

| Benchmark / escenario | Resultado |
|---|---|
| Serving vLLM, Qwen3-4B, GSM8K (concurrencia 64–1024) | Hasta 3,8× de rendimiento agregado frente a decodificación autorregresiva; traza la frontera exterior frente a EAGLE-3 y DFlash (tamaños de bloque 4 y 16) |
| RLVR en línea, Qwen3-4B / 8B / 14B | 1,93–2,15× de aceleración de extremo a extremo, con calidad de política final preservada |
| Caché KV del drafter | Cero (el adaptador lee la caché KV del modelo objetivo) |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de checkpoints ocupa 0,7 GB y el modelo objetivo Qwen3-4B requiere aproximadamente 8–10 GB en FP16/BF16, menos con cuantización.
- GPU recomendadas: no disponibles en la información; la model card menciona vLLM con CUDA graphs y MLX en Apple silicon.
- Compatibilidad con GPU de consumo: no disponible explícitamente; Qwen3-4B es viable en GPUs de consumo con cuantización, pero no se detalla para el adaptador.
- Opciones de despliegue: vLLM (script `run_dstreamer_vllm.sh`), PyTorch, MLX en Apple silicon.
- Latencia y throughput: hasta 3,8× de rendimiento agregado en vLLM/GSM8K; 1,93–2,15× en RLVR; no se detallan latencias absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| dStreamer (sobre Qwen3-4B) | Adaptador de decodificación especulativa por difusión | No disponible (repo 0,7 GB) | Heredado de Qwen3-4B | Hasta 3,8× throughput agregado en vLLM/GSM8K; 1,93–2,15× en RLVR | apple-amlr |
| EAGLE-3 | Decodificación especulativa | No disponible | No disponible | Referencia comparativa en la frontera de serving | No disponible |
| DFlash (bloques 4 y 16) | Decodificación especulativa | No disponible | No disponible | Referencia comparativa en la frontera de serving | No disponible |

## Limitaciones y advertencias

- La salida es sin pérdida respecto a Qwen3-4B, pero depende del formato de chat no-thinking del modelo objetivo.
- La licencia apple-amlr puede imponer restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- El código del repositorio usa la Apple Sample Code License, distinta de la licencia de los pesos.
- No se dispone de datos sobre sesgos, idiomas soportados ni tasas de alucinación del adaptador.
- El rendimiento reportado se limita a GSM8K y RLVR; no hay datos publicados para otras tareas.
- La variante k16 con cabeza GRU está orientada a MLX en Apple silicon; la variante k4 es la indicada para vLLM y RLVR.
- No se detallan requisitos de VRAM ni compatibilidad con GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/apple/dStreamer
- Paper arXiv: https://arxiv.org/abs/2612.04814
- Repositorio GitHub: https://github.com/apple-aiml-research/ml-dStreamer
- Blog interactivo: https://apple-aiml-research.github.io/ml-dStreamer/
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B

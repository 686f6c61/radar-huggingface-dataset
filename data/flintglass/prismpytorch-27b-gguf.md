# flintglass/PrismPyTorch-27B-GGUF

## Resumen

PrismPyTorch-27B-GGUF es la distribución en formato GGUF (cuantización Q4_K_M, 15,59 GB) del modelo flintglass/PrismPyTorch-27B, un ajuste fino con LoRA PEFT sobre Qwen/Qwen3.8-27B orientado a programación de sistemas de deep learning en PyTorch 2.x. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0, con un total de 26.895.998.464 parámetros.

El modelo está entrenado sobre el corpus sintético flintglass/PrismPyTorch-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado mediante ejecución real de comprobaciones de forward en CPU con PyTorch 2.x y de backward con autograd (formas exactas de tensores, preservación de dtype y device, estabilidad numérica, torch.allclose frente a implementaciones de referencia y gradientes finitos sin NaN). El objetivo es especializar al modelo base en la escritura de módulos y algoritmos de tensor autocontenidos en memoria.

Su relevancia radica en que mejora al modelo base en la tarea objetivo: pasa de 48,40 % a 50,60 % de Pass@1 en el conjunto hard_test (n=500), reduce un 2,8 % los tokens de salida medios y se distribuye en GGUF Q4_K_M para su uso con llama.cpp y Ollama. La longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B; detalles de capas y atención no disponibles) |
| Parámetros totales | 26.895.998.464 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de arranque usa -c 8192) |
| Tipos de cuantización | Q4_K_M (único archivo publicado: PrismPyTorch-27B-Q4_K_M.gguf, 15,59 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización de Qwen/Qwen3.8-27B); el adaptador LoRA PEFT original está en flintglass/PrismPyTorch-27B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta mediante un adaptador LoRA PEFT (flintglass/PrismPyTorch-27B, Wave 60). El entrenamiento se realiza exclusivamente sobre flintglass/PrismPyTorch-Hard-Corpus, un corpus sintético generado con google/gemma-4-26b-a4b-it y verificado en ejecución con arneses de forward en CPU con PyTorch 2.x y de backward con autograd. La selección del checkpoint es estricta sobre validación (best_epoch=1). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, RLHF o DPO.

La innovación técnica destacable es la verificación por ejecución: cada solución del corpus se valida con comprobaciones de forma de tensores, dtype/device, estabilidad numérica, torch.allclose frente a implementaciones ingenuas de referencia y gradientes finitos no NaN, tanto en conjuntos visibles como en conjuntos ocultos adversariales. La cuantización Q4_K_M reduce el modelo a 15,59 GB para inferencia local. El modelo no emplea extensión CUDA/Triton ni E/S a disco en los benchmarks.

## Capacidades

- Generación de código PyTorch 2.x: módulos en memoria, operaciones con tensores, capas, funciones de pérdida y algoritmos numéricos.
- Verificación de correctitud numérica: comparación con implementaciones de referencia mediante torch.allclose y comprobación de gradientes finitos.
- Conocimiento de autograd: backward pass, gestión de dtype y device, estabilidad numérica.
- Ajuste al estilo de respuesta concisa (reducción del 2,8 % de tokens de salida frente al modelo base).
- Conversacional (etiqueta conversational en el Hub), orientado a instrucciones técnicas.
- Compatible con llama.cpp y Ollama, y con endpoints compatibles (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de módulos PyTorch: el modelo produce clases nn.Module y funciones de tensor autocontenidas en memoria que se verifican con forward y backward en CPU antes de integrarlas en un repositorio.
- Revisión de código de deep learning: dado un fragmento de PyTorch, el modelo puede reescribirlo preservando dtype y device y comprobando estabilidad numérica con torch.allclose.
- Educación y formación técnica: explicación de mecanismos de autograd y verificación de gradientes con ejemplos ejecutables en CPU sin GPU.
- Generación de pruebas unitarias numéricas: creación de tests que comparan una implementación con una referencia ingenua y comprueban que los gradientes son finitos.
- Prototipado en portátiles: el GGUF Q4_K_M de 15,59 GB permite ejecutar el modelo en hardware consumer con llama.cpp u Ollama mediante `ollama run hf.co/flintglass/PrismPyTorch-27B-GGUF:Q4_K_M`.
- Servicio local de asistencia a código: despliegue con `llama-server -hf flintglass/PrismPyTorch-27B-GGUF:Q4_K_M --port 8080 -c 8192` para consultas de programación en un equipo de desarrollo.
- Evaluación de pipelines de verificación: uso del modelo para generar candidatos que alimenten un arnés de ejecución y se filtren automáticamente por correctitud numérica.

## Benchmarks y rendimiento

Resultados del conjunto hard_test (n=500) publicados por el autor:

| Modelo | All-PyTorch Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 59,40 % | 98,0 % | 81,4 % | 59,4 % | 1181,4 |
| DeepSeek-V3.2 | 53,00 % | 99,0 % | 79,0 % | 53,0 % | 1046,8 |
| PrismPyTorch-27B | 50,60 % | 77,8 % | 68,2 % | 50,6 % | 960,3 |
| Qwen/Qwen3.8-27B (base) | 48,40 % | 77,4 % | 65,8 % | 48,4 % | 987,9 |
| GPT-OSS-120B | 39,80 % | 59,4 % | 51,8 % | 39,8 % | 1784,3 |
| Qwen3.8-27B | 39,20 % | 76,2 % | 58,8 % | 39,2 % | 1436,8 |
| Qwen3.6-35B-A3B | 29,80 % | 67,2 % | 46,6 % | 29,8 % | 1530,1 |

Mejora respecto al modelo base: +2,20 puntos en Pass@1, +2,4 puntos en tasa visible, +2,2 puntos en tasa oculta y reducción del 2,8 % en tokens de salida medios.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 15,59 GB; se necesita aproximadamente 16-17 GB de VRAM para cargar los pesos, más overhead de contexto KV y activaciones.
- GPU recomendadas: GPUs con 24 GB o más (RTX 4090, RTX A5000, A100 40/80 GB, H100) para cargar el GGUF completo con margen; con menos de 16 GB hay que recurrir a offloading parcial a RAM/CPU.
- GPU consumer: encaja en RTX 4090 (24 GB) y GPUs de 24 GB como RX 7900 XTX; en GPUs de 12 GB requiere descarga parcial a CPU y puede degradar la latencia.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/flintglass/PrismPyTorch-27B-GGUF:Q4_K_M`); el adaptador PEFT original puede usarse con transformers y, presumiblemente, vLLM o TGI (no verificado en la información).
- Latencia y throughput: no disponibles; el ejemplo usa una ventana de contexto de 8192 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 hard_test | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| PrismPyTorch-27B-GGUF | 26,9B densos | No disponible | 50,60 % | Apache-2.0 | GGUF Q4_K_M y LoRA PEFT |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | 48,40 % | Apache-2.0 | Transformers, GGUF |
| Gemma-4-31B-IT | 31B | No disponible | 59,40 % | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 53,00 % | No disponible | No disponible |

La comparativa se limita a dos métricas (tarea especializada) porque el modelo está orientado a programación PyTorch y no hay datos de benchmarks generales publicados en la información disponible.

## Limitaciones y advertencias

- Sesgos: no hay evaluación de sesgos; el modelo hereda el comportamiento del modelo base Qwen/Qwen3.8-27B.
- Alucinación: los benchmarks son auto-contenidos y sintéticos; el rendimiento fuera del dominio (código PyTorch autocontenido) no se ha medido, por lo que la calidad en otras tareas no está verificada.
- Alcance técnico del corpus: no cubre extensiones CUDA/Triton ni E/S a disco; las respuestas pueden ser insuficientes en esos escenarios.
- Error en el archivo de pruebas del autor: una fila de la tabla etiqueta Qwen3.8-27B (base) con pass@1 39,20 % en una de las filas frente a 48,40 % en otra; hay que tratar esos números con cautela.
- Contexto: no se especifica la longitud máxima de atención de esta cuantización; el ejemplo usa 8192 tokens.
- Calidad de la cuantización: Q4_K_M introduce pérdida de precisión respecto al LoRA PEFT original; el autor no publica métricas de degradación por cuantización.
- Reputación del repo: 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente y no ha sido validada por la comunidad.
- Idiomas: no confirmados; puede tener un comportamiento inferior fuera del inglés.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe cumplir su propia licencia (no detallada aquí).

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismPyTorch-27B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismPyTorch-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

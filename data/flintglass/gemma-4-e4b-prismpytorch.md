# flintglass/Gemma-4-E4B-PrismPyTorch

## Resumen

Gemma-4-E4B-PrismPyTorch es un adaptador LoRA PEFT, publicado bajo licencia Apache-2.0, que especializa el modelo base `google/gemma-4-e4b-it` en sistemas de aprendizaje profundo con PyTorch 2.x. Lo desarrolla el usuario flintglass (linaje "Wave 60") y se entrena sobre el corpus sintético `flintglass/PrismPyTorch-Hard-Corpus`, generado con `google/gemma-4-26b-a4b-it` y validado mediante ejecución real en CPU con comprobaciones de forward y backward de autograd.

La aportación principal es la verificación ejecutiva: cada solución del dataset se ejecuta y se valida (formas de tensores exactas, preservación de dtype y dispositivo, estabilidad numérica, `torch.allclose` frente a implementaciones de referencia y gradientes finitos sin NaN) tanto en suites visibles como en ocultas adversariales. El adaptador ocupa 0,3 GB y modifica un modelo base de la familia Gemma-4 en su variante E4B, orientada a despliegue en el borde.

Es relevante porque demuestra una mejora medible y reproducible sobre el modelo base en una tarea técnica concreta: el Pass@1 en tareas de PyTorch pasa del 14,20 % al 31,60 % (+17,40 puntos), con una reducción del 42,6 % en tokens de salida generados. También incluye un GGUF Q4_K_M independiente de 4,94 GB para llama.cpp y Ollama.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; los parámetros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en el repositorio hermano `Gemma-4-E4B-PrismPyTorch-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en el repositorio cuantizado |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con PEFT sobre `google/gemma-4-e4b-it`. No se especifican detalles internos del transformer base (número de capas, dimensión, mecanismo de atención), por lo que no se pueden confirmar innovaciones de arquitectura del modelo subyacente.

El entrenamiento usa exclusivamente `flintglass/PrismPyTorch-Hard-Corpus`, un corpus sintético generado con `google/gemma-4-26b-a4b-it` (también Apache-2.0) y filtrado mediante un arnés de ejecución en PyTorch 2.x sobre CPU: se comprueban forward y backward de autograd, formas exactas de tensores, preservación de dtype y dispositivo, estabilidad numérica, coincidencia con `torch.allclose` frente a referencias ingenuas y gradientes finitos. La selección de checkpoint se hizo solo con el conjunto de validación (`best_epoch=1`). No se indica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de módulos y algoritmos de PyTorch 2.x puros, en memoria, sin extensiones CUDA/Triton C++ ni E/S a disco.
- Implementación de operaciones de tensores, autograd y comprobaciones de gradientes.
- Producción de código con verificación ejecutiva implícita en el entrenamiento (forward y backward).
- Reducción de la verbosidad: los promedios de tokens pasan de 1767,3 a 1013,7 en la suite de evaluación.
- Capacidades heredadas del modelo base Gemma-4-E4B-IT: no disponibles en la model card.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de módulos de PyTorch para pruebas unitarias: el modelo produce implementaciones de operaciones de tensores que se pueden ejecutar en un arnés de CPU y comparar con referencias, lo que encaja con su entrenamiento verificado con `torch.allclose`.
- Asistente de código en entornos de I+D sin GPU: el adaptador de 0,3 GB sobre un modelo E4B se puede cargar en CPU con PyTorch 2.x y usarse para resolver ejercicios de autograd y estabilidad numérica.
- Despliegue en el borde con llama.cpp u Ollama: el GGUF Q4_K_M de 4,94 GB permite inferencia local en equipos modestos para generación de código PyTorch.
- Aumento de datos para entrenamiento de modelos de código: el modelo puede generar soluciones candidatas que después se filtran con un arnés de ejecución (forward + backward) y se incorporan a corpus supervisados.
- Revisión de gradientes y errores de dtype: el modelo se orienta a señalar problemas de preservación de dtype/dispositivo y gradientes no finitos, un caso concreto para herramientas de análisis estático.
- Evaluación de calidad de código matemático: útil como referencia comparativa frente al modelo base en tareas de implementación de algoritmos, gracias a la mejora medible de 14,20 % a 31,60 % de Pass@1.
- Integración en pipelines de CI para experimentos reproducibles: el adaptador se puede cargar con `PeftModel.from_pretrained` y evaluar sobre suites propias con tests visibles y ocultos.

## Benchmarks y rendimiento

Datos publicados en la model card (suite `hard_test`, n=500, mismo test para modelo base y adaptador):

| Modelo | All-PyTorch Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 59,40 % | 98,0 % | 81,4 % | 59,4 % | 1181,4 |
| DeepSeek-V3.2 | 53,00 % | 99,0 % | 79,0 % | 53,0 % | 1046,8 |
| GPT-OSS-120B | 39,80 % | 59,4 % | 51,8 % | 39,8 % | 1784,3 |
| Qwen3.8-27B | 39,20 % | 76,2 % | 58,8 % | 39,2 % | 1436,8 |
| Gemma-4-E4B-PrismPyTorch | 31,60 % | 67,2 % | 45,8 % | 31,6 % | 1013,7 |
| Qwen3.6-35B-A3B | 29,80 % | 67,2 % | 46,6 % | 29,8 % | 1530,1 |
| Gemma-4-E4B-IT (base) | 14,20 % | 34,8 % | 23,2 % | 14,2 % | 1767,3 |

Mejora del adaptador sobre el base: +17,40 puntos en Pass@1, +22,6 puntos en tasa visible, +17,4 puntos en tasa oculta y reducción del 42,6 % en tokens promedio.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. El adaptador LoRA ocupa 0,3 GB y el GGUF Q4_K_M del repositorio hermano 4,94 GB, lo que da una estimación de memoria total cercana a 5 GB en cuantización Q4_K_M para el modelo fusionado.
- GPU recomendadas: no disponibles. Por el tamaño del modelo base E4B, cabría esperar que se ejecute en GPU de consumo, pero la información no lo confirma.
- Despliegue: soportado mediante `transformers` + `peft` en PyTorch, y mediante llama.cpp u Ollama con el GGUF Q4_K_M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pass@1 All-PyTorch | Visible | Hidden | Avg Tokens | Licencia |
|---|---|---:|---:|---:|---:|---|
| Gemma-4-31B-IT | base, 31B | 59,40 % | 81,4 % | 59,4 % | 1181,4 | Apache-2.0 |
| DeepSeek-V3.2 | base, MoE | 53,00 % | 79,0 % | 53,0 % | 1046,8 | no disponible |
| Qwen3.8-27B | base, 27B | 39,20 % | 58,8 % | 39,2 % | 1436,8 | no disponible |
| Gemma-4-E4B-PrismPyTorch | LoRA sobre E4B | 31,60 % | 45,8 % | 31,6 % | 1013,7 | Apache-2.0 |
| Qwen3.6-35B-A3B | base, MoE 35B-A3B | 29,80 % | 46,6 % | 29,8 % | 1530,1 | no disponible |

La comparativa es asimétrica en tamaño: el adaptador queda por detrás de modelos de 27B-31B y de DeepSeek-V3.2 en Pass@1, pero supera a Qwen3.6-35B-A3B y al modelo base Gemma-4-E4B-IT, con un coste de computación menor.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada.
- Alucinación: riesgo esperable en generación de código sin ejecución; la tarjeta lo mitiga parcialmente con entrenamiento verificado, pero no elimina errores.
- Alcance restringido: los benchmarks cubren módulos PyTorch en memoria, sin extensiones CUDA/Triton C++ ni E/S a disco.
- Idiomas: no disponibles.
- Licencia: Apache-2.0 tanto en adaptador como en el corpus; el uso comercial no parece restringido, pero debe verificarse la licencia del modelo base `google/gemma-4-e4b-it` en su propia ficha.
- Corpus sintético: los datos de entrenamiento provienen de generación sintética con `google/gemma-4-26b-a4b-it`, lo que puede introducir sesgos de distribución y de estilo limitados a ese generador.
- Checkpoint único: la selección se realizó con `best_epoch=1`, sin más épocas documentadas.
- Hygiene de 67,2 %: un tercio de las salidas no supera las comprobaciones de higiene (estabilidad numérica, preservación de dtype), por lo que el modelo no debe usarse sin ejecución de tests en producción.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPyTorch
- GGUF cuantizado: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPyTorch-GGUF
- Dataset: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it

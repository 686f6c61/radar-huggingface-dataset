# flintglass/PrismPyTorch-9B-GGUF

## Resumen

PrismPyTorch-9B-GGUF es la distribucion en formato GGUF (cuantizacion Q4_K_M, 5,29 GB) del ajuste fino PrismPyTorch-9B, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un especialista en sistemas de aprendizaje profundo con PyTorch 2.x, entrenado para escribir modulos y algoritmos de tensores en PyTorch puro que se ejecutan y verifican de forma automatica (checks de forward en CPU, backward con autograd, formas exactas de tensor, preservacion de dtype y dispositivo, estabilidad numerica y gradientes finitos no NaN).

El modelo parte de una arquitectura transformer densa de 9B de parametros (8.953.803.264 pesos completos) y se ajusta sobre el corpus sintetico flintglass/PrismPyTorch-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y validado con arneses de ejecucion de PyTorch 2.x. Su relevancia radica en el salto medido frente al modelo base identico en la suite hard_test (n=500): el Pass@1 en tareas de PyTorch puro pasa del 11,40% al 31,00% (+19,60 puntos), reduciendo ademas la longitud media de salida de 1268,3 a 864,8 tokens.

La publicacion incluye la version GGUF lista para llama.cpp y Ollama, con licencia Apache-2.0 en todo el pipeline (base, corpus, adaptador y cuantizacion), lo que facilita su despliegue local en hardware de consumo sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (archivo publicado de 5,29 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismPyTorch-9B-Q4_K_M.gguf`), repo de 5,7 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-9B, un transformer denso de 8.953.803.264 parametros, sobre el que se aplica un ajuste fino especifico de dominio. El adaptador PEFT LoRA original se publica por separado en flintglass/PrismPyTorch-9B, y esta ficha distribuye la conversion a GGUF con cuantizacion Q4_K_M para inferencia con llama.cpp y Ollama.

El entrenamiento se realizo integramente sobre flintglass/PrismPyTorch-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it y verificado mediante ejecucion en vivo con PyTorch 2.x en CPU: forward y backward con autograd, comprobacion de formas de tensor, preservacion de dtype y dispositivo, estabilidad numerica, comparacion con torch.allclose frente a implementaciones de referencia ingenuas y verificacion de gradientes finitos no NaN, tanto en conjuntos visibles como en conjuntos ocultos adversariales. La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=1). No se dispone de datos sobre volumen de tokens de entrenamiento, composicion detallada del dataset, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo especializado en PyTorch 2.x: modulos `torch.nn` en memoria, algoritmos de tensores y operaciones de autograd.
- Verificacion implicita de correccion: el modelo esta entrenado para producir soluciones que pasan checks de forward y backward en CPU, con formas exactas de tensor y gradientes finitos.
- Razonamiento tecnico multi-step sobre problemas de sistemas de deep learning (formas, broadcasting, dtype, dispositivo, estabilidad numerica).
- Soporte conversacional (tag `conversational` en el Hub y endpoints compatibles).
- Compatibilidad con tool calling y function calling: no disponible explicitamente; depende de las capacidades heredadas del modelo base Qwen/Qwen3.5-9B.
- Soporte de agentes: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible explicitamente; depende del modelo base.

## Casos de uso

- Generacion asistida de modulos PyTorch en produccion: el modelo escribe capas y bloques `torch.nn` que pueden validarse automaticamente con un arnes de forward y backward antes de integrarse en un pipeline de CI.
- Revision y correccion de implementaciones de autograd: dado que el entrenamiento verifica gradientes finitos y estabilidad numerica, es adecuado para depurar funciones `autograd.Function` o perdidas personalizadas.
- Docencia y formacion en deep learning: genera implementaciones de referencia de algoritmos de tensores (atencion, normalizacion, convoluciones) ejecutables en CPU para comparar con implementaciones ingenuas mediante `torch.allclose`.
- Prototipado rapido de operaciones de tensor: reduce la longitud media de salida a 864,8 tokens frente a 1268,3 del base en la suite hard_test, lo que acelera la iteracion en entornos de investigacion.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M de 5,29 GB permite ejecutar el modelo con llama.cpp u Ollama en GPU de consumo o incluso en CPU, sin depender de API externas.
- Evaluacion de tecnicas de ajuste fino de dominio: sirve como caso de estudio reproducible de especializacion de un modelo de 9B con corpus sintetico verificado por ejecucion, con comparativa frente al modelo base identico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la suite `hard_test` (n=500), con el modelo base identico y el ajustado evaluados bajo el mismo protocolo:

| Modelo | All-PyTorch Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 59,40% | 98,0% | 81,4% | 59,4% | 1181,4 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 53,00% | 99,0% | 79,0% | 53,0% | 1046,8 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 39,80% | 59,4% | 51,8% | 39,8% | 1784,3 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 39,20% | 76,2% | 58,8% | 39,2% | 1436,8 |
| PrismPyTorch-9B (9B denso) | 31,00% | 73,2% | 45,8% | 31,0% | 864,8 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 29,80% | 67,2% | 46,6% | 29,8% | 1530,1 |
| Base identico (`Qwen/Qwen3.5-9B`) | 11,40% | 55,6% | 20,6% | 11,4% | 1268,3 |

Mejora del ajuste frente al base identico: +19,60 puntos en Pass@1 global (de 11,40% a 31,00%), +25,2 puntos en tasa de paso visible (de 20,6% a 45,8%), +19,6 puntos en tasa de paso oculta (de 11,4% a 31,0%) y una reduccion del 31,8% en tokens de salida medios (de 1268,3 a 864,8). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB de pesos en Q4_K_M, mas la memoria del contexto KV (dependiente de la ventana utilizada; el ejemplo usa 8192 tokens).
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, cualquier GPU con 8 GB o mas de VRAM permite cargar el modelo cuantizado.
- GPU de consumo: cabe en tarjetas consumer de gama media y alta con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), ademas de ejecucion solo en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismPyTorch-9B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismPyTorch-9B-GGUF:Q4_K_M`). Tambien la libreria transformers con el adaptador PEFT original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-PyTorch Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPyTorch-9B | 9B denso | No disponible (ejemplo con 8192) | 31,00% | Apache-2.0 | GGUF (llama.cpp/Ollama) y PEFT LoRA |
| Qwen/Qwen3.5-9B (base identico) | 9B denso | No disponible | 11,40% | Apache-2.0 | Hugging Face |
| Qwen3.5-35B-A3B | 35B MoE | No disponible | 29,80% | No disponible en la informacion | Hugging Face |
| Qwen3.5-27B | 27B | No disponible | 39,20% | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B (MoE) | No disponible | 39,80% | No disponible en la informacion | Hugging Face |

PrismPyTorch-9B iguala y supera ligeramente al Qwen3.5-35B-A3B (31,00% frente a 29,80%) con un modelo denso de 9B y menos tokens de salida, aunque queda por debajo de Qwen3.5-27B (39,20%), GPT-OSS-120B (39,80%), DeepSeek-V3.2 (53,00%) y Gemma-4-31B-IT (59,40%) en esta tarea concreta.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion proporcionada; al derivarse de Qwen/Qwen3.5-9B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; el arnes de verificacion por ejecucion mitiga este riesgo solo cuando se aplica en el pipeline del usuario.
- Cobertura de la evaluacion: los benchmarks se limitan a modulos PyTorch puros en memoria; la propia model card advierte que no cubren extensiones CUDA/Triton en C++ ni operaciones de E/S en disco.
- Datos sinteticos: el corpus de entrenamiento es completamente sintetico (generado por gemma-4-26b-a4b-it), lo que puede limitar la generalizacion a patrones reales no representados en el corpus.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial, pero al derivar de Qwen/Qwen3.5-9B conviene revisar los terminos del modelo base.
- Estado del repositorio: el modelo tiene 0 descargas y 0 likes, y se publico el 2026-12-30; no hay evidencia externa de uso en produccion ni validacion independiente de los resultados declarados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPyTorch-9B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismPyTorch-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
- Modelo generador del corpus: `google/gemma-4-26b-a4b-it` (referenciado en la model card, sin enlace directo en la informacion proporcionada)

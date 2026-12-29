# flintglass/PrismPyTorch-4B

## Resumen

PrismPyTorch-4B es un adaptador LoRA de PEFT desarrollado por flintglass, fine-tuneado sobre el modelo base Qwen/Qwen3.5-4B, orientado a la resolucion de tareas de programacion en PyTorch 2.x. El modelo esta especializado en generar modulos y algoritmos de tensor en PyTorch puro, con validacion mediante ejecucion real (comprobaciones de forward en CPU, backward con autograd, formas exactas de tensor, preservacion de dtype y dispositivo y verificacion de gradientes finitos).

El adaptador se entrena sobre el corpus sintetico flintglass/PrismPyTorch-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado con harnesses de PyTorch 2.x. Con 4B parametros en el modelo base y una licencia Apache-2.0 en todos los componentes, resulta relevante para equipos que necesitan un modelo pequeno y desplegable en entornos con recursos limitados para tareas de generacion de codigo PyTorch verificado, donde el modelo base sin ajuste obtiene un Pass@1 de 4,60 % y el adaptador lo eleva hasta el 28,20 % en la suite hard_test de 500 casos.

El repositorio contiene unicamente el adaptador LoRA (0,2 GB en safetensors) y no los pesos fusionados; el autor publica tambien una version GGUF Q4_K_M de 2,55 GB en un repositorio separado para su uso con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base (el adaptador LoRA se distribuye aparte; numero de parametros del adaptador no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M disponible en el repositorio GGUF; otros no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre el transformer Qwen/Qwen3.5-4B. La arquitectura interna del modelo base (capas, atencion, ventana de contexto) no se detalla en la model card mas alla de la referencia al modelo base de Qwen.

El entrenamiento se realizo sobre flintglass/PrismPyTorch-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it en el que cada solucion fue ejecutada y verificada en CPU con PyTorch 2.x (comprobaciones de forward y backward con autograd, formas de tensor exactas, preservacion de dtype y dispositivo, estabilidad numerica con torch.allclose frente a implementaciones de referencia y gradientes finitos no NaN). La seleccion de checkpoint se hizo estrictamente sobre el split de validacion (best_epoch=1). No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor declara que el entrenamiento es 100 % Apache-2.0 y que los benchmarks cubren modulos y algoritmos de PyTorch puros en memoria, sin extensiones CUDA ni Triton C++ ni E/S de disco.

## Capacidades

- Generacion de codigo PyTorch 2.x: modulos, capas, funciones de perdida y algoritmos de tensor con verificacion de ejecucion.
- Razonamiento numerico y de formas de tensor, con enfasis en estabilidad numerica y gradientes finitos.
- Ejecucion simulada de codigo con autograd en CPU como parte de la tarea de generacion.
- No hay informacion sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso general, vision o audio.
- Capacidades multilingues no disponibles.

## Casos de uso

- Generacion de modulos PyTorch verificables: el modelo puede producir clases nn.Module con forward y backward consistentes, util como assistente en pipelines de revision de codigo o generacion bajo test.
- Implementacion de perdidas y operaciones de tensor personalizadas: util para prototipar funciones que deben cumplir criterios de estabilidad numerica y compatibilidad con autograd.
- Generacion de codigo bajo test automatico en CI: el adaptador puede integrarse en pipelines que validan el codigo generado con tests de ejecucion en CPU, reduciendo el tiempo de revision manual.
- Modelo de referencia para evaluacion de codificacion en PyTorch en entornos de pocos recursos: su tamano de 4B permite ejecutar evaluaciones y fine-tunes en GPUs de consumo.
- Despliegue local como asistente especializado via llama.cpp u Ollama usando la version GGUF Q4_K_M (2,55 GB), apto para portatiles y estaciones sin GPU dedicada.
- Investigacion en metodos de verificacion de codigo: el corpus y los harnesses de ejecucion asociados permiten estudiar tecnicas de entrenamiento con verificacion de ejecucion.

## Benchmarks y rendimiento

Resultados del conjunto hard_test (n=500) publicados por el autor:

| Modelo | All-PyTorch Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 59,40 % | 98,0 % | 81,4 % | 59,4 % | 1181,4 |
| DeepSeek-V3.2 | 53,00 % | 99,0 % | 79,0 % | 53,0 % | 1046,8 |
| GPT-OSS-120B | 39,80 % | 59,4 % | 51,8 % | 39,8 % | 1784,3 |
| Qwen3.8-27B | 39,20 % | 76,2 % | 58,8 % | 39,2 % | 1436,8 |
| Qwen3.6-35B-A3B | 29,80 % | 67,2 % | 46,6 % | 29,8 % | 1530,1 |
| PrismPyTorch-4B | 28,20 % | 73,0 % | 42,8 % | 28,2 % | 959,1 |
| Qwen/Qwen3.5-4B (base) | 4,60 % | 60,6 % | 11,4 % | 4,6 % | 1165,8 |

Mejora del adaptador sobre el modelo base: +23,60 puntos en Pass@1 total, 11,4 % a 42,8 % en visibles y 4,6 % a 28,2 % en ocultos, con un 17,7 % de reduccion en tokens generados. No hay datos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Los pesos del adaptador son minimos (repositorio de 0,2 GB) y se cargan sobre Qwen/Qwen3.5-4B; la VRAM necesaria depende del modelo base.
- Para el modelo base en bf16 se estiman aproximadamente 8-10 GB de VRAM; la version GGUF Q4_K_M ocupa 2,55 GB y cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en CPU con llama.cpp.
- Opciones de despliegue: transformers + peft para cargar el adaptador, llama.cpp y Ollama para la version GGUF Q4_K_M. No hay informacion sobre soporte en vLLM o TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismPyTorch-4B | 4B | No disponible | 28,20 % | Apache-2.0 | Adapter PEFT + GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 4,60 % | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE | No disponible | 29,80 % | No disponible | No disponible |
| Qwen3.8-27B | 27B | No disponible | 39,20 % | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 59,40 % | No disponible | No disponible |

El adaptador supera ampliamente a su modelo base con el mismo presupuesto de parametros y se acerca al rendimiento de Qwen3.6-35B-A3B con un orden de magnitud menos de parametros, aunque sin datos sobre contexto y licencia de los modelos comparados.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar junto con Qwen/Qwen3.5-4B y no es autonomo salvo que se use la version GGUF.
- Los benchmarks son auto-contenidos y sinteticos: miden modulos PyTorch en memoria sin extensiones CUDA/Triton ni E/S de disco, por lo que el rendimiento en codigo de produccion complejo puede ser inferior.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinacion especificos; al ser un modelo de codigo, el riesgo de alucinacion en APIs de PyTorch es relevante.
- El adaptador esta seleccionado sobre un unico epoch (best_epoch=1) y un dataset sintetico generado por gemma-4-26b-a4b-it; puede generalizar peor fuera de la distribucion del corpus.
- Licencia Apache-2.0 para adaptador y corpus; no hay restricciones adicionales conocidas, pero la licencia del modelo base debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el pipeline no esta disponible: no hay validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/flintglass/PrismPyTorch-4B)
- [Version GGUF Q4_K_M](https://huggingface.co/flintglass/PrismPyTorch-4B-GGUF)
- [Modelo base Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Corpus de entrenamiento](https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus)

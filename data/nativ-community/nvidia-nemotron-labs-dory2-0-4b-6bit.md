# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-6bit

## Resumen

Dory 2.0 4B 6-bit es una cuantizacion en formato MLX de 6 bits con cuantizacion afin y tamano de grupo 64 del modelo NVIDIA Nemotron Labs Dory 2.0 4B, publicada por la comunidad nativ-community para su ejecucion en Apple silicon. El modelo original lo desarrolla NVIDIA y esta distribuido bajo la licencia OpenMDW 1.1. Esta version concreta pesa 3,832 GB en disco y esta pensada para generacion de texto en ingles en Mac con chip de la serie M.

La arquitectura es inusual: Gated DeltaProduct (un modelo de espacio de estados con compuertas), atencion con query agrupada (GQA) y activacion ReLU cuadratica. El modelo puede aplicar las mismas 24 capas compartidas entre una y cuatro veces por token, lo que permite intercambiar computo por calidad: con un solo bucle se reduce la latencia y con cuatro (valor por defecto) se maximiza la capacidad de razonamiento. La longitud de contexto que especifica NVIDIA alcanza los 262.144 tokens, aunque las comprobaciones locales realizadas por el autor de la cuantizacion solo usaron prompts cortos.

Su relevancia radica en que permite ejecutar localmente en un portatil con Apple silicon un modelo de 4.120 millones de parametros con arquitectura recurrente y contexto muy largo, sin depender de la nube. La cuantizacion de 6 bits reduce el peso a menos de 4 GB manteniendo en BF16 las proyecciones criticas del mecanismo recurrente (controlador de bucles, adaptadores, compuertas y normalizaciones), lo que preserva la estabilidad del estado recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con atencion GQA y ReLU cuadratica; 24 capas compartidas aplicadas de 1 a 4 veces por token |
| Parametros totales | 4.120 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; comprobaciones locales solo con prompts cortos |
| Tipos de cuantizacion | 6-bit affine, group size 64 (weight-only); capas recurrentes y normalizaciones en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo base); implementacion MLX bajo licencia MIT |
| Formato de pesos | MLX safetensors (3,832 GB en 1 archivo de pesos) |
| Libreria | mlx (mlx-vlm 0.8.6, mlx 0.33.0, transformers 5.27.1) |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos: capas recurrentes basadas en Gated DeltaProduct (GDP) y capas de atencion con query agrupada. Las 24 capas son compartidas y se ejecutan en bucle entre una y cuatro veces por token, controladas por un loop controller. Las proyecciones de compuerta del GDP (`a_proj`, `b_proj`, `z_proj`), la actualizacion de estado, el decaimiento GDP, las convoluciones, los sesgos y los pesos de normalizacion se mantienen en BF16 original; el resto (embeddings, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward) esta cuantizado solo en pesos a 6 bits con grupo de 64.

El modelo original fue entrenado por NVIDIA y distribuido en BF16. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el bucle recurrente configurable, que permite decodificacion especulativa propia (self-speculative decoding) en el modelo original, aunque esta implementacion MLX no la incluye. Tampoco implementa el KV sharing de la ultima iteracion.

## Capacidades

- Generacion de texto en ingles con modo conversacional (chat template).
- Razonamiento con modo de pensamiento activable mediante `enable_thinking=True` en el chat template (etiquetas think).
- Generacion de codigo y respuesta a preguntas.
- Aritmetica basica y tareas de geografia comprobadas en modo greedy.
- Contexto largo de hasta 262.144 tokens segun especificacion de NVIDIA (no verificado en esta cuantizacion).
- Ajuste de esfuerzo de computo por token: 1 bucle (rapido) a 4 bucles (por defecto, mayor calidad).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el modelo es solo de texto (mlx-vlm solo se usa como runtime).

## Casos de uso

- Asistente local en Mac: ejecutar un chatbot en ingles completamente offline en un portatil Apple silicon, aprovechando que el checkpoint de 6 bits ocupa menos de 4 GB y cabe en memoria unificada de 8 GB o superior.
- Razonamiento con presupuesto variable: usar `n_recurrent_loops = 1` para respuestas rapidas en tareas simples y `n_recurrent_loops = 4` con `enable_thinking=True` para problemas que requieren razonamiento encadenado, ajustando el coste computacional al caso.
- Analisis de documentos largos: con la ventana de 262.144 tokens que especifica NVIDIA, el modelo puede procesar contratos, articulos o bases de codigo extensas en una sola pasada, aunque la precision en contexto largo no ha sido evaluada por el autor de la cuantizacion.
- Generacion de codigo en local para desarrollo: integrable en flujos de trabajo de edicion asistida en el portatil sin enviar codigo a servicios externos, con la ventaja de privacidad de ejecucion local.
- Prototipado de investigacion sobre modelos recurrentes: el codigo `dory2.py` incluido y la posibilidad de variar el numero de bucles permiten experimentar con el compromiso latencia/calidad de arquitecturas GDP sin reentrenar.
- Educacion y demostraciones: ideal para talleres donde se ensena el funcionamiento de modelos de espacio de estados y cuantizacion, porque el modelo cabe en un Mac estandar y la inferencia es reproducible con `temperature=0`.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion 6-bit frente al BF16 original en tareas cortas de geografia y aritmetica, que son las que el autor verifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que solo se realizaron comprobaciones basicas de funcionalidad: carga estricta, inferencia con prompt completo y con cache en 1 a 4 bucles, y prompts cortos de geografia y aritmetica en modo greedy con 1 y 4 bucles. La precision en contexto largo y el rendimiento en benchmarks no fueron evaluados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 4-5 GB para el checkpoint de 3,832 GB mas cache y estados recurrentes; se recomienda un Mac con 8 GB de memoria unificada como minimo y 16 GB para contexto largo.
- GPU recomendadas: exclusivamente Apple silicon (serie M) mediante el framework MLX; no es compatible con CUDA ni con GPU NVIDIA directamente.
- Cabe en consumer GPU: si, en Mac con chip M1 o posterior; no aplica a GPU NVIDIA o AMD en este formato.
- Opciones de despliegue: mlx-vlm 0.8.6 con mlx 0.33.0 y transformers 5.27.1; requiere `trust_remote_code=True` para importar `dory2.py`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que reducir `n_recurrent_loops` a 1 produce una pasada mas rapida.
- Nota: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B 6-bit (esta ficha) | 4.120 M | Hasta 262.144 tokens | Gated DeltaProduct + GQA, 1-4 bucles | OpenMDW 1.1 | MLX 6-bit, Apple silicon |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (base) | 4.120 M | Hasta 262.144 tokens | Gated DeltaProduct + GQA, 1-4 bucles | OpenMDW 1.1 | BF16, multiplataforma |
| Modelos transformer densos de ~4B en MLX | no disponible | no disponible | Transformer denso | variable | MLX |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; solo se dispone del modelo base BF16 del que deriva esta cuantizacion. Frente a el, esta version reduce el peso de 3,832 GB en 6 bits frente al BF16 original, a costa de no implementar el KV sharing de la ultima iteracion ni la decodificacion especulativa propia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues verificadas.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de benchmarks.
- La precision en contexto largo (hasta 262.144 tokens) no ha sido evaluada en esta cuantizacion; las pruebas locales usaron prompts cortos.
- La cuantizacion de 6 bits puede degradar la calidad frente al BF16 original; el autor solo verifico tareas basicas de geografia y aritmetica.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo `dory2.py` incluido en el repositorio; hay que revisarlo antes de habilitarlo.
- Limitada a Apple silicon y al runtime MLX; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Al cambiar `n_recurrent_loops` es necesario usar una cache nueva; reutilizar cache con otro numero de bucles produce resultados incorrectos.
- MLX-VLM 0.8.6 puede registrar el aviso `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto carga igualmente.
- No implementa KV sharing de la ultima iteracion ni decodificacion especulativa propia.
- Restricciones de licencia: OpenMDW 1.1 para el modelo y MIT para la implementacion MLX; revisar los terminos de OpenMDW 1.1 antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; no usar para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-6bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision concreta del checkpoint base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Codigo de implementacion MLX: ./dory2.py (incluido en el repositorio)
- Licencia del modelo: ./LICENSE (OpenMDW 1.1)
- Licencia de la implementacion MLX: ./LICENSE-MLX (MIT)
- Demo/plataforma del autor: https://runnativ.ai/

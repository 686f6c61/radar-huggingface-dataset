# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B es un modelo de generacion de texto en ingles desarrollado por NVIDIA, aqui distribuido como conversion cuantizada a 4 bits para Apple Silicon mediante la libreria MLX. La ficha corresponde a la variante publicada por la comunidad nativ-community, derivada del checkpoint original en BF16 de NVIDIA. El modelo esta orientado a razonamiento, generacion de codigo y respuesta a preguntas.

Su rasgo diferencial es la arquitectura Gated DeltaProduct, un diseno recurrente con atencion de grupo de consultas (grouped-query attention) y activacion ReLU al cuadrado. El modelo permite ejecutar las mismas 24 capas compartidas entre una y cuatro veces por token, de modo que reducir el numero de bucles disminuye el coste computacional (el valor por defecto es cuatro). Con 4.120 millones de parametros y un contexto declarado por NVIDIA de hasta 262.144 tokens, resulta relevante para despliegues locales en Mac con memoria unificada.

Esta variante aplica cuantizacion affine de 4 bits con grupo de 64 a las matrices principales, lo que reduce el peso del repositorio a 2,906 GB y facilita la inferencia en equipos de consumo con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con grouped-query attention y ReLU al cuadrado; 24 capas compartidas ejecutables de 1 a 4 veces por token |
| Parametros totales | 4.120 millones (4,12 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA (las comprobaciones locales usaron prompts cortos) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (weight-only) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (modelo original); implementacion MLX bajo licencia MIT |
| Formato de pesos | safetensors (MLX), 2,906 GB en archivos de pesos |

## Arquitectura y entrenamiento

El modelo emplea Gated DeltaProduct como mecanismo recurrente, combinado con grouped-query attention y activacion ReLU al cuadrado. La innovacion principal es el control de bucles: las mismas 24 capas compartidas pueden aplicarse entre una y cuatro veces por token, lo que permite intercambiar calidad por velocidad sin cambiar los pesos. En esta conversion, el controlador de bucles, los adaptadores, la actualizacion de estado, las proyecciones de decaimiento GDP y de puerta (`a_proj`, `b_proj`, `z_proj`), las convoluciones, los sesgos y los pesos de normalizacion se mantienen en BF16 original, mientras que los embeddings de tokens, la cabeza de lenguaje, las proyecciones de atencion y las matrices feed-forward usan cuantizacion weight-only de 4 bits.

La conversion se realizo directamente desde el checkpoint BF16 de NVIDIA con MLX-VLM y la implementacion Dory incluida en el repositorio. El export paso comprobaciones de carga estricta, inferencia con prompt completo y con cache para uno a cuatro bucles, ademas de prompts cortos de geografia y aritmetica en modo greedy con uno y cuatro bucles. No se han evaluado la precision en contexto largo ni el rendimiento en benchmarks. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, razonamiento y respuesta a preguntas.
- Generacion de codigo, segun la model card.
- Modo de razonamiento opcional mediante etiquetas think: se activa con `enable_thinking=True` y un limite de tokens mayor; se desactiva con `enable_thinking=False`.
- Ajuste del coste computacional mediante el numero de bucles recurrentes (`model.config.n_recurrent_loops`, de 1 a 4).
- Inferencia con cache de prompt y soporte de prompts con plantilla de chat (`apply_chat_template`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision o audio: no disponible; la model card menciona `mlx-vlm` y un procesador de imagen opcional, pero el modelo empaquetado es de texto.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera codigo en ingles y puede ejecutarse en Apple Silicon con 2,9 GB de pesos en 4 bits, lo que permite integrarlo en editores o scripts de desarrollo sin depender de la nube.
- Razonamiento con control de coste: ajustando `n_recurrent_loops` a 1 se obtiene una pasada mas rapida para tareas simples, y con 4 bucles y `enable_thinking=True` se activa el modo de razonamiento para problemas mas complejos.
- Respuesta a preguntas sobre documentos largos: el contexto declarado de hasta 262.144 tokens permite procesar manuales o bases de conocimiento extensas, aunque la precision en contexto largo no ha sido evaluada en esta conversion.
- Chat conversacional en local: la plantilla de chat y el pipeline de text-generation permiten construir un asistente multi-turno privado en equipos de consumo.
- Prototipado de investigacion en arquitecturas recurrentes: el control de bucles por token convierte al modelo en una plataforma para estudiar el equilibrio entre profundidad efectiva y latencia.
- Evaluacion de cuantizacion 4-bit en Apple Silicon: al mantener en BF16 las proyecciones de estado y puerta, sirve para medir el impacto de la cuantizacion weight-only en tareas de aritmetica y geografia con prompts cortos.
- Generacion de texto en pipelines offline: para entornos sin GPU dedicada, la conversion MLX ofrece una alternativa ejecutable en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se evaluaron la precision en contexto largo ni el rendimiento en benchmarks; las unicas comprobaciones fueron de carga estricta, inferencia con y sin cache para uno a cuatro bucles, y prompts cortos de geografia y aritmetica en modo greedy.

## Requisitos de hardware

- VRAM/memoria estimada: los archivos de pesos ocupan 2,906 GB; con overhead de ejecucion y cache de contexto, se recomienda al menos 6-8 GB de memoria unificada, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: Apple Silicon con soporte MLX (series M); no se proporcionan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX-VLM 0.8.6 con MLX 0.33.0 y transformers 5.27.1; requiere `trust_remote_code=True` para importar `dory2.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que reducir el numero de bucles reduce la computacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la informacion proporcionada. La unica referencia directa es el checkpoint original en BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`), del que esta variante es una conversion cuantizada a 4 bits para MLX.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit | 4,12 B | Hasta 262.144 tokens | MLX 4-bit affine (safetensors) | openmdw-1.1 / MIT (implementacion) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 B | Hasta 262.144 tokens | BF16 | openmdw-1.1 |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni benchmarks.
- La precision en contexto largo (hasta 262.144 tokens) no ha sido evaluada en esta conversion; las pruebas locales usaron prompts cortos.
- La cuantizacion 4-bit weight-only puede degradar la calidad frente al checkpoint BF16 original; no hay mediciones comparativas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo incluido en el repositorio (`dory2.py`); conviene revisarlo antes de habilitarlo.
- MLX-VLM 0.8.6 puede registrar el aviso `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto se carga igualmente.
- Esta implementacion mantiene estados de atencion y recurrentes separados por cada bucle; no estan disponibles el intercambio de KV del ultimo bucle ni la decodificacion autoespeculativa.
- Al cambiar el numero de bucles hay que usar una cache nueva.
- Restricciones de licencia: el modelo original se distribuye bajo OpenMDW 1.1, que debe revisarse para uso comercial; la implementacion MLX es MIT.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision del checkpoint base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Demo en Nativ: https://runnativ.ai/
- Licencia del modelo (OpenMDW 1.1): LICENSE en el repositorio
- Licencia de la implementacion MLX (MIT): LICENSE-MLX en el repositorio

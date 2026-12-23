# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-8bit

## Resumen
NVIDIA Nemotron Labs Dory 2.0 4B es un modelo de lenguaje de 4.120 millones de parametros desarrollado por NVIDIA, orientado a generacion de texto en ingles para tareas de razonamiento, programacion y respuesta a preguntas. La version aqui descrita es una conversion no oficial a formato MLX en cuantizacion de 8 bits afines (grupo de 64), publicada por la comunidad nativ-community para ejecutarse en Apple Silicon.

La arquitectura es inusual: combina Gated DeltaProduct (un mecanismo de estado recurrente), atencion con grouped-query attention y activacion squared ReLU, con 24 capas compartidas que pueden recorrerse entre una y cuatro veces por token. El numero de bucles recurrentes controla el equilibrio entre coste computacional y calidad, con cuatro como valor por defecto. NVIDIA especifica una ventana de contexto de hasta 262.144 tokens.

Su relevancia radica en que ofrece un modelo de 4B con contexto muy largo y un patron de ejecucion configurable en bucles, empaquetado en un formato de 8 bits (4,758 GB de pesos) que cabe en memoria unificada de equipos Mac. La licencia del modelo original es OpenMDW 1.1, mientras que la implementacion MLX aportada por la comunidad se distribuye bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con grouped-query attention y squared ReLU; 24 capas compartidas con 1 a 4 bucles por token |
| Parametros totales | 4.120 millones (segun la model card) |
| Parametros activos | no disponible (no es MoE declarado; el bucle recurrente no es una mezcla de expertos) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; las comprobaciones locales usaron prompts cortos |
| Tipos de cuantizacion | 8-bit affine, group size 64 (weight-only en embeddings, head, proyecciones de atencion y feed-forward; el resto en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 para el modelo; MIT para la implementacion MLX |
| Formato de pesos | safetensors (MLX), 4,758 GB en archivos de pesos |
| Libreria | mlx / mlx-vlm |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Tamano del repo | 4,8 GB |

## Arquitectura y entrenamiento
El modelo emplea Gated DeltaProduct (GDP), una variante de mecanismos de estado lineal con compuertas, combinada con atencion grouped-query y activacion squared ReLU. La innovacion principal es el reciclado de 24 capas compartidas: cada token atraviesa esas capas de una a cuatro veces, configurable mediante `n_recurrent_loops`. Reducir el numero de bucles disminuye el coste de computo a costa de capacidad; el valor por defecto es cuatro. La cuantizacion 8-bit affine aplica cuantizacion weight-only a embeddings, head de lenguaje, proyecciones de atencion y matrices feed-forward, mientras que el controlador de bucles, adaptadores, actualizacion de estado, decaimiento GDP, proyecciones de compuerta (`a_proj`, `b_proj`, `z_proj`), convoluciones, sesgos y normalizaciones permanecen en BF16.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la informacion proporcionada no los detalla. La conversion a MLX se realizo directamente desde el checkpoint BF16 de NVIDIA y paso comprobaciones de carga estricta, inferencia con prompt completo y con cache para uno a cuatro bucles. En esta implementacion MLX no estan disponibles el last-loop KV sharing ni la decodificacion autoespeculativa.

## Capacidades
- Generacion de texto en ingles para razonamiento, programacion y respuesta a preguntas.
- Modo de razonamiento activable mediante `enable_thinking=True` en la plantilla de chat (etiquetas think).
- Numero de bucles recurrentes configurable (1 a 4) para ajustar coste y calidad.
- Ventana de contexto declarada de hasta 262.144 tokens, aunque las pruebas locales se limitaron a prompts cortos.
- Ejecucion en Apple Silicon mediante MLX y MLX-VLM.
- Soporte de plantilla de chat con roles (user/assistant) y prompt de generacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Asistente de programacion local en Mac: el modelo puede generar y explicar codigo en ingles ejecutandose en memoria unificada de Apple Silicon con 4,758 GB de pesos en 8 bits, adecuado para entornos sin GPU dedicada.
- Respuesta a preguntas sobre documentos largos: la ventana declarada de 262.144 tokens permite ingerir manuales o bases de codigo extensas, aunque la precision en contexto largo no ha sido evaluada por el conversor.
- Razonamiento con presupuesto de computo ajustable: usar un bucle para consultas rapidas y cuatro bucles para tareas de razonamiento o matematicas, segun el equilibrio coste-calidad deseado.
- Prototipado de aplicaciones conversacionales: la plantilla de chat y el modo thinking permiten construir chatbots de un solo turno o multi-turno con prompts cortos en fase de desarrollo.
- Evaluacion comparativa de arquitecturas recurrentes: investigadores pueden estudiar el comportamiento de Gated DeltaProduct variando `n_recurrent_loops` entre 1 y 4 con una cache nueva en cada cambio.
- Inferencia educativa y de bajo coste en portatiles: al ser una conversion MLX de 8 bits, sirve para demostrar despliegue de LLM en hardware consumer Apple sin infraestructura cloud.
- Generacion de codigo en scripts locales: integrable en flujos de trabajo de desarrollo en Mac para autocompletado o explicacion de fragmentos en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados durante la conversion; solo se realizaron comprobaciones de funcionalidad basica con prompts cortos de geografia y aritmetica en modo greedy con uno y cuatro bucles.

## Requisitos de hardware
- VRAM/memoria estimada: los archivos de pesos suman 4,758 GB en 8-bit affine; se requiere memoria unificada adicional para cache KV y estados recurrentes, no cuantificada en la informacion disponible.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada) es el objetivo declarado por el formato MLX; no se especifican modelos concretos de chip.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con GPU NVIDIA/AMD en esta conversion.
- Opciones de despliegue: MLX-VLM 0.8.6 con MLX 0.33.0 y transformers 5.27.1, usando `trust_remote_code=True` para importar `dory2.py`.
- Latencia y throughput: no disponibles; la model card sugiere reducir `n_recurrent_loops` a 1 para una pasada mas rapida, sin cifras concretas.
- Nota: MLX-VLM 0.8.6 puede registrar `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto incluido carga igualmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B (8-bit MLX, este) | 4,12B | Hasta 262.144 tokens (declarado) | openmdw-1.1 (modelo) / MIT (MLX) | safetensors MLX 8-bit | Conversion comunitaria para Apple Silicon; sin benchmarks publicados |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (original) | 4,12B | Hasta 262.144 tokens | openmdw-1.1 | safetensors BF16 | Checkpoint oficial de NVIDIA; mayor huella de memoria |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparables en la informacion disponible |

## Limitaciones y advertencias
- Solo soporta ingles; no se documentan capacidades multilingues.
- La precision en contexto largo (hasta 262.144 tokens) no ha sido evaluada por el conversor; las pruebas locales usaron prompts cortos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que midan fiabilidad.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la implementacion MLX es MIT, pero el modelo base mantiene su licencia original.
- Requiere `trust_remote_code=True` para cargar `dory2.py`; la model card recomienda revisar el archivo antes de habilitarlo.
- En esta conversion MLX no estan disponibles el last-loop KV sharing ni la decodificacion autoespeculativa, lo que puede afectar al rendimiento frente a la implementacion original.
- Al cambiar `n_recurrent_loops` es necesario usar una cache nueva; reutilizarla puede producir resultados incorrectos.
- El aviso `Model type dory2 not supported` de MLX-VLM 0.8.6 puede aparecer aunque el modelo de texto cargue correctamente.
- El recuento de parametros de la plataforma no esta verificado; el dato de 4,12B proviene de la model card.

## Enlaces
- Hugging Face (esta conversion): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-8bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision concreta del checkpoint base usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Implementacion MLX incluida en el repo: ./dory2.py
- Licencia del modelo (OpenMDW 1.1): ./LICENSE
- Licencia de la implementacion MLX (MIT): ./LICENSE-MLX
- Demo/plataforma Nativ: https://runnativ.ai/

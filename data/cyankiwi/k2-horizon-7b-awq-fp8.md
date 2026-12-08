# cyankiwi/K2-Horizon-7B-AWQ-FP8

## Resumen

K2-Horizon-7B-AWQ-FP8 es una version cuantizada del modelo K2-Horizon-7B, un modelo de lenguaje denso de tipo decoder-only desarrollado por IFM (publicado en Hugging Face bajo la organizacion IFM). La cuantizacion la firma cyankiwi, agente de inferencia especializado en modelos abiertos, que aplica Activation-aware Weight Quantization (AWQ) con calibracion orientada a dominios STEM y agenticos. El resultado es un checkpoint de aproximadamente 11,06 GB que conserva la ventana de contexto nativa de 512K tokens del modelo original.

El modelo resuelve el problema de desplegar un LLM de clase 7B con contexto ultralargo en hardware de inferencia con memoria limitada, manteniendo a la vez capacidades de razonamiento, codigo y uso agentico. Es relevante porque combina tres factores poco habituales en su rango: contexto de 524.288 tokens, publicacion completa del recetario de entrenamiento (datos, codigo y evaluacion) y una licencia Apache 2.0 sin restricciones para uso comercial.

La arquitectura es un transformer denso con 8.999.178.240 parametros totales segun los safetensors del repositorio. Los pesos se distribuyen en formato compressed-tensors, lo que permite cargar el modelo con transformers y ejecutarlo con kernels compatibles con AWQ/FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (k2_horizon, custom_code) |
| Parametros totales | 8.999.178.240 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | AWQ + FP8 (compressed-tensors), calibracion STEM y agentica |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 11,1 GB |
| Version de cuantizacion | cyankiwi 26.05.01 |
| Modelo base | IFM/K2-Horizon-7B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso decoder-only de clase 7B con contexto nativo de 524.288 tokens, activo desde las etapas de midtraining. La familia K2-Horizon incluye checkpoints intermedios publicados para estudiar la evolucion de capacidades a lo largo del entrenamiento, no solo en el checkpoint final. El entrenamiento utilizo los datasets IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data, y el autor declara que tanto los datos como el recetario, el codigo de entrenamiento y los recursos de evaluacion son publicos.

La model card menciona "Diffusion Adapters" para acelerar la inferencia, con un checkpoint asociado en IFM/K2-Horizon-7B-Uno. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La cuantizacion AWQ-FP8 de cyankiwi se calibro especificamente con datos de dominios STEM y agenticos, lo que busca preservar el rendimiento en matematicas, codigo y tareas de varios pasos frente a calibraciones genericas.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de contextos de hasta 512K tokens.
- Razonamiento matematico de competicion: el modelo reporta 73,3 en HMMT Feb 2026 segun la model card.
- Evaluacion en benchmarks de codigo, agenticos, contexto largo y razonamiento (la model card referencia una figura con resultados completos).
- Capacidad de uso agentico y multi-step reasoning, reforzada por la calibracion de la cuantizacion en datos agenticos.
- Checkpoints intermedios para estudiar la evolucion de capacidades durante el entrenamiento.
- Diffusion Adapters para inferencia acelerada (checkpoint separado IFM/K2-Horizon-7B-Uno).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: limitado a ingles segun el campo language de la model card.

## Casos de uso

- Analisis de documentos extensos: con 512K tokens de contexto, el modelo puede procesar libros tecnicos, expedientes completos o bases de codigo de gran tamano en una sola pasada sin fragmentacion ni recuperacion externa.
- Razonamiento matematico asistido: adecuado para tutoria, verificacion de demostraciones y resolucion de problemas de competicion, dado su rendimiento en HMMT Feb 2026 (73,3) y la calibracion STEM de la cuantizacion.
- Agentes autonomos de varios pasos: la calibracion orientada a datos agenticos y el contexto largo permiten mantener historiales de herramientas y observaciones extensos dentro de la ventana, reduciendo la perdida de informacion entre pasos.
- Despliegue en infraestructura de memoria limitada: los 11,06 GB del checkpoint permiten servirlo en una sola GPU de 16-24 GB, algo inviable con el modelo original en BF16.
- Generacion y revision de codigo en pipelines: util para autocompletado, revision de parches y explicacion de repositorios completos cuando el contexto del proyecto cabe en la ventana.
- Investigacion sobre cuantizacion: al existir el modelo base y checkpoints intermedios, sirve para medir la degradacion introducida por AWQ-FP8 en tareas STEM y agenticas frente al original.
- Procesamiento por lotes de documentacion tecnica en ingles: traduccion interna, resumenes y extraccion de datos estructurados con coste de memoria reducido.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados con modelos de referencia, pero en la informacion proporcionada solo se ha conservado con claridad la fila de HMMT Feb 2026; el resto de filas y los nombres completos de los modelos de referencia no estan disponibles de forma fiable. No se inventan cifras adicionales.

| Benchmark | K2-Horizon-7B | Referencia 1 | Referencia 2 | Referencia 3 |
|---|---|---|---|---|
| HMMT Feb 2026 (matematicas de competicion) | 73,3 | Gemma 4-12B: 63,1 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks para la version cuantizada AWQ-FP8; las cifras corresponden al modelo base K2-Horizon-7B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11-12 GB solo para pesos en FP8/AWQ; con cache KV para contexto largo la demanda crece de forma significativa. Para 512K tokens de contexto se requiere hardware con memoria muy superior (multiples GPU o aceleradores con gran HBM), ya que la cache KV escala linealmente con la longitud de secuencia.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S para contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas para contextos cortos y medios.
- Opciones de despliegue: transformers con soporte compressed-tensors; vLLM y TGI si incorporan kernels AWQ/FP8 compatibles con este formato; llama.cpp/Ollama no estan confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-AWQ-FP8 | 9,0 B | 512K | Apache 2.0 | safetensors (AWQ/FP8) | Version cuantizada, calibracion STEM/agentica |
| K2-Horizon-7B (base) | 9,0 B | 512K | Apache 2.0 | safetensors (BF16) | Referencia de calidad sin cuantizar |
| Gemma 4-12B | no disponible | no disponible | no disponible | no disponible | Citado como referencia en HMMT Feb 2026 (63,1 frente a 73,3) |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con otras alternativas de la misma categoria mas alla de la referencia a Gemma 4-12B en el benchmark de matematicas.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Cuantizacion: la version AWQ-FP8 puede degradar ligeramente la precision respecto al modelo base, especialmente en tareas de razonamiento matematico y generacion de codigo; no se han publicado evaluaciones de la version cuantizada.
- Contexto largo: aunque la ventana es de 512K tokens, la calidad efectiva en posiciones muy lejanas y el coste de memoria de la cache KV no estan documentados en la informacion disponible.
- Alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual; como en cualquier LLM, requiere verificacion en produccion.
- Sesgos: no se documentan analisis de sesgos en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de un despliegue productivo.
- Tool calling: no confirmado explicitamente; validar antes de integrarlo en pipelines agenticos.
- Fecha de publicacion: el repositorio data de septiembre de 2026 y se actualizo en octubre de 2026; verificar si existen revisiones posteriores del modelo base.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/cyankiwi/K2-Horizon-7B-AWQ-FP8
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Checkpoint con Diffusion Adapters: https://huggingface.co/IFM/K2-Horizon-7B-Uno
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- Dataset de calibracion de cyankiwi: https://huggingface.co/datasets/cyankiwi/calibration
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/

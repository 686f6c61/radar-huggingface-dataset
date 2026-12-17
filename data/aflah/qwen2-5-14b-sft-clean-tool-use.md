# aflah/Qwen2.5-14B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-14B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 sobre el modelo base Qwen/Qwen2.5-14B-Instruct, publicado por el usuario aflah. Su proposito declarado es servir como punto de partida experimental para estudiar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (tool deference), es decir, si el modelo acepta informacion incorrecta devuelta por una funcion o API en lugar de corregirla o cuestionarla.

El modelo se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Al derivar de Qwen2.5-14B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5 con 14.770.033.664 parametros y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5, aunque la ficha del autor no lo detalla).

Es relevante ahora porque el uso de tool calling y agentes es uno de los frentes activos de evaluacion de fiabilidad: este checkpoint permite comparar el comportamiento de un modelo afinado especificamente con trayectorias limpias frente a variantes afinadas con errores inyectados, dentro de una coleccion de modelos del mismo autor dedicada al analisis de errores en herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun tags del Hub) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento (contexto nativo del base Qwen2.5-14B-Instruct: 32.768 tokens, ampliable a 131.072; no detallado en la ficha del autor) |
| Tipos de cuantizacion | No disponible en la ficha; el checkpoint se publica en BF16 y es compatible con cuantizacion estandar (GPTQ, AWQ, GGUF) al derivar de Qwen2.5 |
| Idiomas soportados | No disponibles en la ficha (heredados de Qwen2.5, multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 29,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de parametros completos (full-parameter SFT) en BF16 sobre Qwen/Qwen2.5-14B-Instruct. La receta publicada indica: 10.000 ejemplos de entrenamiento, 1 epoca (625 pasos de optimizador), longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU con 8 pasos de acumulacion de gradiente (tamano de batch efectivo de 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2 y paralelismo en 2 GPU con FSDP2 full sharding y activation checkpointing. La semilla es 42.

Los datos proceden del dataset aflah/dolci-tool-use-10k-clean: 10.000 trayectorias limpias de uso de herramientas (Dolci), muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion especulativa o atencion lineal; el objetivo es estrictamente experimental, orientado a comparar el fenomeno de tool deference. El checkpoint se consolida como estado final (no sharded training state) e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida.
- Tool calling / function calling en el formato nativo de Qwen2.5, reforzado mediante el ajuste con trayectorias de uso de herramientas.
- Razonamiento multi-paso en el contexto de interacciones con herramientas, al haberse entrenado con trayectorias completas de tool use.
- Capacidades multilingues heredadas del modelo base Qwen2.5-14B-Instruct (no detalladas en la ficha del autor).
- Generacion de codigo y matematicas: capacidades heredadas del base, no evaluadas especificamente en la ficha.
- No se documentan modos de pensamiento (etiquetas think), vision, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el checkpoint sirve como linea base "limpia" para medir la tasa de tool deference frente a variantes afinadas con respuestas erroneas de herramientas, comparando salidas en el mismo conjunto de evaluacion.
- Evaluacion de robustez en tool calling: permite construir pruebas controladas en las que una API devuelve valores incorrectos y observar si el modelo los acepta o los corrige.
- Desarrollo de agentes multi-paso: el modelo puede encadenar llamadas a herramientas con contexto de hasta 4.096 tokens en el formato de entrenamiento, adecuado para tareas acotadas de recuperacion y calculo.
- Generacion asistida de codigo con invocacion de funciones: integrable en pipelines donde el modelo debe emitir llamadas estructuradas a funciones y consumir sus resultados.
- Analisis comparativo de metodos de SFT: al publicarse la receta completa (epocas, LR, FSDP2, packing), sirve como referencia reproducible para estudiar el efecto del SFT en modelos de 14B.
- Prototipado academico de evaluacion de alucinacion en entornos de herramientas: util para disenar experimentos que midan la adherencia del modelo a la evidencia devuelta por funciones.
- Fine-tuning posterior: al estar consolidado en BF16 con tokenizer y plantilla, puede usarse como punto de partida para nuevos ajustes en tareas de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,6 GB de pesos, por lo que se necesitan del orden de 32 GB o mas de VRAM (los 29,6 GB del repo corresponden a los pesos en BF16; el modelo completo en memoria ronda los 30 GB).
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB o dos GPU de 24 GB con reparto de modelo (device_map="auto").
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en BF16; con cuantizacion a 8 bits o 4 bits (GPTQ/AWQ/GGUF) podria caber en 24 GB y, en 4 bits, en tarjetas de 16 GB.
- Opciones de despliegue: transformers (uso documentado en la ficha), text-generation-inference (tag text-generation-inference y endpoints_compatible), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.
- Entrenamiento: la receta uso 2 GPU con FSDP2 full sharding y activation checkpointing, microbatch 1 y acumulacion de 8, lo que da una idea del perfil de memoria necesario para reentrenar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-SFT-Clean-Tool-Use | 14,77B | 4.096 en entrenamiento (32.768 nativo del base) | SFT completo en BF16 sobre trayectorias limpias de tool use | No disponible | Hugging Face (aflah) |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 (ampliable a 131.072) | Instruct generalista con tool calling | Qwen Research / Apache 2.0 segun variante (no confirmado en esta ficha) | Hugging Face (Qwen) |
| Variantes de la coleccion tool-error-analysis-finetuning | 14,77B (mismo base) | 4.096 en entrenamiento | SFT con errores inyectados para estudiar tool deference | No disponible | Hugging Face (coleccion aflah) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y enfoque.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen2.5-14B-Instruct antes de cualquier despliegue productivo.
- Modelo de investigacion: su proposito declarado es estudiar tool deference, no ser un asistente generalista de produccion; el ajuste con 10.000 ejemplos y 1 epoca puede degradar capacidades generales del base.
- Contexto de entrenamiento limitado a 4.096 tokens: aunque el base soporta contextos mayores, el comportamiento afinado solo esta garantizado en ese rango.
- Riesgo de alucinacion y de aceptar respuestas erroneas de herramientas: precisamente el fenomeno que el modelo pretende estudiar; no se han publicado evaluaciones que cuantifiquen su tasa de deference.
- Idiomas no documentados en la ficha: el multilingueismo depende del base y no ha sido verificado tras el SFT.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni en tareas de tool calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion comunitaria.
- No se documentan restricciones de seguridad, filtros de contenido ni evaluaciones de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-14B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos del autor: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct

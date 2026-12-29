# ggufvault/Qwen3.5-4B-Base-i1-GGUF

## Resumen

Qwen3.5-4B-Base-i1-GGUF es una reedicion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault el 20 de diciembre de 2026. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta variante concreta aplica cuantizacion no lineal de tipo IQ (perfil `iq4_xs` con proteccion de tensores de salida y embeddings en Q8_0) generada con llama.cpp.

El objetivo de esta publicacion es ofrecer una version compacta (repositorio de 2,8 GB, frente a los aproximadamente 4.660 millones de parametros del modelo original) lista para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin necesidad de GPU de gran formato. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, lo que sugiere un modelo de generacion condicional con soporte potencial de vision (la plantilla de chat incluye marcas de imagen y video), aunque la ficha disponible no detalla la parte multimodal.

Es relevante ahora porque permite desplegar un modelo de la familia Qwen 3.5 en hardware de consumo con cuantizacion calibrada mediante imatrix sobre un corpus estratificado (chat, tool calling, codigo y razonamiento). La licencia Apache 2.0 facilita su uso comercial, y la disponibilidad de plantilla ChatML con soporte de herramientas y de etiquetas think lo hace adecuado para agentes y aplicaciones conversacionales locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer condicional; detalles internos no disponibles) |
| Parametros totales | 4.660 millones (metadatos del Hub: 4.326.350.848) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (con tensores de salida y embeddings protegidos en Q8_0); el autor ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer de generacion condicional de 4.660 millones de parametros. La plantilla Jinja2 incrustada en el GGUF (`tokenizer.chat_template`) contempla contenido textual, imagenes (`<|vision_start|><|image_pad|><|vision_end|>`) y video (`<|vision_start|><|video_pad|><|vision_end|>`), lo que indica que el modelo base admite entradas multimodales de imagen y video ademas de texto. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento del modelo original.

La cuantizacion se ha realizado con llama.cpp usando un perfil tensor-protected denominado `kaggle_27b_q8`, que preserva tensores criticos en Q8_0, y una calibracion imatrix sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid). Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, mezcla conversacion multiturno, llamada a funciones, matematicas de cadena de pensamiento y fragmentos de codigo. Segun el autor, el objetivo es una calibracion estratificada en varios dominios. No se indica si el modelo base recibio RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generacion de texto autonomo y conversacional en formato ChatML.
- Modo de razonamiento con etiquetas think (plantilla declarada como "Thinking-Ready").
- Llamada a funciones y herramientas (`<tool_call>` con `<function=...>` y `<parameter=...>`), lista para `--jinja` en llama.cpp.
- Soporte de agentes y razonamiento en varios pasos, segun el formato de herramientas incrustado.
- Entrada multimodal de imagen y video a nivel de plantilla (`image-text-to-text`), aunque la cuantizacion concreta disponible y su ejecucion en llama.cpp dependen del soporte del runtime.
- Capacidad de seguir instrucciones y de ejecutar tareas de codigo y matematicas, reflejada en la composicion del corpus de calibracion.
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Atencion al cliente automatizada local: el modelo puede gestionar conversaciones multiturno con plantilla ChatML y marcas de fin de turno (`<|im_end|>`, `<|im_start|>`), integrándose en Open WebUI o Jan sin enviar datos a terceros. La longitud de contexto no se especifica, por lo que conviene validar la ventana real antes de desplegarlo.
- Agentes con herramientas en entornos de desarrollo: gracias al formato `<tool_call>` y a la plantilla `--jinja`, se puede conectar con funciones locales en pipelines de automatizacion, por ejemplo para consultar bases de datos o ejecutar comandos controlados.
- Asistente de programacion offline: la calibracion incluye `python_code_instructions_18k_alpaca`, por lo que el modelo es razonable para autocompletado, explicacion y generacion de fragmentos de codigo en editores con integracion de llama.cpp.
- Razonamiento matematico de apoyo: el corpus incorpora `openai/gsm8k`, lo que lo hace util para problemas aritmeticos encadenados en entornos sin acceso a la nube, con el modo think activado.
- Analisis de imagen o video en local: la plantilla admite `<|image_pad|>` y `<|video_pad|>`, de modo que, si el runtime y los ficheros multimodales estan presentes, se puede emplear para etiquetado o resumen de contenido visual sin conexion.
- Prototipado rapido en portatil: con 2,8 GB de repositorio en IQ4_XS, se puede cargar en un portatil con 8 GB de RAM y ejecutar en LM Studio para evaluar la familia Qwen 3.5 antes de pasar a tamaños mayores.
- Generacion de texto en entornos aislados: para organismos con requisitos de confidencialidad, el despliegue en llama.cpp sobre CPU o GPU de gama media evita exponer datos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para IQ4_XS, mas el overhead de contexto (KV cache); el propio repositorio ocupa 2,8 GB.
- GPU recomendadas: para este tamaño, tarjetas consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090, o incluso GPUs de 8 GB como RTX 3060 Ti/4060. Una A100 o H100 es innecesaria para 4B y solo tendria sentido en despliegues por lotes.
- Cabe en GPU consumer: si, en cualquier tarjeta con 6-8 GB de VRAM o mas, y en CPU con al menos 6-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card). Tambien es compatible con el formato GGUF en general.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-Base-i1-GGUF (IQ4_XS) | 4,66B | no disponible | no disponible (sin benchmarks publicados) | Apache 2.0 | GGUF en HF, 1.724 descargas |
| ggufvault/Qwen3.5-4B-Base-GGUF (K-Quants estandar) | 4,66B | no disponible | no disponible | Apache 2.0 | GGUF en HF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3.5-4B-Base (original en safetensors) | 4,66B | no disponible | no disponible | Apache 2.0 | HF, pesos completos |

La comparativa con modelos de otras familias (Llama, Mistral, Gemma, Phi) no esta disponible porque la informacion proporcionada no incluye datos de esos modelos.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks; el rendimiento real del modelo es incierto y debe validarse en tareas propias.
- Los sesgos del modelo base no estan documentados en esta ficha; es esperable que presente sesgos linguisticos y culturales derivados de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinacion: como cualquier modelo generativo de 4B, puede producir contenido falso; la cuantizacion IQ4_XS introduce ademas una perdida de precision no medida.
- Limitacion de idiomas: no se declara la lista de idiomas soportados. Conviene no asumir un rendimiento uniforme en castellano frente al ingles.
- La plantilla de chat menciona imagen y video, pero los ficheros multimodal necesarios no se detallan en el repositorio; es posible que la inferencia visual no funcione sin componentes adicionales.
- La cuantizacion IQ4_XS depende de llama.cpp y de sus corridas de imatrix; runtimes mas antiguos pueden no cargar los tensores correctamente.
- Aunque la licencia Apache 2.0 permite uso comercial, el despliegue del modelo base Qwen/Qwen3.5-4B-Base debe revisarse por si impone condiciones adicionales a las de esta cuantizacion.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Repositorio de K-Quants estandar: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

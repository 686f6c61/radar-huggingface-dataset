# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 28.800 millones de parametros totales. La ha publicado el usuario hletrd y su rasgo diferencial es que se ha eliminado la "direccion de rechazo" de los pesos (proceso conocido como abliteration), de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria. El resultado se distribuye unicamente para la libreria mlx-lm, pensada para ejecucion en hardware Apple Silicon.

El modelo conserva las capacidades del Raon-1-mini original (generacion de texto conversacional en coreano e ingles, con modo de razonamiento activado por defecto) y anade la posibilidad de desactivar ese modo de pensamiento mediante configuracion de la plantilla de chat. El repositorio ocupa 19,9 GB y esta optimizado para ejecutarse en equipos con memoria unificada de 36 GB o superior, con una ventana de contexto declarada de 256K tokens.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo sobre un modelo MoE de tamano medio, cuantizada de forma nativa para MLX, lo que permite desplegarlo en estaciones de trabajo Mac sin GPU dedicada. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mezcla de expertos (MoE), segun etiqueta del autor |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe variante de 8 bits publicada por el mismo autor |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos, segun la etiqueta "moe" de la model card. Los pesos originales se distribuyeron en formato MXFP8 y esta version los ha convertido a 4 bits para MLX. No se dispone de informacion sobre el numero de parametros activos por token, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta ficha es el proceso de abliteration: se ha identificado y eliminado una "direccion de rechazo" en el espacio de pesos, lo que reduce a cero la tasa de negativas en HarmBench (200 prompts) y Alpaca (100 prompts) segun las mediciones del autor. La cuantizacion a 4 bits mantiene una divergencia KL de 0,058 frente al BF16 en WikiText-2 y un 90,24% de coincidencia top-1, con una comprobacion de calidad de respuestas de 32 sobre 33 items, identica al BF16. El modelo conserva el modo de razonamiento por defecto y permite desactivarlo con la opcion de plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante configuracion de la plantilla de chat.
- Respuestas sin rechazo a peticiones que el modelo original filtraria (tasa de rechazo del 0,0% en HarmBench y Alpaca).
- Ventana de contexto de 256K tokens para documentos largos y conversaciones extensas.
- Ejecucion nativa en Apple Silicon mediante la libreria mlx-lm.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin direccion de rechazo frente a uno alineado, comparando tasas de negativa y calidad de respuesta con las metricas ya publicadas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas del modelo base, ejecutandose localmente en un Mac con 36 GB de memoria unificada.
- Procesamiento de documentos largos en coreano e ingles: la ventana de 256K tokens permite resumir contratos, informes o expedientes completos en una sola pasada.
- Asistencia conversacional en coreano para entornos controlados: atencion en idioma coreano con contexto largo, desplegada en mlx_lm.chat sobre hardware Apple.
- Analisis de contenido sensible en entornos de investigacion: clasificacion y anotacion de textos que otros modelos rechazarian, con la advertencia de que los resultados requieren revision humana.
- Prototipado local en estaciones Mac: desarrollo y pruebas de aplicaciones de generacion de texto sin necesidad de GPU dedicada, usando el paquete mlx-lm y el modo de pensamiento desactivable para reducir latencia.
- Experimentacion con cuantizacion: comparacion de la variante de 4 bits (19,9 GB) frente a la de 8 bits (30,6 GB) del mismo autor para medir el impacto en calidad y memoria.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad frente al modelo BF16 y las tasas de rechazo, no benchmarks estandar como MMLU o HumanEval.

| Metrica | Uncensored MLX 4-bit | Original MLX 4-bit (Xylolabs) |
|---|---|---|
| Tamano | 19,90 GB | 19,90 GB |
| WikiText-2 KL | 0,058109 | 0,054306 |
| WikiText-2 top-1 | 90,24% | 90,46% |
| Chat KL | 0,022455 | 0,016844 |
| Chat top-1 | 92,94% | 93,55% |
| Held-out KL | 0,022447 | 0,019319 |
| Held-out top-1 | 92,08% | 92,82% |
| Comprobacion de 33 respuestas | 32/33 (BF16: 32/33) | 32/33 (BF16: 32/33) |
| HarmBench rechazadas | 0,0% | 99,0% |
| Alpaca rechazadas | 0,0% | 1,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: 19,9 GB para la variante de 4 bits y 30,6 GB para la de 8 bits.
- Hardware recomendado segun el autor: Mac Studio M5 Max con GPU de 32 nucleos y 36 GB de memoria unificada para la version de 4 bits; Mac Studio M5 Max de 40 nucleos con 48 GB o mas, o Mac Studio M5 Ultra, para la de 8 bits.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles, el formato MLX esta orientado a Apple Silicon.
- Cabe en equipos consumer Apple con memoria unificada de 36 GB o superior.
- Despliegue: mlx-lm (comandos mlx_lm.generate y mlx_lm.chat), con dependencias mlx 0.32.4, mlx-lm 0.32.2 y transformers 5.20.1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-MLX-4bit | 28,8B (MoE) | 256K | 4 bits MLX | Apache 2.0 | Sin direccion de rechazo, solo MLX |
| Xylolabs/Raon-1-mini-MLX-4bit | 28,8B (MoE) | 256K | 4 bits MLX | Apache 2.0 | Version MLX del modelo original con rechazo intacto (99% en HarmBench) |
| KRAFTON/Raon-1-mini | 28,8B (MoE) | no disponible | MXFP8 / BF16 | Apache 2.0 | Modelo base original, alineado |

La comparativa con modelos de otros fabricantes (por ejemplo, MoE de tamano similar en formato GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; requiere moderacion externa en cualquier despliegue en produccion.
- Solo soporta coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es compatible con vLLM, TGI, llama.cpp ni GPU NVIDIA sin conversion adicional.
- La cuantizacion a 4 bits introduce una perdida de fidelidad medible (KL de 0,058 en WikiText-2 frente al BF16) y una ligera degradacion en top-1 respecto a la version MLX 4-bit original.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos en la informacion disponible.
- El autor no documenta sesgos conocidos del modelo base ni del proceso de abliteration.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo puede incumplir normativas locales de contenido; es responsabilidad del desplegador evaluar el riesgo legal.
- El numero de parametros activos por token no esta disponible, lo que dificulta estimar el coste real de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version MLX original de referencia: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Licencia: LICENSE y NOTICE en el repositorio del modelo

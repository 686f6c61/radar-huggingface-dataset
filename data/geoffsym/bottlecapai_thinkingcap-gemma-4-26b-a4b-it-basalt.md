# geoffsym/bottlecapai_ThinkingCap-gemma-4-26B-A4B-it-basalt

## Resumen

ThinkingCap Gemma 4 26B A4B para Basalt es un empaquetado optimizado del fine-tune `bottlecapai/ThinkingCap-gemma-4-26B-A4B-it`, que a su vez deriva de `google/gemma-4-26B-A4B-it`. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token, disenado para tareas multimodales de imagen-texto a texto. Este paquete concreto, publicado por el usuario `geoffsym`, no modifica los pesos del fine-tune: los reempaqueta en el formato propietario `.basalt` del motor de inferencia Basalt, aplicando una receta de cuantizacion mixta (expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16) y anadiendo un modelo borrador para decodificacion especulativa.

La relevancia de este artefacto es fundamentalmente de despliegue: permite ejecutar un modelo MoE multimodal de 26B con ventana de contexto de hasta 262.144 tokens en una GPU de consumo (el autor reporta 11,41 GiB de VRAM en una RTX 5060 Ti de 16 GB). No obstante, esta atado a hardware NVIDIA Blackwell (`sm_120`) y al motor Basalt 0.6.0+, lo que limita su portabilidad frente a formatos abiertos como GGUF o safetensors.

La licencia declarada es Apache 2.0, heredada del fine-tune y del modelo base de Google. El repositorio ocupa 18,4 GB y acumula 1.134 descargas en los pocos dias transcurridos desde su publicacion (5 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (torre de vision + LLM) |
| Parametros totales | 26B (heredado del nombre y del modelo base) |
| Parametros activos | ~4B (heredado del sufijo A4B) |
| Longitud de contexto | Hasta 262.144 tokens (segun configuracion de ejemplo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de la familia Gemma 4, con 26B parametros totales y ~4B activos por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad de un modelo de mayor tamano. Incluye una torre de vision para entrada de imagenes, coherente con el pipeline `image-text-to-text`. El fine-tune `ThinkingCap` anade un ajuste adicional sobre el modelo base de Google, presumiblemente orientado a razonamiento (el nombre "ThinkingCap" sugiere modo de razonamiento extendido, aunque la model card no lo detalla). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion tecnica de este paquete reside en el pipeline de conversion a Basalt: cuantizacion mixta por componente (NVFP4 para expertos, FP8 para el resto del LLM, BF16 para vision), empaquetado con un modelo borrador (`gemma-4-26B-A4B-it-assistant`) para decodificacion especulativa, y soporte de vision dinamica. El autor reporta una tasa de aceptacion del borrador del 79,9% a profundidad de prompt 2.048, lo que explica el throughput de decodificacion de 117,4 t/s en hardware de consumo.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imagenes mediante torre de vision en BF16 (modo `--vision dynamic`).
- Ventana de contexto larga de hasta 262.144 tokens, adecuada para documentos extensos o conversaciones multi-turno prolongadas.
- Decodificacion especulativa integrada mediante modelo borrador, con aceleracion significativa en decodificacion.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la model card.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a los 262.144 tokens de contexto, el modelo puede ingerir manuales tecnicos, informes o expedientes completos con figuras y tablas, y responder preguntas sobre ellos en una sola pasada.
- Procesamiento de facturas y formularios: la torre de vision permite extraer datos estructurados de documentos escaneados, y el contexto largo permite procesar lotes de documentos en una misma sesion.
- Asistencia tecnica multimodal: atencion al cliente donde el usuario adjunta capturas de pantalla o fotos de productos; el modelo combina vision y texto con contexto conversacional amplio.
- Investigacion academica asistida: resumen y comparacion de articulos cientificos con figuras, manteniendo multiples papers en contexto simultaneamente.
- Despliegue en estaciones de trabajo con GPU de consumo: el empaquetado NVFP4/FP8 permite ejecutar un MoE de 26B en una RTX 5060 Ti de 16 GB, habilitando prototipado local sin infraestructura de servidor.
- Generacion de descripciones y alt-text para imagenes a escala: el pipeline image-text-to-text y el throughput de decodificacion (~117 t/s) permiten procesar catalogos de imagenes con latencia baja.
- Evaluacion de modelos multimodales en investigacion: el contexto de 256K y la decodificacion especulativa facilitan experimentos de razonamiento de largo alcance sobre entradas visuales.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de calidad) en una RTX 5060 Ti 16 GB con Basalt 0.7.1.327:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 1598,9 | 117,4 | 79,9% | 11,41 | 11,06 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,41 GiB con contexto de 262.144 tokens y KV en FP16 (medido por el autor en RTX 5060 Ti 16 GB).
- RAM del sistema: ~11,06 GiB en la misma configuracion.
- GPU compatibles: exclusivamente NVIDIA Blackwell (`sm_120`) por el momento; el autor cita RTX 5060 Ti como referencia. No se garantiza funcionamiento en Ada, Hopper ni Ampere.
- GPU de consumo: si, cabe en RTX 5060 Ti de 16 GB (y presumiblemente en otras Blackwell con >=12 GB, aunque no se confirma).
- Motor de despliegue: Basalt 0.6.0+ (build con 0.6.2.560; serving con 0.7.1.327). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Throughput medido: 1.598,9 t/s en prefill y 117,4 t/s en decode a profundidad de prompt 2.048.
- Tamano del pack: 17,16 GiB (18.425.226.935 bytes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| ThinkingCap Gemma 4 26B A4B (este pack) | 26B totales / ~4B activos | 262.144 | `.basalt` (NVFP4/FP8/BF16) | Apache 2.0 | NVIDIA Blackwell |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it (original) | 26B totales / ~4B activos | no disponible | safetensors (presumible) | Apache 2.0 | Multiples GPUs |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | safetensors | Apache 2.0 | Multiples GPUs |
| jesdga/Gemma-4-Basalt (pack de referencia) | 26B totales / ~4B activos | 262.144 | `.basalt` | Apache 2.0 | NVIDIA Blackwell |

La diferencia clave frente a los originales es el empaquetado cuantizado y el motor Basalt, que habilita despliegue en GPUs de consumo a cambio de perder portabilidad. No se dispone de datos de calidad comparativos entre estas variantes.

## Limitaciones y advertencias

- Restriccion de hardware: requiere NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; no funciona en GPUs anteriores ni en motores estandar como vLLM, llama.cpp u Ollama.
- Formato propietario: los pesos solo son utilizables con el motor Basalt, lo que introduce dependencia de un proyecto de un unico desarrollador.
- Idiomas no declarados: se desconoce el soporte multilingue real; conviene validar el comportamiento en castellano antes de produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Calidad del fine-tune no verificada: no se publican benchmarks de calidad (MMLU, HumanEval, etc.) para ThinkingCap, por lo que se desconoce si mejora o degrada respecto al Gemma 4 base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del fine-tune original, ya que la cadena de licencias puede incluir terminos adicionales no reflejados en este pack.
- Modelo borrador acoplado: la decodificacion especulativa depende de `gemma-4-26B-A4B-it-assistant`; si se sustituye o elimina, se pierde la aceleracion reportada.
- Fecha de publicacion futura (diciembre de 2026) y ausencia de likes: ecosistema muy reciente, con poca validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/bottlecapai_ThinkingCap-gemma-4-26B-A4B-it-basalt
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Modelo base original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo borrador: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md

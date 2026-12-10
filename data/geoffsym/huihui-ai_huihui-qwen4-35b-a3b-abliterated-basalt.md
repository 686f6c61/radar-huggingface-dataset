# geoffsym/huihui-ai_Huihui-Qwen4-35B-A3B-abliterated-basalt

## Resumen

Huihui Qwen4 35B A3B Abliterated for Basalt es un empaquetado en formato Basalt del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, que a su vez es un fine-tune del Qwen/Qwen4-35B-A3B. El autor del empaquetado es geoffsym, y su aportacion consiste en convertir los pesos originales a un formato optimizado para el motor de inferencia Basalt, con expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hyper-connections en FP8, tabla de n-gramas en IQ4_NL, torre de vision en BF16 y un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para tareas multimodales de imagen-texto a texto. La variante "abliterated" implica que se han eliminado o atenuado las direcciones de rechazo del modelo original, lo que afecta a su comportamiento en materia de seguridad y filtrado de contenido.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE multimodal de gran contexto, una cuantizacion agresiva a NVFP4 para expertos y un motor de inferencia (Basalt) orientado a hardware NVIDIA Blackwell. El paquete ocupa 32,01 GiB y esta pensado para ejecutarse en GPUs consumer de gama alta con 16 GB de VRAM, segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (hyper-connections), IQ4_NL (tabla de n-gramas), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack propietario del motor Basalt); tamano 34.374.079.130 bytes (32,01 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La variante empaquetada por geoffsym mantiene la torre de vision en BF16 para preservar la calidad de las representaciones visuales, mientras que los expertos enrutados se cuantizan a NVFP4 e incorporan un drafter de decodificacion especulativa (Dflash2) para acelerar la generacion.

El proceso de conversion se realizo con Basalt 0.7.2.47.g7792b906c en cuatro pasadas: primero se genera un pack base con tabla de n-gramas en IQ4_NL y expertos en CUDA, despues se anaden proyecciones densas en int8, luego la cabeza de salida en int8 con hyper-connections en FP8 y el drafter, y finalmente se consolida en una sola copia. El autor advierte que la calibracion NVFP4 oficial (`--expert-stats`) no pudo ejecutarse por limitaciones de hardware, por lo que los expertos se redondearon con escalas de minimos cuadrados, lo que anade aproximadamente 0,007 KLD (0,4% en top-1) respecto al pack calibrado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Procesamiento de imagenes mediante torre de vision en BF16.
- Razonamiento multi-paso y contexto largo: la configuracion de ejemplo admite hasta 1.048.576 tokens de contexto.
- Decodificacion especulativa integrada mediante el drafter Dflash2, con tasas de aceptacion de borradores del 84,2% (contexto 262.144) y 64,4% (contexto 1.048.576) segun el autor.
- Comportamiento "abliterated": se han atenuado las direcciones de rechazo del modelo original, lo que altera las respuestas en materia de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a la ventana de hasta 1.048.576 tokens, el modelo puede procesar informes completos, manuales tecnicos o expedientes con figuras y tablas en una sola pasada, sin fragmentacion.
- Asistente de investigacion multimodal: permite consultar articulos cientificos con graficos, diagramas y ecuaciones, combinando la torre de vision con el razonamiento del modelo de lenguaje.
- Procesamiento de imagenes medicas o tecnicas en entornos controlados: la modalidad image-text-to-text permite describir, clasificar o resumir imagenes, siempre con supervision humana y validacion posterior.
- Generacion de codigo asistida con contexto visual: el modelo puede recibir capturas de pantalla de interfaces o diagramas de arquitectura y generar codigo o documentacion a partir de ellos.
- Despliegue en estaciones de trabajo con GPU consumer: el pack de 32 GiB y los requisitos de 16 GB de VRAM documentados permiten ejecutarlo en una RTX 5060 Ti, lo que facilita prototipado local sin infraestructura de centro de datos.
- Investigacion sobre alineacion y seguridad: al ser una variante "abliterated", es util para estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas y analizar sesgos residuales en entornos de laboratorio.
- Extraccion de informacion estructurada a partir de capturas o formularios: el modelo puede transformar contenido visual en JSON o tablas, integrándose en pipelines de automatizacion documental.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no de calidad en tareas estandar) en una RTX 5060 Ti de 16 GB con 64 GB de DDR4 y Basalt 0.7.2.47.g7792b906c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1833,1 | 205,3 | 84,2% | 13,99 | 21,66 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1924,2 | 180,4 | 64,4% | 13,99 | 22,20 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,99 GiB segun las mediciones del autor con contexto de 262.144 y 1.048.576 tokens.
- RAM del sistema: entre 21,66 y 22,20 GiB en las pruebas del autor.
- GPU recomendadas: NVIDIA Blackwell con soporte `sm_120` (el autor cita RTX 5060 Ti de 16 GB). El motor Basalt requiere version 0.7.0 o superior y hardware Blackwell.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB segun los datos publicados; no hay datos para otras GPU consumer.
- Opciones de despliegue: motor Basalt (`basalt-inference serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de 1833,1 t/s y decode de 205,3 t/s con contexto 262.144 y KV fp16; prefill de 1924,2 t/s y decode de 180,4 t/s con contexto 1.048.576 y KV int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| geoffsym/huihui-ai_Huihui-Qwen4-35B-A3B-abliterated-basalt | 35B totales / 3B activos | hasta 1.048.576 | Apache 2.0 | Basalt (NVFP4/int8/FP8) | Pack optimizado para Basalt en Blackwell |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo base del pack, variante abliterated |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo original de Qwen |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | no disponible | Basalt | Pack de referencia con la misma disposicion de secciones |

No se dispone de datos de benchmarks de calidad para establecer una comparacion de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Variante "abliterated": se han atenuado o eliminado las direcciones de rechazo, lo que puede producir respuestas sin filtros de seguridad en temas sensibles; no es adecuada para produccion orientada al publico sin capas de moderacion adicionales.
- Calibracion NVFP4 suboptima: el autor reconoce que los expertos se redondearon con escalas de minimos cuadrados en lugar de la calibracion oficial, con una perdida estimada de 0,007 KLD (0,4% top-1) frente al pack calibrado.
- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`) y Basalt 0.7.0+, lo que limita su despliegue a infraestructura muy especifica.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue uniforme.
- Contexto maximo: aunque la configuracion de ejemplo admite 1.048.576 tokens, la calidad del modelo en contextos muy largos no esta documentada.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento abliterated puede incumplir politicas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: geoffsym/huihui-ai_Huihui-Qwen4-35B-A3B-abliterated-basalt](https://huggingface.co/geoffsym/huihui-ai_Huihui-Qwen4-35B-A3B-abliterated-basalt)
- [Modelo base: huihui-ai/Huihui-Qwen4-35B-A3B-abliterated](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Pack de referencia: jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- [Drafter: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Repositorio Basalt](https://github.com/jesdga95/basalt)
- [Documentacion Basalt para Qwen4 35B A3B](https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md)
- [Benchmarks de precision de Basalt para Qwen4 35B A3B](https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md)

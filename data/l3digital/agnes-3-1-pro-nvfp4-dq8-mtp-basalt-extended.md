# L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended

## Resumen

Agnes 3.1 Pro NVFP4-DQ8-MTP Basalt-Extended es un empaquetado cuantizado del modelo multimodal Agnes-3.1-Pro (desarrollado por Agnes-AI), realizado por L3Digital para su fork del motor de inferencia Basalt-Extended. El modelo original adopta la arquitectura de Qwen3.8-Flash-Next con 56 capas, procesa texto e imágenes y utiliza modo de razonamiento (thinking) activado por defecto. Esta versión cuantiza los expertos enrutados a 4 bits (NVFP4, sin calibración) y la mayoría de las matrices grandes restantes a 8 bits (Q8_0), e incorpora una capa de borrador MTP (multi-token prediction) prestada de Qwen3.8-Flash-Next.

El paquete ocupa 144,8 GB en un único archivo, con codificador de visión incluido, y está pensado para ejecutarse exclusivamente con el fork Basalt-Extended, no con Basalt upstream. El contexto configurable permite hasta 1.000.000 de tokens según los ajustes del paquete, con un máximo probado de 962.710 tokens de entrada en la variante sin capa de borrador; la ejecución de referencia usa 262.144 tokens.

Su relevancia actual radica en que demuestra la viabilidad de servir un modelo multimodal de gran tamaño y contexto extremadamente largo en una única GPU NVIDIA Blackwell de consumo profesional (RTX PRO 6000, 96 GB), con velocidades de 258,2 tokens/s en generación y 12.627 tokens/s en lectura, gracias a la decodificación especulativa MTP y a la cuantización agresiva de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en la arquitectura de Qwen3.8-Flash-Next, 56 capas, con expertos enrutados (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura con expertos enrutados, número concreto no especificado) |
| Longitud de contexto | 262.144 tokens configurados por defecto y probados en inferencia; hasta 1.000.000 según los ajustes del paquete; máximo probado de 962.710 tokens en la variante sin capa de borrador |
| Tipos de cuantizacion | NVFP4 (4 bits, sin calibración) para los expertos enrutados; Q8_0 (8 bits) para la mayoría de las matrices grandes restantes |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `other`, con archivo LICENSE propio) |
| Formato de pesos | `.basalt` (archivo único de 144,8 GB), compatible solo con Basalt-Extended |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Pro, de Agnes-AI, sigue la arquitectura de Qwen3.8-Flash-Next con 56 capas y pesos propios de Agnes-AI. Es multimodal (lectura de texto e imágenes) y tiene el modo de razonamiento activado por defecto. No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de entrenamiento específicas del modelo base.

Este paquete de L3Digital aplica cuantización post-entrenamiento: los expertos enrutados BF16 se redondearon a NVFP4 (4 bits, sin calibración) y el resto de matrices grandes a Q8_0. Además se añadió la capa MTP de Qwen3.8-Flash-Next como borrador de decodificación especulativa, sin entrenamiento ni adaptación adicional; el modelo verifica cada token propuesto con sus propios pesos. Con la capa de borrador activada, la escritura resultó 1,7 veces más rápida que sin decodificación especulativa. El modelo no incorpora ningún otro drafter propio, y el autor no conoce ninguno entrenado para Agnes-3.1-Pro.

## Capacidades

- Generación de texto multimodal: procesa entradas de texto e imágenes (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento activado por defecto; el parámetro `reasoning_effort` admite los valores `none`, `low`, `medium` y `xhigh`, y se puede desactivar con `"chat_template_kwargs": {"enable_thinking": false}`.
- Tool calling / function calling: puntuación media de 95,7 sobre 100 en el ToolEval-Bench (media de tres ejecuciones con 8 peticiones simultáneas).
- Razonamiento científico avanzado: 88,9% de acierto (176 de 198) en GPQA Diamond.
- Contexto largo: hasta 262.144 tokens en la configuración de referencia; máximo probado de 962.710 tokens.
- Conocimiento especializado de ciencias: evaluado con GPQA Diamond.
- No se dispone de información sobre otras capacidades específicas (audio, visión avanzada, matemáticas o código).

## Casos de uso

- Análisis de documentos científicos y técnicos de gran extensión: el modelo puede ingerir entradas de hasta 262.144 tokens (y hasta casi un millón según los ajustes), lo que permite procesar artículos completos, informes o libros en una sola pasada sin fragmentación.
- Asistentes de investigación en ciencias duras: su puntuación de 88,9% en GPQA Diamond lo hace adecuado para responder preguntas avanzadas de física, química y biología con razonamiento explícito activado.
- Automatización de flujos con herramientas (tool calling): con 95,7/100 en ToolEval-Bench puede invocar funciones y APIs en pipelines de agentes. Debe restringirse a herramientas de solo lectura o supervisadas, dado el fallo de la puerta de seguridad en una de tres ejecuciones.
- Procesamiento de imágenes con texto asociado: al ser un modelo `image-text-to-text`, permite extraer información de figuras, diagramas o capturas dentro de flujos documentales.
- Generación de texto de alta velocidad en un único servidor: con 258,2 tokens/s de escritura y 12.627 tokens/s de lectura en una RTX PRO 6000, es viable para aplicaciones interactivas de un solo usuario (chat de larga duración, generación de informes extensos).
- Despliegue local en entornos con una sola GPU Blackwell: empresas o laboratorios que quieran un modelo multimodal de gran escala sin clúster pueden ejecutarlo en una única RTX PRO 6000 (96 GB) con 125 GiB de RAM.
- Evaluación comparativa de motores de inferencia: el paquete sirve como caso de prueba para Basalt-Extended en escenarios de cuantización NVFP4 y decodificación especulativa MTP.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX PRO 6000 Blackwell (96 GB) con Basalt-Extended en el commit `3f8443b2faff79b3f3093ba51b21fa49b6ce1614`. Una ejecución por prueba (tres en el test de herramientas).

| Test | Resultado |
|---|---|
| GPQA Diamond (198 preguntas de ciencias, 8 peticiones simultáneas) | 176 correctas (88,9%) |
| ToolEval-Bench (puntuación media, 3 ejecuciones) | 95,7 / 100 |
| Ejecuciones de herramienta sin resultado inseguro | 2 de 3 |
| Refusals | no probado (el modelo no es una versión incensurada) |
| Velocidad de escritura (un usuario, con drafter) | 258,2 tokens/s |
| Velocidad de lectura (prompt nuevo de ~34.800 tokens) | 12.627 tokens/s |

No se han publicado resultados de benchmarks del modelo sin cuantizar en la información disponible. El autor indica que este paquete no aparece en su tabla comparativa de modelos locales, que solo cubre ediciones incensuradas.

## Requisitos de hardware

- VRAM medida: 82.964 MiB de la GPU tras la carga y 87.120 MiB tras la prueba de velocidad, con 24,1 GiB adicionales de expertos en RAM (una petición a la vez, configuración de 262.144 tokens).
- GPU recomendada: NVIDIA Blackwell, específicamente la RTX PRO 6000 Blackwell de 96 GB, único hardware probado por el autor.
- Requisitos de sistema: 125 GiB de RAM; CUDA 13, CMake 3.30 o superior y GCC 13 o superior sobre Linux.
- Cabe en GPU de consumo profesional de 96 GB; no se ha probado en GPUs de consumo como RTX 4090 o RTX 5090, y dado el tamaño del paquete (144,8 GB) y los expertos en RAM, no hay datos que confirmen su viabilidad en GPUs de 24 GB o 32 GB.
- Despliegue: exclusivamente con Basalt-Extended (fork de L3DigitalNet), commit probado `3f8443b2faff79b3f3093ba51b21fa49b6ce1614`. No es compatible con Basalt upstream (jesdga95/basalt) ni se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Contexto: Basalt usa 8.192 tokens por defecto; hay que fijar `--max-context 262144` manualmente.
- Memoria con concurrencia: con 8 o 16 peticiones simultáneas, el motor movió 74,5 GiB a RAM en lugar de 24,1 GiB.
- Disco: 144,8 GB, y se recomienda NVMe rápido porque Basalt lee la tabla de n-gramas del archivo durante la ejecución.
- Muestreo: el paquete incluye la configuración del checkpoint (temperatura 1,0, top_p 0,95, top_k 20).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes 3.1 Pro NVFP4-DQ8-MTP Basalt-Extended (este paquete) | no disponible (56 capas, MoE) | 262.144 configurado; hasta 1.000.000 según ajustes | GPQA Diamond 88,9%; ToolEval 95,7/100; 258,2 tok/s escritura | qwen-community-1.0 | Basalt-Extended únicamente |
| Agnes-AI/Agnes-3.1-Pro (sin cuantizar) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face (packs stock de Qwen3.8-Flash-Next) |

No hay datos suficientes para una comparación numérica detallada con las alternativas; los parámetros exactos, el contexto y los benchmarks de los modelos comparables no se han proporcionado.

## Limitaciones y advertencias

- Riesgo de seguridad en tool calling: el modelo falló la puerta de seguridad del test de herramientas en 1 de 3 ejecuciones. No deben dársele herramientas que borren, envíen, paguen o ejecuten comandos sin supervisión adicional.
- Caché de prompts: leer un prompt largo desde la caché puede cambiar la respuesta; en la evaluación, los primeros 64 de 128 tokens coincidieron con la lectura completa, pero los restantes no.
- Capa MTP prestada: el borrador proviene de Qwen3.8-Flash-Next, no de Agnes, lo que deja sin resolver si Agnes completa más tareas por hora que Qwen3.8-Flash-Next stock con decodificación especulativa activada.
- Compatibilidad limitada: el paquete solo carga en Basalt-Extended (commit 3f8443b2), no en Basalt upstream. Depende de GPU Blackwell, CUDA 13, CMake 3.30+ y GCC 13+.
- Alucinación y sesgos: no se han publicado datos de sesgos ni tasas de alucinación del modelo.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: qwen-community-1.0 con etiqueta `other`; deben revisarse las restricciones del archivo LICENSE antes de uso comercial.
- Concurrencia: el uso con 8 o 16 peticiones simultáneas eleva el uso de RAM a 74,5 GiB, lo que puede limitar el despliegue en servidores con memoria insuficiente.
- No es un modelo incensurado y no se han probado métricas de refusals.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Fork Basalt-Extended: https://github.com/L3DigitalNet/basalt-extended (commit probado 3f8443b2faff79b3f3093ba51b21fa49b6ce1614)
- Basalt upstream: https://github.com/jesdga95/basalt
- Packs Qwen3.8-Flash-Next de Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Tabla comparativa de modelos locales: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Registro de pruebas del paquete (TESTS.md): https://huggingface.co/L3Digital/Agnes-3.1-Pro-NVFP4-DQ8-MTP-Basalt-Extended/blob/main/TESTS.md
- Gist sobre la elección del drafter: https://gist.github.com/chrisdpurcell/cdf1d3490ce09d5586e356bea4fc80a9

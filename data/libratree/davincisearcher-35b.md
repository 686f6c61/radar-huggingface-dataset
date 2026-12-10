# LibraTree/davinciSearcher-35B

## Resumen

davinciSearcher-35B es un modelo multimodal de tipo image-text-to-text publicado por el usuario LibraTree en Hugging Face. Los pesos y la configuracion corresponden a Qwen3.5-35B-A3B, el modelo de tamano medio de la familia Qwen3.5 desarrollada por Alibaba (equipo Qwen), reempaquetado bajo un identificador propio. El repositorio contiene unicamente pesos y ficheros de configuracion en formato Transformers; no se documenta ningun ajuste fino adicional ni cambio respecto al modelo base.

Tecnicamente se trata de un modelo de lenguaje causal con codificador de vision, construido sobre una arquitectura hibrida que combina capas de atencion lineal (Gated DeltaNet) con capas de atencion completa (Gated Attention), intercaladas con capas de mezcla de expertos dispersa (MoE). Cuenta con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que le permite ofrecer un coste de inferencia propio de un modelo de 3B con calidad de un modelo denso mucho mayor.

Su relevancia actual radica en tres factores: una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, soporte declarado de 201 idiomas y dialectos, y un entrenamiento con fusion temprana de tokens multimodales que, segun el autor del modelo base, iguala o supera a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Gated Attention) con MoE disperso y codificador de vision |
| Parametros totales | 35.951.822.704 (~35B) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y KTransformers |

Otros datos de configuracion relevantes: dimension oculta 2048, 40 capas, embedding de tokens de 248.320 (con padding), 32 cabezas de atencion lineal para V y 16 para QK con dimension 128, 16 cabezas de atencion completa para Q y 2 para KV con dimension 256, RoPE de dimension 64, 256 expertos con dimension intermedia 512, y entrenamiento con MTP (multi-token prediction) multi-paso.

## Arquitectura y entrenamiento

El modelo sigue un layout de capas repetido diez veces: tres bloques de (Gated DeltaNet seguido de MoE) y un bloque de (Gated Attention seguido de MoE). La Gated DeltaNet es un mecanismo de atencion lineal que reduce el coste computacional y de memoria en contextos largos, mientras que las capas de Gated Attention convencional preservan la capacidad de recuperacion exacta de informacion. La capa MoE enruta cada token a 8 expertos de los 256 disponibles mas un experto compartido, manteniendo el coste de computo en el orden de un modelo de 3B activos.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento. Segun la model card del modelo base, la fusion temprana de tokens multimodales alcanza una eficiencia cercana al 100 % respecto al entrenamiento solo de texto, y el entrenamiento por refuerzo se escala sobre entornos multiagente con distribuciones de tarea progresivamente complejas. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. El modelo incorpora prediccion multi-token (MTP) entrenada con varios pasos, lo que habilita decodificacion especulativa nativa.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes y texto conjuntamente (pipeline image-text-to-text) con un codificador de vision integrado.
- Razonamiento, codigo y matematicas: la model card del modelo base declara paridad con Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, programacion y agentes.
- Comprension visual: descripcion de imagenes, respuesta a preguntas sobre contenido visual y tareas que combinan imagen y texto.
- Soporte de tool calling / function calling: compatible con los formatos de herramientas de Transformers, vLLM y SGLang; la version alojada Qwen3.5-Flash incluye herramientas integradas oficiales.
- Razonamiento multi-paso y agentes: entrenado con RL sobre entornos multiagente; la model card menciona etiquetas think para modos de razonamiento.
- Capacidades multilingues: 201 idiomas y dialectos declarados.
- Contexto largo: hasta 262.144 tokens nativos, extensible a 1.010.000, adecuado para documentos extensos, repositorios de codigo o historiales largos.
- Modo thinking: la model card del modelo base hace referencia a etiquetas think, indicando soporte de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener historiales de conversacion muy largos y consultar documentacion adjunta sin truncar, reduciendo la perdida de informacion en dialogos multi-turno.
- Analisis de documentos con imagenes: facturas, informes escaneados o capturas de pantalla pueden enviarse junto con preguntas en texto; el codificador de vision y la fusion temprana permiten extraer y razonar sobre el contenido visual y textual en una sola pasada.
- Generacion de codigo en produccion: su soporte de tool calling y su compatibilidad con vLLM y SGLang permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica, con un coste de inferencia cercano al de un modelo de 3B activos.
- Agentes autonomos multi-paso: el entrenamiento con RL sobre entornos multiagente y el modo thinking lo hacen adecuado para orquestacion de tareas con planificacion, uso de herramientas y verificacion de resultados.
- Asistencia en investigacion multilingue: con 201 idiomas declarados, sirve para resumir, traducir y comparar fuentes en distintos idiomas dentro de un mismo contexto largo.
- Procesamiento de repositorios completos: la extension de contexto hasta 1.010.000 tokens permite cargar bases de codigo extensas para busqueda semantica, explicacion de arquitectura o refactorizacion asistida.
- Despliegue en infraestructura moderada: al activar solo ~3B parametros por token, puede servirse en una unica GPU de gama alta con cuantizacion, lo que lo hace viable para equipos sin clusters grandes.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo base (Qwen3.5-35B-A3B). Se reproduce la seccion de conocimiento disponible; el resto de categorias de la tabla original no se incluyeron en la informacion proporcionada.

| Benchmark | GPT-5-mini (2025-08-07) | GPT-OSS-120B | Qwen3-235B-A22B | Qwen3.5-122B-A10B | Qwen3.5-27B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 83,7 | 80,8 | 84,4 | 86,7 | 86,1 | 85,3 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 (71,9 GB de repo) se necesitan del orden de 72-80 GB, lo que requiere una GPU de 80 GB (A100, H100) o varias GPUs. Con cuantizacion a 8 bits el requisito baja a ~36-40 GB; a 4 bits, a ~18-22 GB mas overhead de cache KV.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16; para cuantizacion 4-8 bits, RTX 4090 (24 GB), RTX 5090 o L40S.
- Cabe en GPU de consumo: si, en configuracion cuantizada a 4 bits en GPUs de 24 GB o mas; en bf16 no cabe en ninguna GPU de consumo.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El diseno MoE con ~3B activos y la atencion lineal sugieren un throughput alto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davinciSearcher-35B (Qwen3.5-35B-A3B) | 35B / ~3B | 262.144 (ext. 1.010.000) | 85,3 | Apache 2.0 | Pesos abiertos en HF |
| Qwen3.5-27B | 27B denso | no disponible | 86,1 | Apache 2.0 | Pesos abiertos |
| Qwen3.5-122B-A10B | 122B / ~10B | no disponible | 86,7 | Apache 2.0 | Pesos abiertos |
| Qwen3-235B-A22B | 235B / ~22B | no disponible | 84,4 | Apache 2.0 | Pesos abiertos |
| GPT-OSS-120B | 120B / no disponible | no disponible | 80,8 | no disponible | Pesos abiertos |

El modelo se situa en la gama media de la familia Qwen3.5: rinde por debajo del 27B denso y del 122B-A10B en MMLU-Pro, pero con un coste de inferencia mucho menor gracias a sus ~3B activos y a la atencion lineal.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia. No hay evidencia de validacion independiente de estos pesos.
- Reempaquetado sin documentacion propia: el autor LibraTree no aporta model card propia; toda la informacion tecnica procede del modelo base Qwen3.5-35B-A3B. No se documenta ningun ajuste fino ni cambio respecto al original.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual o con contexto muy largo.
- Sesgos: no se dispone de informacion sobre evaluaciones de sesgo o seguridad en la informacion proporcionada.
- Idiomas: aunque se declaran 201 idiomas, el rendimiento relativo por idioma no esta documentado; el castellano no tiene evaluacion especifica publicada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar el fichero LICENSE enlazado en el repositorio del modelo base antes de desplegar en produccion.
- Contexto extendido: la extension hasta 1.010.000 tokens puede degradar la calidad y aumentar el coste de memoria de la cache KV; no se documentan resultados en esa configuracion.
- Cuantizacion: no se publican pesos GGUF ni recetas de cuantizacion validadas para este repositorio concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibraTree/davinciSearcher-35B
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio (Qwen3.5-Flash): https://modelstudio.alibabacloud.com/
- Guia de usuario de Model Studio: https://www.alibabacloud.com/help/en/model-studio/text-generation

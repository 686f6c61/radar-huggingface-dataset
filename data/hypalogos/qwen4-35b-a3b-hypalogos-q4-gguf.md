# hypalogos/Qwen4-35B-A3B-Hypalogos-Q4-GGUF

## Resumen

Qwen4-35B-A3B-Hypalogos-Q4-GGUF es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hypalogos y optimizada especificamente para el motor de inferencia Hypalogos. Se trata de una cuantizacion mixta que mantiene los expertos enrutados (la mayor parte de los pesos) a 4 bits y todo lo que se lee en cada token a 8 bits, de modo que el modelo completo cabe en una sola GPU de 32 GB. La relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano con capacidades multimodales (imagen-texto) en hardware de gama profesional, con una divergencia KL de solo 0,034 frente al modelo BF16 original.

El modelo base es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados por capa (8 activos por token) y un experto compartido, con soporte de atencion lineal y atencion dispersa mediante indexer. La cuantizacion conserva la cabeza de prediccion multi-token (MTP) como drafter separado para decodificacion especulativa, y un fichero de proyeccion multimodal (mmproj) para procesar imagenes y PDF. La licencia es Apache 2.0.

Esta ficha se centra en el artefacto GGUF cuantizado, no en el modelo base original, por lo que muchos datos de entrenamiento y benchmarks del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, atencion dispersa (indexer) y prediccion multi-token (MTP) |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | 8 de 256 expertos enrutados por token, mas experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262K tokens por defecto; hasta 1M tokens con la receta `qwen4-q4-1to4` desde dos GPUs |
| Tipos de cuantizacion | Q4_K, IQ4_NL, Q8_0, Q6_K, F32, BF16 (mixta por familia de tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo, drafter y mmproj separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas. Cada capa contiene 256 expertos enrutados, de los cuales se activan 8 por token, mas un experto compartido que se aplica siempre. La arquitectura incorpora atencion lineal (tensores `ssm_*`), atencion dispersa con proyecciones de indexer, conexiones de hiperconexion (`hc_*`) y proyecciones N-gram (`ple_key`, `ple_value`, `per_layer_token_embd`). Incluye una cabeza de prediccion multi-token (MTP) que se distribuye como fichero drafter independiente para decodificacion especulativa.

La cuantizacion Hypalogos Q4 aplica Q4_K a las proyecciones gate y up de los expertos enrutados, IQ4_NL a las proyecciones down de los expertos y a la tabla de embeddings N-gram, Q8_0 a las proyecciones de atencion, experto compartido, hiperconexiones, proyecciones N-gram, embeddings de token y proyecciones de atencion lineal, Q6_K a la cabeza de salida, F32 a gates de atencion lineal, routers, convoluciones y normas, y BF16 a las proyecciones del indexer (igual que en el modelo fuente). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262K tokens por defecto y hasta 1M tokens en configuraciones multi-GPU.
- Razonamiento y codigo: la model card menciona su uso en transcripciones de codigo agentico y chat de programacion.
- Vision: lectura de imagenes y documentos PDF mediante el fichero `mmproj-Qwen4-35B-A3B-F16.gguf` (encoder de vision convertido a F16).
- Decodificacion especulativa: el drafter MTP (`mtp-Qwen4-35B-A3B-shared-Q8_0.gguf`) acelera la generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona uso en chats de codigo agentico, pero no se detallan capacidades de agente.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona "thinking off" como opcion de ejecucion, lo que sugiere un modo de razonamiento configurable.

## Casos de uso

- Asistente de programacion en local: el modelo puede mantener conversaciones de codigo de unos 2.000 tokens con decodificacion rapida (unos 147 tokens por segundo en una AMD Radeon AI PRO R9700 con thinking desactivado), adecuado para entornos de desarrollo sin conexion a la nube.
- Procesamiento de documentacion tecnica con imagenes y PDF: gracias al fichero mmproj, el modelo lee diagramas, capturas y documentos PDF dentro de la conversacion, util para extraer informacion de manuales o informes escaneados.
- Analisis de repositorios y code review: con 262K tokens de contexto por defecto, puede ingerir multiples ficheros de codigo y mantener el hilo de una revision completa en una sola sesion.
- Chat de atencion al cliente con contexto largo: la ventana de 262K tokens permite gestionar historiales de conversacion extensos y documentacion de producto sin truncar.
- Despliegue en una sola GPU de 32 GB: al ocupar unos 20,6 GB de pesos en GPU (mas 12,1 GB que pueden residir en RAM del sistema), es viable en estaciones de trabajo con una GPU profesional de 32 GB, sin necesidad de cluster.
- Prototipado de agentes multimodales: la combinacion de vision, contexto largo y decodificacion especulativa permite construir pipelines que alternan texto e imagenes con latencia contenida en hardware local.
- Inferencia con expansion automatica de GPUs: la receta `qwen4-q4-1to4` anade GPUs (hasta cuatro) segun la carga, lo que facilita escalar de una a varias GPU sin cambiar de artefacto.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 original, medidas con la divergencia KL de llama.cpp sobre transcripciones de codigo agentico:

| Metrica | Hypalogos Q4 (este fichero) | Hypalogos Q8 |
|---|---|---|
| Divergencia KL, contexto 2K | 0,034 | 0,021 |
| Divergencia KL, contexto 16K | 0,035 | 0,024 |
| Mismo token top, contexto 2K | 92,7% | 94,4% |
| Mismo token top, contexto 16K | 94,7% | 95,9% |

Rendimiento de inferencia medido: aproximadamente 147 tokens por segundo en una AMD Radeon AI PRO R9700, con thinking desactivado, decodificacion greedy y unos 2.000 tokens de codigo en la conversacion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 20,6 GB de pesos en GPU, mas unos 12,1 GB (tabla N-gram y embeddings de token) que el runtime puede mantener en RAM del sistema. El fichero del modelo ocupa 32,6 GB en disco.
- GPU recomendadas: una GPU de 32 GB (la model card cita la AMD Radeon AI PRO R9700). Para la receta multi-GPU se contemplan hasta cuatro GPUs con 128, 192 o 256 GB de RAM del sistema en configuraciones de 2, 3 o 4 GPUs.
- Cabe en GPU de consumo: no se indica compatibilidad con GPUs de consumo; el requisito de 32 GB de VRAM supera la mayoria de tarjetas consumer actuales.
- Opciones de despliegue: Hypalogos Inference Engine 1.1.0 o superior (motor para el que fue construido, con recetas `qwen4-q4-1gpu` y `qwen4-q4-1to4`). La model card no menciona otros runtimes como vLLM, llama.cpp u Ollama para este artefacto concreto.
- Latencia y throughput: unos 147 tokens por segundo en una AMD Radeon AI PRO R9700 (thinking off, greedy, ~2.000 tokens de codigo en contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hypalogos-Q4 (este) | 55.518.065.792 totales, MoE 8/256 activos | 262K por defecto, hasta 1M | Q4_K / IQ4_NL / Q8_0 mixta | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Hypalogos-Q8 | 55.518.065.792 totales, MoE 8/256 activos | 262K por defecto, hasta 1M | Q8 (mayor fidelidad) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 55.518.065.792 totales, MoE 8/256 activos | 262K por defecto, hasta 1M | BF16 | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: 0,034 de divergencia KL a 2K y 0,035 a 16K, con un 92,7% y 94,7% de coincidencia en el token top respectivamente. Para tareas que requieran maxima precision puede ser preferible la version Q8.
- El modelo requiere el motor Hypalogos Inference Engine 1.1.0 o superior para aprovechar el drafter MTP y el fichero de vision; con runtimes anteriores o sin el mmproj, el modelo solo procesa texto.
- El drafter y el mmproj son ficheros separados que deben descargarse en la misma carpeta que el modelo; sin ellos se pierden velocidad y capacidades multimodales.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no disponible; la lista de idiomas soportados no se especifica.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el fichero LICENSE y NOTICE incluidos en el repositorio por si hubiera condiciones adicionales del modelo base.
- El requisito de 32 GB de VRAM limita su despliegue a GPUs profesionales; en configuraciones multi-GPU se necesita ademas entre 128 y 256 GB de RAM del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q4-GGUF
- Version Q8: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Hypalogos: https://hypalogos.ai
- Cuantizacion Hypalogos Q4 para Qwen3.8 Flash: https://huggingface.co/hypalogos/Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF

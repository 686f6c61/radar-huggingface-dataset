# Biomanticus/Qwen4-35B-A3B-UD-IQ3_XXS-UD3.5-Basalt

## Resumen

Qwen4-35B-A3B-UD-IQ3_XXS-UD3.5-Basalt es una conversion al formato Basalt del GGUF cuantizado en IQ3_XXS que Unsloth publico para Qwen4-35B-A3B, el modelo abierto de la serie Qwen4 de Alibaba. Se trata de un modelo MoE (expertos mezcla) de 35.000 millones de parametros totales con 3B parametros activos, que ademas incorpora una matriz de embeddings de n-gramas de 20B y un modulo MTP de 2B para decodificacion especulativa. La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa y soporta vision mediante un encoder dedicado, con una ventana de contexto nativa de 1.000.000 de tokens.

El modelo esta orientado a cargas agenticas de largo horizonte y a tareas de productividad, con enfasis en eficiencia de tokens: menos rondas de interaccion y razonamiento mas conciso por ronda. Al ser MoE con solo 3B parametros activos, resulta viable en hardware de consumo cuando se cuantiza a 3 bits, especialmente si se descarga la matriz de n-gramas (Engram) a SSD. Esta ficha describe la conversion Basalt publicada por Biomanticus, que incluye el proyector de vision en FP16 y un drafter DFlash2, aunque no incluye MTP en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibr温rido de atencion lineal (Gated DeltaNet) y atencion dispersa; MoE con embeddings de n-gramas (Engram) |
| Parametros totales | 35B (mas 20B de embeddings de n-gramas y 2B de MTP en el modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativa en el modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | IQ3_XXS (UD-IQ3_XXS Dynamic v3.5, conversion Basalt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), con vision projector `mmproj-Q4-35-F16.gguf` en FP16 y drafter DFlash2; el GGUF origen es UD-IQ3_XXS Dynamic v3.5 de Unsloth |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con encoder de vision, disenado por Alibaba sobre un layout hibrido de 40 capas: 10 bloques de 3 portales Gated DeltaNet seguidos de un bloque MoE con atencion dispersa (Qwen Spar...). La dimension oculta es 2048 con token embedding de 248.320 entradas. El componente Engram anade 10 millones de n-gramas (bigramas y trigramas en la capa 2) que mejoran la calidad sin incrementar el computo ni la memoria del acelerador, y pueden descargarse a SSD para reducir el consumo de RAM y VRAM. El modulo MTP (2B) esta pensado para decodificacion especulativa opcional en los cuantizados oficiales; esta conversion Basalt del usuario Biomanticus no lo incluye y emplea un drafter DFlash2 como alternativa.

El entrenamiento del modelo base paso por pre-entrenamiento y post-entrenamiento, enfocados en productividad y tareas agenticas de largo horizonte, con mejoras especificas en generacion de codigo para entregables visuales y creativos (frontend, modelado 3D y desarrollo de juegos con software profesional). No se han publicado en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La cuantizacion Dynamic v3.5 de Unsloth reduce un 10-20% el razonamiento respecto a otros cuantizados segun la documentacion del autor.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (etiquetas think) y niveles de esfuerzo de razonamiento diferenciados.
- Comprension de imagenes y texto (pipeline image-text-to-text) con proyector de vision en FP16.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Razonamiento matematico y resolucion de problemas de conocimiento.
- Soporte de tool calling y function calling orientado a agentes.
- Capacidades agenticas de largo horizonte con contexto nativo de 1.000.000 de tokens y cache reducida por la atencion lineal.
- Capacidades multilingues: presentes en el modelo base Qwen4, aunque la lista exacta de idiomas no esta disponible en esta ficha.
- Decodificacion especulativa mediante drafter DFlash2 en el paquete Basalt (sin MTP incluido).
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas conciso por ronda.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1.000.000 de tokens) sin fragmentar el historial, algo util para cuentas con muchas interacciones previas o documentos de referencia extensos.
- Agentes autonomos en entornos de desarrollo: su soporte de tool calling y su capacidad para tareas de largo horizonte permiten encadenar ediciones de codigo, ejecuciones de tests y correcciones en un bucle continuo con menos rondas que modelos de contexto corto.
- Generacion de frontend y prototipos visuales: las capacidades declaradas en entregables visuales y creativos lo hacen adecuado para generar interfaces a partir de bocetos o capturas, usando el encoder de vision.
- Automatizacion de documentacion tecnica con imagenes: pipeline image-text-to-text que permite extraer informacion de diagramas, capturas o PDF renderizados y combinarla con texto para producir manuales.
- Analisis de codigo de repositorios extensos: la ventana nativa de 1M de tokens permite cargar gran parte de un proyecto en una sola pasada para revisiones de seguridad o refactorizaciones.
- Despliegue local en portatil o estacion de trabajo: al ser MoE con 3B activos, puede correr en un portatil con 18 GB de RAM (segun Unsloth) descargando Engram a SSD, lo que lo hace util para prototipos de agentes sin GPU de datacenter.
- Asistente interno con privacidad de datos: la licencia Apache 2.0 y el formato Basalt local permiten ejecutar el modelo on-premise sin enviar informacion sensible a terceros.
- Generacion de codigo en pipelines de CI/CD: integrable como componente de revision de cambios con tool calling para consultar ficheros, ejecutar comandos y proponer parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La documentacion de Unsloth menciona que los cuantizados Dynamic v3.5 han sido evaluados en Terminal Bench 4.1 (afirmando ser los cuantizados con mayor precision en esa prueba), y la model card enlaza a graficos de benchmark, pero no se proporcionan cifras concretas en los datos extraidos. Tampoco se han facilitado resultados de MMLU, HumanEval, GSM8K ni similares para el modelo base o para esta conversion Basalt.

## Requisitos de hardware

- VRAM estimada: al tratarse de un cuantizado IQ3_XXS de 35B con 3B activos y un proyector de vision en FP16, la estimacion razonable ronda los 15-20 GB para los pesos completos en VRAM; Unsloth afirma que el 3-bit GGUF puede ejecutarse con 18 GB de RAM si se descarga el Engram a SSD.
- GPU recomendadas para el modelo base sin cuantizar: A100 80GB, H100 o H200 para despliegue en datacenter; una RTX 4090 de 24 GB no es suficiente para el modelo completo en precision alta pero si para este cuantizado IQ3_XXS en la mayoria de configuraciones.
- GPU de consumo: si cabe en GPUs consumer de 24 GB (RTX 4090, RTX 5090) y, con descarga de Engram a SSD y el cuantizado IQ3_XXS, en equipos con 18 GB de RAM.
- Opciones de despliegue: motor Basalt v0.11.0 (recomendado para este paquete con drafter DFlash2), llama.cpp y Unsloth Desktop. No se indica soporte explicito para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa (DFlash2 en este paquete; MTP en los cuantizados oficiales) esta pensada para acelerar la inferencia, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ3_XXS-UD3.5-Basalt (esta ficha) | 35B / 3B | 1.000.000 tokens | Si (mmproj FP16) | Apache 2.0 | HF, formato Basalt |
| Qwen4-35B-A3B (modelo base, Alibaba) | 35B / 3B (+20B n-gramas, +2B MTP) | 1.000.000 tokens | Si | Apache 2.0 | HF oficial y blog de Qwen |
| Qwen4-35B-A3B-GGUF-UD-IQ3_XXS Dynamic v3.5 (Unsloth) | 35B / 3B | 1.000.000 tokens | Si | Apache 2.0 | HF, formato GGUF con MTP |
| Qwen4-Max (Alibaba) | No disponible | No disponible | No disponible | No disponible | Modelo propietario / cerrado de la serie Qwen4 |

Las tres variantes abiertas comparten arquitectura, parametros y contexto; las diferencias estan en el formato de empaquetado (Basalt frente a GGUF), en la inclusion o no del modulo MTP para decodificacion especulativa y en el drafter asociado (DFlash2 en esta conversion).

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible; el modelo base Qwen4 hereda los sesgos tipicos de modelos preentrenados con datos web, pero no se especifican.
- Riesgo de alucinacion: el modelo base carece de datos publicados de evaluacion de factualidad en esta ficha, y el cuantizado a 3 bits puede degradar ligeramente la precision frente a pesos en mayor precision.
- Contexto e idiomas: la etiqueta `language` no esta informada en la model card, por lo que no se puede confirmar que idiomas se han validado en este cuantizado; el contexto nativo de 1M es del modelo base y depende de los parametros de configuracion del motor (RoPE scaling, cache, etc.).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion siempre que se conserve la licencia y el aviso de copyright; no se indica restriccion adicional para este tipo de conversion.
- Caveats de produccion: esta conversion Basalt no incluye MTP, por lo que la aceleracion por decodificacion especulativa depende del drafter DFlash2 del motor; requiere Basalt v0.11.0. El autor de la conversion es un usuario externo (Biomanticus) con 0 descargas y 0 likes en el momento de redactar, por lo que no ha sido validado por la comunidad; para produccion se recomienda el GGUF original de Unsloth. El repo de 31 GB de tamano incluye el GGUF origen y los ficheros auxiliares.

## Enlaces

- Ficha en Hugging Face de esta conversion: https://huggingface.co/Biomanticus/Qwen4-35B-A3B-UD-IQ3_XXS-UD3.5-Basalt
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guia de ejecucion de Qwen4-35B-A3B en Unsloth: https://unsloth.ai/docs/models/qwen4
- Documentacion de Unsloth Dynamic 3.5 GGUF: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Blog oficial de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog oficial de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Guia de MTP y decodificacion especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guia de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Discord de Unsloth: https://discord.gg/unsloth

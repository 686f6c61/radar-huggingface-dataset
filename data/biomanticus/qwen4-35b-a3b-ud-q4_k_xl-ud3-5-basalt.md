# Biomanticus/Qwen4-35B-A3B-UD-Q4_K_XL-UD3.5-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones de parametros activos por token, al que se anaden 20.000 millones de parametros adicionales en forma de embeddings de n-gramas y 2.000 millones en un modulo MTP. Su arquitectura hibrida combina atencion lineal y atencion dispersa, lo que le permite operar con una ventana de contexto nativa de 1.000.000 de tokens con un coste de cache drasticamente reducido.

El artefacto publicado por Biomanticus no es el modelo original, sino una conversion al formato Basalt de la cuantizacion UD-Q4_K_XL Dynamic v3.5 que Unsloth publico en GGUF a partir de Qwen4-35B-A3B. Esta pensado para ejecutarse con el motor Basalt v0.11.0, incluye un proyector de vision en FP16 (`mmproj-Q4-35-F16.gguf`) y un drafter DFlash2 para decodificacion especulativa, pero no incorpora el modulo MTP.

La relevancia de esta publicacion radica en que demuestra la cadena de herramientas de cuantizacion comunitaria (Unsloth Dynamic v3.5, tokens de razonamiento mas concisos y 10-20 % menos razonamiento que otras cuantizaciones, segun la documentacion de Unsloth) y la portabilidad entre motores de inferencia. Para desarrolladores que quieran evaluar Qwen4 en local, este formatoBasalt es una alternativa al GGUF original, si bien su ecosistema es mucho mas joven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: atencion lineal (Gated DeltaNet) + atencion dispersa + MoE; capa 2 con embeddings de n-gramas; codificador de vision |
| Parametros totales | 35B (mas 20B de embeddings de n-gramas y 2B de MTP, segun la model card del modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | Este repo: UD-Q4_K_XL Dynamic v3.5 en formato Basalt; el autor de la cuantizacion base (Unsloth) publica otras variantes GGUF (hasta 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`); proyector de vision en GGUF FP16 (`mmproj-Q4-35-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo se construye sobre una pila de 40 capas dispuestas en un layout hibrido de 10 bloques, cada uno con tres sub-bloques de tipo (Gated DeltaNet -> MoE) y un sub-bloque de tipo (Qwen Sparse Attention). La dimension oculta es 2048 y el vocabulario de tokens suma 248.320 entradas (con padding). A ello se suman 10.000.000 de embeddings de bi-gramas y tri-gramas insertados en la capa 2, que segun la documentacion de Qwen mejoran la calidad del modelo sin incrementar el computo ni la memoria del acelerador. La combinacion de atencion lineal y dispersa reduce la huella de cache y acelera la inferencia en secuencias largas.

El artefacto concreto es una conversion a Basalt de la cuantizacion UD-Q4_K_XL Dynamic v3.5 de Unsloth, que segun su documentacion ofrece mayor precision y entre un 10 % y un 20 % menos de tokens de razonamiento que otras cuantizaciones. El empaquetado Basalt incluye un proyector de vision en FP16 y un drafter DFlash2 para decodificacion especulativa, pero no el modulo MTP, que si esta presente en la coleccion GGUF original de Unsloth. En cuanto a datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), la informacion disponible no detalla estos puntos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modos de esfuerzo configurables ("effort levels"), segun la documentacion de Qwen.
- Entradas multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y el pack incluye proyector de vision.
- Capacidades de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agentico de largo alcance ("long-horizon agentic"): tareas mantenidas durante muchas interacciones con un contexto de hasta 1.000.000 de tokens.
- Eficiencia de tokens: la documentacion de Qwen afirma que las tareas requieren menos rondas de interaccion y razonamientos mas concisos.
- Uso en local y autoalojado, con soporte en Basalt v0.11.0, llama.cpp y Unsloth Desktop.
- Descodificacion especulativa mediante drafter DFlash2 (incluido) y MTP (no incluido en este pack).
- Soporte de etiquetas think (mencionado en la documentacion de Unsloth sobre modos de razonamiento).
- Tool calling / function calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistentes agenticos de largo alcance: tareas que requieren decenas de pasos (consulta de multiples herramientas, navegacion por repositorios, elaboracion de informes) se benefician de la ventana de 1.000.000 de tokens y de una cache pequeña, lo que permite mantener el estado de la tarea sin reenviar todo el historial.
- Desarrollo frontend asistido: generacion de componentes, refactorizacion de proyectos grandes y trabajo con frameworks mediante conversaciones largas con el codigo completo en contexto.
- Analisis de documentos extensos: ingesta de manuales, contratos o expedientes completos (cientos o miles de paginas) en una sola ventana, sin trocear ni recuperar por fragmentos.
- Evaluacion visual asistida: el proyector de vision permite procesar capturas de interfaz, diagramas o imagenes de diseno para tareas de revision de UI, generacion de descripciones o generacion de codigo a partir de maquetas.
- Despliegue en estaciones de trabajo modestas: gracias a los 3.000 millones de parametros activos y a la cuantizacion Q4, un equipo consumer puede servir el modelo en local; el offload de los embeddings de n-gramas a SSD (mencionado en la documentacion de Unsloth) reduce aun mas los requisitos de RAM/VRAM.
- Prototipado rapido de agentes con herramienta de vision: combinando el drafter DFlash2 y la cuantizacion Q4, se puede iterar rapidamente sobre prompts y flujos agenticos sin coste de API.
- Analisis de codigo heredado a gran escala: con el contexto largo y la capacidad de codigo, el modelo puede revisar repositorios completos y proponer cambios coherentes entre archivos.

## Benchmarks y rendimiento

La model card menciona comparativas de Unsloth Dynamic v3.5 frente a otras cuantizaciones y referencia "Terminal Bench 4.1" como benchmark de referencia, pero no proporciona cifras numericas en el texto extraido. Tampoco se publican resultados de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4: el repositorio ocupa 38,7 GB, por lo que el modelo cuantizado requiere aproximadamente 35-40 GB entre pesos y cache. La ventana de 1.000.000 tokens no es practica en consumer con Q4 sin offload.
- Unsloth documenta que sus cuantizaciones de 3 bits pueden ejecutarse en 18 GB de RAM si se usa el offload de los embeddings de n-gramas a SSD con Unsloth Desktop.
- GPU recomendadas: H100 80 GB o A100 80 GB para servirlo sin offload; con Q4 cabe en una RTX 4090 24 GB solo en configuraciones muy agresivas de offload o en cuantizaciones menores.
- Opciones de despliegue: Basalt v0.11.0 (motor recomendado para este artefacto), llama.cpp y Unsloth Desktop. vLLM y TGI no estan documentados para este formato en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable. Se puede ofrecer una comparativa basica con el modelo base y la version GGUF original:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1.000.000 | safetensors (FP/BF16, no confirmado en la info) | Apache-2.0 | Hugging Face: Qwen/Qwen4-35B-A3B |
| Qwen4-35B-A3B UD-Q4_K_XL Dynamic v3.5 (Unsloth) | 35B totales, 3B activos | 1.000.000 | GGUF | Apache-2.0 | Hugging Face: unsloth/Qwen4-35B-A3B-GGUF |
| Qwen4-35B-A3B-UD-Q4_K_XL-UD3.5-Basalt (este repo) | 35B totales, 3B activos | 1.000.000 | Basalt | Apache-2.0 | Hugging Face: Biomanticus/Qwen4-35B-A3B-UD-Q4_K_XL-UD3.5-Basalt |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han documentado evaluaciones de sesgo para esta conversion.
- Riesgo de alucinacion: inherente a todos los modelos de lenguaje; la conversion no altera el comportamiento del modelo base pero no se ha evaluado de forma independiente.
- Idiomas: la model card no especifica los idiomas soportados, por lo que el soporte multilingue real (en particular en castellano) no esta verificado.
- Licencia: Apache-2.0 permite uso comercial y modificaciones; hay que conservar los avisos de licencia y atribuciones de Qwen, Unsloth y Biomanticus.
- Caveat de produccion: este artefacto depende del motor Basalt v0.11.0 y no incluye el modulo MTP (si esta en la version GGUF de Unsloth); la decodificacion especulativa se cubre con el drafter DFlash2.
- La cuantizacion Q4 introduce perdida de precision frente al modelo base, y el tamaño de 38,7 GB limita el despliegue en equipos con menos de 40 GB de memoria combinada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no existe validacion comunitaria ni evidencia de estabilidad en produccion.
- No inventar cifras ni comparativas: las ventajas ("10-20 % menos de razonamiento") provienen de la documentacion de Unsloth y no estan verificadas de forma independiente en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Biomanticus/Qwen4-35B-A3B-UD-Q4_K_XL-UD3.5-Basalt
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guia de ejecucion de Qwen4-35B-A3B: https://unsloth.ai/docs/models/qwen4
- Documentacion de Unsloth Dynamic v3.5: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de MTP y decodificacion especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guia de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth

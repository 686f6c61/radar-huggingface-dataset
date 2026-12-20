# emee-ai/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion en formato GGUF del modelo multimodal Muse Glimmer 1.5, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. El repositorio, mantenido por el usuario emee-ai, empaqueta el modelo base en cuantizacion INT4 (Q4_K) junto con el proyector de vision (`mmproj`) y el drafter DFlash-2, pensados para su ejecucion en llama.cpp y en equipos de consumo.

El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros, con un codificador de percepcion ViT-G/14 de unos 1,8 mil millones adicionales, contexto de mas de 1 millon de tokens y soporte nativo de entradas de texto, imagen y video. Su diseno prioriza flujos agente y programacion, con decodificacion especulativa y destilacion consciente de cuantizacion (QAD) para acelerar la inferencia local sin aumentar el tamano.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 30B con vision y contexto de 1M en hardware sin aceleradores NVFP4, mediante cuantizacion INT4 (INT4w/INT8a). El repositorio ocupa 19,2 GB y registra 486 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de vision); 27.854.794.240 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | INT4 (INT4w/INT8a) en este repo, Q4_K en GGUF; el modelo base tambien ofrece NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K), mas proyector de vision mmproj y drafter DFlash-2 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimension oculta de 6656, patron de atencion `[Local, Local, Local, Global]` repetido, ventana deslizante de 2048 tokens en las capas locales y atencion con compuertas. Usa GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968 y RoPE (theta = 500.000) aplicado solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE mas 2.048 especiales). El codificador de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, ancho 1536 y patch de 14, con un maximo de 4096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados por proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Como innovaciones destacables, el modelo incorpora destilacion consciente de cuantizacion (QAD) desde el modelo BF16 para las variantes NVFP4 e INT4, decodificacion especulativa con drafters DFlash-2 (~2,8B, 5 capas, QAT W4A16) y un motor propio, `muse-inference`, construido sobre PyTorch, ExecuTorch y Helion.

## Capacidades

- Generacion de texto y razonamiento con trazas mas cortas que la version 1.0.
- Programacion y tareas agente de varios pasos.
- Entrada multimodal: texto, imagen y video; salida solo de texto.
- Uso de herramientas (tool calling / function calling) y secuencias de llamadas mas concisas.
- Razonamiento multi-paso para flujos agente de larga duracion.
- Manejo de contexto extendido de mas de 1M de tokens, reforzado con entrenamiento en contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think, segun la model card.
- Inferencia local acelerada mediante decodificacion especulativa en hardware de consumo compatible.

## Casos de uso

- Asistencia de programacion en IDE: el modelo completa tareas de codigo multi-archivo gracias a su contexto de 1M+ tokens, lo que permite cargar repositorios completos o historiales largos de conversacion sin truncar.
- Agentes autonomos de desarrollo: con tool calling y razonamiento multi-paso, puede orquestar llamadas a herramientas (ejecucion de tests, consultas a APIs) en pipelines de CI/CD con trazas de razonamiento reducidas que abaratan el coste por tarea.
- Analisis de documentacion tecnica con imagenes: la entrada de imagen y video permite extraer informacion de diagramas de arquitectura, capturas de pantalla o manuales escaneados, hasta 4096 tokens visuales por imagen.
- Revision de codigo y deteccion de errores en produccion: integrado via llama.cpp o el servidor HTTP de `muse-inference`, puede revisar diffs y sugerir correcciones en un flujo de integracion continua.
- Despliegue local en estaciones de trabajo: la cuantizacion INT4 (Q4_K) y el drafter DFlash-2 permiten ejecutar el modelo en GPUs de consumo o CPUs con operaciones INT8 nativas, sin depender de la nube.
- Prototipado de asistentes multimodales: para aplicaciones que combinan texto e imagen (por ejemplo, soporte tecnico con capturas), el modelo ofrece una alternativa Apache 2.0 sin restricciones comerciales.
- Procesamiento de video para resumenes: aunque la salida es solo texto, la entrada de video habilita transcripcion descriptiva y extraccion de eventos en flujos de analisis de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica perdidas medias de precision frente al modelo BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 19,2 GB, por lo que la cuantizacion Q4_K requiere aproximadamente 20-24 GB de VRAM incluyendo cache KV y el proyector de vision; el modelo base en BF16 necesitaria del orden de 60 GB.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPUs con operaciones INT8 nativas (Apple M5+ con Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel) para la variante INT4; CPUs como alternativa.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo, RTX 4090) usando Q4_K y ventanas de contexto moderadas; el contexto de 1M completo exige mas memoria.
- Opciones de despliegue: llama.cpp (formato nativo de este repo), `muse-inference` (servidor HTTP local con tool calling y multi-sesion), y runtimes con soporte de INT8 activado; no se menciona soporte nativo en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card solo afirma una inferencia local mas rapida gracias a QAD y decodificacion especulativa.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la model card; al entrenarse con datos de productos y servicios de Meta, pueden aparecer sesgos de dominio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere verificacion en tareas criticas.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto de 1M+ puede degradar la precision en ventanas muy largas y exige memoria adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de terceros mencionados en la model card.
- Caveats para produccion: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no ha llegado a los motores upstream y remite a una guia temporal de inicio; la cuantizacion INT4 introduce una perdida media de precision del 2,0% frente a BF16.
- El repositorio es una redistribucion de terceros (emee-ai) con 0 likes y 486 descargas; la integridad de los ficheros GGUF no esta verificada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion NVFP4: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

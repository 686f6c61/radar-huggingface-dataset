# ml-resources/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse-Glimmer-1.5-30B-assistant es el drafter DFlash-2 en BF16 que acompana a Muse-Glimmer-1.5-30B, un modelo de lenguaje causal denso de aproximadamente 29,6B de parametros desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. No es un modelo independiente: es el componente de decodificacion especulativa que acelera la inferencia del modelo base en hardware local, con unos 2,77B de parametros en pesos segun los metadatos del Hub y un repositorio de 5,5 GB.

La relevancia de esta ficha esta en que el drafter viene acompanado de la arquitectura del modelo base, que combina un transformer causal denso con un encoder de percepcion ViT-G/14 de unos 1,8B de parametros, ventana de contexto de 1M+ tokens, atencion con patron local/global y soporte nativo de imagen y video. El conjunto esta orientado a flujos agenticos y generacion de codigo con despliegue local eficiente, mediante destilacion con conciencia de cuantizacion (QAD) y decodificacion especulativa DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 de 5 capas para decodificacion especulativa; modelo base: transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | 2.772.159.744 en este repositorio (drafter); ~29,6B en el modelo base (incluye encoder de vision) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens (modelo base) |
| Tipos de cuantizacion | BF16 en este repositorio; el modelo base ofrece NVFP4 e INT4 (INT4w/INT8a), con drafter en W4A16 NVFP4 o W4A16 INT4 (grupo 256) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el drafter DFlash-2 en BF16, de 5 capas y unos 2,8B de parametros, entrenado con QAT en W4A16 para las variantes cuantizadas. Su funcion es proponer tokens candidatos que el modelo base de 29,6B verifica en paralelo, reduciendo el coste por token generado. En las variantes cuantizadas, el drafter aplica W4A16 (NVFP4 con bloques 1x16 o INT4 con grupo 256) sobre atencion, MLP y proyeccion de caracteristicas, sin cuantizar activaciones ni cache KV.

El modelo base emplea un transformer causal denso de 52 capas, dimension oculta 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14. El corte de conocimiento es el 28 de febrero de 2026. Los datos de entrenamiento son contenido multimodal de fuentes publicas, de terceros y de productos de Meta, curados por proveedores externos y personal de Meta; no se detallan el numero de tokens ni si hubo RLHF o DPO. Las variantes cuantizadas se obtuvieron por destilacion con conciencia de cuantizacion (QAD) desde el modelo BF16.

## Capacidades

- Generacion de texto y razonamiento con trazas mas cortas que en la version 1.0, segun la model card.
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion complejas.
- Flujos agenticos multi-paso con secuencias de llamadas a herramientas mas concisas.
- Soporte de tool calling y function calling, tambien en el servidor local de muse-inference.
- Entrada multimodal nativa de imagen y video (hasta 4.096 tokens visuales por imagen); la salida es solo texto.
- Manejo de contexto largo de 1M+ tokens para sesiones de codigo y agentes de larga duracion.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido en este repositorio.
- Multilingue: no se especifican los idiomas soportados.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el par modelo base mas drafter reduce la latencia por token en GPU de consumo, lo que hace viable la asistencia en tiempo real sin conexion a la nube.
- Agentes de programacion multi-paso: la ventana de 1M+ tokens permite mantener en contexto repositorios completos y trazas largas de herramientas durante tareas de refactorizacion o depuracion.
- Revision de codigo en pipelines de CI/CD: el soporte de tool calling permite invocar linters y ejecutar pruebas desde el propio flujo agentico y resumir los resultados.
- Analisis de capturas y videos de interfaz: el encoder ViT-G/14 admite entrada de imagen y video para tareas de QA visual, extraccion de texto de pantallas o generacion de pasos de reproduccion de errores.
- Asistentes de documentacion tecnica: con contexto largo puede indexar manuales extensos y responder preguntas citando secciones concretas.
- Servidor local de inferencia para aplicaciones existentes: muse-inference expone un servidor HTTP con tool calling y multiples sesiones, de modo que aplicaciones compatibles con API de chat pueden apuntar a el sin cambios.
- Despliegue en portatiles con Apple Silicon o CPU: las variantes INT4w/INT8a estan pensadas para hardware con operaciones INT8 nativas, incluidos aceleradores neuronales de Apple M5+ y CPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica perdidas medias de precision de las variantes cuantizadas frente al modelo BF16: 1,3 % para NVFP4 y 2,0 % para INT4.

## Requisitos de hardware

- Drafter BF16 (este repositorio): unos 5,5 GB de pesos; requiere cargar ademas el modelo base de ~29,6B, por lo que la VRAM total depende de la cuantizacion elegida para el modelo principal.
- Modelo base en NVFP4: orientado a GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos.
- Modelo base en INT4w/INT8a: hardware con operaciones INT8 nativas (Apple M5+ con Neural Accelerators, NVIDIA anteriores a Blackwell, GPU AMD/Intel y CPU); en runtimes sin aceleracion nativa se sirve en W4A16 con activaciones BF16/FP16.
- No se dispone de cifras concretas de VRAM por configuracion ni de GPU recomendadas especificas en la informacion proporcionada.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion) con servidor HTTP local; el encoder de percepcion cuantizado se distribuye tambien en GGUF (Q4_1/Q8_0), lo que sugiere soporte de llama.cpp para esa parte, aunque no se detalla el runtime completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant (este repo) | 2,77B (drafter) | 1M+ (modelo base) | Apache 2.0 | Drafter DFlash-2 BF16 para decodificacion especulativa del modelo base |
| Muse-Glimmer-1.5-30B (modelo base) | ~29,6B | 1M+ | Apache 2.0 | Modelo completo multimodal con encoder ViT-G/14 |
| Muse-Glimmer-1.0 | No disponible | No disponible | No disponible | Arquitectura previa sobre la que se construye la 1.5 |

No hay en la informacion disponible otros drafters ni modelos comparables de terceros con datos verificables.

## Limitaciones y advertencias

- Este repositorio no es utilizable por si solo: es un drafter que requiere el modelo base Muse-Glimmer-1.5-30B para funcionar.
- Las variantes cuantizadas pierden precision frente a BF16 (1,3 % con NVFP4 y 2,0 % con INT4 segun el autor); conviene validar en la tarea concreta antes de produccion.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni composicion exacta del dataset de entrenamiento.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue mas alla de lo que se verifique.
- El corte de conocimiento es febrero de 2026; el modelo no conoce hechos posteriores.
- La licencia Apache 2.0 permite uso comercial, pero el entrenamiento con datos de productos de Meta y de terceros puede conllevar obligaciones adicionales no detalladas en la ficha.
- El rendimiento de la decodificacion especulativa depende del runtime: sin soporte nativo de NVFP4 o INT8 se recurre a W4A16, con posibles diferencias de velocidad.
- El modelo genera solo texto; las entradas de video e imagen no producen salidas multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ml-resources/Muse-Glimmer-1.5-30B-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre cache KV NVFP4 sin escala global (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Articulo sobre quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Repositorio muse-inference: https://github.com/meta-m (enlace truncado en la informacion disponible)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

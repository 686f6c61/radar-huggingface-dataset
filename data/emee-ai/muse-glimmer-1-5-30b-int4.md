# emee-ai/Muse-Glimmer-1.5-30B-INT4

## Resumen

Muse-Glimmer-1.5-30B-INT4 es la variante cuantizada a 4 bits del modelo multimodal Muse Glimmer 1.5, desarrollado por Meta Superintelligence Labs y publicado por el usuario emee-ai. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros que incorpora un codificador de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, lo que le permite aceptar entradas de texto, imagen y video y generar texto. La version INT4 ha sido entrenada mediante destilacion con conciencia de cuantizacion (QAD) a partir del modelo BF16, con pesos empaquetados en grupos de 256 y codificador visual tambien cuantizado.

El modelo esta orientado a flujos de trabajo agenticos y generacion de codigo, con enfasis en despliegue local eficiente. Destaca por su ventana de contexto de mas de 1 millon de tokens, su patron de atencion por ventanas deslizantes combinado con capas globales, y la inclusion de un drafter DFlash-2 de aproximadamente 2,8 mil millones de parametros para decodificacion especulativa. Su relevancia actual radica en que ofrece capacidades de nivel frontera en un formato que cabe en hardware de consumo y estaciones de trabajo con aceleracion INT8, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | INT4 asimetrico (grupo 256, escalas y puntos cero FP16) en pesos; activaciones INT8 simetricas por token; KV cache global INT4 (grupo 32) y local BF16/FP16; codificador visual mixto INT4/INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (configuracion en `packed_quant_config.json`); existe variante GGUF en el repositorio oficial |

Datos adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y maximo de 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con un codificador de percepcion ViT-G/14 de 50 capas y anchura 1536, con parches de 14x14. La atencion alterna capas locales con ventana deslizante de 2048 tokens y capas globales en un patron de cuatro capas, lo que reduce el coste computacional en contextos muy largos manteniendo acceso global periodico. La codificacion posicional RoPE se aplica unicamente en las capas locales, con una base de 500.000 para favorecer la extrapolacion a contextos extensos.

El entrenamiento parte de la arquitectura de Muse Glimmer 1.0 y se ha reforzado con entrenamiento en contexto extendido para alcanzar mas de 1 millon de tokens. Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. La variante INT4 se obtiene mediante destilacion con conciencia de cuantizacion (QAD) desde el modelo BF16, combinada con decodificacion especulativa mediante el drafter DFlash-2 (~2,8B, 5 capas, QAT W4A16) y codificadores de percepcion cuantizados por PTQ en precision mixta. El autor reporta una perdida media de precision del 2,0% para INT4 frente a un 1,3% para NVFP4.

## Capacidades

- Generacion de texto, razonamiento y codigo con soporte de tareas agenticas multi-paso.
- Entrada multimodal nativa: texto, imagen y video; salida exclusivamente de texto.
- Ventana de contexto de mas de 1 millon de tokens, reforzada con entrenamiento en contexto extendido.
- Razonamiento mas eficiente con trazas mas cortas y secuencias de llamadas a herramientas mas concisas que la version 1.0.
- Soporte de tool calling y function calling orientado a agentes.
- Decodificacion especulativa con drafter DFlash-2 para acelerar la inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede resolver tareas de codigo multi-archivo y agenticas gracias a su contexto de 1M+ tokens, lo que permite cargar repositorios completos o historiales largos de conversacion sin truncar.
- Agentes autonomos de automatizacion: su soporte de tool calling y su tendencia a trazas de razonamiento concisas reducen el consumo de tokens y la latencia en bucles de agente con muchas llamadas a herramientas.
- Analisis de documentos con imagenes y video: al aceptar imagenes y video como entrada, puede procesar capturas de pantalla, diagramas tecnicos o fotogramas de video junto con texto para tareas de extraccion y resumen.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo y adjuntos visuales, aprovechando la ventana de 1M+ tokens para mantener el historial completo de la interaccion.
- Revision de codigo en pipelines de CI/CD: integrable como paso de revision automatica mediante function calling, con la ventaja de que la cuantizacion INT4 permite desplegarlo en hardware propio sin GPU de datacenter.
- Despliegue en estaciones de trabajo y Apple Silicon: la cuantizacion INT4 con activaciones INT8 esta pensada para hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel y CPU), lo que facilita inferencia local sin conexion.
- Analisis de video para monitorizacion o documentacion: el maximo de 4.096 tokens visuales por imagen y el soporte de video permiten resumir secuencias y detectar eventos en flujos de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es la perdida media de precision de la cuantizacion: 2,0% para INT4 y 1,3% para NVFP4 respecto al modelo en precision completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,0 GB, lo que da una referencia del espacio de pesos en INT4; a ello hay que sumar la KV cache (global INT4 con grupo 32 y local BF16/FP16) y el drafter DFlash-2 (~2,8B en W4A16).
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPU NVIDIA pre-Blackwell, AMD, Intel y Apple M5+ con aceleracion INT8 para la variante INT4.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM para la variante INT4 con contexto moderado; el contexto de 1M+ tokens incrementa notablemente el consumo de KV cache.
- Opciones de despliegue: el autor publica el motor `muse-inference` (PyTorch, ExecuTorch y Helion); para llama.cpp existe la variante GGUF en el repositorio oficial. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que la decodificacion especulativa con DFlash-2 acelera la inferencia en hardware de consumo compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 | ~29,6B (denso) | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face (INT4 y GGUF) |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B (denso) | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B (denso) | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida media de precision del 2,0% frente al modelo BF16, segun el autor.
- El modelo genera unicamente texto; no produce imagenes ni audio.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El contexto de 1M+ tokens exige una gestion cuidadosa de la KV cache, especialmente en la variante INT4 con cache global cuantizada.
- Hasta que los motores upstream incorporen soporte nativo, es necesario seguir la guia de inicio temporal del autor.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El recuento de parametros del repositorio no esta verificado; el tamano del repo (16,0 GB) es la referencia fiable para planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/Muse-Glimmer-1.5-30B-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de cuantizacion (referenciado en los tags): https://arxiv.org/abs/2609.19969
- Blog sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de unos 29,6B de parametros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Incluye un encoder de percepcion ViT-G/14 de ~1.8B de parametros que le permite aceptar entradas de texto, imagen y video, con salida exclusivamente de texto.

El modelo esta orientado a flujos agenticos y programacion, con enfasis en despliegue local eficiente. Respecto a la version 1.0 mantiene el mismo tamano y anade mejoras en tareas agenticas y de codigo, trazas de razonamiento y llamadas a herramientas mas concisas, y manejo de contexto extendido de mas de 1M de tokens.

Su principal innovacion de despliegue son dos esquemas cuantizados entrenados mediante distillation con QAD (NVFP4 e INT4w/INT8a), acompanados de drafters DFlash-2 para decodificacion especulativa y de un motor propio de inferencia, muse-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (atencion local/global, patron [Local, Local, Local, Global]) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub, incluye el encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (full precision), NVFP4 y INT4 (INT4w / INT8a), obtenidas via QAD; PTQ para el encoder de percepcion; GGUF con `Q4_1`/`Q8_0` en el encoder |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB en BF16); disponibles variantes cuantizadas en el collection de Muse Glimmer 1.5 |

Detalles adicionales de arquitectura: dimension oculta 6656, 52 capas, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension por cabeza 128, FFN SwiGLU con dimension intermedia 19,968, codificacion posicional RoPE con theta = 500,000 aplicada solo en capas locales, vocabulario de 202,048 tokens (200,000 BPE + 2,048 especiales) y hasta 4,096 tokens visuales por imagen. El encoder de percepcion es un ViT-G/14 de 50 capas, ancho 1536 y patch de 14.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con un patron de atencion que alterna tres capas locales por cada capa global, con ventana deslizante de 2048 tokens en las locales. El contexto global se soporta mediante RoPE con theta 500,000 en las capas locales, y se reforzo con entrenamiento en contexto extendido para alcanzar 1M+ tokens. El encoder de percepcion es un ViT-G/14 de ~1.8B de parametros que permite procesar imagen y video como entrada.

Los datos de entrenamiento proceden de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La fecha de corte de conocimiento es el 28 de febrero de 2026. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Destacan dos innovaciones tecnicas: los esquemas cuantizados NVFP4 e INT4w/INT8a obtenidos mediante QAD (quantization-aware distillation) desde el modelo BF16, con perdida media de precision reportada de 1,3% para NVFP4 y 2,0% para INT4; y los drafters DFlash-2 de ~2,8B de parametros y 5 capas (QAT W4A16) para decodificacion especulativa, que aceleran la inferencia local. El motor muse-inference, construido sobre PyTorch, ExecuTorch y Helion, explota fusion de kernels y los esquemas de cuantizacion simplificados para mejorar la utilizacion de computo local.

## Capacidades

- Generacion de texto conversacional en tareas de razonamiento, programacion y matematicas (capacidades cuantitativas no desglosadas en la informacion disponible).
- Comprension de imagen y video como entrada, con salida de texto y hasta 4,096 tokens visuales por imagen.
- Soporte de tool calling / function calling, con secuencias de llamadas mas concisas que en la version 1.0.
- Orientacion a flujos agenticos multi-paso y tareas de codigo complejas.
- Manejo de contexto largo de 1M+ tokens para tareas de codigo y agentes de larga duracion.
- Razonamiento mas eficiente en numero de tokens generados (trazas mas cortas), segun la model card.
- Multilingue: no se detallan los idiomas soportados.
- Despliegue local mediante el motor muse-inference con servidor HTTP local, tool calling y multi-sesion.

## Casos de uso

- Asistente de programacion en IDE: el modelo acepta capturas de pantalla del editor o diagramas junto con el codigo y genera parches o explicaciones, gracias al encoder de vision y a 1M+ tokens de contexto para incluir repositorios completos en la ventana.
- Agentes autonomos de ejecucion de tareas: su soporte de tool calling con llamadas concisas y el contexto largo permiten ciclos multi-paso sobre herramientas externas con menor coste de tokens por iteracion.
- Analisis de documentacion tecnica multimododsa: procesado de PDFs con tablas, diagramas y figuras combinando texto e imagen como entrada para extraer especificaciones o resumir manuales extensos.
- Revision de codigo en pipelines de CI/CD: el modelo puede recibir diffs e imagenes de fallos de tests y emitir comentarios o correcciones, desplegado contra el servidor HTTP local de muse-inference.
- Automatizacion de atencion al cliente con material visual: responder consultas sobre productos a partir de fotos o videos del usuario, manteniendo contexto largo de conversaciones multi-turno.
- Analisis de contenido audiovisual local: transcripcion de eventos en video (demostraciones, grabaciones de pantalla) para generar resumenes o documentacion, con la ventaja de ejecutarse en hardware de consumo cuantizado.
- Prototipado de investigacion en local: las variantes NVFP4/INT4 y el motor muse-inference permiten evaluar capacidades agenticas en estaciones de trabajo sin depender de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento proporcionada por la model card es la perdida media de precision derivada de la cuantizacion: 1,3% para NVFP4 y 2,0% para INT4 respecto al modelo BF16.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 59,6 GB de pesos (tamano del repo), por lo que no cabe en GPUs de consumo individuales sin cuantizacion; requiere aproximadamente 64-80 GB o reparto en multiples GPU.
- VRAM estimada cuantizado a 4 bits: se indican esquemas NVFP4 e INT4 con consumo de memoria similar entre ellos, aunque la model card no publica cifras exactas de VRAM; el peso del LLM a 4 bits ronda los 15-18 GB mas overhead de KV cache.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; hardware con operaciones INT8 nativas (Apple M5+ con Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel GPUs y CPUs) para INT4w/INT8a. En BF16 son necesarias GPUs de datacenter tipo A100 80GB, H100 o reparto multi-GPU.
- En GPUs de consumo: las variantes cuantizadas estan pensadas para despliegue local (la model card cita hardware de consumo compatible con decodificacion especulativa); el modelo BF16 no cabe en RTX 4090 de 24 GB.
- Despliegue: transformadores de referencia con soporte nativo "aun por llegar a los motores upstream" (guia GETTING_STARTED temporal); motor propietario muse-inference via PyTorch, ExecuTorch y Helion; formatos GGUF disponibles en variantes cuantizadas con `Q4_1`/`Q8_0` para el encoder, lo que indica soporte de llama.cpp para esos ficheros.
- Latencia y throughput: no se publican cifras concretas; la model card afirma inferencia local mas rapida mediante QAD y decodificacion especulativa con drafters DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B densos (+1,8B encoder) | 1M+ tokens | Texto, imagen, video (entrada) | Apache 2.0 | No disponible |
| Muse Glimmer 1.0 | ~29,6B (mismo tamano, segun la model card) | No disponible | Texto e imagen | Apache 2.0 | Base de la comparacion de la model card |
| Otras alternativas de ~30B densos | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar con Muse Glimmer 1.0, del que se indica que 1.5 mejora capacidades agenticas y de codigo, eficiencia de razonamiento, contexto (1M+) y velocidad de inferencia local sin aumentar el tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de datos de fuentes publicas, terceros y productos de Meta, es esperable un sesgo no cuantificado hacia el material de entrenamiento, que no se detalla.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no se publica evaluacion de factualidad ni tasas de hallucion.
- Idiomas: la lista de idiomas soportados no esta disponible, por lo que el rendimiento multilingue no puede verificarse.
- Licencia Apache 2.0: permite uso comercial y modificaciones con las obligaciones habituales de atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Cuantizacion: las variantes NVFP4 e INT4 introducen degradation medible (1,3% y 2,0% de perdida media); para tareas sensibles a precision conviene validar con el modelo BF16.
- Soporte de motores: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun no estaba disponible en el momento de su publicacion, requiriendo la guia temporal o el motor muse-inference.
- Fecha de corte de conocimiento: 28 de febrero de 2026.
- Entrada multimodal con salida solo de texto: no genera imagenes ni video.
- Los datos de la ficha del Hub (0 descargas, 0 likes) indican un repositorio recien creado, sin adopcion publica verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B
- Collection de Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio (GETTING_STARTED.md, referenciada en la model card): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor de inferencia muse-inference: https://github.com/meta-models/muse-inference
- Paper del encoder de percepcion (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper de escala KV cache (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de quantization-aware training/distillation de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

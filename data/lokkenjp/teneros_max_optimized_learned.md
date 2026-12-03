# LokkenJP/TenEros_Max_optimized_learned

## Resumen

TenEros_Max_optimized_learned es un conjunto de cuantizaciones "learned" y activation-aware del modelo generativo de vídeo ErosMax v1 de TenStrip, construido sobre la arquitectura MiniMax H3. Lo publica LokkenJP y su propósito es reducir el peso en disco y los requisitos de memoria del modelo original (que en BF16 ocupa cientos de GB) manteniendo la calidad de reconstrucción, de modo que pueda ejecutarse en entornos ComfyUI con GPUs de gama alta de consumo. Incluye tanto el transformer de difusión (variantes Ref2VA Orthfix en tres niveles: HQ, Compact y Micro) como el codificador de texto Qwen3-VL-32B cuantizado de forma independiente (Compact y Micro).

El modelo base es un text-to-video / image-to-video / image-text-to-video con capacidad de generar audio, con un modo Turbo integrado de ocho pasos de muestreo. Las cuantizaciones emplean esquemas mixtos W3A8, W4A8, W5A8, W6A8 e INT8, con granularidad de grupo g16 y una asignación de precisión por capa ("precision map") que se distribuye junto a cada checkpoint. El repo completo pesa 406,7 GB y acumula más de 400.000 descargas, lo que refleja un uso intensivo en la comunidad de generación de vídeo local.

Es relevante ahora porque demuestra una vía práctica para desplegar modelos de vídeo de gran tamaño en hardware no empresarial: la variante Micro del transformer baja a 9,995 GB y el codificador de texto Micro a 13,10 GB, a costa de exigir soporte nativo de W3A8 y W5A8 en el runtime (ComfyUI 0.46.0 nightly con Comfy Kitchen 0.2.42 como combinación conocida compatible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMax H3 (modelo de difusion para video con audio; transformer Ref2VA Orthfix sobre base TenStrip/10Eros-Max) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8, con granularidad de grupo g16 y mapas de precision por capa |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (con ficheros .sha256 y .quantization.json asociados) |

Variantes publicadas y tamanos:

| Componente | Variante | Tamano | Composicion de cuantizacion |
|---|---|---:|---|
| Transformer Orthfix | HQ | 17,92 GB | 90 capas W6 g16, 110 INT8; refiner de tokens 8 INT8 |
| Transformer Orthfix | Compact | 13,99 GB | 81 W4 g16, 107 W6 g16, 12 INT8; refiner 8 INT8 |
| Transformer Orthfix | Micro (experimental) | 9,995 GB | 100 W3 g16, 68 W4 g16, 32 W5 g16; refiner 8 W5 g16 |
| Text encoder Qwen3-VL-32B | Learned Compact | 17,15 GB | W4/W6 + INT8 |
| Text encoder Qwen3-VL-32B | Learned Micro | 13,10 GB | W3/W4/W5 |

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax H3, un generador de vídeo condicionado por texto e imagen que produce también audio, con un modo Turbo de ocho pasos integrado en el checkpoint original de TenStrip. La variante Ref2VA Orthfix acepta medios de referencia para guiar la generación de vídeo y audio, y según el autor funciona también para image-to-video a partir de una sola imagen y para text-to-video desde prompt, con calidad cercana al ErosMax v1 Hybrid original. El codificador de texto es Qwen3-VL-32B, empleado para el condicionamiento textual en los flujos Ref2VA Orthfix y Hybrid.

La innovación de esta ficha no está en el entrenamiento del modelo base, sino en el proceso de cuantización: se trata de cuantizaciones "learned" y activation-aware, es decir, la asignación de precisión por capa se optimiza considerando las activaciones, y no solo los pesos. Cada checkpoint se acompaña de un mapa de cuantización en JSON que documenta la precisión exacta por capa, y de un hash SHA-256 para verificación de integridad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) usando únicamente un prompt.
- Generación de vídeo a partir de una imagen inicial (image-to-video).
- Generación condicionada por medios de referencia (Ref2VA), que guía vídeo y audio a partir de material de referencia.
- Generación conjunta de audio asociada al vídeo, según la descripción del pipeline image-text-to-video y de los flujos Ref2VA.
- Muestreo Turbo de ocho pasos integrado, que reduce el coste de inferencia frente a schedules de difusión largos.
- Modo de dos pasadas con upscaling latente, disponible en los flujos Simple y Advanced.
- Modo de continuación que reutiliza el movimiento y el audio de un clip existente (flujo Advanced).
- Condicionamiento textual mediante Qwen3-VL-32B cuantizado, con dos niveles de precisión.
- Integración nativa con ComfyUI mediante flujos JSON arrastrables al lienzo.
- Soporte de tool calling, agentes, razonamiento multi-step o capacidades multilingües: no disponible (no es un modelo de lenguaje conversacional).

## Casos de uso

- Generación de vídeo publicitario a partir de un prompt: el flujo Simple permite una primera pasada de previsualización y una segunda pasada con upscaling latente, de modo que se puede iterar rápido sobre el concepto y luego renderizar en calidad final con el mismo checkpoint HQ.
- Animación de ilustraciones o fotografías: usando la variante Orthfix en modo image-to-video con una sola imagen de partida, el modelo añade movimiento y audio coherentes, lo que resulta adecuado para estudios que quieren animar storyboards sin reentrenar nada.
- Creación de vídeo con audio sincronizado para redes sociales: al generar vídeo y audio conjuntamente y usar el modo Turbo de ocho pasos, el coste por clip se mantiene bajo y el flujo cabe en una sola GPU de gama alta de consumo.
- Prototipado en equipos con presupuesto de VRAM limitado: la combinación Orthfix Micro (9,995 GB) más text encoder Micro (13,10 GB) reduce el peso en disco de forma drástica, lo que permite montar un entorno de pruebas en una estación de trabajo con una única GPU de 24 GB o similar.
- Continuación y extensión de clips existentes: el flujo Advanced reutiliza el movimiento y el audio de un clip previo, útil para alargar tomas o generar variaciones manteniendo la continuidad visual y sonora.
- Guionización visual con medios de referencia: el modo Ref2VA permite introducir referencias de estilo, personaje o ambiente para mantener la coherencia entre planos, algo aplicable a series cortas o contenido episódico.
- Evaluación comparativa de cuantizaciones: los mapas de cuantización en JSON y los hashes SHA-256 permiten reproducir experimentos y medir la degradación de HQ a Compact y Micro en un pipeline de investigación interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta comparaciones cualitativas: HQ conserva la mayor precisión y el menor error de reconstrucción, Compact ahorra 3,93 GB respecto a HQ y el autor indica que la calidad de Orthfix en image-to-video y text-to-video se acerca a la del ErosMax v1 Hybrid original en sus pruebas con ComfyUI.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia, el transformer Orthfix va de 9,995 GB (Micro) a 17,92 GB (HQ) en disco, y el text encoder de 13,10 GB (Micro) a 17,15 GB (Compact), por lo que la suma de pesos ya exige más de 23 GB en la configuración Micro y más de 35 GB en HQ más Compact, antes de contar activaciones y latentes.
- GPU recomendadas: no disponible en la información proporcionada. Por volumen de pesos, la configuración Micro es la única plausible en GPUs de consumo de 24 GB con gestión cuidadosa de memoria; HQ más Compact requiere GPUs de mayor capacidad (A100, H100 o RTX 6000 Ada, sin confirmación del autor).
- Cabe en consumer GPU: sí para la combinación Micro, siempre que el runtime soporte W3A8 y W5A8 de forma nativa; no hay confirmación de encaje para HQ en GPUs de consumo.
- Opciones de despliegue: ComfyUI exclusivamente según la model card. La combinación conocida compatible con Micro es ComfyUI 0.46.0 nightly con Comfy Kitchen 0.2.42. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponible. El modo Turbo de ocho pasos es el principal factor de reducción de coste, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TenEros_Max_optimized_learned (esta ficha) | no disponible | no disponible | safetensors cuantizado, 9,995-17,92 GB (transformer) y 13,10-17,15 GB (encoder) | minimax-h3-community-license-agreement | Hugging Face, 403.076 descargas |
| TenStrip/10Eros-Max (base, BF16) | no disponible | no disponible | safetensors BF16, sin cuantizar | la del modelo base | Hugging Face |
| MiniMax H3 (modelo de referencia) | no disponible | no disponible | pesos originales | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI) |

No se dispone de datos de rendimiento comparado ni de otros modelos de vídeo con audio de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia es minimax-h3-community-license-agreement, no una licencia de código abierto estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- El repositorio está etiquetado como "not-for-all-anchored" en el campo de tags del autor ("not-for-all-audiences"), lo que indica contenido para adultos o no apto para todo público; no debe desplegarse en entornos sin control de acceso.
- La variante Micro es explícitamente experimental y requiere soporte nativo de W3A8 y W5A8; con runtimes no compatibles fallará o producirá resultados degradados.
- Las cuantizaciones agresivas (W3, W4) introducen error de reconstrucción; el propio autor reconoce que HQ es la opción con menor error, por lo que Micro debe tratarse como compromiso de memoria, no como equivalente de calidad.
- El modelo base está diseñado para generación de vídeo y audio, no para texto conversacional: no ofrece tool calling, razonamiento multi-step ni garantías de fidelidad factual.
- No hay información sobre idiomas soportados, sesgos del dataset de entrenamiento ni tasas de alucinación, lo que dificulta evaluar riesgos en producción.
- El tamaño del repo (406,7 GB) implica requisitos de almacenamiento y ancho de banda considerables solo para descargar las variantes.
- Al ser una cuantización de un modelo de terceros, la trazabilidad de cambios depende del proyecto original TenStrip/10Eros-Max; conviene fijar versiones por hash SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint BF16 upstream Orthfix: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- PR de publicación upstream: https://huggingface.co/TenStrip/10Eros-Max/discussions/102
- Directorio de text encoders: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/main/text_encoder/Latest_learned
- Descripción técnica del text encoder: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/blob/main/text_encoder/Latest_learned/README.md
- Flujos de trabajo Orthfix: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/main/SampleWorkFlowTwoPassOptimized/Newer%20Ref2va%20ErosMax
- Aviso de compatibilidad de Micro con ComfyUI: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/blob/main/ErosMax_v1_hybrid/Experimental_ErosMax_v1_hybrid_micro/00_WARNING_MICRO_COMFYUI_COMPATIBILITY.md
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

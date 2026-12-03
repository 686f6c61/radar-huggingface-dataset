# LokkenJP/10Eros_Max_optimized_w4a8_exp_learned

## Resumen

ErosMax v1 eight-step Turbo es una familia de cuantizaciones conscientes de las activaciones (activation-aware) del modelo de generación de vídeo MiniMax H3, publicada por el usuario LokkenJP bajo el identificador `10Eros_Max_optimized_w4a8_exp_learned`. El modelo parte del checkpoint comunitario `TenStrip/10Eros-Max`, un ajuste fino de MiniMax H3 orientado a generación de vídeo con audio a partir de texto, imagen o medios de referencia (pipeline `image-text-to-video`). El trabajo de LokkenJP no entrena un modelo nuevo, sino que comprime los pesos del transformer y del codificador de texto para que quepan en presupuestos de VRAM mucho menores manteniendo la calidad perceptual.

La aportación técnica principal es un esquema de cuantización mixta por capas (W3/W4/W5/W6 con grupos de 16 canales, más capas INT8) combinado con un codificador de texto Qwen3-VL-32B también cuantizado de forma aprendida. El repositorio ofrece tres niveles del transformer (HQ de 17,92 GB, Compact de 13,99 GB y Micro de 9,995 GB) y dos del codificador de texto (Compact de 17,15 GB y Micro de 13,10 GB), lo que permite desplegar el modelo en GPUs de consumo alto en lugar de exigir hardware de centro de datos.

El modelo conserva el modo Turbo de ocho pasos del checkpoint original, lo que reduce drásticamente el coste de inferencia frente a los pipelines de difusión habituales de 30-50 pasos. Es relevante para quienes quieren experimentar con generación de vídeo MiniMax H3 en ComfyUI sin disponer de 80 GB de VRAM, y acumula más de 400.000 descargas, lo que indica una adopción considerable en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (MiniMax H3) con codificador de texto Qwen3-VL-32B; cuantización mixta por capas |
| Parametros totales | no disponible (el repositorio publica tamanos en GB, no recuento de parámetros) |
| Parametros activos | no aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8; grupos de 16 canales (g16); esquema activation-aware con ConvRot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta `license: other`) |
| Formato de pesos | safetensors (con mapas de cuantización `.quantization.json` y sumas SHA-256 adjuntas) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax H3, un generador de vídeo con audio condicionado por texto, imagen o medios de referencia. La variante Ref2VA Orthfix de ErosMax v1 incorpora un refinador de tokens (*token refiner*) separado del transformer principal y un modo Turbo integrado de ocho pasos de muestreo. El pipeline combina un codificador de texto Qwen3-VL-32B que produce el condicionamiento textual, un transformer de difusión que genera los latentes de vídeo y audio, y un decodificador que los convierte en píxeles y muestras de audio.

El trabajo de LokkenJP es exclusivamente de compresión post-entrenamiento: no hay datos sobre el corpus de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO, porque esa información pertenece al modelo base y no se detalla en la model card. La innovación está en la asignación de precisión por capa, decidida mediante un procedimiento "aprendido" que mide el error de reconstrucción de las activaciones y asigna W6, W4, W3 o INT8 según la sensibilidad de cada bloque. El nivel HQ concentra 90 capas en W6 y 110 en INT8; el Compact reparte 81 en W4, 107 en W6 y 12 en INT8; el Micro baja a 100 capas en W3, 68 en W4 y 32 en W5. Los ficheros incluyen el mapa de cuantización para auditar la asignación.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con prompt únicamente.
- Generación de vídeo a partir de una imagen inicial (I2V).
- Generación condicionada por medios de referencia (Ref2VA), usando vídeo o imagen de referencia para guiar el resultado.
- Generación conjunta de vídeo y audio en el mismo pipeline.
- Muestreo Turbo de ocho pasos, que reduce el número de evaluaciones del transformer frente a los esquemas de difusión estándar.
- Flujo de dos pasadas con escalado de latentes (*latent upscaling*) para aumentar la resolución final.
- Modo de continuación que reutiliza el movimiento y el audio de un clip existente.
- Integración nativa con ComfyUI mediante flujos de trabajo JSON listos para arrastrar al lienzo.
- Codificador de texto Qwen3-VL-32B cuantizado de forma independiente, reutilizable en los flujos Orthfix e Hybrid.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje conversacional.

## Casos de uso

- **Prototipado de vídeo generativo en una sola GPU de consumo**: con el transformer Compact (13,99 GB) y el codificador Compact (17,15 GB) se puede montar un pipeline completo en una RTX 4090 de 24 GB usando descarga de módulos entre etapas; el modo Turbo de ocho pasos mantiene el tiempo por clip en un rango manejable.
- **Iteración rápida de guiones gráficos**: el flujo Simple ofrece una primera pasada de previsualización antes de la pasada final con escalado de latentes, lo que permite descartar ideas sin pagar el coste completo de generación.
- **Animación de ilustraciones o fotografías**: el modo I2V del Orthfix acepta una única imagen de partida y genera movimiento coherente, útil para marketing, editorial o contenido para redes.
- **Posproducción con transferencia de movimiento**: el modo de continuación reutiliza el movimiento y el audio de un clip existente para extender o variar una toma sin volver a rodar.
- **Generación de vídeo con audio sincronizado**: al producir vídeo y audio en el mismo pipeline, sirve para bocetos de anuncios, doblajes preliminares o piezas de audio-visual de bajo presupuesto.
- **Investigación en cuantización de modelos de difusión**: los mapas de cuantización publicados por capa y las sumas SHA-256 permiten reproducir experimentos sobre el impacto de W3/W4/W5/W6 en la calidad perceptual de un modelo de vídeo.
- **Despliegue en entornos con VRAM limitada**: el tier Micro (9,995 GB de transformer y 13,10 GB de codificador) está pensado para configuraciones más ajustadas, a costa de requerir soporte nativo de W3A8 y W5A8 en el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe comparaciones cualitativas de fidelidad de reconstrucción entre los niveles HQ, Compact y Micro (el HQ presenta el menor error de reconstrucción), sin cifras de métricas estándar como FVD, CLIP score o MMLU.

## Requisitos de hardware

- **Transformer HQ**: 17,92 GB en disco; requiere al menos ~18 GB de VRAM para cargar los pesos, más overhead de activaciones y latentes.
- **Transformer Compact**: 13,99 GB; ahorra 3,93 GB respecto al HQ con la misma arquitectura de codificador aprendido.
- **Transformer Micro**: 9,995 GB; tier experimental, exige un runtime ComfyUI con soporte nativo de W3A8 y W5A8. Configuración compatible conocida: ComfyUI 0.46.0 nightly con Comfy Kitchen 0.2.42.
- **Codificador de texto Compact**: 17,15 GB, recomendado para la mayoría de configuraciones cuando importa la fidelidad de las referencias.
- **Codificador de texto Micro**: 13,10 GB, para presupuestos de memoria más ajustados y prompts simples; también requiere W3A8 y W5A8 nativos.
- **GPU recomendadas**: no se especifican modelos concretos en la información disponible. Por tamaño, los tiers Compact y Micro son los candidatos para GPUs de consumo de 24 GB o más; el HQ se acerca al límite de una RTX 4090 y deja poco margen para activaciones.
- **Opciones de despliegue**: ComfyUI es el entorno documentado, con flujos JSON en la carpeta `SampleWorkFlowTwoPassOptimized/Newer Ref2va ErosMax`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- **Latencia y throughput**: no disponibles. El modo Turbo de ocho pasos reduce el número de evaluaciones, pero no se publican tiempos por clip ni resolución de salida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ErosMax v1 Turbo (esta ficha, tier HQ) | Difusión vídeo+audio, cuantizado W6/INT8 | 17,92 GB (transformer) + 17,15 GB (encoder) | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| ErosMax v1 Turbo (tier Compact) | Difusión vídeo+audio, cuantizado W4/W6/INT8 | 13,99 GB + 17,15 GB | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| ErosMax v1 Turbo (tier Micro) | Difusión vídeo+audio, cuantizado W3/W4/W5 | 9,995 GB + 13,10 GB | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI; requiere runtime específico |
| TenStrip/10Eros-Max (BF16 original) | Difusión vídeo+audio, precisión completa | no disponible en la información | no disponible | licencia del modelo base | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos de vídeo comparables en la información proporcionada, por lo que la comparación se limita a tamaño, licencia y disponibilidad dentro de la propia familia.

## Limitaciones y advertencias

- **Licencia restrictiva**: se rige por la MiniMax H3 Community License Agreement, no por una licencia open source estándar. Es imprescindible revisar los términos antes de cualquier uso comercial; la etiqueta `license: other` en Hugging Face así lo indica.
- **Contenido para adultos**: el repositorio está marcado como `not-for-all-adversaries` (etiqueta `not-for-all-audiences`), lo que implica que el modelo base y sus ajustes pueden generar contenido no apto para todo público. Requiere moderación y control de acceso en cualquier despliegue.
- **Riesgo de alucinación visual**: como todo modelo generativo de vídeo, puede producir artefactos anatómicos, incoherencias temporales entre fotogramas y desincronización entre audio y movimiento. No hay métricas publicadas que cuantifiquen estos fallos.
- **Cuantización agresiva en el tier Micro**: el uso de W3 en 100 capas y W5 en el refinador de tokens degrada la fidelidad de reconstrucción respecto al HQ; la propia model card lo califica de experimental y exige un runtime con soporte nativo de W3A8/W5A8.
- **Dependencia de ComfyUI**: los flujos están diseñados para ComfyUI y una versión concreta del ecosistema (0.46.0 nightly + Comfy Kitchen 0.2.42 para Micro). Cambios de versión pueden romper la compatibilidad.
- **Idiomas no documentados**: no se especifica qué lenguas acepta el codificador de texto Qwen3-VL-32B en este contexto ni la calidad del condicionamiento multilingüe.
- **Contexto y resolución no documentados**: no se publican la longitud de contexto, la resolución máxima de salida ni la duración máxima de clip, lo que dificulta planificar el dimensionamiento de memoria.
- **Repositorio de gran tamaño**: 406,7 GB en total, lo que implica descargas largas y necesidad de espacio en disco considerable si se quieren probar varios tiers.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/LokkenJP/10Eros_Max_optimized_w4a8_exp_learned)
- [Modelo base TenStrip/10Eros-Max](https://huggingface.co/TenStrip/10Eros-Max)
- [Checkpoint Orthfix BF16 upstream](https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors)
- [PR de publicación upstream](https://huggingface.co/TenStrip/10Eros-Max/discussions/102)
- [Ficheros del codificador de texto](https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/main/text_encoder/Latest_learned)
- [Descripción técnica del codificador de texto](https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/blob/main/text_encoder/Latest_learned/README.md)
- [Flujos de trabajo Orthfix para ComfyUI](https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/main/SampleWorkFlowTwoPassOptimized/Newer%20Ref2va%20ErosMax)
- [Notas de compatibilidad del tier Micro](https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/blob/main/ErosMax_v1_hybrid/Experimental_ErosMax_v1_hybrid_micro/00_WARNING_MICRO_COMFYUI_COMPATIBILITY.md)
- [Licencia MiniMax H3 Community](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE)

# LokkenJP/10Eros_Max_optimized_w4a8_exp_learned

## Resumen

10Eros_Max_optimized_w4a8_exp_learned es una cuantizacion del transformer de video de TenStrip/10Eros-Max, un modelo de generacion de video condicionada por texto e imagen (pipeline image-text-to-video) basado en la arquitectura MiniMax-H3. El autor, LokkenJP, ha ajustado cuatro variantes de precision reducida (W3/W4/W5/W6 combinadas con activaciones INT8) para reproducir las salidas por capa del modelo original en BF16, manteniendo el comportamiento de Turbo en 8 pasos de la finetune base ErosMax v1 Ref2VA Orthfix.

La relevancia practica reside en la reduccion de huella: los checkpoints van de 9,995 GB (Micro) a 22,89 GB (Ultra), frente al BF16 original, lo que permite ejecutar generacion de video con audio en ComfyUI sobre GPUs de consumo y estaciones de trabajo. El repositorio acumula 382.416 descargas y 189 likes, lo que indica una adopcion amplia en la comunidad de difusion.

El modelo esta etiquetado como not-for-all-audiences y, segun la model card, puede generar contenido adulto explicito. La licencia es la MiniMax-H3 Community License Agreement, no una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (familia MiniMax-H3) con refiner de tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por el text encoder Qwen3-VL, no por el transformer) |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8 con activaciones INT8, cuantizacion activation-aware con ajuste learned |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (checkpoints empaquetados para ComfyUI) |

Variantes publicadas en el repositorio:

| Variante | Tamano en disco | Precision |
|---|---:|---|
| HQ (recomendada) | 17,92 GB | W6 e INT8 con refiner INT8 |
| Ultra | 22,89 GB | INT8 learned en bloques centrales, BF16 en extremos y refiner |
| Compact | 13,99 GB | W4, W6 e INT8, comparte refiner con HQ |
| Micro | 9,995 GB | W3, W4 y W5 con refiner W5 |

El repo completo ocupa 471,5 GB porque aloja las cuatro variantes junto con sus ficheros SHA-256 y mapas de cuantizacion JSON; para inferencia solo se necesita un checkpoint.

## Arquitectura y entrenamiento

El transformer cuantizado deriva de TenStrip/10Eros-Max (finetune ErosMax v1 Ref2VA Orthfix sobre MiniMax-H3), un modelo de difusion para generacion de video condicionada por texto, imagen inicial y medios de referencia, con capacidad de generar audio junto al video. El pipeline declarado es image-text-to-video, con soporte de text-to-video e image-to-video. La model card menciona un componente adicional de "token refiner" integrado en el checkpoint, cuantizado de forma independiente en cada variante.

El proceso de cuantizacion es el elemento tecnico diferenciador: LokkenJP ajusta los pesos empaquetados (W3 a W6 en pesos, INT8 en activaciones) para aproximar las salidas por capa del transformer BF16 original, en lugar de aplicar una cuantizacion post-entrenamiento generica. Los ficheros `.quantization.json` documentan la precision de cada matriz cuantizada. Se mantiene el regimen Turbo de 8 pasos de la finetune base. No se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio asociado.
- Generacion de video a partir de una imagen inicial (image-to-video).
- Generacion condicionada por medios de referencia (ref2va), incluida la continuacion de clips.
- Ejecucion en 8 pasos (Turbo), lo que reduce el coste de muestreo frente a schedules de 20-50 pasos.
- Integracion nativa en ComfyUI mediante grafos de nodos y la extension Lokken VideoTools (version 2.0.1 o superior).
- Uso combinable con text encoders Qwen3-VL optimizados del mismo autor, con niveles Compact y HQ intercambiables.
- Reescalado latente mediante nodos externos (LBH upscaler para MiniMax-H3).
- Generacion de contenido adulto explicito (capacidad declarada, con etiqueta not-for-all-audiences).
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso: es un modelo generativo de video, no un LLM conversacional.

## Casos de uso

- Produccion de clips cortos en estaciones de trabajo con GPU de consumo: la variante Micro (9,995 GB) o Compact (13,99 GB) permite cargar el transformer junto al text encoder Qwen3-VL en GPUs de 16-24 GB usando offloading, manteniendo el regimen de 8 pasos.
- Iteracion rapida de guiones visuales: con HQ (17,92 GB) y el encoder Compact se pueden generar borradores de escenas a partir de prompts de texto antes de pasar a una version de mayor fidelidad.
- Continuacion de clips existentes: la capacidad ref2va permite extender tomas previas manteniendo coherencia de personaje y estilo, util en postproduccion y animatica.
- Generacion condicionada por imagen de referencia: para storyboards o fichas de personaje, se usa image-to-video con la imagen como ancla y el prompt para describir accion y camara.
- Prototipado de anuncios y piezas de video corto con audio: el pipeline genera video y audio en la misma pasada, lo que evita una etapa separada de sonorizacion en pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles publicados (Micro, Compact, HQ, Ultra) permiten medir el compromiso calidad/VRAM en un mismo flujo de ComfyUI antes de fijar un checkpoint para produccion.
- Flujos de investigacion sobre cuantizacion activation-aware: los mapas JSON por matriz y los checksums publicados hacen del repo una referencia reproducible para estudiar el ajuste learned de pesos empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que Ultra presenta el "menor error medido" y que Micro implica el mayor compromiso de calidad, sin cifras de PSNR, SSIM, FVD ni metricas de audio.

## Requisitos de hardware

- VRAM estimada para el transformer: aproximadamente el tamano del checkpoint mas overhead de activaciones, latentes y text encoder. Como referencia, Micro parte de unos 10 GB de pesos y Ultra de unos 23 GB; el consumo real depende de resolucion, duracion del clip, offloading y modelos auxiliares cargados.
- El repositorio incluye VAEs, text encoder Qwen3-VL y upscaler como descargas separadas, que suman VRAM adicional.
- GPU recomendadas: H100 o A100 de 80 GB para Ultra sin offloading y resoluciones altas; RTX 4090 (24 GB) para HQ con offloading parcial; GPUs de 16 GB para Compact o Micro con offloading.
- Cabe en GPU de consumo: si, con Micro (9,995 GB) en tarjetas de 12-16 GB y con Compact en 16-24 GB, asumiendo offloading del text encoder.
- Opciones de despliegue: ComfyUI con Lokken VideoTools >= 2.0.1 y nodos LBH upscaler; no se documentan rutas vLLM, llama.cpp, Ollama ni TGI, que no aplican a un transformer de difusion de video.
- Latencia y throughput: no disponibles. El modelo esta disenado para 8 pasos de muestreo, lo que reduce el numero de evaluaciones del transformer frente a schedules largos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Pasos | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| 10Eros_Max Micro | Cuantizacion W3/W4/W5 | 9,995 GB | 8 (Turbo) | MiniMax-H3 Community | Hugging Face, ComfyUI |
| 10Eros_Max Compact | Cuantizacion W4/W6/INT8 | 13,99 GB | 8 (Turbo) | MiniMax-H3 Community | Hugging Face, ComfyUI |
| 10Eros_Max HQ | Cuantizacion W6/INT8 | 17,92 GB | 8 (Turbo) | MiniMax-H3 Community | Hugging Face, ComfyUI |
| 10Eros_Max Ultra | INT8 learned + BF16 | 22,89 GB | 8 (Turbo) | MiniMax-H3 Community | Hugging Face, ComfyUI |
| TenStrip/10Eros-Max (base) | BF16 original | no disponible | 8 (Turbo) | MiniMax-H3 Community | Hugging Face |

La comparativa natural es entre las cuatro variantes del propio repo y su base BF16. No se dispone de datos de benchmarks ni de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido adulto: el modelo esta marcado como not-for-all-audiences y puede generar material explicito; no es apto para despliegues sin moderacion ni para entornos con requisitos de contenido.
- Licencia restrictiva: MiniMax-H3 Community License Agreement no es una licencia permisiva; hay que revisar los terminos antes de cualquier uso comercial o redistribucion.
- Perdida de calidad por cuantizacion: Micro (W3/W4/W5) y Compact (W4) introducen degradacion medible frente a HQ y Ultra; la model card no cuantifica el error.
- Dependencia de ecosistema: la inferencia documentada pasa por ComfyUI y nodos de terceros (Lokken VideoTools, LBH upscaler), lo que anade fragilidad de versiones.
- Sin datos de idiomas ni de sesgos: no hay informacion sobre cobertura linguistica de los prompts ni sobre sesgos del modelo base.
- Riesgo de alucinacion visual y artefactos: como todo modelo de difusion de video, puede producir incoherencias temporales, anatomias incorrectas y sincronizacion de audio deficiente; no se aportan metricas que lo cuantifiquen.
- Consumo de disco elevado: el repo completo ocupa 471,5 GB, aunque solo se necesite un checkpoint para inferir.
- Parametros y arquitectura interna no documentados: no se publican numero de parametros, capas ni dimensiones, lo que dificulta estimar coste computacional a priori.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LokkenJP/10Eros_Max_optimized_w4a8_exp_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint BF16 original: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Text encoders Qwen3-VL optimizados: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Vision general tecnica: https://huggingface.co/LokkenJP/10Eros_Max_optimized_learned/blob/main/H3_EROSMAX_V1_REF2VA_ORTHFIX_V2D_TECHNICAL_OVERVIEW.md
- Checkpoint HQ: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_HQ_v2d.safetensors
- Checkpoint Ultra: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Ultra_v2d.safetensors
- Checkpoint Compact: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Compact_v2d.safetensors
- Checkpoint Micro: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Micro_v2d.safetensors
- Nodos Lokken VideoTools: https://registry.comfy.org/nodes/lokken-videotools
- Nodos LBH upscaler: https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

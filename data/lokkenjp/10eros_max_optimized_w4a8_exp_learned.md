# LokkenJP/10Eros_Max_optimized_w4a8_exp_learned

## Resumen

10Eros_Max_optimized_w4a8_exp_learned es un checkpoint de cuantizacion del modelo de generacion de video TenStrip/10Eros-Max (familia MiniMax-H3), publicado por el usuario LokkenJP. No es un modelo entrenado desde cero: se trata de una version comprimida del transformer BF16 original, con pesos empaquetados y ajustados mediante entrenamiento "activation-aware" para reproducir las salidas de cada capa con menor error de reconstruccion que una cuantizacion a baja precision convencional. El repositorio agrupa cuatro niveles de calidad (HQ, Ultra, Compact y Micro) que cubren desde 17,92 GB hasta 9,995 GB en disco.

El modelo resuelve la generacion de video y audio a partir de texto, imagen inicial o medios de referencia (pipeline image-text-to-video), manteniendo el comportamiento "8-step Turbo" del modelo base. Su relevancia practica radica en que permite ejecutar un modelo de video de gran tamano en ComfyUI con requisitos de VRAM mucho menores, a cambio de una perdida de calidad controlada y medible. El modelo base puede producir contenido adulto explicito, por lo que la ficha lleva la etiqueta not-for-all-audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video y audio (base MiniMax-H3, con refiner de tokens) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8, con cuantizacion activation-aware y "convrot"; BF16 en los extremos de la red en la variante Ultra |
| Idiomas soportados | no disponible (entrada de texto via codificador Qwen3-VL) |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (un unico checkpoint de transformer por nivel) |

Tamano de los checkpoints por nivel (GB decimales en disco):

| Nivel | Tamano | Precision |
|---|---:|---|
| HQ | 17,92 GB | W6 + INT8 con refiner INT8 |
| Ultra | 22,89 GB | INT8 aprendido en bloques centrales, BF16 en extremos y refiner |
| Compact | 13,99 GB | W4, W6 e INT8 |
| Micro | 9,995 GB | W3, W4 y W5 con refiner W5 |

## Arquitectura y entrenamiento

El modelo deriva de TenStrip/10Eros-Max, una variante "Ref2VA Orthfix" de MiniMax-H3 orientada a generacion de video con audio y condicionamiento por medios de referencia. La arquitectura es un transformer de difusion con un refiner de tokens, disenado para funcionar en modo Turbo de 8 pasos. El autor de la cuantizacion no entrena el modelo desde cero: toma el transformer en BF16, cuantiza los pesos para ComfyUI y ajusta los pesos empaquetados mediante un procedimiento de entrenamiento activation-aware, de modo que las salidas por capa se aproximen a las del modelo original.

El resultado son cuatro configuraciones con distinta mezcla de precision: la variante Ultra mantiene BF16 en las capas de entrada y salida y en el refiner, mientras que Compact y Micro reducen progresivamente los pesos a W4, W3 y W5. La model card indica que los pesos fueron modificados respecto al modelo base y que el codificador de texto, los VAE y el upscaler son descargas separadas (codificador Qwen3-VL optimizado del mismo autor, VAE de video y audio y upscaler latente de Comfy-Org/MiniMax-H3). No se detallan numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de una imagen inicial (image-to-video).
- Generacion de video condicionada por medios de referencia (image-text-to-video, variante Ref2VA).
- Generacion de audio junto con el video, con VAE de audio independiente.
- Modo Turbo de 8 pasos, orientado a inferencia rapida.
- Condicionamiento por prompts complejos con varias referencias, mediante el codificador Qwen3-VL.
- Cuantizacion activation-aware con mapas de cuantizacion por matriz para inspeccionar la precision de cada capa.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje conversacional.

## Casos de uso

- Produccion de clips cortos en ComfyUI: el checkpoint HQ (17,92 GB) permite generar video con audio en una estacion de trabajo con GPU de 24 GB o superior, usando los nodos nativos de MiniMax-H3 y los grafos de ejemplo del autor.
- Prototipado en hardware limitado: la variante Micro (9,995 GB) hace viable iterar prompts y composiciones en GPU de consumo, aceptando una perdida de calidad mayor a cambio de caber en memoria.
- Flujos image-to-video para animar ilustraciones o fotogramas clave: el modelo acepta una imagen inicial y genera la secuencia a partir de ella, util para previsualizacion de storyboards.
- Generacion condicionada por referencias: con la variante Ref2VA y el codificador Qwen3-VL se pueden encadenar varias imagenes o medios de referencia para fijar identidad y estilo entre planos.
- Tuberias de postproduccion con upscaler latente: al combinarse con el upscaler de Comfy-Org/MiniMax-H3, el modelo sirve como etapa de generacion base y el upscaler se encarga del reescalado final.
- Experimentacion en investigacion sobre cuantizacion de modelos de difusion: los mapas de cuantizacion y el documento tecnico permiten reproducir y comparar el error de reconstruccion entre niveles W3, W4, W5, W6 e INT8.
- Despliegue de bajo coste en entornos con VRAM restringida: la mezcla libre de niveles entre transformer y codificador de texto permite ajustar el consumo de memoria sin cambiar el flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica de forma cualitativa que la variante Ultra tiene el "menor error medido" y que Micro implica el mayor compromiso de calidad, sin cifras de PSNR, SSIM, FVD ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; depende de resolucion, duracion del video, offloading y del resto de modelos cargados. Como referencia, el checkpoint en disco ocupa entre 9,995 GB (Micro) y 22,89 GB (Ultra), y a ello hay que sumar el codificador Qwen3-VL, los VAE de video y audio y el upscaler latente.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los checkpoints, las variantes Compact y Micro son las candidatas para GPU de consumo, mientras que HQ y Ultra requieren GPU de gama profesional o de mayor memoria.
- Cabe en GPU de consumo: si, previsiblemente con las variantes Compact y Micro, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: ComfyUI con soporte nativo de MiniMax-H3 (libreria minimax-h3), con nodos personalizados segun indique el grafo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Tipo | Licencia | Disponibilidad |
|---|---:|---|---|---|
| 10Eros_Max_optimized_w4a8_exp_learned (HQ) | 17,92 GB | Cuantizacion de video/audio H3 | minimax-h3-community | Hugging Face, 433.259 descargas |
| 10Eros_Max_optimized_w4a8_exp_learned (Micro) | 9,995 GB | Cuantizacion de video/audio H3 | minimax-h3-community | Hugging Face |
| TenStrip/10Eros-Max (base) | no disponible | Modelo original BF16 | no disponible | Hugging Face |
| MiniMax-H3 (familia original) | no disponible | Modelo de video/audio | minimax-h3-community | Hugging Face (MiniMaxAI) |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tamano, tipo y licencia.

## Limitaciones y advertencias

- Contenido adulto: el modelo base puede generar contenido explicito; la ficha lleva la etiqueta not-for-all-audiences y no es apto para entornos sin control de edad o moderacion.
- Licencia restrictiva: la minimax-h3-community-license-agreement impone condiciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Perdida de calidad por cuantizacion: las variantes Compact y Micro reducen la precision a W3, W4 y W5, con un compromiso de calidad que el autor describe como el mayor en el caso de Micro.
- Dependencia de modelos auxiliares: el transformer no funciona solo; requiere el codificador Qwen3-VL, los VAE de video y audio y el upscaler, lo que incrementa los requisitos totales de memoria y descarga.
- Riesgo de artefactos y alucinacion visual: al ser un modelo generativo de difusion, puede producir incoherencias temporales, artefactos y contenido no solicitado; no hay datos publicados de evaluacion cuantitativa.
- Idiomas: no se documenta el soporte multilingue del codificador de texto en esta ficha.
- Requisitos de version: necesita una version actual de ComfyUI con soporte nativo de H3 y los nodos personalizados indicados en los grafos de ejemplo.
- Repositorio de gran tamano (471,5 GB en total): conviene descargar solo el checkpoint del nivel deseado y verificar el SHA-256.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LokkenJP/10Eros_Max_optimized_w4a8_exp_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint base BF16: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Codificadores de texto Qwen3-VL optimizados: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Checkpoint HQ: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_HQ_v2d.safetensors
- Modelos auxiliares de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Documento tecnico de la cuantizacion: ./H3_EROSMAX_V1_REF2VA_ORTHFIX_V2D_TECHNICAL_OVERVIEW.md (en el repositorio)

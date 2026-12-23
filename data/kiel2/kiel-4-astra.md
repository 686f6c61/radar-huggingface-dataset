# kiel2/kiel-4-Astra

## Resumen

kiel-4-Astra es un sistema multimodal de doble ruta publicado por kiel2 (KielTech) en Hugging Face, distribuido como un repositorio de 92,5 GB con licencia Apache 2.0. Combina un router híbrido de intención (`SmartHybridRouter`) con dos backends de ejecución especializados: una ruta de razonamiento basada en `Qwen/Qwen3-Omni-30B-A3B-Instruct` (con 288/288 adaptadores LoRA fusionados en los shards 00001–00013) y una ruta de generación visual basada en `stabilityai/stable-diffusion-xl-base-1.0` alojada en la subcarpeta `sdxl/`.

El modelo base es un transformer MoE de la familia Qwen3-Omni: los metadatos del Hub registran 35.259.818.545 parámetros totales, lo que concuerda con la nomenclatura 30B-A3B (aproximadamente 3B parámetros activos por token). La ruta Thinker cubre razonamiento con cadena de pensamiento, generación de código, matemáticas y robótica sobre ROS 2 Humble; la ruta SDXL genera imágenes de 1024x1024. Es relevante porque ejemplifica un patrón de empaquetado "any-to-any" que agrupa pesos de dos modelos distintos en un único repositorio con enrutado explícito y descarga secuencial de backends para GPUs con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ruta Thinker, Qwen3-Omni) + U-Net de difusion latente (ruta SDXL) |
| Parametros totales | 35.259.818.545 (metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; la nomenclatura del base (30B-A3B) sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo menciona `float16` para la ruta SDXL) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (codigo del sistema y router); los checkpoints base se rigen por las licencias de Qwen3-Omni-30B-A3B-Instruct y SDXL base 1.0 |
| Formato de pesos | safetensors (15 shards fusionados, ~45 GB), pesos Diffusers en la subcarpeta `sdxl/` |

## Arquitectura y entrenamiento

El sistema se organiza en dos rutas ejecutables de forma independiente. La ruta Thinker parte de `Qwen/Qwen3-Omni-30B-A3B-Instruct`, un modelo MoE multimodal de la familia Qwen3-Omni, al que se han fusionado 288 de 288 pesos objetivo de LoRA en los shards 00001–00013. Durante la inferencia de texto, código, matemáticas y robótica el componente `talker` permanece desactivado y se invoca con `return_audio=False`, de modo que la ruta se comporta como un modelo de razonamiento y generación de texto. La ruta visual emplea `stabilityai/stable-diffusion-xl-base-1.0` en formato Diffusers, con generación a 1024x1024 y 25 pasos en `float16`.

El autor indica que la ruta SDXL se entrenó con 1.000 imágenes reales para generación visual de alta resolución, renders conceptuales e ilustraciones. No se documentan en la información disponible el número de tokens de entrenamiento del Thinker, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa o atención lineal. El elemento diferencial es el enrutado híbrido (`SmartHybridRouter`), que decide entre la ruta de razonamiento y la de generación de imagen, junto con la gestión de memoria mediante descarga secuencial de backends (`unload_sdxl()` / `unload_thinker()`) y offload a disco de los pesos MoE.

## Capacidades

- Razonamiento multi-paso con cadena de pensamiento (etiquetas think) y análisis lógico estructurado.
- Generación, depuración y refactorización de código, además de scripting de sistemas.
- Razonamiento matemático cuantitativo, derivaciones y resolución de ecuaciones.
- Robótica sobre ROS 2 Humble: cinemática, transformadas de coordenadas TF2, flujos de trabajo con URDF y controladores, y depuración de sistemas robóticos.
- Generación de imágenes de 1024x1024 en la ruta SDXL: renders conceptuales, diseño e ilustraciones.
- Enrutado híbrido de intención entre la ruta de texto/razonamiento y la ruta visual.
- Capacidad multimodal "any-to-any" declarada en el pipeline del Hub.
- Soporte de carga con `transformers` mediante `Qwen3OmniMoeForConditionalGeneration` y `trust_remote_code=True`.
- Gestión de memoria para GPUs limitadas: descarga secuencial de backends y offload a disco.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).

## Casos de uso

- Asistente de ingeniería robótica: el modelo puede resolver consultas sobre cinemática, transformadas TF2 y URDF en ROS 2 Humble, un dominio poco cubierto por modelos generalistas, y depurar controladores a partir de descripciones de fallos.
- Generación de código en pipelines internos: la ruta Thinker produce y refactoriza código y scripts de sistemas, integrándose en flujos de revisión donde se necesita explicación estructurada del cambio.
- Tutoría técnica y matemáticas: el modo de razonamiento con cadena de pensamiento permite explicaciones paso a paso de derivaciones y problemas cuantitativos.
- Prototipado visual en entornos de diseño: la ruta SDXL genera renders conceptuales e ilustraciones a 1024x1024 en 25 pasos, útil para exploración rápida de ideas antes de producción.
- Sistemas de doble propósito en una sola GPU: gracias al enrutado híbrido y a `unload_sdxl()` / `unload_thinker()`, un mismo despliegue puede alternar entre asistencia textual y generación de imagen sin mantener ambos backends en VRAM.
- Automatización de documentación técnica: combinando razonamiento y generación de imagen, el sistema puede producir explicaciones escritas acompañadas de diagramas o ilustraciones conceptuales.
- Despliegue en entornos de recursos acotados: el offload a disco de los pesos MoE (`offload_thinker`) y el requisito configurable `min_thinker_free_gib` permiten operar en máquinas con VRAM insuficiente para los 35B parámetros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el repositorio ocupa 92,5 GB y los 15 shards fusionados del Thinker suman aproximadamente 45 GB; cargar 35,3B parámetros en `float16` requiere del orden de 70 GB de VRAM, por lo que el offload a disco es necesario en GPUs de menor capacidad.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajan A100 80 GB o H100 80 GB para la ruta Thinker completa sin offload; la ruta SDXL (1024x1024, `float16`, 25 pasos) es viable en GPUs consumer de gama alta.
- GPU consumer: la ruta SDXL cabe en GPUs consumer con suficiente VRAM; la ruta Thinker completa no cabe en GPUs consumer sin cuantización u offload, y no se documentan recetas de cuantización.
- Opciones de despliegue: `transformers` con `Qwen3OmniMoeForConditionalGeneration` y `trust_remote_code=True`; Diffusers para la subcarpeta `sdxl/`; endpoints compatibles del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de proceso es la generación SDXL en 25 pasos y `float16`.
- Notas de memoria: el autor recomienda llamar a `engine.unload_sdxl()` antes de cargar el Thinker y `engine.unload_thinker()` antes de volver a SDXL, mantener espacio libre en disco (`min_thinker_free_gib`, por defecto 8,0 GiB) y evitar montajes tmpfs pequeños como `/dev/shm` para el staging temporal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ruta visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-4-Astra | 35,26B totales (MoE, ~3B activos por nomenclatura) | No disponible | SDXL 1024x1024 | Apache 2.0 (codigo) + licencias base | Hugging Face, 151 descargas, 1 like |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~30B MoE (3B activos) | No disponible | No aplica (omni: texto, audio, vision) | Segun el modelo base | Hugging Face, modelo oficial |
| stabilityai/stable-diffusion-xl-base-1.0 | No disponible | No disponible | SDXL 1024x1024 | Segun el modelo base | Hugging Face, modelo oficial |

kiel-4-Astra se diferencia de sus dos modelos base por empaquetar ambos en un único repositorio con enrutado híbrido y gestión de memoria secuencial; frente a Qwen3-Omni, desactiva el `talker` y la salida de audio en la ruta de razonamiento y añade una ruta de generación de imagen independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar de Qwen3-Omni y SDXL, arrastra los sesgos de ambos modelos base, no documentados en la ficha.
- Riesgo de alucinación: no se reportan evaluaciones de fiabilidad; el modo de razonamiento con cadena de pensamiento no garantiza corrección factual.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados, lo que impide planificar despliegues multilingües o de contexto largo.
- Licencia: el código del sistema y el router son Apache 2.0, pero los checkpoints base quedan sujetos a las licencias de Qwen3-Omni-30B-A3B-Instruct y SDXL base 1.0; conviene revisarlas antes de uso comercial.
- Repositorio de terceros: el autor es kiel2 (KielTech), no el equipo de Qwen ni Stability AI; el modelo tiene 151 descargas y 1 like, con una validación comunitaria muy limitada.
- Requiere `trust_remote_code=True` para cargar con `transformers`, lo que implica ejecutar código del repositorio.
- Consumo de recursos elevado: 92,5 GB de repositorio y ~45 GB de shards fusionados; sin cuantizaciones documentadas, el despliegue en producción exige hardware de gama alta u offload a disco.
- La ruta SDXL se entrenó con 1.000 imágenes reales, un volumen pequeño que puede limitar la generalización estilística.
- No hay benchmarks publicados que permitan comparar su rendimiento real frente a los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-4-Astra
- Modelo base Thinker: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base visual: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0

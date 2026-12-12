# image2garment/GarmentParticles-Realistic

## Resumen

GarmentParticles-Realistic es un conjunto de checkpoints ajustados (fine-tuned) del modelo Garment Particles, un sistema generativo de prendas de vestir en 3D desarrollado por image2garment (autor principal George Nakayama). El modelo resuelve el problema de generar representaciones de prendas en 2D y 3D de forma simétrica a partir de imagenes reales, produciendo tanto la geometria de la prenda como su patron de costura bidimensional. Esta version concreta adapta el modelo base para aceptar imagenes reales y renderizadas como condicionamiento, en lugar de exclusivamente texto o renders sinteticos.

La relevancia de esta publicacion radica en que la mayoria de los modelos image-to-3D de ropa se entrenan con renders sinteticos y fallan ante fotografias reales con texturas, pliegues y condiciones de iluminacion diversas. Este repositorio ofrece ocho checkpoints de la etapa 1 (PGF) con distintos grados de convergencia, ademas de un modelo de etapa 2 (Edge) para reconstruccion de patrones 2D, lo que permite elegir el equilibrio entre diversidad y consistencia geometrica segun la aplicacion.

El modelo se basa en una arquitectura de diffusion con flow matching sobre un backbone sparse LightningDiT con atencion cruzada imagen-texto, entrenada con FSDP2 en 16 GPU H100. El repositorio ocupa 168,1 GB e incluye 200 imagenes de evaluacion. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con flow matching; backbone sparse LightningDiT (variante XL1) con atencion cruzada imagen-texto; modelo Edge auxiliar para reconstruccion 2D |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal imagen-a-3D; el condicionamiento textual usa captions en ingles segun los ejemplos de inferencia) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints de entrenamiento de 15 GB por etapa 1 y 8,8 GB para Edge; el comando de descarga usa `hf download` sobre directorios) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La etapa 1 (PGF, Particle Generation Field) genera particulas de prenda en el espacio 2D-3D simetrico mediante un diffusion transformer sparse LightningDiT XL1 con flow matching, configurado con QK-norm activado y RoPE desactivado (`model.use_qknorm=True`, `model.use_rope=False`), 6 canales de entrada (`model.in_channels=6`) y atencion cruzada sobre imagen y texto. La etapa 2 (Edge) es un modelo separado de 8,8 GB que reconstruye el patron de costura 2D a partir de las particulas generadas.

El ajuste fino de esta version se realizo sobre 46.119 renders de outfits completos generados con GPT Image 2, distribuidos en 16 GPU H100 con entrenamiento paralelo FSDP2. Se publican dos linajes: un baseline entrenado directamente desde el checkpoint `pgf_text` sin atencion cruzada sintetica previa (pasos 1.000 y 2.000) y una serie ajustada desde el baseline `pgf_image` preentrenado (pasos 5.000 a 35.000). La perdida de validacion desciende de 0,8781 en el paso 5.000 a 0,6131 en el paso 35.000, una reduccion del 30,2 %, con plateau en los ultimos escalones. La inferencia se ejecuta con 100 pasos de muestreo (`sample.num_sampling_steps=100`) y condicionamiento solo-imagen (`dataset.img_drop_prob=0`, `dataset.text_drop_prob=1`, `dataset.front_only=True`).

## Capacidades

- Generacion image-to-3D de prendas de vestir completas a partir de una imagen real o renderizada.
- Produccion simultanea de representacion 3D (particulas) y patron de costura 2D simetrico.
- Reconstruccion de patrones 2D de costura mediante el modelo Edge de etapa 2.
- Condicionamiento por imagen con atencion cruzada vision-texto; el modo texto se desactiva en la inferencia realista.
- Generacion de variaciones diversas: los checkpoints intermedios (paso 20.000) priorizan diversidad, los tardios (paso 30.000-35.000) priorizan consistencia geometrica y detalle de costuras.
- Edicion de prendas segun el paper de referencia (representacion simetrica para generacion y edicion).
- Soporte de inferencia distribuida con `torchrun` y configuracion Hydra.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de audio.

## Casos de uso

- Digitalizacion de catalogo de moda: a partir de fotografias de producto reales se genera la geometria 3D y el patron 2D de cada prenda, lo que permite reconstruir un catalogo digital sin modelado manual. Los checkpoints tardios (paso 30.000-35.000) son los adecuados por su consistencia geometrica.
- Previsualizacion de disenos en e-commerce: el modelo produce mallas 3D de prendas a partir de una sola imagen, utiles para visores web o configuradores de producto con renderizado en tiempo real.
- Fabricacion y prototipado textil: el modelo Edge reconstruye el patron de costura 2D, que puede exportarse a herramientas CAD de confeccion para generar piezas de tela y reducir el ciclo de prototipado fisico.
- Aumento de datos para entrenamiento: los checkpoints intermedios de alta diversidad (paso 20.000) permiten generar variaciones de silueta y pliegues a partir de una imagen semilla, utiles para ampliar datasets de vision de moda.
- Investigacion en representaciones 2D-3D simetricas: el repositorio publica la progresion completa de checkpoints con sus perdidas de validacion, lo que facilita estudios de convergencia y ablaciones sobre el paradigma de particulas.
- Integracion en pipelines de diseno generativo: mediante el script `inference/infer_twostage.py` y configuracion Hydra, el modelo puede encadenarse en flujos automatizados de generacion y evaluacion de prendas sobre lotes de imagenes.
- Evaluacion comparativa de modelos image-to-3D: las 200 imagenes de `test_images/` (`eval_set_40_prompt5`) proporcionan un conjunto fijo para medir calidad geometrica entre checkpoints y frente a otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento son las perdidas de validacion por checkpoint:

| Checkpoint | Pasos | Perdida de validacion | Tamano |
|---|---|---|---|
| `from_text_baseline/pgf_image_realistic_step1000` | 1.000 | no disponible | 15 GB |
| `from_text_baseline/pgf_image_realistic_step2000` | 2.000 | no disponible | 15 GB |
| `pgf_image_realistic_step5000` | 5.000 | 0,8781 | 15 GB |
| `pgf_image_realistic_step10000` | 10.000 | 0,7472 | 15 GB |
| `pgf_image_realistic_step15000` | 15.000 | 0,6867 | 15 GB |
| `pgf_image_realistic_step20000` | 20.000 | 0,6466 | 15 GB |
| `pgf_image_realistic_step25000` | 25.000 | 0,6255 | 15 GB |
| `pgf_image_realistic_step30000` | 30.000 | 0,6150 | 15 GB |
| `pgf_image_realistic_step35000` | 35.000 | 0,6131 | 15 GB |
| `edge` | no disponible | no disponible | 8,8 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con checkpoints de 15 GB en precision de entrenamiento, una carga completa en FP16 requiere del orden de 30 GB de VRAM solo para pesos, mas activaciones y el modelo Edge de 8,8 GB; se recomienda GPU de 80 GB para ejecutar ambas etapas sin cuantizar.
- GPU recomendadas: H100 o A100 de 80 GB para el pipeline completo en precision nativa. El entrenamiento documentado uso 16 H100 con FSDP2.
- Cabe en GPU de consumo: no disponible; con pesos de 15 GB y el modelo Edge adicional, una RTX 4090 de 24 GB no permite cargar ambas etapas en precision completa sin tecnicas de offloading o cuantizacion no documentadas.
- Opciones de despliegue: el repositorio proporciona `torchrun` con `inference/infer_twostage.py` y configuracion Hydra (`sparselightningdit_xl_garment_particle_inference`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia usa 100 pasos de muestreo, lo que implica un coste computacional considerable por muestra.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GarmentParticles-Realistic | Diffusion transformer sparse + flow matching | no disponible | no disponible | Particulas 3D + patron 2D | MIT | Hugging Face, 168,1 GB |
| GarmentParticles (base, georgeNakayama) | Diffusion transformer sparse + flow matching | no disponible | no disponible | Particulas 3D + patron 2D | no disponible en la informacion | Hugging Face |
| Alternativas image-to-3D genericas de ropa | no disponible | no disponible | no disponible | Malla 3D | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo se entrena y evalua principalmente con prendas de vestir; no esta disenado para objetos genericos ni escenas completas.
- El condicionamiento en esta version es exclusivamente por imagen: la inferencia realista desactiva el texto (`text_drop_prob=1`), por lo que no se puede guiar la generacion con prompts textuales.
- La calidad depende fuertemente del checkpoint elegido: los primeros pasos (5.000-10.000) producen siluetas menos definidas y los tardios sacrifican diversidad por consistencia.
- El pipeline requiere dos etapas y un modelo auxiliar adicional, lo que incrementa los requisitos de memoria y la complejidad de despliegue.
- No se documentan sesgos conocidos, tasas de alucinacion geometrica ni evaluaciones de robustez ante imagenes con oclusiones, fondos complejos o iluminacion adversa.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los datos de entrenamiento (renders generados con GPT Image 2) y de los modelos base enlazados.
- El repositorio es de gran tamano (168,1 GB) y no incluye pesos en formatos ligeros como GGUF o safetensors cuantizados, lo que limita su uso en entornos con ancho de banda o VRAM reducidos.
- No hay informacion sobre latencia, throughput ni coste por muestra en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/image2garment/GarmentParticles-Realistic
- Paper (arXiv): https://huggingface.co/papers/2605.26391
- Pagina del proyecto: https://garment-particles.github.io
- Codigo: https://github.com/garment-particles/GarmentParticles
- Modelo base: https://huggingface.co/georgeNakayama/GarmentParticles

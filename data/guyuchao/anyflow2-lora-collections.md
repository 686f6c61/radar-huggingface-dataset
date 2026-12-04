# guyuchao/AnyFlow2-LoRA-Collections

## Resumen

AnyFlow2-LoRA-Collections es una colección de cinco adaptadores LoRA publicada por el usuario guyuchao que implementa la destilación de trayectoria distribucional (distributional trajectory regression, DTR) descrita en el artículo AnyFlow 2.0, orientado a acelerar la inferencia de modelos de difusión grandes para generación de imagen, vídeo y audio-vídeo. En lugar de entrenar un modelo desde cero, la colección proporciona adaptadores BF16 con pesos EMA que se cargan sobre modelos base ya existentes (FLUX.1-dev, FLUX.3 Klein Base, Wan2.1 T2V 14B y MiniMax-H3 33B) para reducir el número de pasos de muestreo a cuatro.

El problema que resuelve es el coste computacional de la inferencia en modelos de difusión de gran escala: los adaptadores permiten generar contenido con cuatro pasos de muestreo en lugar de las decenas habituales, manteniendo la fidelidad de la distribución objetivo gracias a la regresión de trayectorias y a un modelo de fake-score parametrizado que aporta retroalimentación distribucional. La colección cubre cinco tareas: texto a imagen (FLUX.1 Dev y FLUX.3 Klein Base), texto a vídeo (Wan2.1 T2V 14B), texto a vídeo con audio (H3 T2VA 33B) y referencia a vídeo con audio (H3 Ref2VA 33B).

La relevancia actual radica en que combina destilación de difusión con modelos base de última generación, incluyendo generación conjunta de vídeo y audio estéreo en el caso de H3. La colección se distribuye bajo licencia Apache 2.0, con soporte de inglés y chino, y un tamaño de repositorio de 10,3 GB. Está pensada para integrarse en el ecosistema diffusers y en el repositorio de código de NVlabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos de difusión (destilación de trayectoria distribucional, DTR) |
| Parametros totales | no disponible (depende del modelo base; H3 33B, Wan2.1 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusión) |
| Tipos de cuantizacion | BF16 (pesos EMA); no se documentan otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (checkpoints PyTorch) con configuración inference.yml; librería diffusers |

## Arquitectura y entrenamiento

La colección se basa en AnyFlow 2.0, un método de destilación de modelos de difusión grandes mediante regresión de trayectoria distribucional (DTR). La innovación principal es una cabeza de curvatura continua que representa las velocidades dentro de cada transición de muestreo, lo que permite que la regresión de trayectoria y el emparejamiento de distribuciones entrenen la misma trayectoria intermedia del estudiante. Además, un modelo de fake-score parametrizado proporciona retroalimentación distribucional que distingue los intervalos de origen. El resultado son adaptadores LoRA que reducen el muestreo a cuatro pasos.

Los adaptadores se entrenan como LoRA con pesos EMA en BF16 sobre cuatro modelos base distintos: FLUX.1-dev y FLUX.3 Klein Base para texto a imagen, Wan2.1 T2V 14B para texto a vídeo, y MiniMax-H3 33B para texto a vídeo con audio y referencia a vídeo con audio. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. Los adaptadores requieren las clases de modelo y los schedulers específicos de AnyFlow 2.0, y se cargan junto con el modelo base correspondiente y la configuración inference.yml proporcionada.

## Capacidades

- Generación de imagen a partir de texto con FLUX.1 Dev y FLUX.3 Klein Base (adaptadores de 4 pasos).
- Generación de vídeo a partir de texto con Wan2.1 T2V 14B.
- Generación conjunta de vídeo y audio estéreo a partir de texto con H3 T2VA 33B.
- Generación de vídeo y audio condicionada por imágenes de referencia con H3 Ref2VA 33B.
- Destilación de difusión para reducir pasos de muestreo (4 pasos en las configuraciones proporcionadas).
- Soporte de prompt upsampler oficial en FLUX.3 (flux-3-image-klein-pup).
- Idiomas: inglés y chino.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a modelos de difusión).

## Casos de uso

- Generación rápida de imágenes de producto: con FLUX.1 Dev y el adaptador de 4 pasos se pueden producir variaciones de ilustración o fotografía comercial en pocos pasos, reduciendo el coste por imagen en pipelines de catálogo.
- Creación de vídeo publicitario a partir de texto: Wan2.1 T2V 14B con el LoRA de 4 pasos permite generar clips de vídeo para campañas o prototipos creativos con menor latencia que el modelo base sin destilar.
- Producción de vídeo con audio integrado: H3 T2VA 33B genera pista de audio estéreo junto al vídeo, útil para demos musicales, teasers o contenido para redes sociales sin postproducción de audio separada.
- Generación condicionada por referencia para avatares o personajes: H3 Ref2VA 33B permite partir de una o varias imágenes de referencia (por ejemplo, dos imágenes en el ejemplo de la model card) para mantener consistencia visual en vídeos con audio.
- Iteración creativa en estudio de diseño: los adaptadores de 4 pasos facilitan ciclos de prueba y error rápidos en la generación de ilustraciones (el ejemplo de la model card incluye una ilustración de té con hanfu para FLUX).
- Integración en herramientas de difusión locales: al cargarse con diffusers y el repositorio AnyFlow, se pueden incorporar en scripts de generación por lotes o en interfaces de usuario que ya usen FLUX o Wan.
- Investigación en destilación de difusión: los adaptadores sirven como referencia reproducible para comparar DTR con otros métodos de destilación en tareas de imagen y vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base. H3 33B y Wan2.1 14B requieren GPUs de gran memoria; FLUX.1 y FLUX.3 son más ligeros pero tampoco se detalla la VRAM.
- GPU recomendadas: no disponible; por el tamaño de los modelos base (hasta 33B) se intuye necesidad de A100/H100 o GPUs profesionales con suficiente VRAM.
- Cabe en GPU de consumo: no disponible; los modelos base de 14B y 33B probablemente no quepan en GPUs de consumo estándar sin cuantización adicional, que no se documenta.
- Opciones de despliegue: repositorio AnyFlow (demo.py, torchrun con nproc_per_node=4), diffusers, checkpoints .pt con inference.yml.
- Latencia y throughput: no disponible; la ventaja declarada es el muestreo en 4 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyFlow2-LoRA-Collections | LoRA de destilación sobre difusión | no disponible (base hasta 33B) | no aplica | Apache 2.0 | Hugging Face (guyuchao) |
| FLUX.1-dev (base) | Difusión texto a imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face (black-forest-labs) |
| Wan2.1-T2V-14B | Difusión texto a vídeo | 14B | no aplica | no disponible en la informacion | Hugging Face (Wan-AI) |
| MiniMax-H3 | Difusión texto a vídeo y audio | 33B | no aplica | no disponible en la informacion | Hugging Face (MiniMaxAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores no son modelos autónomos: requieren el modelo base correspondiente y las clases y schedulers de AnyFlow 2.0; no funcionan con diffusers estándar sin el código de NVlabs.
- Solo se documentan cuatro pasos de muestreo en las configuraciones proporcionadas; no se especifica el comportamiento con otros números de pasos.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser modelos generativos de imagen y vídeo, existe riesgo de contenido no fiel al prompt o de artefactos visuales.
- Algunos repositorios base pueden estar restringidos (gated), requiriendo autenticación y acceso aprobado.
- La licencia Apache 2.0 se aplica a la colección de adaptadores, pero el uso comercial depende también de las licencias de los modelos base, que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria.
- No se documentan requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/guyuchao/AnyFlow2-LoRA-Collections
- Código: https://github.com/NVlabs/AnyFlow
- Paper: https://arxiv.org/abs/2612.05524
- Web del proyecto: https://nvlabs.github.io/AnyFlow/2.0/
- Vídeo demo: https://www.youtube.com/watch?v=BZtCBaqqO4s
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Modelo base FLUX.3 Klein Base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Prompt upsampler FLUX.3: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- Modelo base Wan2.1 T2V 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3

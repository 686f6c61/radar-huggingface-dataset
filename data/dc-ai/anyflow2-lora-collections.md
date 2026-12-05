# dc-ai/AnyFlow2-LoRA-Collections

## Resumen

AnyFlow 2.0 LoRA Collections es un conjunto de cinco adaptadores LoRA en BF16 (con pesos EMA) desarrollados por NVIDIA Labs (NVlabs) para acelerar la inferencia de modelos de difusión grandes mediante destilación de trayectoria distribucional (DTR, *distributional trajectory regression*). Cada adaptador se asocia a un modelo base distinto: FLUX.1 Dev y FLUX.3 Klein Base para generación de imagen a partir de texto, Wan2.1 T2V 14B para generación de vídeo desde texto, y MiniMax H3 (33B) para generación conjunta de vídeo y audio estéreo, tanto a partir de texto (T2VA) como de imágenes de referencia (Ref2VA). El objetivo es reducir drásticamente el número de pasos de muestreo: las configuraciones de inferencia incluidas emplean solo 4 pasos.

La innovación central es el uso de una cabeza de curvatura continua que representa las velocidades dentro de cada transición de muestreo, permitiendo que la regresión de trayectoria y el emparejamiento de distribuciones entrenen la misma trayectoria intermedia del estudiante. Un modelo de *fake-score* parametrizado aporta retroalimentación distribucional que distingue los intervalos de origen. El resultado son adaptadores ligeros que se cargan sobre el modelo base con las clases y planificadores de AnyFlow 2.0.

El repositorio tiene un tamaño de 10,3 GB y está publicado bajo licencia Apache 2.0. La colección es relevante ahora porque permite desplegar modelos de difusión de gran escala (hasta 33B parámetros en el caso de H3) con un coste de inferencia muy reducido en pasos, sin necesidad de reentrenar el modelo base completo y manteniendo la compatibilidad con el ecosistema diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos de difusión transformer (FLUX.1 Dev, FLUX.3 Klein Base, Wan2.1 T2V 14B, MiniMax H3 33B) |
| Parametros totales | No disponible (depende del modelo base; H3 tiene 33B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la ventana viene determinada por el modelo base) |
| Tipos de cuantizacion | BF16 (pesos EMA); no se documentan otras cuantizaciones para los adaptadores |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (checkpoints PyTorch) + configuración inference.yml; cargables con diffusers y el código de AnyFlow |

## Arquitectura y entrenamiento

Los adaptadores se entrenan mediante destilación de trayectoria distribucional (DTR) sobre modelos de difusión preentrenados. La técnica introduce una cabeza de curvatura continua que modela las velocidades dentro de cada transición de muestreo, de modo que la regresión de trayectoria y el emparejamiento de distribuciones operan sobre la misma trayectoria intermedia del estudiante. Un modelo de *fake-score* parametrizado proporciona retroalimentación distribucional que permite distinguir los intervalos de origen durante el entrenamiento. El resultado es un estudiante que aproxima la trayectoria del profesor con muy pocos pasos (4 en las configuraciones publicadas).

Los adaptadores son LoRA en BF16 con pesos EMA, lo que los hace ligeros frente al modelo base y compatibles con el ecosistema diffusers. La colección cubre cinco tareas: texto a imagen (FLUX.1 Dev y FLUX.3 Klein Base), texto a vídeo (Wan2.1 T2V 14B), texto a vídeo y audio (H3 T2VA 33B) y referencia a vídeo y audio (H3 Ref2VA 33B). No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de destilación.

## Capacidades

- Generación de imagen a partir de texto con 4 pasos de muestreo (FLUX.1 Dev y FLUX.3 Klein Base).
- Generación de vídeo a partir de texto con 4 pasos (Wan2.1 T2V 14B).
- Generación conjunta de vídeo y audio estéreo a partir de texto (H3 T2VA 33B).
- Generación de vídeo y audio condicionada por imágenes de referencia (H3 Ref2VA 33B).
- Compatibilidad con el *prompt upsampler* oficial de FLUX.3 (flux-3-image-klein-pup).
- Soporte multilingüe de prompts en inglés y chino.
- Integración con diffusers y con las clases y planificadores de AnyFlow 2.0.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generación rápida de imágenes de producto: usar el adaptador FLUX.1 Dev con 4 pasos para producir variaciones de un artículo a partir de descripciones textuales, reduciendo el coste por imagen frente al muestreo completo del modelo base.
- Creación de vídeo corto para redes sociales: el adaptador Wan2.1 T2V 14B permite generar clips desde texto con solo 4 pasos, adecuado para pipelines de contenido que necesitan throughput alto.
- Vídeo con audio sincronizado: el adaptador H3 T2VA 33B genera pista de audio estéreo junto al vídeo, útil para prototipos de anuncios o escenas con diálogo sin postproducción de audio separada.
- Animación de personajes a partir de referencias: el adaptador H3 Ref2VA 33B toma imágenes de referencia y produce vídeo con audio, aplicable a avatares o presentadores virtuales.
- Iteración de diseño conceptual: FLUX.3 Klein Base con el *prompt upsampler* permite refinar prompts y obtener imágenes de alta fidelidad en pocos pasos para revisiones rápidas en estudio.
- Prototipado de experiencias interactivas: al requerir solo 4 pasos, los adaptadores encajan en demos en tiempo casi real donde el usuario ajusta el prompt y ve el resultado con baja latencia.
- Investigación en destilación de difusión: la colección sirve como referencia reproducible para comparar DTR frente a otras técnicas de destilación en seis tareas del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una figura de rendimiento en seis tareas del proyecto, pero no se proporcionan cifras numéricas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base. H3 (33B) requiere un entorno multi-GPU para inferencia en BF16; los adaptadores LoRA añaden una huella pequeña sobre el base.
- GPU recomendadas: no especificadas; el quickstart usa CUDA 12.8 y `torchrun` con `--nproc_per_node=4`, lo que sugiere despliegue multi-GPU para las tareas de vídeo/audio (H3 y Wan2.1 14B).
- ¿Cabe en GPU consumer? No disponible. Los adaptadores de imagen (FLUX.1 Dev, FLUX.3) podrían caber en GPUs de gama alta con suficiente VRAM, pero no se confirma en la información.
- Opciones de despliegue: repositorio de código de AnyFlow (github.com/NVlabs/AnyFlow), diffusers, `torchrun` para ejecución multi-GPU, `hf download` para obtener pesos.
- Latencia y throughput: no disponibles; la ventaja declarada es el muestreo en 4 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros base | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyFlow 2.0 LoRA Collections | Adaptadores LoRA de destilación | Depende del base (hasta 33B en H3) | 4 | Apache 2.0 | Hugging Face (dc-ai/AnyFlow2-LoRA-Collections) |
| Modelos base sin destilar (FLUX.1 Dev, Wan2.1 T2V 14B, MiniMax H3) | Modelos de difusión completos | 14B–33B | Muestreo completo (decenas de pasos) | Según cada modelo base | Hugging Face |
| Otras técnicas de destilación de difusión | Adaptadores o modelos destilados | Variable | Variable (típicamente 1–8) | Variable | Variable |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores dependen de los modelos base; es necesario descargar cada base por separado y, en el caso de FLUX.3, también el *prompt upsampler*.
- Algunos repositorios base pueden estar restringidos (*gated*), requiriendo autenticación y acceso aprobado.
- Solo se documentan prompts en inglés y chino; el rendimiento en otros idiomas no está garantizado.
- No hay datos publicados de sesgos, tasas de alucinación visual o fidelidad en dominios específicos.
- La licencia Apache 2.0 aplica a los adaptadores, pero el uso comercial está sujeto también a la licencia de cada modelo base (FLUX.1 Dev, FLUX.3, Wan2.1, MiniMax H3), que puede imponer restricciones adicionales.
- El despliegue de las tareas de vídeo/audio (H3 33B, Wan2.1 14B) requiere recursos multi-GPU según el quickstart; no es un despliegue ligero en una sola GPU consumer.
- No se documentan garantías de calidad para producción ni métricas de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/dc-ai/AnyFlow2-LoRA-Collections
- Colección original en Hugging Face: https://huggingface.co/guyuchao/AnyFlow2-LoRA-Collections
- Código: https://github.com/NVlabs/AnyFlow
- Paper: https://arxiv.org/abs/2612.05524
- Web del proyecto: https://nvlabs.github.io/AnyFlow/2.0/
- Vídeo demo: https://www.youtube.com/watch?v=BZtCBaqqO4s
- Modelo base FLUX.1 Dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Modelo base FLUX.3 Klein Base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Prompt upsampler FLUX.3: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- Modelo base Wan2.1 T2V 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3

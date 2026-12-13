# aissasell/Krea-2-LoRAs

## Resumen

Krea-2-LoRAs es una colección de adaptadores LoRA (Low-Rank Adaptation) publicada por el usuario aissasell en Hugging Face, diseñada para su uso sobre el modelo base krea/Krea-2-Turbo. No se trata de un modelo fundacional, sino de un repositorio de pesos PEFT que modifica el comportamiento del modelo base. El repositorio tiene un tamaño de 7,3 GB y fue creado el 4 de septiembre de 2026, con una última actualización el 28 de septiembre de 2026.

Según la model card, el contenido de los LoRA está orientado explícitamente a la generación de imágenes para adultos (NSFW), incluyendo adaptadores para rasgos anatómicos, sliders de proporciones corporales, estilos de renderizado (Pixar/Disney 3D) y un LoRA de reducción de rechazos ("TextFusion Refusal-Reduction"). El autor indica que retiró un Hugging Face Space asociado tras una notificación del equipo de Hugging Face, que deshabilitó el espacio por alojar un modelo ajustado para generación image-to-video de contenido adulto, citando el riesgo de generación de imágenes íntimas no consentidas (NCII).

La relevancia de esta ficha es limitada desde el punto de vista técnico: no hay información sobre arquitectura del modelo base, datos de entrenamiento, benchmarks ni licencia. Se documenta aquí como ejemplo de adaptadores PEFT sobre un modelo de difusión, con las advertencias de uso y licencia correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelo base krea/Krea-2-Turbo; arquitectura del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA) |
| Tamano del repositorio | 7,3 GB |
| Libreria | peft |
| Modelo base | krea/Krea-2-Turbo |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Krea-2-Turbo ni sobre el proceso de entrenamiento de los adaptadores. Por la naturaleza del repositorio (librería `peft`, pesos en safetensors, tags `base_model:adapter`), se trata de adaptadores LoRA de bajo rango que se cargan junto al modelo base para modificar su comportamiento generativo. El tamaño del repositorio (7,3 GB) sugiere que contiene múltiples adaptadores, algunos de rango elevado (la model card menciona al menos un archivo con `rank_128`).

No hay datos sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. La model card únicamente enumera los archivos y sus enlaces a CivitAI, sin detallar hiperparámetros de entrenamiento (rango, alpha, tasa de aprendizaje, pasos).

## Capacidades

- Modificación del comportamiento generativo del modelo base Krea-2-Turbo mediante adaptadores LoRA.
- Adaptadores orientados a rasgos anatómicos y proporciones corporales (sliders de tamaño, edad, etc.).
- Adaptador de reducción de rechazos ("TextFusion Refusal-Reduction"), que disminuye las negativas del modelo base ante ciertas peticiones.
- Adaptador de estilo visual (Pixar/Disney 3D).
- Adaptador de rostro (Japanese Woman Face 01).
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; el repositorio es de generación de imágenes.

## Casos de uso

- Investigación sobre adaptadores PEFT: el repositorio sirve como ejemplo de cómo se estructuran múltiples LoRA sobre un modelo de difusión y cómo se enlazan a CivitAI para su distribución.
- Estudio de mitigación de rechazos: el adaptador "Refusal-Reduction" puede analizarse académicamente para entender cómo los LoRA alteran las capas de seguridad de un modelo base.
- Generación de imágenes de estilo cartoon: el adaptador Pixar/Disney 3D permite obtener un estilo de renderizado concreto sobre el base, útil en proyectos de ilustración no sensible.
- Ajuste fino de retratos: el adaptador de rostro japonés puede emplearse en pipelines de generación de retratos con un sesgo estilístico definido.
- Pruebas de sliders de proporciones: los adaptadores de slider permiten experimentar con control continuo de atributos en la generación, una técnica habitual en investigación de control de difusión.
- Auditoría de seguridad de modelos: el conjunto permite evaluar cómo los LoRA pueden eludir filtros del modelo base, relevante para equipos de moderación y seguridad.

Advertencia: muchos de los adaptadores listados están explícitamente orientados a contenido para adultos y su uso en producción conlleva riesgos legales y de política de plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; depende enteramente del modelo base Krea-2-Turbo, cuyas especificaciones no se proporcionan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: al ser pesos PEFT en safetensors, se cargan con la librería `peft` de Hugging Face sobre el modelo base; el autor menciona un repositorio de GitHub para ejecutarlo en Runpod.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-LoRAs (este) | Colección de LoRA sobre Krea-2-Turbo | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Krea-2-Turbo | Modelo base de difusión | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Adaptadores LoRA genéricos en CivitAI | LoRA sobre modelos SD/SDXL/Flux | variable | no aplica | variable | CivitAI |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Contenido explícito para adultos: la mayoría de los adaptadores están diseñados para generar contenido NSFW, lo que puede violar las políticas de uso de plataformas de despliegue.
- Riesgo de NCII: Hugging Face deshabilitó el Space asociado por el riesgo de generación de imágenes íntimas no consentidas al combinar capacidades image-to-video con un modelo adulto sin moderación.
- Licencia no especificada: la ausencia de licencia impide determinar si el uso comercial está permitido; en la práctica, debe asumirse restricción hasta confirmación.
- Sin información sobre el modelo base: no se conocen parámetros, contexto ni requisitos de hardware, lo que impide evaluar su viabilidad en producción.
- Adaptador de reducción de rechazos: puede degradar las salvaguardas del modelo base y facilitar usos no deseados.
- Sesgos: no documentados, pero los adaptadores de rasgos anatómicos y de edad pueden introducir sesgos de representación.
- Riesgo de alucinación y calidad: no evaluable sin benchmarks ni demos.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aissasell/Krea-2-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio GitHub del autor: https://github.com/minipasila/Krea-2-Turbo_I2I
- Enlaces a CivitAI de cada LoRA: incluidos en la model card (varios, orientados a contenido adulto)

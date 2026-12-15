# alphaedge-ai/siglip2-base-patch16-512-som-32768

## Resumen

`siglip2-base-patch16-512-som-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por alphaedge-ai. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 256.000 a 32.768 tokens, lo que reduce el numero de parametros un 45,62% (de 375.823.874 a 204.381.698) y el peso del repositorio a 0,8 GB.

El modelo esta especializado en somali (`so`) y esta pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen mediante embeddings. Al eliminar los tokens poco frecuentes en somali, se obtiene una huella de memoria mucho menor, a costa de perder cobertura para otros idiomas.

Es relevante ahora porque el metodo de trimming permite desplegar encoders SigLIP 2 en entornos con recursos limitados para idiomas de bajos recursos, manteniendo el comportamiento del modelo original dentro del dominio linguistico seleccionado. La licencia es Apache 2.0 y se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagenes y texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario actua como reduccion de tamano) |
| Idiomas soportados | somali (`so`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| Biblioteca | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-base-patch16-512 |
| Relacion con el modelo base | quantized (trimming de vocabulario) |
| Tamano de vocabulario | 32.768 tokens (original: 256.000; reduccion del 87,20%) |
| Patch size | 16 |
| Resolucion de entrada | 512 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`, un codificador vision-lenguaje con patch size de 16 y resolucion de entrada de 512. SigLIP 2 introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786.

El proceso de trimming consiste en reducir el vocabulario del tokenizador a 32.768 tokens seleccionados para somali, eliminando los tokens poco frecuentes en ese idioma. Para ello se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` como corpus de mineria. No se ha realizado un reentrenamiento completo del modelo; se trata de una version derivada del modelo base con la matriz de embeddings recortada. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas especificas de esta version recortada.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en somali.
- Generacion de embeddings de imagen y de texto para similitud texto-imagen.
- Recuperacion y ranking texto-imagen mediante similitud de embeddings.
- Procesamiento de imagenes a resolucion 512 con patch size 16.
- Soporte multilingue limitado al somali (los tokens de otros idiomas se han eliminado).
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.
- No dispone de tool calling ni capacidades de agentes.

## Casos de uso

- Clasificacion automatica de imagenes en somali: el modelo permite etiquetar imagenes con categorias expresadas en somali sin necesidad de entrenamiento especifico, usando el pipeline `zero-shot-image-classification`.
- Busqueda visual multilingue en somali: generando embeddings de imagen y texto, se puede construir un motor de busqueda que relacione consultas en somali con imagenes del catalogo.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes en categorias de riesgo definidas en somali para plataformas con audiencia somali.
- Organizacion de archivos fotograficos: etiquetado automatico de imagenes con descripciones en somali para sistemas de gestion documental.
- Sistemas de recomendacion visual: calculo de similitud entre imagenes y descripciones textuales en somali para sugerir contenido relevante.
- Accesibilidad: generacion de descripciones o etiquetas en somali para imagenes en aplicaciones dirigidas a usuarios somaliparlantes.
- Analisis de redes sociales: clasificacion de imagenes publicadas junto a texto en somali para estudios de opinion o monitorizacion de contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,8 GB en safetensors; en precision completa (fp32) los 204 millones de parametros ocupan aproximadamente 0,8 GB, y en fp16/bf16 alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para cargas ligeras.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-som-32768 | 204.381.698 | 32.768 | somali | Apache 2.0 |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingue | Apache 2.0 |
| SigLIP 2 base (otras variantes recortadas) | no disponible | no disponible | segun recorte | Apache 2.0 |

Frente al modelo base, esta version reduce el tamano un 45,62% y el vocabulario un 87,20%, a cambio de perder cobertura multilingue y limitarse al somali. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del somali puede degradarse significativamente.
- Al ser una version derivada sin reentrenamiento completo, puede presentar ligeras diferencias de rendimiento respecto al modelo base incluso en somali.
- No es un modelo generativo: no sirve para generacion de texto, razonamiento ni tareas de chat.
- Riesgo de alucinacion en clasificacion: las etiquetas zero-shot pueden asignarse con confianza aunque la imagen no corresponda, especialmente con etiquetas ambiguas.
- Sesgos heredados del modelo base y del corpus de mineria (`lbourdois/fineweb-2-trimming`), no evaluados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero conviene revisar las condiciones del modelo base.
- No hay datos publicados de benchmarks que permitan validar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-som-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming

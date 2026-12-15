# alphaedge-ai/siglip2-base-patch16-512-tgl-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-tgl-16384` es una version podada (*trimmed*) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, lo que recorta el numero de parametros de 375.823.874 a 191.798.786 (un 48,97% menos) y el tamano del repositorio a unos 0,8 GB. La poda se ha optimizado para el idioma tagalo (`tl`), usando 110.351 textos del conjunto `lbourdois/fineweb-2-trimming` para decidir que tokens conservar.

Se trata de un modelo de embeddings imagen-texto orientado a clasificacion zero-shot de imagenes y a similitud texto-imagen mediante `sentence-transformers`, con licencia Apache 2.0. Su relevancia practica es la reduccion de huella de memoria y de coste de despliegue en entornos donde solo se necesita cobertura linguistica en tagalo, a cambio de perder capacidad multilingue para el resto de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, base, patch 16, resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | tagalo (`tl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de SigLIP 2 (`google/siglip2-base-patch16-512`), un codificador vision-lenguaje con torre de vision basada en parches de 16x16 a 512 px y torre de texto, entrenado con la funcion de perdida sigmoidea de SigLIP. La innovacion de esta version concreta no es arquitectonica sino de vocabulario: se aplica la tecnica de *trimming* descrita en el blog de Hugging Face, que elimina del tokenizador los tokens poco frecuentes en tagalo y reduce el vocabulario de 256.000 a 16.384 entradas (un 93,60% de reduccion). El proceso de seleccion se realizo sobre 110.351 textos del dataset `lbourdois/fineweb-2-trimming`.

La model card no detalla el numero total de tokens de entrenamiento original de SigLIP 2, ni si hubo fases de ajuste adicionales sobre el modelo podado. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un codificador de embeddings y no en un modelo generativo.

## Capacidades

- Clasificacion zero-shot de imagenes: asigna etiquetas candidatas en tagalo a una imagen dada.
- Similitud texto-imagen: genera embeddings de imagenes y de textos para calcular similitudes coseno.
- Recuperacion multimodal imagen-texto en tagalo.
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- Cobertura linguistica restringida al tagalo tras la poda del vocabulario.
- No es un modelo generativo: no produce texto libre ni codigo.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en tagalo: el modelo permite etiquetar productos o contenidos con categorias escritas en tagalo sin entrenamiento adicional, gracias a la clasificacion zero-shot.
- Moderacion de contenido visual en plataformas filipinas: se definen etiquetas candidatas en tagalo y el modelo puntua cada imagen, con una huella de memoria reducida respecto al SigLIP 2 original.
- Busqueda semantica imagen-texto en tagalo: indexar embeddings de imagenes y consultar con descripciones en tagalo mediante similitud coseno.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de producto en tagalo para ordenar resultados.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,8 GB en safetensors y la mitad de parametros que el original, es viable en GPUs consumer y en servidores de borde.
- Anotacion asistida de datasets: preetiquetar imagenes con categorias en tagalo antes de una revision humana, reduciendo el coste de anotacion.
- Filtrado de imagenes por criterios textuales en pipelines de datos: descartar o priorizar imagenes segun su similitud con descripciones en tagalo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" con 16.384 tokens, sin cifras concretas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp16 para los 191,8 millones de parametros, mas el overhead de activaciones y del pipeline; en la practica, menos de 2 GB en GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de borde y en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: `transformers` (pipeline de clasificacion zero-shot), `sentence-transformers`, y exportacion a otros formatos no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tgl-16384` | 191.798.786 | 16.384 | tagalo | Apache 2.0 |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 (segun el modelo base) |
| Otras variantes podadas de SigLIP 2 | no disponible | no disponible | no disponible | no disponible |

La ventaja frente al modelo base es la reduccion del 48,97% en parametros y del 93,60% en vocabulario, con la contrapartida de perder cobertura multilingue. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- La poda del vocabulario esta optimizada para tagalo; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Es un codificador de embeddings, no un modelo generativo: no sirve para generar texto, codigo ni respuestas.
- No se han publicado benchmarks que verifiquen que el rendimiento se mantiene respecto al modelo original.
- Riesgo de sesgo heredado del modelo base y de los datos de mineria (`lbourdois/fineweb-2-trimming`), no evaluado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos utilizados.
- El modelo tiene muy pocas descargas (23) y ningun "like", lo que sugiere poca validacion comunitaria.
- No se documentan limitaciones de contexto ni de resolucion de imagen mas alla de la arquitectura base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tgl-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786

# mobilint/edgenext_x_small_in1k

## Resumen

`edgenext_x_small_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura EdgeNeXt (variante X-Small) entrenado sobre ImageNet-1k y publicado por Mobilint como una conversion a su formato propietario MXQ (MXQv7) para su plataforma de aceleracion `aries-rb`. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta publicacion es un artefacto de despliegue empaquetado con la toolchain de Mobilint, no un modelo entrenado desde cero por el autor.

El interes practico de esta ficha es limitado pero concreto: se trata de un clasificador de imagenes muy compacto (el fichero MXQ pesa 5.514.856 bytes, unos 5,3 MiB) pensado para inferencia en hardware de borde o aceleradores dedicados, con una precision top-1 reportada de 0,752 sobre las 50.000 imagenes de validacion de ImageNet. No es un modelo de lenguaje ni un modelo multimodal generativo: no tiene contexto, no genera texto y no soporta tool calling.

La relevancia actual es de nicho: sirve como referencia para desarrolladores que evaluan el ecosistema de despliegue de Mobilint (`mobilint` como `library_name`, formato MXQv7, modos `single`, `multi`, `global4` y `global8`) y necesitan un clasificador ligero con licencia permisiva para pipelines de vision por computador en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeNeXt (CNN hibrida con atencion), variante X-Small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto publicado en formato MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | mit (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el checkpoint original de timm esta en safetensors/PyTorch |
| Tamano del artefacto | 5.514.856 bytes (~5,3 MiB) |
| SHA-256 | `f44b6112e76d748cbeab8c1e45be0eeae5778c2dd2f494ea08fc3eeeb6e322be` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

EdgeNeXt es una red convolucional hibrida disenada para vision en dispositivos con recursos limitados. Combina bloques de convolucion por separado en canales (split depth-wise convolution) con un modulo de atencion ligero (SDTA, split depth-wise transpose attention) que captura dependencias de largo alcance a un coste computacional reducido. La variante X-Small es la mas pequena de la familia y esta optimizada para latencia baja en hardware de borde.

El entrenamiento del checkpoint original se realizo sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento) dentro del framework timm. La model card no documenta el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas, por lo que esos detalles se consideran no disponibles. La publicacion de Mobilint no reentrena el modelo: empaqueta los pesos en MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261206T043833Z-50aa394a`) y verifica la precision tras la compilacion, con una retencion de exactitud top-1 del 99,38 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (etiquetas estandar de WordNet).
- Inferencia en cuatro modos de ejecucion del runtime de Mobilint: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o batching sobre el acelerador `aries-rb`.
- Extraccion de caracteristicas visuales intermedias (al ser una CNN, las activaciones de capas intermedias son utilizables para tareas downstream, aunque la model card no lo documenta explicitamente).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagen de entrada.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el artefacto MXQ ocupa unos 5,3 MiB, lo que permite desplegarlo en aceleradores con memoria muy limitada para tareas de etiquetado automatico en camaras o sensores industriales.
- Filtrado previo en pipelines de vision: usar el modelo como primera etapa para descartar imagenes irrelevantes antes de pasar a modelos mas costosos (deteccion, segmentacion o modelos generativos), reduciendo el coste computacional global.
- Moderacion de contenido basica: clasificar imagenes entrantes en categorias de ImageNet para activar reglas de revision humana en funcion de la clase predicha.
- Organizacion automatica de bibliotecas de imagenes: etiquetado masivo de fotografias en categorias genericas (animales, vehiculos, objetos cotidianos) para indexacion y busqueda.
- Validacion de calidad en lineas de produccion: comprobar que el objeto detectado en una cinta transportadora pertenece a la clase esperada, usando la precision top-1 de 0,752 como umbral de aceptacion.
- Benchmarking de la plataforma Mobilint: servir como caso de prueba reproducible (release check 1.5.1, 50.000 muestras, top-1 0,752) para validar el rendimiento y la fidelidad numerica de la toolchain MXQv7 frente al checkpoint original de timm.
- Prototipado de clasificadores personalizados: emplear el modelo como backbone preentrenado y ajustarlo con fine-tuning en dominios especificos cuando se necesite una red ligera con licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,752 | Medido en release check 1.5.1, run `20261206T043833Z-50aa394a` |
| ImageNet-1k (val) | Retencion top-1 tras compilacion MXQ | 99,38 % | Respecto al checkpoint de referencia |
| Protocolo de evaluacion | `imagenet/imagenet-top1@1` | — | Conjunto `imagenet/val/all-50000` |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el artefacto MXQ pesa ~5,3 MiB, por lo que la huella de memoria del modelo es minima y el cuello de botella sera el runtime y las activaciones intermedias.
- GPU recomendadas: el modelo esta empaquetado para el acelerador `aries-rb` de Mobilint, no para GPU convencionales. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no se documenta soporte para GPU consumer; el checkpoint original de timm (formato PyTorch) si podria ejecutarse en cualquier GPU con PyTorch, pero la publicacion de Mobilint esta orientada a su propio hardware.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en la model card) sobre `aries-rb`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/edgenext_x_small_in1k` (esta ficha) | no disponible | no aplica | 0,752 | mit (checkpoint) / Apache-2.0 (codigo) | Hugging Face, formato MXQv7 |
| `timm/edgenext_x_small.in1k` | no disponible | no aplica | no disponible en la informacion | mit (checkpoint) / Apache-2.0 (codigo) | Hugging Face, formato PyTorch/safetensors |
| Otras variantes EdgeNeXt (XX-Small, Small, Base) | no disponible | no aplica | no disponible | mit / Apache-2.0 | Hugging Face (timm) |
| MobileNetV2 / MobileNetV3 (referencia de clasificadores ligeros) | no disponible | no aplica | no disponible | Apache-2.0 | Amplia disponibilidad |

La comparativa se limita a senalar la relacion directa con el checkpoint original de timm, del que este artefacto es una conversion. No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que no se establecen comparaciones numericas.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado exclusivamente sobre ImageNet-1k, hereda los sesgos de representacion y etiquetado de ese dataset (predominancia de clases occidentales, etiquetas de WordNet con ambiguedades). La model card no documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta cuando la imagen de entrada esta fuera de la distribucion de ImageNet-1k (por ejemplo, imagenes medicas, satelitales o de dominios industriales).
- Limitaciones de contexto o idioma: no hay contexto secuencial; las etiquetas de salida estan en ingles y corresponden a las 1.000 clases de ImageNet-1k, sin soporte para clases personalizadas sin fine-tuning.
- Restricciones de licencia: el checkpoint declara licencia MIT, pero el codigo de timm del que procede esta bajo Apache-2.0. La model card advierte que "la licencia upstream sigue siendo aplicable; la publicacion no otorga derechos adicionales". Para uso comercial conviene revisar ambas licencias y los terminos del dataset ImageNet-1k, cuyos terminos no quedaron registrados en el onboarding.
- Caveat de produccion: el artefacto esta en formato MXQv7 y depende del runtime `mobilint` y del acelerador `aries-rb`; no es portable a entornos estandar sin reconvertir al checkpoint original de timm. El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion indicada (2026-12-15) es posterior a la fecha actual, lo que sugiere un artefacto reciente o de publicacion automatizada sin validacion comunitaria.
- El tamano del repo se reporta como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos no estan correctamente contabilizados o que el artefacto es extremadamente pequeno; conviene verificar la integridad del fichero con el SHA-256 proporcionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/edgenext_x_small_in1k
- Checkpoint original de timm: https://huggingface.co/timm/edgenext_x_small.in1k
- README del checkpoint original: https://huggingface.co/timm/edgenext_x_small.in1k/blob/8525b3ecc3c7a25c07406163de827d8814f5f1ef/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/edgenext_x_small_in1k

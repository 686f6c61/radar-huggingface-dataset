# mobilint/regnetz_d8_ra3_in1k

## Resumen

`mobilint/regnetz_d8_ra3_in1k` es una publicacion de Mobilint del clasificador de imagenes RegNetZ-D8 entrenado con el esquema de aumento de datos RandAugment (ra3) sobre ImageNet-1K. El checkpoint original procede de la libreria `timm` (PyTorch Image Models) de Hugging Face, y esta ficha corresponde a una conversion empaquetada en formato MXQv7 para el runtime propietario de Mobilint, orientado a sus aceleradores (referidos en la model card como `aries-rb`).

El modelo resuelve el problema clasico de clasificacion de imagenes en 1.000 categorias de ImageNet, con una precision top-1 declarada de 0,837 sobre el conjunto de validacion completo (50.000 muestras), lo que supone una retencion del 99,59 % respecto al checkpoint de referencia. Su relevancia practica no esta en la arquitectura en si (RegNet es una familia bien conocida desde 2020), sino en que Mobilint publica una version compilada y verificada con hashes, modos de ejecucion (`single`, `multi`, `global4`, `global8`) y resultados reproducibles de su propio pipeline de release check.

El repositorio ocupa aproximadamente 0,2 GB y el artefacto MXQ pesa 197.174.528 bytes. La licencia declarada es Apache-2.0, heredada del checkpoint de `timm`. No se dispone de informacion sobre parametros totales, contexto (no aplica a un clasificador) ni idiomas (no aplica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetZ-D8 (familia RegNet de redes convolucionales disenadas por diseno de espacio de busqueda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es MXQv7 (formato propietario de Mobilint) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 197.174.528 bytes); el checkpoint upstream de `timm` esta en formato PyTorch/safetensors |
| Entrada | imagen RGB (resolucion no especificada en la informacion disponible) |
| Salida | 1.000 clases de ImageNet-1K |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `cd7903d1c45076d5d1786f46c53b29afc6360ebc9bced70416a0a2e7cdb52dde` |
| Version de release check | 1.5.1 (run `20261205T111608Z-00dff0cb`, toolchain `2ce0bc8a4676`) |

## Arquitectura y entrenamiento

RegNetZ-D8 pertenece a la familia RegNet, introducida por Facebook AI Research en el paper "Designing Network Design Spaces" (2020). El principio de diseno es parametrizar la red mediante un espacio de busqueda de anchos y profundidades gobernado por unas pocas constantes (ancho inicial, pendiente, cuantizacion del ancho, grupos por etapa), de modo que el modelo final se obtiene optimizando esos hiperparametros sobre un espacio reducido en lugar de buscar arquitectura por arquitectura. RegNetZ es la variante de la implementacion de `timm` que incorpora bloques con atencion de canal (SE-like) y ajustes de entrenamiento modernos.

El sufijo `ra3` indica que el entrenamiento utilizo RandAugment con tres operaciones por imagen, un esquema de aumento de datos que aplica transformaciones aleatorias de la politica de RandAugment. El sufijo `in1k` indica que el preentrenamiento se realizo sobre ImageNet-1K (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento). No se dispone del numero exacto de tokens (no aplica), epocas, tamano de lote, optimizador ni si hubo tecnicas adicionales como mixup, cutmix o destilacion; la model card no detalla la receta de entrenamiento.

La innovacion relevante de esta publicacion concreta es el empaquetado: Mobilint convierte el checkpoint de `timm` a su formato MXQv7 y lo valida con un protocolo de release check reproducible (hashes de anotaciones y de la lista de muestras de evaluacion incluidos en el JSON). El artefacto admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que en el contexto de aceleradores de inferencia suelen corresponder a distintas estrategias de paralelismo o de reparto de trabajo entre nucleos; la model card no describe su semantica exacta.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K.
- Inferencia en modo imagen unica (`single`) y en modos por lotes o paralelos (`multi`, `global4`, `global8`).
- Ejecucion sobre el runtime de Mobilint para aceleradores `aries-rb` mediante el formato MXQv7.
- Precision top-1 verificada de 0,837 sobre las 50.000 imagenes de validacion de ImageNet.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un clasificador de vision puro.
- No se declaran capacidades de vision mas alla de la clasificacion (ni deteccion, ni segmentacion, ni captioning, ni respuesta a preguntas visuales).

## Casos de uso

- Moderacion de contenido en pipelines de subida de imagenes: el modelo clasifica cada imagen en una de las 1.000 categorias de ImageNet, lo que permite filtrar categorias sensibles o no permitidas antes de almacenar el fichero; su coste computacional es bajo y la precision de 0,837 top-1 es suficiente para un primer filtro que despues se refina con un modelo especifico.
- Etiquetado automatico de catalogos de producto: en un comercio electronico con miles de imagenes sin etiquetar, el modelo asigna una categoria ImageNet a cada imagen para prellenar metadatos; las clases de ImageNet cubren objetos cotidianos (muebles, ropa, vehiculos, alimentos), lo que reduce el trabajo manual de revision.
- Organizacion y busqueda en bibliotecas de fotos: indexar una coleccion personal o corporativa por categoria para habilitar busqueda por texto ("perro", "coche", "pizza") sin necesidad de un modelo multimodal; la inferencia en modo `multi` permite procesar lotes en paralelo.
- Clasificacion en el borde (edge) sobre aceleradores Mobilint: el formato MXQv7 y los modos `global4`/`global8` estan pensados para ejecutar el modelo en el hardware de Mobilint, lo que encaja en escenarios de camara inteligente, control de calidad en linea de produccion o inspeccion visual con latencia baja y sin dependencia de la nube.
- Control de calidad industrial: clasificar piezas o productos en categorias conocidas (defecto, tipo de componente, estado) siempre que las clases de interes se mapeen a las 1.000 clases de ImageNet o se reentrene la cabeza clasificadora sobre el backbone RegNetZ-D8.
- Benchmark y validacion de hardware: el propio artefacto sirve como referencia reproducible (SHA-256, run id, toolchain hash) para medir el rendimiento de un acelerador `aries-rb` frente a la precision de referencia de 0,837 top-1 en ImageNet.
- Base para transfer learning: el backbone RegNetZ-D8 preentrenado en ImageNet-1K puede reutilizarse como extractor de caracteristicas congelado o fine-tuneado para tareas de vision especificas con pocos datos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,837 | ImageNet-1K (validacion) | 50.000 |
| Retencion top-1 respecto al upstream | 99,59 % | ImageNet-1K (validacion) | 50.000 |

No se han publicado en la informacion disponible resultados de top-5 accuracy, throughput, latencia ni comparativas con otros modelos. Los datos de evaluacion corresponden al release check 1.5.1 (run `20261205T111608Z-00dff0cb`, toolchain `2ce0bc8a4676`) y el protocolo declarado es `imagenet/imagenet-top1@1` sobre el conjunto `imagenet/val/all-50000`.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 197.174.528 bytes (aproximadamente 188 MiB), lo que sugiere un modelo de tamano moderado; un RegNetZ-D8 en precision completa suele situarse en el orden de decenas de millones de parametros, aunque no se confirma el dato.
- GPU recomendadas: el artefacto esta orientado a aceleradores Mobilint (`aries-rb`) mediante el runtime `mobilint`. No se especifican GPU NVIDIA o AMD compatibles.
- Cabe en GPU de consumo: no disponible; depende de si el runtime MXQv7 puede ejecutarse sobre CUDA o solo sobre hardware Mobilint, extremo no aclarado en la model card.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7 (modos `single`, `multi`, `global4`, `global8`). El checkpoint upstream de `timm` puede cargarse con PyTorch/timm, pero la model card no documenta el despliegue con vLLM, llama.cpp, Ollama ni TGI (ninguno aplica a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetz_d8_ra3_in1k | no disponible | no aplica | 0,837 | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/regnetz_d8.ra3_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (checkpoint PyTorch/timm) |
| Otras variantes RegNetZ de timm (p. ej. regnetz_d32) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| ResNet-50 (referencia clasica) | ~25,6 M | no aplica | ~0,76-0,80 segun receta | Apache-2.0 / BSD | Amplia |

La comparativa se limita a lo verificable: el modelo es una conversion de `timm/regnetz_d8.ra3_in1k` y la unica diferencia documentada es el formato (MXQv7 frente a PyTorch) y la validacion de release check con 0,837 top-1. No se dispone de datos de parametros ni de resultados de las otras variantes en la informacion proporcionada, por lo que no se ofrecen cifras comparativas adicionales.

## Limitaciones y advertencias

- Es un clasificador de vision cerrado a las 1.000 clases de ImageNet-1K; no genera texto ni responde preguntas, y no debe presentarse como modelo multimodal.
- La precision top-1 de 0,837 implica que aproximadamente 1 de cada 6 imagenes de validacion se clasifica de forma incorrecta; en produccion conviene combinarlo con umbrales de confianza o un segundo modelo.
- Sesgos conocidos: al entrenarse sobre ImageNet-1K hereda los sesgos de ese conjunto (desequilibrio de clases, sesgos geograficos y culturales en las imagenes, representacion desigual de personas y objetos). La model card no documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de falsos positivos de clasificacion con alta confianza en clases poco representadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; sin embargo, la model card advierte de que "la licencia upstream sigue siendo aplicable; la publicacion no concede derechos adicionales" y que no se registraron terminos del dataset de entrenamiento (ImageNet-1K) en el onboarding, por lo que el uso comercial de un modelo entrenado sobre ImageNet debe revisarse segun los terminos de ImageNet.
- El artefacto esta empaquetado en MXQv7 para el runtime de Mobilint; su portabilidad a otros entornos no esta documentada y puede requerir el checkpoint original de `timm`.
- La model card no especifica resolucion de entrada, normalizacion, ni la semantica exacta de los modos `single`, `multi`, `global4` y `global8`, datos necesarios para integrar el modelo correctamente en produccion.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetz_d8_ra3_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/regnetz_d8.ra3_in1k/tree/bbf93e819e7d913bf68de090b4368564ee8bd1cc
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el arxiv de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_d8_ra3_in1k
- Model card upstream: https://huggingface.co/timm/regnetz_d8.ra3_in1k/blob/bbf93e819e7d913bf68de090b4368564ee8bd1cc/README.md

# mobilint/nf_regnet_b1_ra2_in1k

## Resumen

`mobilint/nf_regnet_b1_ra2_in1k` es una conversión al formato MXQv7 del modelo de clasificación de imágenes `nf_regnet_b1.ra2_in1k`, originalmente publicado por el proyecto timm (Hugging Face pytorch-image-models). Mobilint lo redistribuye empaquetado para su toolchain de despliegue (release check 1.5.1, toolchain `2ce0bc8a4676`), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8` sobre aceleradores Aries-RB.

Se trata de una red convolucional de la familia RegNet/NFNet entrenada sobre ImageNet-1k, pensada para clasificación de imágenes a 224x224 con un equilibrio razonable entre precisión y coste computacional. El checkpoint en formato MXQ ocupa unos 56,2 MB (56.165.983 bytes) y alcanza un top-1 de 0,7888 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,46 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo fundacional ni un LLM, sino un artefacto de inferencia empaquetado para hardware específico. Resulta útil para quien despliegue clasificadores de imagen en el stack de Mobilint y necesite una referencia con métricas verificadas y hash reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de la familia RegNet/NFNet (variante `nf_regnet_b1`, configuracion `ra2_in1k`) |
| Parametros totales | No disponible de forma explicita; el artefacto MXQ ocupa 56.165.983 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); checkpoint original en timm |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `413968601fbd77fdb04b56b592a9c7141eaf559b567aca114cab829d800f61db` |
| Dataset de entrenamiento | ImageNet-1k |
| Entrada | Imagen, clasificacion top-1 (protocolo `imagenet/imagenet-top1@1`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RegNet con normalizacion libre (NF, "Normalizer-Free"), en la variante `b1` con ajuste de entrenamiento `ra2` sobre ImageNet-1k. Las redes NFNet sustituyen la normalizacion por lotes por tecnicas de escalado adaptativo de pesos y funciones de activacion escaladas, lo que permite entrenar redes profundas sin BatchNorm y mejora la estabilidad y el comportamiento en inferencia. La configuracion `ra2` corresponde a un conjunto de hiperparametros de regularizacion y aumentado de datos de la receta de timm para ImageNet-1k.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento (no aplica, es vision), la composicion detallada del dataset mas alla de ImageNet-1k, ni si se aplicaron tecnicas de ajuste fino adicionales. El artefacto distribuido por Mobilint es una compilacion/empaquetado a MXQv7 con modos de ejecucion `single`, `multi`, `global4` y `global8`, verificado mediante release check 1.5.1 (run `20261205T111608Z-65f45308`).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes de entrada estandar (protocolo de evaluacion ImageNet top-1).
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision generativo ni de salida en lenguaje natural: la salida es una distribucion de probabilidad sobre clases.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Aries-RB: el modelo se integra en el runtime de Mobilint y devuelve la clase top-1 con una precision verificada de 0,7888 sobre ImageNet, adecuado para pipelines de etiquetado automatico.
- Filtrado y moderacion de contenido visual: como clasificador previo en un pipeline que descarte o marque imagenes por categoria antes de un modelo mas costoso.
- Organizacion automatica de bibliotecas de imagenes: etiquetado de fotos por clase para indexacion y busqueda.
- Control de calidad en lineas de inspeccion visual: clasificacion de piezas o productos en categorias predefinidas cuando las clases coinciden con las de ImageNet o tras ajuste fino.
- Clasificacion de bajo coste en el borde (edge): el artefacto de ~56 MB y los modos `global4`/`global8` permiten despliegues con requisitos de memoria reducidos.
- Benchmarking y validacion de toolchains: el hash SHA-256 y las metricas de release check lo convierten en una referencia reproducible para comparar versiones del compilador MXQ.
- Prototipado rapido de pipelines de vision: punto de partida para evaluar el stack de Mobilint antes de invertir en modelos propios.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| Top-1 accuracy | 0,7888 | ImageNet (50.000 muestras) | `imagenet/imagenet-top1@1` |
| Retencion top-1 | 99,46 % | ImageNet | Respecto al modelo de referencia |
| Release check | 1.5.1 | — | Run `20261205T111608Z-65f45308`, toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 56,2 MB, por lo que la huella de memoria es reducida y compatible con aceleradores de gama baja.
- GPU recomendadas: el modelo esta empaquetado para el runtime de Mobilint (Aries-RB), no para GPU convencionales; no se proporcionan recomendaciones de GPU NVIDIA/AMD.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es especifico del stack de Mobilint.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/nf_regnet_b1_ra2_in1k` | No disponible (artefacto 56,2 MB) | Imagen (clasificacion) | Top-1 0,7888 en ImageNet | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/nf_regnet_b1.ra2_in1k` | No disponible | Imagen (clasificacion) | Referencia upstream | Apache-2.0 | Hugging Face (checkpoint timm) |
| Otras variantes RegNet/NFNet de timm | No disponible | Imagen (clasificacion) | No disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al modelo upstream de timm y a variantes de la misma familia; no se dispone de datos numericos de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision puro: no genera texto ni mantiene conversaciones; cualquier uso fuera de clasificacion de imagenes no es aplicable.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea fuera de la distribucion de ImageNet-1k.
- Sesgos conocidos: heredados de ImageNet-1k (sesgos de representacion de clases y contextos); no se documentan analisis de sesgo en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la licencia upstream sigue siendo aplicable y que la publicacion no otorga derechos adicionales; los terminos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding.
- Formato propietario MXQv7: la portabilidad fuera del runtime de Mobilint no esta garantizada; para otros entornos conviene usar el checkpoint original de timm.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado.
- No se proporcionan datos de latencia, throughput ni requisitos de memoria detallados, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/nf_regnet_b1_ra2_in1k
- Modelo upstream (timm): https://huggingface.co/timm/nf_regnet_b1.ra2_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/nf_regnet_b1_ra2_in1k

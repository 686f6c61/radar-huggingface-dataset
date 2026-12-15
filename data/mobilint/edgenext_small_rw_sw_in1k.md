# mobilint/edgenext_small_rw_sw_in1k

## Resumen

edgenext_small_rw_sw_in1k es un modelo de clasificacion de imagenes basado en la arquitectura EdgeNeXt (variante "small", con pesos preentrenados en ImageNet-1k via el framework timm). El modelo original procede del repositorio pytorch-image-models (timm) de Hugging Face, y esta publicacion concreta es una redistribucion realizada por mobilint en formato MXQv7, optimizada para su toolchain de compilacion e inferencia (incluyendo el backend denominado aries-rb).

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un clasificador de imagenes compacto (18,7 MB de pesos) disenado para despliegue en entornos con recursos limitados. La publicacion de mobilint anade artefactos de compilacion y una evaluacion reproducible sobre las 50.000 muestras de validacion de ImageNet, con una precision top-1 de 0,803 y una retencion del 99,82 % respecto al modelo de referencia.

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 categorias (ImageNet-1k) y es util como componente de vision en pipelines de inferencia en dispositivo (edge), donde el tamano reducido y el formato compilado permiten ejecucion eficiente sin GPU de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeNeXt (variante small, con atencion por ventanas desplazadas / "rw_sw") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; modos de ejecucion: single, multi, global4, global8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado); origen timm/ONNX |

## Arquitectura y entrenamiento

EdgeNeXt es una familia de redes neuronales convolucionales hibridas disenadas para vision en dispositivo. Combina operaciones convolucionales con mecanismos de atencion por ventanas, lo que permite capturar dependencias de largo alcance con un coste computacional reducido. La variante "small" con sufijo "rw_sw" corresponde a la configuracion con atencion por ventanas desplazadas (shifted window) y pesos preentrenados en ImageNet-1k ("sw_in1k").

El entrenamiento original se realizo sobre el conjunto ImageNet-1k (1.000 clases). La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo tecnicas de aumento de datos o regularizacion especificas, mas alla de la referencia a timm. La publicacion de mobilint anade una compilacion a MXQv7 con soporte para los modos single, multi, global4 y global8, y una verificacion de release (release check 1.5.1, run 20261206T043833Z-fb75001d) que reporta la precision sobre el conjunto de validacion completo.

## Capacidades

- Clasificacion de imagenes en 1.000 categorias (ImageNet-1k).
- Inferencia en dispositivo (edge) gracias al tamano reducido del modelo (18,7 MB).
- Ejecucion en distintos modos de compilacion (single, multi, global4, global8) segun el backend aries-rb.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el modelo, con solo 18,7 MB de pesos, puede desplegarse en hardware con recursos limitados (moviles, camaras inteligentes, microcontroladores con acelerador) para etiquetar imagenes en tiempo real.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias predefinidas para descartar o priorizar contenido antes de un analisis mas profundo.
- Organizacion automatica de galerias: etiquetar lotes de imagenes por categoria para indexacion y busqueda, aprovechando la precision top-1 de 0,803 sobre ImageNet-1k.
- Componente de vision en pipelines de robotica: clasificacion rapida de escenas o objetos en robots con computo restringido, donde la latencia y el consumo importan mas que la precision maxima.
- Preprocesado en sistemas de videovigilancia: clasificar fotogramas clave para detectar categorias de interes antes de invocar modelos mas pesados.
- Validacion de modelos en produccion: usar la evaluacion reproducible (50.000 muestras, top-1 0,803) como referencia para comparar el rendimiento de la compilacion MXQv7 frente al modelo original de timm.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,803 | ImageNet (val) | 50.000 |
| Retencion top-1 | 99,82 % | ImageNet (val) | 50.000 |

Datos de la evaluacion de release check 1.5.1 (run 20261206T043833Z-fb75001d, toolchain 2ce0bc8a4676). No se han publicado resultados adicionales de benchmarks (top-5, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del artefacto es de 18,7 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponibles; el modelo esta orientado a inferencia en dispositivo (edge) mediante el backend aries-rb de mobilint.
- Cabe en GPU consumer: si, dado el tamano reducido, aunque no se especifican GPUs concretas probadas.
- Opciones de despliegue: toolchain de mobilint (formato MXQv7, backend aries-rb); no se indican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edgenext_small_rw_sw_in1k (esta ficha) | no disponible | no aplica | top-1 0,803 (ImageNet val) | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face (mobilint) |
| edgenext_small (timm original) | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face (timm) |
| Otras variantes EdgeNeXt (x_small, base) | no disponible | no aplica | no disponible en esta ficha | MIT / Apache-2.0 | Hugging Face (timm) |

No se dispone de datos comparativos detallados de modelos alternativos en la informacion proporcionada; la comparativa se limita a la relacion con el modelo original de timm del que deriva esta publicacion.

## Limitaciones y advertencias

- Es un clasificador de imagenes, no un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, razonamiento o generacion.
- La precision top-1 de 0,803 implica un 19,7 % de errores sobre ImageNet-1k; no es adecuado para aplicaciones que exijan alta exactitud sin validacion adicional.
- No se dispone de informacion sobre sesgos del modelo ni sobre el desglose por clases.
- La licencia del checkpoint es MIT, pero el codigo de timm es Apache-2.0; es necesario revisar ambas condiciones para uso comercial.
- El formato MXQv7 y el backend aries-rb son especificos de la toolchain de mobilint; la portabilidad a otros entornos de inferencia no esta garantizada.
- No se documentan terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding.
- No se han publicado datos de latencia, throughput ni consumo energetico.

## Enlaces

- Hugging Face (mobilint): https://huggingface.co/mobilint/edgenext_small_rw_sw_in1k
- Modelo original en timm: https://huggingface.co/timm/edgenext_small_rw.sw_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/edgenext_small_rw_sw_in1k

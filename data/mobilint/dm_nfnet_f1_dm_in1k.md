# mobilint/dm_nfnet_f1_dm_in1k

## Resumen

`dm_nfnet_f1_dm_in1k` es un clasificador de imagenes basado en la arquitectura NFNet (Normalizer-Free Network) de la familia `dm_nfnet_f1`, originalmente publicada en la libreria `timm` (pytorch-image-models) de Hugging Face y entrenada sobre ImageNet-1k. El modelo aqui publicado por `mobilint` no es un checkpoint nuevo en cuanto a entrenamiento, sino una conversion del checkpoint original de `timm` a un formato propietario denominado MXQ (MXQv7) orientado a la aceleracion en hardware de Mobilint (familia Aries, con modos `single`, `multi`, `global4` y `global8`).

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases de ImageNet. Su relevancia practica radica en que permite ejecutar un backbone NFNet de alta precision (top-1 del 84,59 % en el conjunto de validacion de 50.000 imagenes) en el runtime y el hardware de Mobilint, con una retencion de precision del 99,88 % respecto al modelo de referencia tras la compilacion. El repositorio ocupa aproximadamente 0,3 GB y el artefacto principal pesa 299.435.917 bytes.

Al tratarse de un modelo de vision puro, no dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling. La ficha se centra, por tanto, en su uso como clasificador de imagenes y en los detalles de su conversion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NFNet (Normalizer-Free Network), variante `dm_nfnet_f1` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo timm y model card del checkpoint) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), tamano 299.435.917 bytes |
| Tarea (pipeline) | image-classification |
| Dataset de entrenamiento | ImageNet-1k |
| Libreria | mobilint |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `05f66aea7a24c0ee6f5e0533c5b92d4cc8bc7e3a301bf098b60cc7e8044ac121` |

## Arquitectura y entrenamiento

NFNet (Normalizer-Free Network) es una familia de redes convolucionales que elimina las capas de normalizacion por lotes (BatchNorm) y las sustituye por tecnicas de escalado de pesos y ajuste de la tasa de aprendizaje, lo que permite entrenar redes muy profundas sin normalizacion y con mayor estabilidad. La variante `dm_nfnet_f1` corresponde a un modelo de la familia de referencia de DeepMind, con un regimen de escalado de profundidad y anchura que lo situa en el rango de los modelos de mayor precision de la familia NFNet. El checkpoint original fue entrenado sobre ImageNet-1k con el pipeline de `timm` (augmentacion estandar de la libreria).

La publicacion de `mobilint` no contiene informacion sobre el numero exacto de parametros, el numero de tokens de entrenamiento (no aplica, es vision), ni sobre tecnicas de RLHF/DPO (no aplica). Lo que si documenta es el proceso de compilacion: el checkpoint se convierte a MXQv7 mediante la toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1) y se evalua en los 50.000 ejemplos de validacion de ImageNet, obteniendo un top-1 de 0,84592 y una retencion del 99,88 % respecto al modelo de referencia. El esquema de inferencia compilado es `all`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia en hardware Mobilint (Aries) mediante el runtime `mobilint` y el formato MXQv7.
- Ejecucion en cuatro modos de core: `single`, `multi`, `global4` y `global8`, lo que permite ajustar el paralelismo y el uso de recursos segun el dispositivo.
- Extraccion de caracteristicas (backbone) potencialmente reutilizable para tareas downstream de vision, aunque no se documenta explicitamente en la model card.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Mobilint: el modelo se despliega en el runtime `mobilint` con el artefacto MXQv7 y devuelve la clase ImageNet predicha para cada imagen, aprovechando los modos `single`/`multi`/`global4`/`global8` para adaptar el paralelismo al dispositivo.
- Filtrado y moderacion de contenido visual: como clasificador de 1.000 clases, puede usarse como primera etapa para etiquetar imagenes entrantes y derivar reglas de moderacion o enrutado.
- Etiquetado automatico de catalogos de producto: el modelo asigna una clase ImageNet a cada imagen, lo que sirve como etiqueta debil para organizar inventarios o entrenar clasificadores especificos.
- Backbone para transfer learning: al ser un NFNet de alta precision (84,59 % top-1 en ImageNet), puede congelarse o afinarse como extractor de caracteristicas en tareas de vision mas especificas.
- Validacion de pipelines de compilacion: el artefacto incluye metadatos de release check (release 1.5.1, run `20261205T111608Z-3ac4318f`) y SHA-256, por lo que es util como caso de prueba reproducible para verificar la toolchain de Mobilint.
- Benchmarking de hardware: la retencion del 99,88 % y el top-1 de 0,84592 sobre 50.000 muestras permiten comparar el rendimiento del dispositivo frente al checkpoint de referencia de `timm`.
- Deteccion de imagenes fuera de dominio: al conocer la distribucion de clases ImageNet, puede usarse para marcar imagenes cuya prediccion tiene baja confianza y desviarlas a revision humana.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet (validacion, 50.000 muestras) | top-1 accuracy | 0,84592 | `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000` |
| Retencion respecto al modelo de referencia | top-1 accuracy | 99,884 % | calculado por el release check 1.5.1 |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 299.435.917 bytes (aproximadamente 0,3 GB), lo que da una cota inferior del espacio necesario en memoria, pero no se detalla el consumo real en el dispositivo.
- GPU recomendadas: no disponible. El modelo esta orientado al hardware Aries de Mobilint (tag `aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecucion en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: runtime `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dm_nfnet_f1_dm_in1k` (este) | no disponible | no aplica | top-1 0,84592 en ImageNet val (50.000) | Apache-2.0 | Hugging Face (mobilint), formato MXQv7 |
| `timm/dm_nfnet_f1.dm_in1k` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm), checkpoint original |
| Otras variantes NFNet de `timm` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint original de `timm` del que deriva este artefacto; no se dispone de datos de otros clasificadores ImageNet en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Es un clasificador de imagenes de 1.000 clases ImageNet; no genera texto ni responde a instrucciones. Cualquier uso fuera de clasificacion requiere adaptacion (transfer learning o extraccion de caracteristicas).
- El artefacto esta en formato MXQv7 y depende del runtime `mobilint`; no es directamente cargable con PyTorch, ONNX Runtime estandar ni otras toolchains sin conversion.
- No se documentan sesgos especificos del modelo, pero al estar entrenado sobre ImageNet-1k hereda los sesgos de etiquetado y de distribucion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones erroneas con alta confianza en imagenes fuera de dominio.
- La licencia Apache-2.0 del codigo de `timm` y la declaracion Apache-2.0 de la model card del checkpoint se mantienen; la publicacion de Mobilint no otorga derechos adicionales. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para uso comercial.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre parametros, cuantizacion ni latencia, lo que dificulta su evaluacion sin ejecutar el release check.
- Los datos de evaluacion provienen de un unico run (`20261205T111608Z-3ac4318f`) con una toolchain concreta (`2ce0bc8a4676`); cambios de version de la toolchain podrian alterar la retencion de precision.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dm_nfnet_f1_dm_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dm_nfnet_f1.dm_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dm_nfnet_f1_dm_in1k

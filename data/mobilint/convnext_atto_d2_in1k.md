# mobilint/convnext_atto_d2_in1k

## Resumen

`convnext_atto_d2_in1k` es una variante del clasificador de imagenes ConvNeXt-Attō publicada por mobilint en formato MXQv7 para su toolchain de compilacion y despliegue (modos `single`, `multi`, `global4` y `global8`). El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face y fue entrenado sobre ImageNet-1k con la receta `d2` (distillation v2) del proyecto timm.

El checkpoint se distribuye como artefacto compilado de 5.294.224 bytes (aproximadamente 5,3 MB) con SHA-256 `f8e8ffa1da96231238ffd1d979b1d830a2513c91ffe0eeb883aaa4f4f5857f2d`. La evaluacion de release (release check 1.5.1, run `20261205T111608Z-f97d4a34`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validacion de ImageNet reporta una top-1 accuracy de 0,76856, con una retencion del 99,80 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo generativo ni un LLM, sino un backbone convolucional de vision extremadamente compacto orientado a clasificacion de imagenes en entornos con fuertes restricciones de memoria y latencia, empaquetado especificamente para el runtime de mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (familia Atto, variante d2_in1k de timm) |
| Parametros totales | no disponible (checkpoint compilado de 5.294.224 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; artefacto en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de mobilint); origen timm en PyTorch |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional pura (CNN) disenada modernizando el diseno de ResNet con decisiones inspiradas en transformers: kernels de convolucion grandes (7x7) en profundidad, normalizacion LayerNorm en lugar de BatchNorm, funcion de activacion GELU, menos funciones de activacion por bloque y un esquema de downsample basado en convolucion seguida de LayerNorm. La variante Atto es la de menor escala de la familia ConvNeXt de timm.

El modelo original fue entrenado sobre ImageNet-1k con la receta `d2` de timm (distillation v2), que combina entrenamiento supervisado con destilacion desde un modelo profesor. No se dispone de informacion detallada sobre el numero exacto de tokens/imagenes vistas, composicion del dataset mas alla de ImageNet-1k, ni sobre el uso de tecnicas de aumento o regularizacion especificas. El artefacto publicado por mobilint anade una fase de compilacion con su toolchain (hash `2ce0bc8a4676`) que genera el fichero MXQv7 y soporta cuatro modos de ejecucion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (backbone convolucional reutilizable para tareas downstream).
- Inferencia en modo `single`, `multi`, `global4` y `global8` segun el runtime de mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el checkpoint compilado de 5,3 MB permite ejecutar inferencia de clasificacion ImageNet en hardware con memoria muy limitada, usando los modos `single` o `multi` del runtime de mobilint.
- Filtrado rapido de imagenes en pipelines de datos: como primer filtro para descartar o etiquetar imagenes por clase antes de pasar a modelos mayores, aprovechando su baja huella de memoria.
- Extraccion de embeddings visuales para busqueda por similitud: usar las activaciones del backbone ConvNeXt-Attō como representacion compacta de imagenes en sistemas de recuperacion o clustering.
- Prototipado de clasificadores personalizados: partir del backbone preentrenado en ImageNet-1k y aplicar fine-tuning o entrenamiento de una cabeza lineal para dominios especificos con pocos datos.
- Monitorizacion visual en entornos industriales: clasificacion de imagenes de camaras en tiempo real en dispositivos con recursos restringidos, donde un modelo de 5 MB cabe en memoria y reduce coste energetico.
- Validacion de pipelines de despliegue de mobilint: el artefacto sirve como referencia para verificar la toolchain (release check 1.5.1) y comparar precision entre los modos `single`, `multi`, `global4` y `global8`.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,76856 | ImageNet (val) | 50.000 |
| Retencion top-1 | 99,80 % | ImageNet (val) | 50.000 |

Datos procedentes del release check 1.5.1 (run `20261205T111608Z-f97d4a34`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto compilado ocupa 5.294.224 bytes (aproximadamente 5,3 MB), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponible; el modelo esta orientado al runtime de mobilint y a modos de ejecucion especificos (`single`, `multi`, `global4`, `global8`).
- Compatibilidad con GPU consumer: no disponible; por el tamano del artefacto es plausible su ejecucion en hardware de baja gama, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: runtime de mobilint con formato MXQv7; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext_atto_d2_in1k (mobilint, MXQv7) | no disponible (5,3 MB compilado) | no aplica | 0,76856 | Apache-2.0 | Hugging Face (mobilint) |
| convnext_atto.d2_in1k (timm, original) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes ConvNeXt de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en 1.000 clases de ImageNet-1k; no generaliza a tareas generativas ni de texto.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clases y sesgos de representacion de la fuente original).
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- El artefacto esta compilado en formato MXQv7 para el runtime de mobilint; no es directamente cargable en frameworks estandar como PyTorch o ONNX sin el toolchain correspondiente.
- La licencia Apache-2.0 se declara tanto para el codigo de timm como para la model card del checkpoint; no se registraron terminos especificos del dataset de entrenamiento en el onboarding.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- Para produccion, verificar la precision en el dominio objetivo: la top-1 reportada (0,76856) corresponde a ImageNet y puede degradarse en datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_atto_d2_in1k
- Modelo original en timm: https://huggingface.co/timm/convnext_atto.d2_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_atto_d2_in1k

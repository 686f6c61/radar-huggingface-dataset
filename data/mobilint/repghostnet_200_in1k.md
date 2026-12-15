# mobilint/repghostnet_200_in1k

## Resumen

`repghostnet_200_in1k` es un modelo de clasificacion de imagenes derivado de la arquitectura RepGhostNet, originalmente publicada en la libreria `timm` (pytorch-image-models) de Hugging Face y distribuida aqui por Mobilint en formato compilado MXQv7 para su toolchain de inferencia en hardware ARIES-RB. El modelo esta entrenado sobre ImageNet-1k y resuelve la tarea de clasificacion de imagenes en 1.000 categorias, con una precision top-1 de 0,7855 sobre el conjunto de validacion completo (50.000 muestras).

La relevancia de esta publicacion es fundamentalmente de despliegue: no se trata de un modelo nuevo entrenado por Mobilint, sino de un artefacto de compilacion y verificacion de un checkpoint de `timm` para el runtime de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`. El repositorio ocupa apenas 11,4 MB (11.421.726 bytes), lo que indica un modelo muy compacto orientado a inferencia de bajo coste en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepGhostNet (CNN con bloques RepGhost, derivada de GhostNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; artefacto en formato MXQv7 compilado |
| Idiomas soportados | no disponible (no aplica; etiquetas de ImageNet-1k en ingles) |
| Licencia | MIT (checkpoint); codigo `timm` bajo Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX compilado para toolchain Mobilint); checkpoint original en `timm` |

## Arquitectura y entrenamiento

RepGhostNet es una red neuronal convolucional para vision por computador que sustituye las operaciones de concatenacion de GhostNet por bloques "RepGhost" con reparametrizacion estructural, de modo que durante la inferencia se fusionan ramas redundantes en una sola convolucion. El modelo `repghostnet_200_in1k` corresponde a la variante de 200 (escala de canales) entrenada sobre ImageNet-1k (1.000 clases), segun la model card del checkpoint original de `timm`.

El artefacto publicado por Mobilint no incluye informacion sobre el proceso de entrenamiento (numero de tokens o imagenes, aumentos de datos, optimizador, regimen de RLHF o destilacion): la model card solo declara el dataset de entrenamiento (`imagenet-1k`) y remite al repositorio `pytorch-image-models`. La innovacion tecnica del artefacto es la compilacion a MXQv7 con soporte para los modos `single`, `multi`, `global4` y `global8`, verificado con la release check 1.5.1 (run `20261205T111608Z-3a330c2d`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificacion de imagenes en 1.000 categorias de ImageNet-1k.
- Inferencia sobre imagenes estaticas (no genera texto ni descripciones).
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime Mobilint.
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No dispone de vision generativa, deteccion, segmentacion ni audio.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo (11,4 MB) puede desplegarse en dispositivos con recursos muy limitados para etiquetar imagenes en 1.000 clases con una precision top-1 de 0,7855, adecuado para filtrado previo o triaje.
- Moderacion de contenido por categorias: usar la salida de ImageNet-1k como senal auxiliar para clasificar imagenes subidas por usuarios y derivar a revision humana las categorias sensibles.
- Clasificacion en pipelines de camaras o IoT: al ser un CNN compacto compilado a MXQv7, encaja en flujos de vision en tiempo real sobre hardware ARIES-RB de Mobilint con modos `global4`/`global8` para procesar lotes.
- Etiquetado automatico de datasets: pre-etiquetar grandes volumenes de imagenes con las 1.000 clases de ImageNet para acelerar la curaccion de datos antes de un etiquetado fino.
- Verificacion de calidad de imagen en manufactura: clasificar imagenes de producto o defectos dentro de las categorias disponibles como primera etapa de un sistema de inspeccion.
- Benchmark de runtime: usar el modelo como referencia para medir latencia y throughput del toolchain Mobilint (release check 1.5.1) en los distintos modos de ejecucion.
- Prototipado de clasificadores: punto de partida con pesos preentrenados en ImageNet-1k para fine-tuning en dominios especificos, dado su bajo coste de almacenamiento y licencia MIT.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,7855 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-3a330c2d` |
| Retention top-1 | 99,67 % | ImageNet val | Respecto al checkpoint de referencia |

No se han publicado resultados adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQv7 ocupa 11.421.726 bytes (aproximadamente 10,9 MiB), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponible; el artefacto esta compilado para el runtime Mobilint (tag `aries-rb`), no para GPU generica.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin el toolchain de Mobilint.
- Opciones de despliegue: runtime Mobilint con toolchain release 1.5.1 (modos `single`, `multi`, `global4`, `global8`); el checkpoint original de `timm` puede ejecutarse con PyTorch/timm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repghostnet_200_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,7855 | MIT (checkpoint) | Hugging Face, formato MXQv7 |
| repghostnet_200.in1k (timm, original) | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face `timm/repghostnet_200.in1k` |
| Otras variantes RepGhostNet de `timm` | no disponible | no aplica | no disponible | MIT (checkpoint) | Hugging Face `timm` |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa mas alla del propio artefacto.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos de representacion), no documentado en la model card.
- Riesgo de alucinacion en el sentido de falsos positivos de clasificacion: la salida es una distribucion sobre clases fijas y puede asignar una clase con alta confianza a imagenes fuera de distribucion.
- La licencia del checkpoint es MIT, pero el codigo de `timm` es Apache-2.0; la publicacion de Mobilint no concede derechos adicionales sobre el codigo upstream.
- El formato MXQv7 esta ligado al toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`); versiones distintas del runtime pueden no ser compatibles.
- No se registraron terminos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- No hay informacion sobre calibracion, cuantizacion ni comportamiento en dominios distintos de ImageNet.
- El repositorio no incluye pesos en safetensors ni GGUF para uso directo en frameworks genericos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/repghostnet_200_in1k
- Repositorio del artefacto MXQ: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_200_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/repghostnet_200.in1k/blob/0c520f5e8de77f9bfedc23f2104c344b1d685530/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE

# mobilint/dla46x_c_in1k

## Resumen

`dla46x_c_in1k` es un clasificador de imagenes de la familia DLA (Deep Layer Aggregation) publicado por Mobilint como artefacto compilado para su runtime propietario. El modelo no es original de Mobilint: es una conversion del checkpoint `dla46x_c.in1k` de la libreria `timm` (huggingface/pytorch-image-models), entrenado sobre ImageNet-1k y redistribuido en formato MXQv7 junto con metadatos de verificacion de release.

El artefacto se distribuye como un unico fichero de 3.685.130 bytes (aproximadamente 3,5 MiB) con SHA-256 `203f83bd7bc18eff4949512049e8f45e1bee352704d41ce2497f48801693a22d`, lo que indica un modelo de clasificacion de muy baja huella, adecuado para inferencia en el borde o en aceleradores especificos de Mobilint. La evaluacion declarada en la release check 1.5.1 reporta una precision top-1 de 0,6575 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,65 % respecto al checkpoint de referencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de compilacion y verificacion (release check, toolchain hash, hashes de anotaciones y de lista de muestras) para modelos de vision de tamano reducido, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), variante `dla46x_c` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7) |
| Idiomas soportados | no disponible (tarea de vision, sin interfaz de texto) |
| Licencia | BSD-3-Clause (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (unico fichero de 3.685.130 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DLA (Deep Layer Aggregation) en su configuracion `dla46x_c`, una red convolucional que agrega caracteristicas a traves de conexiones jerarquicas y profundas entre bloques, en lugar de la agregacion puramente secuencial de una ResNet. El checkpoint original proviene de `timm/dla46x_c.in1k`, entrenado sobre ImageNet-1k; la model card no detalla el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste adicionales, por lo que esos datos se consideran no disponibles.

El artefacto publicado por Mobilint no contiene los pesos en formato estandar (safetensors o PyTorch) sino una representacion compilada MXQv7 en la carpeta `aries-rb/`, generada por la release check 1.5.1 con el toolchain de hash `2ce0bc8a4676` y el run `20261205T111608Z-34df56f0`. El esquema de compilacion declara `inference_scheme: all` y soporta los modos de nucleo `single`, `multi`, `global4` y `global8`, lo que sugiere que el runtime puede repartir la inferencia entre distintos numeros de nucleos o particiones del acelerador. La retencion de precision top-1 tras la compilacion es del 99,6514 %, es decir, la cuantizacion y el empaquetado introducen una perdida inferior al 0,35 % relativo.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (protocolo `imagenet/imagenet-top1@1`).
- Inferencia sobre lotes de imagenes a traves del runtime `mobilint` y del formato MXQv7.
- Seleccion de modo de ejecucion entre `single`, `multi`, `global4` y `global8` para ajustar el reparto de computo en el acelerador.
- Sin soporte de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generativa, audio ni modo de pensamiento: es exclusivamente un cabezal de clasificacion.
- Sin capacidades multilingues: no procesa texto.

## Casos de uso

- Clasificacion de imagenes en el borde: el artefacto ocupa 3,5 MiB, por lo que cabe en memoria de dispositivos con recursos muy limitados y permite etiquetar imagenes localmente sin conexion con el runtime de Mobilint.
- Filtrado previo en pipelines de datos: usar el modelo como primera etapa para descartar o etiquetar imagenes antes de pasarlas a un modelo mayor, aprovechando su bajo coste computacional.
- Verificacion de integridad de despliegues: el hash SHA-256 y los hashes de anotaciones y de lista de muestras permiten comprobar que el artefacto desplegado coincide exactamente con el evaluado en la release check 1.5.1.
- Benchmark de referencia para el runtime: al estar evaluado sobre las 50.000 imagenes de validacion de ImageNet con un protocolo documentado, sirve para medir regresiones del runtime o del toolchain de compilacion.
- Pruebas de seleccion de modo de ejecucion: comparar `single`, `multi`, `global4` y `global8` sobre el mismo artefacto para caracterizar latencia y throughput en un acelerador concreto.
- Docencia y prototipado de vision por computador: modelo pequeno y con licencia permisiva (BSD-3-Clause) para experimentos de clasificacion sin requisitos de infraestructura.
- Auditoria de licencias en cadenas de suministro de modelos: la model card documenta explicitamente la discrepancia entre la licencia del codigo de timm (Apache-2.0) y la del checkpoint (BSD-3-Clause), lo que facilita revisiones de cumplimiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,6575 | ImageNet (validacion) | 50.000 |
| Retencion top-1 tras compilacion | 99,6514 % | ImageNet (validacion) | 50.000 |

Datos de la release check 1.5.1, run `20261205T111608Z-34df56f0`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 3.685.130 bytes (aproximadamente 3,5 MiB), por lo que el requisito de memoria es del orden de megabytes, no de gigabytes.
- GPU recomendadas: no disponible. El artefacto esta compilado para el runtime `mobilint` y la carpeta `aries-rb`, orientado a aceleradores de Mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; al no publicarse pesos en formatos estandar (safetensors, GGUF, ONNX ejecutable), no se puede confirmar su ejecucion en GPUs de consumo con herramientas habituales.
- Opciones de despliegue: runtime `mobilint` con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/dla46x_c_in1k` | no disponible | no aplica | 0,6575 (release check) | BSD-3-Clause | Hugging Face (formato MXQv7) |
| `timm/dla46x_c.in1k` | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause | Hugging Face (checkpoint original) |
| Otras variantes DLA de timm (`dla60`, `dla102`, `dla169`) | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause / Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y origen del artefacto.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagen en 1.000 clases de ImageNet; no admite prompts, texto ni tareas generativas.
- Precision top-1 de 0,6575: adecuada para filtrado o prototipado, insuficiente para aplicaciones que exijan alta exactitud sobre clases finas.
- El artefacto esta en formato MXQv7 y depende del runtime `mobilint`; no es portable a ecosistemas estandar sin reconversion desde el checkpoint original de timm.
- Discrepancia de licencias documentada: el codigo de timm es Apache-2.0 y el checkpoint declara BSD-3-Clause; conviene revisar cual aplica a cada uso antes de redistribuir.
- No se registraron terminos de dataset en el onboarding; el entrenamiento se declara sobre ImageNet-1k, cuyos terminos de uso deben verificarse por separado.
- Riesgo de sesgo heredado de ImageNet-1k (desequilibrio de clases, sesgos culturales y de representacion), no cuantificado en la informacion disponible.
- Sin datos de latencia, throughput ni consumo energetico, no es posible garantizar objetivos de rendimiento en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni soporte documentado mas alla de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/dla46x_c_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla46x_c.in1k/blob/64e9f19841a976f2bae5481fdb05cf1662259c9c/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla46x_c_in1k

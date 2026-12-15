# mobilint/cs3darknet_focus_l_c2ns_in1k

## Resumen

`mobilint/cs3darknet_focus_l_c2ns_in1k` es un modelo de clasificacion de imagenes derivado del backbone CSP-DarkNet con modulo Focus, originalmente publicado en la libreria `timm` (PyTorch Image Models) de Hugging Face y reempaquetado por Mobilint para su despliegue en su plataforma `aries-rb` con el formato de compilacion propietario MXQv7. El checkpoint upstream corresponde a la variante `cs3darknet_focus_l.c2ns_in1k`, entrenada sobre ImageNet-1k (1000 clases) y con una precision top-1 reportada de 0,8058 sobre las 50.000 imagenes de validacion.

El modelo no es un modelo generativo ni un LLM: es un clasificador de imagenes convolucional pensado para inferencia de baja latencia en hardware acelerador de Mobilint (familia `aries-rb`). Su relevancia practica radica en que Mobilint publica el artefacto ya compilado (MXQv7, 22.148.814 bytes) junto con verificaciones reproducibles de precision y hashes SHA-256, lo que permite integrarlo directamente en pipelines de vision por computador sobre ese hardware sin necesidad de recompilar desde los pesos originales de `timm`.

La ficha se centra en el artefacto tal como se distribuye en Hugging Face: un unico archivo MXQ compilado, sin pesos en safetensors ni GGUF, con soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y licencia Apache-2.0 heredada del codigo de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo CSP-DarkNet con modulo Focus (familia CSPNet), variante `l` (large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no aplica (entrada de imagen, salida de 1000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 (codigo `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (artefacto compilado para `aries-rb`); no se distribuyen safetensors, GGUF ni ONNX en este repositorio, aunque la etiqueta `onnx` aparece en los tags |

Datos adicionales del artefacto: SHA-256 `dd2ff65351a409d015c327bb2996155b7a383efae902b72200bb7ff07705530f`, tamano 22.148.814 bytes, release check 1.5.1 (run `20261205T111608Z-af13739d`, toolchain `2ce0bc8a4676`), modos soportados `single`, `multi`, `global4` y `global8`, y retencion de precision top-1 del 99,6143 % respecto al modelo de referencia.

## Arquitectura y entrenamiento

La arquitectura subyacente es `cs3darknet_focus_l`, una red neuronal convolucional de la familia CSPNet (Cross Stage Partial Network) implementada en `timm`. El bloque `Focus` realiza un remuestreo por slicing espacial que reduce la resolucion a la mitad y cuadruplica los canales en la primera capa, lo que reduce el coste computacional de las primeras etapas frente a una convolucion estandar. La variante `l` (large) escala la profundidad y el ancho de los bloques CSP-DarkNet respecto a las variantes `s` y `m`. El sufijo `c2ns` hace referencia a la configuracion de etapas de la red en `timm` y `in1k` indica que el checkpoint se entreno sobre ImageNet-1k.

El entrenamiento se realizo sobre ImageNet-1k (1000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento y 50.000 de validacion), segun indica la model card. No se documentan en la informacion disponible el numero exacto de tokens equivalentes, la composicion detallada del dataset, ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste fino posteriores. Tampoco se documenta el uso de RLHF/DPO, algo que no aplica a un clasificador de imagenes. La innovacion principal del artefacto distribuido por Mobilint no esta en la arquitectura sino en el pipeline de compilacion: el checkpoint de `timm` se compila a MXQv7 para el acelerador `aries-rb` y se valida con un protocolo reproducible (`imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`) con hashes de anotaciones y de lista de muestras.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con una precision top-1 de 0,8058 sobre el conjunto de validacion completo (50.000 muestras).
- Inferencia compilada para el acelerador `aries-rb` de Mobilint en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`, que permiten ajustar el esquema de ejecucion segun el despliegue.
- Extraccion de caracteristicas visuales mediante el backbone CSP-DarkNet, reutilizable como base para tareas downstream (deteccion, segmentacion, retrieval) si se dispone de acceso a las capas intermedias en el runtime de Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, function calling, agentes, modo thinking, vision multimodal ni audio: es un clasificador de imagenes puro.
- No tiene capacidades multilingues en el sentido de modelos de lenguaje; las etiquetas de salida son las 1000 clases de ImageNet-1k, habitualmente en ingles.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Mobilint `aries-rb`: el artefacto MXQv7 se carga directamente en el runtime de Mobilint y ejecuta inferencia de clasificacion top-1/top-5 sobre imagenes de entrada, sin necesidad de recompilar desde `timm`. Es adecuado porque el artefacto ya ha sido validado con un protocolo reproducible y con hashes verificables.
- Filtrado y triaje automatico de imagenes en pipelines de ingestion: el modelo puede etiquetar lotes de imagenes con una de las 1000 clases de ImageNet-1k para enrutar contenido (por ejemplo, separar categorias de producto, escenas o especies) antes de etapas mas costosas. Su precision top-1 del 80,58 % es suficiente para triaje con revision humana posterior.
- Moderacion de contenido basada en categorias visuales: combinado con una lista de clases sensibles de ImageNet-1k, el modelo puede marcar imagenes candidatas para revision. Es adecuado por su baja latencia en hardware dedicado, aunque requiere umbrales de confianza calibrados.
- Clasificacion en el borde (edge) con acelerador dedicado: al estar compilado para `aries-rb` y ocupar unos 22 MB, el artefacto cabe en dispositivos con memoria limitada y permite clasificacion local sin enviar imagenes a la nube.
- Benchmarking y validacion de toolchains de compilacion: el repositorio incluye el release check con toolchain hash y retencion de precision (99,61 % top-1), lo que lo convierte en una referencia util para comparar versiones del compilador de Mobilint o para verificar regresiones de cuantizacion.
- Base para fine-tuning o destilacion en tareas de vision especificas: si se accede al checkpoint original de `timm` (`cs3darknet_focus_l.c2ns_in1k`), el backbone CSP-DarkNet puede reentrenarse con una cabeza nueva para dominios concretos (defectos industriales, clasificacion medica, etc.). El artefacto MXQv7 en si no esta pensado para reentrenamiento.
- Extraccion de embeddings visuales para busqueda por similitud: usando las activaciones del backbone (si el runtime de Mobilint las expone), el modelo puede alimentar un indice vectorial para recuperacion de imagenes. Es adecuado por su coste computacional moderado frente a backbones tipo ViT.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,8058 | Release check 1.5.1, run `20261205T111608Z-af13739d`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val, 50.000 muestras) | Retencion top-1 | 99,6143 % | Respecto al modelo de referencia antes de la compilacion |
| ImageNet-1k (val, 50.000 muestras) | Top-5 accuracy | no disponible | No reportado en la informacion proporcionada |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, throughput, latencia o precision en otros datasets). Los unicos datos numericos son los del release check de Mobilint sobre ImageNet-1k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQv7 ocupa 22.148.814 bytes (aproximadamente 21,1 MiB), por lo que el peso en memoria es muy reducido; el consumo real depende del runtime de Mobilint y del modo de ejecucion (`single`, `multi`, `global4`, `global8`).
- GPU recomendadas: el artefacto esta compilado especificamente para el acelerador `aries-rb` de Mobilint. No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con otras plataformas en la informacion proporcionada.
- Cabe en GPU consumer: no disponible. Al ser un artefacto propietario MXQv7, no se puede ejecutar directamente en GPU consumer sin el runtime de Mobilint; para GPUs convencionales habria que usar el checkpoint original de `timm` en PyTorch.
- Opciones de despliegue: runtime de Mobilint para `aries-rb` con soporte de MXQv7. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes). Para despliegue en PyTorch/ONNX habria que partir del checkpoint upstream `timm/cs3darknet_focus_l.c2ns_in1k`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/cs3darknet_focus_l_c2ns_in1k` | no disponible | Imagen (clasificacion ImageNet-1k) | Top-1 0,8058 en ImageNet-1k val | Apache-2.0 | Hugging Face, formato MXQv7 para `aries-rb` |
| `timm/cs3darknet_focus_l.c2ns_in1k` (upstream) | no disponible | Imagen (clasificacion ImageNet-1k) | No reportado en la informacion disponible (el artefacto Mobilint reporta retencion del 99,61 % respecto a este) | Apache-2.0 | Hugging Face, pesos PyTorch (`timm`) |
| Otras variantes CSP-DarkNet de `timm` (`cs3darknet_focus_s`, `cs3darknet_focus_m`) | no disponible | Imagen (clasificacion ImageNet-1k) | No reportado en la informacion disponible | Apache-2.0 | Hugging Face, pesos PyTorch (`timm`) |

No se dispone en la informacion proporcionada de datos de benchmarks de los modelos comparables, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad. No se han incluido alternativas de otras familias (ResNet, EfficientNet, ViT) porque no hay datos en la informacion proporcionada para compararlas numericamente.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de ese dataset en cuanto a representacion de categorias, sesgos geograficos y culturales en las imagenes, y posibles correlaciones espurias entre fondo y clase. No se documenta ningun analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de clasificaciones erroneas con alta confianza; el modelo siempre asigna una de las 1000 clases, incluso ante imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica contexto secuencial; las etiquetas de salida son las 1000 clases de ImageNet-1k, por lo que el modelo no reconoce categorias fuera de ese conjunto. No se documenta soporte para otras taxonomias ni para etiquetas en castellano.
- Restricciones de licencia para uso comercial: la licencia declarada es Apache-2.0, que permite uso comercial con atribucion y sin garantias. Sin embargo, la model card advierte de que los terminos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding, por lo que el uso comercial de un modelo entrenado sobre ImageNet-1k puede estar sujeto a condiciones adicionales del dataset que deben verificarse antes de desplegarlo en produccion.
- El artefacto es especifico de hardware: el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8` estan ligados al acelerador `aries-rb` y al runtime de Mobilint. No es portable a GPU convencional sin recompilar desde el checkpoint original de `timm`.
- No se distribuyen pesos en safetensors, GGUF ni ONNX en este repositorio, pese a la etiqueta `onnx`; quien necesite esos formatos debe acudir al repositorio upstream de `timm`.
- La fecha de creacion y actualizacion del repositorio (2026-12-15) y el release check (2026-12-05) son posteriores a la fecha de redaccion habitual de fichas; conviene verificar la vigencia de los hashes y del toolchain antes de citarlos.
- El modelo no es un LLM: no debe utilizarse para tareas de generacion, razonamiento, codigo, agentes ni tool calling.

## Enlaces

- Hugging Face (artefacto Mobilint): https://huggingface.co/mobilint/cs3darknet_focus_l_c2ns_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/cs3darknet_focus_l.c2ns_in1k/blob/716c262f64db0f46a238cf8745782b85238f7654/README.md
- Repositorio `pytorch-image-models` (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3darknet_focus_l_c2ns_in1k

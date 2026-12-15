# mobilint/nest_base_jx_goog_in1k

## Resumen

`mobilint/nest_base_jx_goog_in1k` es un checkpoint de clasificacion de imagenes publicado por Mobilint, derivado del modelo `nest_base_jx.goog_in1k` de la familia NEST (Nested Hierarchical Transformer) disponible en la libreria `timm` de Hugging Face. El modelo original fue entrenado sobre ImageNet-1k y aqui se redistribuye en un formato propietario de Mobilint denominado MXQv7, pensado para su despliegue en el runtime `aries-rb` de la compania, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`.

La relevancia practica de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo multimodal generativo, sino de un clasificador de imagenes de proposito general empaquetado para un runtime de inferencia especifico. El checkpoint ocupa aproximadamente 98,3 MB (98293423 bytes) y declara una precision top-1 de 0,83594 sobre las 50000 muestras de validacion de ImageNet, medida con la release check 1.5.1 de la herramienta de Mobilint.

La licencia declarada es Apache-2.0, heredada del checkpoint de `timm`, y el codigo fuente de `timm` tambien es Apache-2.0. No se dispone de informacion sobre parametros, contexto, idiomas ni cuantizaciones en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEST (Nested Hierarchical Transformer), segun el identificador `nest_base_jx` heredado de `timm` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el checkpoint original de `timm` esta en formato PyTorch |

## Arquitectura y entrenamiento

El modelo procede de la familia NEST de `timm`, una arquitectura de transformer jerarquico con atencion anidada disenada para vision por computador. El sufijo `base` indica un tamano base dentro de la familia, y `goog_in1k` hace referencia al esquema de inicializacion o preentrenamiento y al conjunto de datos ImageNet-1k. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de los embeddings, numero de cabezas de atencion ni el volumen total de tokens de entrenamiento.

El entrenamiento se realizo sobre ImageNet-1k, segun la model card. No se documenta si hubo fases adicionales de ajuste fino, destilacion, aumento de datos o tecnicas de regularizacion especificas. La innovacion principal de esta publicacion no reside en el entrenamiento sino en el empaquetado: Mobilint convierte el checkpoint a su formato MXQv7 y lo valida con su toolchain (hash `2ce0bc8a4676`) y su release check 1.5.1, verificando que la precision top-1 se mantiene respecto al modelo original (el campo `retention_percent` indica 100,074 % para top-1, es decir, sin perdida apreciable).

## Capacidades

- Clasificacion de imagenes en 1000 categorias de ImageNet-1k.
- Inferencia en cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8`, que presumiblemente corresponden a distintas estrategias de paralelizacion o batching en el runtime `aries-rb`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.
- El artefacto esta pensado para ejecutarse exclusivamente en el ecosistema de Mobilint (`aries-rb`); no se documenta compatibilidad con otros runtimes.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de Mobilint: el modelo se carga en el runtime `aries-rb` y se usa para etiquetar imagenes en 1000 clases de ImageNet, aprovechando los modos `multi`, `global4` y `global8` para procesar lotes en paralelo.
- Filtrado y moderacion de contenido visual: como clasificador generico de 1000 categorias, puede emplearse como primera etapa para descartar o enrutar imagenes antes de un modelo mas costoso.
- Etiquetado automatico de datasets: el modelo puede preetiquetar imagenes con clases de ImageNet para acelerar la anotacion manual en proyectos de vision.
- Control de calidad en linea de produccion industrial: clasificacion de piezas o productos en categorias predefinidas cuando estas coinciden con las clases de ImageNet.
- Benchmarking de hardware de inferencia: al ser un checkpoint con precision top-1 documentada (0,83594) y un SHA-256 verificado, sirve para medir throughput y latencia en placas o aceleradores de Mobilint.
- Validacion de pipelines de compilacion: el campo `compile.inference_scheme: all` y los modos soportados permiten usar el modelo como caso de prueba para verificar que el toolchain de Mobilint compila y ejecuta correctamente.
- Investigacion en vision por computador: como referencia de la familia NEST en formato MXQv7 para comparar precision frente al checkpoint original de `timm`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,83594 | 50000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-f3137a0c` |
| ImageNet-1k | Retencion top-1 | 100,074 % | 50000 muestras | Respecto al checkpoint original |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 98293423 bytes (aproximadamente 93,7 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible; el modelo esta orientado al runtime `aries-rb` de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/nest_base_jx_goog_in1k` | no disponible | no aplica | Top-1 0,83594 en ImageNet-1k | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/nest_base_jx.goog_in1k` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, formato PyTorch |
| Otras variantes NEST de `timm` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otras familias (por ejemplo, ResNet, ViT o ConvNeXt) en terminos de precision, parametros o latencia, ya que la informacion proporcionada no incluye esos resultados.

## Limitaciones y advertencias

- Modelo de clasificacion de imagenes: no genera texto ni responde a instrucciones; cualquier uso como modelo conversacional es invalido.
- Restringido a 1000 clases de ImageNet-1k; no clasifica categorias fuera de ese vocabulario.
- Dependencia del runtime `aries-rb` de Mobilint: el formato MXQv7 no es estandar y no se documenta compatibilidad con PyTorch, ONNX Runtime u otros motores, lo que limita su portabilidad.
- La etiqueta `onnx` aparece en los tags, pero el artefacto distribuido es MXQv7; no queda claro si se ofrece un ONNX equivalente.
- Riesgo de sesgo heredado de ImageNet-1k: el conjunto de entrenamiento tiene sesgos conocidos de representacion de clases y contextos.
- Riesgo de alucinacion en clasificacion: el modelo siempre asigna una de las 1000 clases, incluso ante imagenes fuera de distribucion, sin mecanismo documentado de rechazo.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del dataset ImageNet-1k, ya que la model card indica que no se registro un hallazgo sobre los terminos del dataset en el onboarding.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.
- No se documentan parametros, arquitectura detallada ni requisitos de hardware, lo que dificulta la planificacion de despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/nest_base_jx_goog_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/nest_base_jx.goog_in1k/tree/fdcbf563911c516b1392e63eece1aa6af72f2263
- Model card original de `timm`: https://huggingface.co/timm/nest_base_jx.goog_in1k/blob/fdcbf563911c516b1392e63eece1aa6af72f2263/README.md
- Repositorio `pytorch-image-models` (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/nest_base_jx_goog_in1k

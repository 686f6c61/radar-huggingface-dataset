# mobilint/resnetaa50_a1h_in1k

## Resumen

`resnetaa50_a1h_in1k` es un modelo de clasificacion de imagenes derivado de la arquitectura ResNet-Aa50 (ResNet con atencion anti-aliasing) originalmente publicada en la libreria `timm` (PyTorch Image Models). El repositorio, alojado por `mobilint`, redistribuye el checkpoint en formato ONNX y en el formato propietario MXQv7 para su despliegue sobre el runtime Aries-RB de Mobilint.

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases (ImageNet-1k) y esta pensado para ejecucion en hardware de inferencia de Mobilint, no como modelo generativo. Su relevancia radica en que ofrece un checkpoint CNN compacto (26.736.178 bytes, aproximadamente 26 MB) con una precision top-1 verificada de 0,8123 sobre las 50.000 imagenes de validacion de ImageNet, junto con metadatos de trazabilidad (hashes SHA-256, run de evaluacion y toolchain) que facilitan la reproducibilidad en pipelines de despliegue.

No es un modelo de lenguaje: no tiene parametros activos tipo MoE, ni ventana de contexto, ni capacidad multilingue. Las filas correspondientes de la tabla tecnica se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-Aa50 (ResNet con atencion anti-aliasing), familia `resnet` segun metadatos del autor |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en MXQv7 y ONNX; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 (checkpoint); codigo upstream timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX; tamano de 26.736.178 bytes |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1.000 clases) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `d8e2b1f3e33cb7a866cdabeca8e2047b94973470b05a85cc4702ccede8856273` |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-Aa50, una variante de ResNet-50 que incorpora capas de anti-aliasing (operaciones de downsampling con filtrado de paso bajo) para mejorar la robustez frente a cambios de escala y traslacion. El modelo procede del repositorio `huggingface/pytorch-image-models` (timm), commit `aabcfa4d7b6e2e3f07409bc23e342dd635c5acb8`, y fue entrenado sobre ImageNet-1k segun la model card upstream.

El repositorio de `mobilint` no reentrena el modelo: lo empaqueta y valida. El proceso de release check (version 1.5.1, run `20261205T111608Z-a26e7d22`, toolchain `2ce0bc8a4676`) compila el modelo con esquema de inferencia `all` y evalua sobre las 50.000 muestras de validacion de ImageNet. El resultado es una precision top-1 de 0,8123, con una retencion del 99,51 % respecto al modelo de referencia. La evaluacion registra hashes de anotaciones (`f80f13d5...`) y de la lista de muestras (`3d4b3ee1...`) para garantizar la identidad del conjunto de evaluacion.

No se documentan en la informacion disponible detalles sobre el numero de tokens, composicion del dataset mas alla de ImageNet-1k, ni tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision clasico).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k con precision top-1 de 0,8123 sobre el conjunto de validacion completo.
- Inferencia en cuatro modos de ejecucion del runtime Aries-RB: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o agrupacion de lotes.
- Empaquetado en formato MXQv7 para despliegue nativo en hardware Mobilint, y en ONNX para interoperabilidad con runtimes estandar.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de pensamiento. Es exclusivamente un clasificador de imagenes.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Mobilint: el modelo se carga en formato MXQv7 y se ejecuta con el runtime Aries-RB en modo `single` o `multi` para servir peticiones de clasificacion top-1/top-k con baja latencia.
- Filtrado y moderacion de contenido visual: al clasificar en las 1.000 categorias de ImageNet, puede actuar como primera etapa de un pipeline de moderacion que descarte o etiquete imagenes antes de un modelo mas costoso.
- Etiquetado automatico de datasets: util para pre-anotar grandes colecciones de imagenes con categorias ImageNet y reducir el trabajo manual en tareas de curacion de datos.
- Control de calidad en lineas de fabricacion: la arquitectura CNN compacta (26 MB) permite desplegar inspeccion visual en dispositivos edge con recursos limitados, clasificando defectos o categorias de producto.
- Benchmark de referencia en pipelines de compilacion: el modelo sirve como caso de prueba reproducible (con SHA-256 y run de evaluacion documentados) para validar toolchains de compilacion y cuantizacion en el ecosistema Mobilint.
- Clasificacion en el borde (edge) para aplicaciones de bajo consumo: el tamano reducido del checkpoint y la disponibilidad de modos `global4`/`global8` facilitan el despliegue en aceleradores con memoria limitada.
- Sistema de recuperacion de imagenes por categoria: combinado con un indice vectorial, las etiquetas top-k del modelo permiten organizar y buscar imagenes por clase sin necesidad de un modelo de lenguaje.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8123 | 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-a26e7d22` |
| ImageNet-1k | Retencion top-1 | 99,51 % | 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint MXQv7 ocupa 26.736.178 bytes (aproximadamente 26 MB), por lo que la huella de memoria del modelo es reducida; la memoria total dependera del runtime Aries-RB y del tamano de lote.
- GPU recomendadas: no disponible. El modelo esta orientado al runtime Aries-RB de Mobilint; no se especifican GPU compatibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. Al distribuirse en MXQv7 (formato propietario) y ONNX, la ejecucion en GPU consumer dependeria de un runtime ONNX compatible, no documentado aqui.
- Opciones de despliegue: runtime Aries-RB de Mobilint (modos `single`, `multi`, `global4`, `global8`); ONNX como formato alternativo para runtimes estandar. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador CNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/resnetaa50_a1h_in1k` | no disponible (checkpoint de 26,7 MB) | no aplica | Top-1 0,8123 en ImageNet-1k | Apache-2.0 | Hugging Face (repo mobilint) |
| `timm/resnetaa50.a1h_in1k` | no disponible en la informacion | no aplica | No disponible en la informacion | Apache-2.0 | Hugging Face (repo timm) |
| Otras variantes ResNet-50 de timm | no disponible en la informacion | no aplica | No disponible en la informacion | Apache-2.0 (codigo timm) | Hugging Face |

La comparativa se limita al modelo upstream de timm, del que este repositorio es una redistribucion empaquetada para Mobilint. No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no razona, no soporta tool calling ni agentes. No debe evaluarse con criterios de modelos de lenguaje.
- Sesgos conocidos: no documentados en la informacion disponible. Al entrenarse sobre ImageNet-1k, hereda los sesgos de dicha taxonomia y de su distribucion de clases.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos/negativos) en clases ambiguas o fuera de dominio; la precision top-1 es 0,8123, lo que implica un 18,77 % de error top-1.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia. La model card advierte que la publicacion no otorga derechos adicionales y que la licencia upstream de timm sigue siendo aplicable. No se registro un hallazgo sobre los terminos del dataset ImageNet-1k en el onboarding.
- Formato propietario MXQv7: la ejecucion nativa requiere el runtime Aries-RB de Mobilint; fuera de ese ecosistema habria que usar la variante ONNX, cuya disponibilidad y compatibilidad no se detallan.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; se trata de una publicacion reciente sin validacion comunitaria documentada.
- Los modos `global4` y `global8` implican esquemas de ejecucion especificos cuyo comportamiento y requisitos de hardware no se describen en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetaa50_a1h_in1k
- Modelo upstream (timm): https://huggingface.co/timm/resnetaa50.a1h_in1k/blob/aabcfa4d7b6e2e3f07409bc23e342dd635c5acb8/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetaa50_a1h_in1k

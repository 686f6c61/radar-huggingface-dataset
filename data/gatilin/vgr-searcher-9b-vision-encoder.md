# gatilin/vgr-searcher-9b-vision-encoder

## Resumen

`gatilin/vgr-searcher-9b-vision-encoder` es un export independiente del componente visual del modelo `meituan-longcat/VGR-Searcher-9B` de Meituan LongCat, publicado por el usuario gatilin. No es un modelo completo: contiene unicamente los tensores del encoder de vision (patch embedder, bloques transformer y merger visual), sin el modelo de lenguaje, el sistema de recuperacion ni el pipeline de busqueda visual. El pipeline declarado en el Hub es `image-feature-extraction`.

El export incluye los 333 tensores `model.visual.*` del checkpoint original, con nombres y valores preservados, y suma 456.010.480 parametros en un repositorio de 0,9 GB en formato safetensors. Su interes practico es acotado: sirve para inspeccionar o reutilizar el encoder visual de forma aislada, pero el propio autor advierte de que los 333 tensores son byte a byte identicos a los de `Qwen/Qwen3.5-9B` en las revisiones comparadas, por lo que no debe contarse como un encoder visual independiente en analisis de diversidad de pesos.

La relevancia es, por tanto, documental y de trazabilidad: permite verificar procedencia, offsets y hashes de los tensores extraidos, y facilita cargar el submodelo en `Qwen3_5VisionModel` de Transformers sin descargar el checkpoint completo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision tipo transformer (patch embedder, bloques transformer y merger visual); clase de carga `Qwen3_5VisionModel` de Transformers |
| Parametros totales | 456.010.480 (solo componente visual; el modelo base completo es de 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente de vision, no gestiona contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde al encoder visual del modelo base `meituan-longcat/VGR-Searcher-9B`, extraido en la revision `336521cc81e0e85787dd65f446e28557a90f35d6`. Incluye los 333 tensores bajo el prefijo `model.visual.*`: el patch embedder, los bloques transformer y el merger visual que proyecta las caracteristicas hacia el espacio del modelo de lenguaje. Todos los tensores cargan de forma estricta en `Qwen3_5VisionModel` de Transformers.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO) especificas de este componente. El autor documenta que, en las revisiones comparadas, los 333 tensores visuales son byte a byte identicos a los de `Qwen/Qwen3.5-9B`, `WeMM-Video-9B` y `microsoft/Sico-GUI-9B`, lo que sugiere que el encoder visual procede de una base compartida y no de un entrenamiento visual propio del modelo VGR-Searcher.

La validacion realizada por el autor consiste en una prueba de humo en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 x 64, usando los ajustes de patch, normalizacion y merge del modelo fuente; las salidas fueron finitas. Esta prueba no evalua el tamano de imagen por defecto, video, el modelo de lenguaje, la recuperacion ni la calidad extremo a extremo.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes, mediante el patch embedder, los bloques transformer y el merger visual.
- Carga estricta en `Qwen3_5VisionModel` de Transformers, lo que permite integrarlo en pipelines que ya usen esa clase.
- No incluye generacion de texto, razonamiento, codigo ni matematicas: el modelo de lenguaje no forma parte del export.
- No incluye tool calling ni function calling.
- No incluye soporte de agentes ni razonamiento multi-paso.
- No incluye capacidades multilingues propias del componente visual.
- No incluye modo de pensamiento (etiquetas think), vision de video ni audio en este export.
- No puede realizar recuperacion ni responder preguntas por si solo, segun indica el propio autor.

## Casos de uso

- Inspeccion y auditoria de pesos: cargar los 333 tensores en `Qwen3_5VisionModel` para verificar hashes, offsets y procedencia recogidos en `extraction.json` y `tensor_mapping.json`, util en revisiones de cadena de suministro de modelos.
- Analisis de diversidad de pesos: usar el export como referencia para confirmar que los tensores visuales de VGR-Searcher-9B, Qwen3.5-9B, WeMM-Video-9B y Sico-GUI-9B son identicos, evitando contarlos como encoders independientes.
- Prototipado de pipelines de vision aislados: extraer caracteristicas de imagenes con el encoder y el merger sin cargar el checkpoint completo de 9B, reduciendo el consumo de memoria en pruebas de laboratorio.
- Investigacion de arquitecturas multimodales: estudiar la configuracion de patch, normalizacion y merge del encoder visual de la familia Qwen3.5 usando `preprocessor_config.json` y `source_config.json`.
- Integracion en sistemas de recuperacion visual: reutilizar el encoder como extractor de features dentro de un pipeline de busqueda por similitud, siempre que se aporte por separado el sistema de recuperacion y el modelo de lenguaje.
- Validacion de exportaciones: comparar los tensores extraidos con el checkpoint original para detectar corrupcion o diferencias de versionado antes de desplegar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es una prueba de humo en CPU con FP32 sobre una imagen de COCO128 a 64 x 64, con salidas finitas, que no mide calidad ni rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 456 M de parametros, en FP32 serian aproximadamente 1,8 GB de pesos, y en FP16/BF16 alrededor de 0,9 GB, sin contar activaciones ni el resto del pipeline.
- GPU recomendadas: no disponible; al ser un componente de vision de 456 M de parametros, cualquier GPU consumer moderna deberia poder cargarlo, aunque no hay datos oficiales de latencia.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del componente; no se especifican modelos concretos.
- Opciones de despliegue: carga mediante `component.load_visual('.')` y la clase `Qwen3_5VisionModel` de Transformers; no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/vgr-searcher-9b-vision-encoder | 456 M (solo vision) | no disponible | sin benchmarks; prueba de humo CPU FP32 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B (modelo completo) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| meituan-longcat/VGR-Searcher-9B | 9B (modelo completo) | no disponible | no disponible en esta ficha | Apache-2.0 (segun el export) | Hugging Face |
| microsoft/Sico-GUI-9B | 9B (modelo completo) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

Nota: el autor documenta que los 333 tensores visuales de los cuatro modelos son byte a byte identicos en las revisiones comparadas, por lo que la comparativa se centra en el alcance del export (solo vision frente a modelo completo) y no en diferencias de pesos visuales.

## Limitaciones y advertencias

- No es un modelo completo: carece de modelo de lenguaje, sistema de recuperacion y pipeline de busqueda visual; no puede responder preguntas ni recuperar informacion por si solo.
- No es un lanzamiento oficial de Meituan: es un export independiente del usuario gatilin.
- Los tensores visuales son identicos a los de Qwen3.5-9B, WeMM-Video-9B y Sico-GUI-9B, por lo que no debe contarse como encoder visual independiente en analisis de diversidad de pesos.
- La validacion se limita a una prueba de humo en CPU FP32 con una imagen de 64 x 64; no se evalua el tamano de imagen por defecto, video, el modelo de lenguaje ni la calidad extremo a extremo.
- La comparacion de tensores se hizo sobre rangos seleccionados de espejos de ModelScope con metadatos SHA-256 y tamano coincidentes con la fuente oficial de Hugging Face; los shards completos no se descargaron ni se hashearon de forma independiente.
- Riesgo de alucinacion: no aplica directamente al componente visual, pero si al modelo completo del que procede, sobre el que no hay datos en esta ficha.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0, segun el checkpoint original; se incluye el archivo LICENSE y se remite a la model card upstream.
- Caveat de produccion: el export no ha sido probado en escenarios de produccion ni con video; su uso debe limitarse a extraccion de caracteristicas o auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/vgr-searcher-9b-vision-encoder
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Comparacion de tensores y analisis de imagenes emparejadas: https://huggingface.co/gatilin/ideogram-4.6-dev-dit/tree/main/attention_diagnostic/coco32_multimodel

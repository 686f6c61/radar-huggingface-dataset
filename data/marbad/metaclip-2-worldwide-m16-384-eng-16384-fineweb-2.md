# MarBad/metaclip-2-worldwide-m16-384-eng-16384-fineweb-2

## Resumen

`MarBad/metaclip-2-worldwide-m16-384-eng-16384-fineweb-2` es un derivado de `facebook/metaclip-2-worldwide-m16-384` en el que se ha aplicado una reduccion del vocabulario del codificador de texto. El autor, MarBad, ha recortado el vocabulario original a 16.384 tokens seleccionados a partir de estadisticas de frecuencia sobre el corpus fineweb-2, manteniendo intacto el resto de pesos del modelo base. El resultado es un checkpoint de 85.301.760 parametros y 0,3 GB en formato safetensors.

La relevancia de esta variante es practica: al reducir el vocabulario del text encoder se disminuye el tamano de la matriz de embeddings y, con ello, el coste de memoria y el tiempo de computo en la rama de texto, algo util en pipelines de recuperacion o clasificacion imagen-texto donde el vocabulario completo resulta sobredimensionado para el dominio de uso. Es un modelo de investigacion, sin descargas ni likes en el momento de la consulta, y sin model card detallada mas alla de la nota de trimming.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en la ficha de Hugging Face. La model card esta redactada en frances y se limita a indicar que los textos integramente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (image encoder + text encoder transformer), base MetaCLIP 2 worldwide m16 384 |
| Parametros totales | 85.301.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/metaclip-2-worldwide-m16-384`: un CLIP con encoder de imagen de parche 16 y resolucion 384, y un text encoder transformer. La unica modificacion respecto al base es el recorte del vocabulario del tokenizer y de la matriz de embeddings de texto a 16.384 tokens, seleccionados por frecuencia sobre fineweb-2. Segun la model card, el resto de pesos es identico al modelo original.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla el procedimiento exacto de seleccion de tokens mas alla de la referencia a fineweb-2 y al objetivo de 16.384 entradas. La afirmacion clave de la model card es que los textos cuyos tokens quedan cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que implica que el trimming es conservador y no altera la representacion para ese subconjunto de entradas.

## Capacidades

- Representacion conjunta imagen-texto al estilo CLIP: embeddings alineados para busqueda y clasificacion zero-shot.
- Codificacion de texto con vocabulario reducido a 16.384 tokens.
- Codificacion de imagen con parche 16 y resolucion 384.
- Coincidencia exacta de vectores con el modelo base para textos integramente cubiertos por el vocabulario recortado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision e imagen-texto por herencia del base; el resto no disponible.

## Casos de uso

- Busqueda multimodal imagen-texto: usar los embeddings del modelo para indexar un catalogo de imagenes y recuperar por consulta textual, aprovechando el menor coste del vocabulario recortado en la rama de texto.
- Clasificacion zero-shot de imagenes: construir clasificadores con prompts textuales y comparar similitudes, util en etiquetado automatico de datasets.
- Filtrado y deduplicacion de pares imagen-texto: calcular similitud coseno entre embeddings para descartar pares mal alineados en un corpus de entrenamiento.
- Moderacion de contenido visual: puntuar la correspondencia entre imagenes y descripciones para detectar desalineaciones o contenido sospechoso.
- Prototipado de sistemas de recuperacion en dominios acotados: cuando el vocabulario efectivo del dominio es pequeno, el recorte reduce memoria y latencia frente al modelo base.
- Investigacion sobre compresion de vocabularios: servir como punto de comparacion controlado frente al MetaCLIP 2 original para medir el impacto del trimming en tareas downstream.
- Integracion en pipelines de anotacion asistida: generar embeddings de imagen y texto para preetiquetar grandes volumenes antes de revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 85,3 millones de parametros y pesos en fp32, el checkpoint ocupa aproximadamente 0,34 GB; en fp16 alrededor de 0,17 GB. La VRAM real dependera del tamano de lote y de las activaciones del encoder de imagen a 384 px.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad de memoria; para throughput alto se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch con transformers, ONNX Runtime, TensorRT; llama.cpp y Ollama no aplican a un modelo CLIP.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-16384-fineweb-2 | 85.301.760 | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-m16-384 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-B/32 de OpenAI | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la ficha, por lo que no puede asumirse uso comercial sin verificar la licencia del modelo base `facebook/metaclip-2-worldwide-m16-384`.
- El recorte de vocabulario puede degradar la representacion de textos que contengan tokens eliminados; la equivalencia exacta con el base solo esta garantizada para textos integramente cubiertos por el nuevo vocabulario.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion de alucinacion.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Al ser un derivado de investigacion, no se han publicado curvas de rendimiento ni comparativas con el modelo base.
- El pipeline no esta declarado, lo que puede requerir configuracion manual en transformers.

## Enlaces

- [Hugging Face: MarBad/metaclip-2-worldwide-m16-384-eng-16384-fineweb-2](https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-16384-fineweb-2)
- [Modelo base: facebook/metaclip-2-worldwide-m16-384](https://huggingface.co/facebook/metaclip-2-worldwide-m16-384)

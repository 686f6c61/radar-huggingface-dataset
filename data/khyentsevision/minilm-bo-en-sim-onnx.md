# khyentsevision/minilm-bo-en-sim-onnx

## Resumen

`minilm-bo-en-sim-onnx` es la exportación en formato ONNX del modelo de similitud semántica `khyentsevision/minilm-bo-en-sim`, desarrollado por el usuario khyentsevision para emparejar oraciones en tibetano (bo) e inglés (en) por su significado. Está orientado específicamente a la alineación de texto en literatura budista tibetana, un dominio con escasez de recursos y de modelos multilingües bien adaptados.

El modelo se publica bajo licencia Apache 2.0 y está pensado para inferencia en navegador mediante transformers.js, lo que facilita su integración en aplicaciones web sin servidor. El repositorio contiene únicamente los pesos convertidos (fp32 e int8 cuantizado), sin código ni pipeline, y ocupa aproximadamente 0,1 GB. La cuantización int8 dinámica reduce el tamaño a unos 22 MB, manteniendo una similitud coseno por oración superior a 0,98 respecto al modelo PyTorch original en una muestra de validación.

Su relevancia radica en cubrir un nicho concreto (alineación tibetano-inglés en textos budistas) con un modelo ligero, desplegable en cliente, y con una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia MiniLM, encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (model.onnx) e int8 dinamica (model_quantized.onnx, ~22 MB) |
| Idiomas soportados | tibetano (bo) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (safetensors/GGUF no disponibles) |

## Arquitectura y entrenamiento

El modelo base es un MiniLM de tipo BERT orientado a generacion de embeddings de oracion (feature-extraction / sentence-similarity). La exportacion ONNX se realizo mediante `optimum` a partir del modelo PyTorch original `khyentsevision/minilm-bo-en-sim`. Para reproducir los embeddings de oracion del modelo original debe aplicarse mean pooling sobre el ultimo estado oculto enmascarado por `attention_mask` y normalizacion L2 (el esquema estandar de sentence-transformers).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el modelo esta desarrollado para literatura budista tibetana y alineacion de texto, pero no detalla el proceso de entrenamiento en la model card proporcionada.

## Capacidades

- Generacion de embeddings de oracion para similitud semantica y alineacion de texto.
- Emparejamiento semantico entre tibetano e ingles (cross-lingual sentence similarity).
- Extraccion de caracteristicas (feature-extraction) mediante mean pooling y normalizacion L2.
- Inferencia en navegador via transformers.js (formato ONNX).
- Ejecucion con cuantizacion int8 dinamica para despliegues ligeros (~22 MB).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Alineacion de corpus budistas tibetanos: el modelo permite emparejar oraciones tibetanas con sus traducciones al ingles mediante similitud coseno, util para construir corpus paralelos en un dominio con pocos recursos.
- Busqueda semantica bilingue en bibliotecas digitales: se pueden indexar embeddings de oraciones y recuperar pasajes relevantes en tibetano o ingles a partir de una consulta en cualquiera de los dos idiomas.
- Aplicaciones web sin servidor: al estar exportado a ONNX y compatible con transformers.js, puede ejecutarse directamente en el navegador del usuario, evitando infraestructura de backend y problemas de privacidad.
- Herramientas de estudio de textos budistas: un estudioso puede comparar pasajes paralelos o localizar correspondencias entre ediciones en tibetano e ingles en tiempo real.
- Deteccion de duplicados y near-duplicates en colecciones de textos: la similitud coseno permite agrupar oraciones equivalentes o muy parecidas dentro de un corpus.
- Integracion en pipelines de etiquetado asistido: como componente de un flujo de anotacion que sugiera traducciones o correspondencias candidatas para revision humana.
- Demo interactiva: el autor mantiene un Space (tibetan-english-aligner) que usa la version int8 por defecto, lo que sirve como referencia de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado por el autor es la validacion de la cuantizacion int8 frente al modelo PyTorch original: similitud coseno por oracion superior a 0,98 en una muestra de validacion, con la estructura de similitud por pares bien preservada (que es lo que realmente determina la puntuacion de alineacion).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0,1 GB) y la version int8 (~22 MB), la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para inferencia en navegador y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluso integradas) y tambien en CPU.
- Opciones de despliegue: transformers.js (navegador), runtime ONNX (onnxruntime) en servidor o cliente, y el Space del autor (tibetan-english-aligner) como referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion suficiente para comparar con alternativas concretas de la misma categoria (modelos de similitud semantica tibetano-ingles). La model card no menciona modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minilm-bo-en-sim-onnx | no disponible | no disponible | Apache 2.0 | ONNX en Hugging Face (transformers.js) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado sobre literatura budista tibetana, su dominio de aplicacion es acotado y puede degradarse fuera de ese ambito.
- Riesgo de alucinacion: no aplica directamente (es un modelo de embeddings, no generativo), pero la similitud coseno puede producir falsos positivos en dominios fuera de distribucion.
- Limitaciones de contexto o idioma: solo tibetano e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el repositorio contiene solo pesos convertidos, sin codigo ni pipeline.
- Caveats para produccion: el repo no incluye codigo; es necesario implementar manualmente el mean pooling sobre el ultimo estado oculto enmascarado por `attention_mask` y la normalizacion L2 para reproducir los embeddings originales. La cuantizacion int8 es la opcion por defecto en el Space del autor, pero la version fp32 esta disponible para mayor fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khyentsevision/minilm-bo-en-sim-onnx
- Modelo base PyTorch: https://huggingface.co/khyentsevision/minilm-bo-en-sim
- Space de demostracion (tibetan-english-aligner): https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js

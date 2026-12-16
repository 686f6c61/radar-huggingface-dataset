# client-onnx-hub/opus-mt-tc-big-el-en

## Resumen

`client-onnx-hub/opus-mt-tc-big-el-en` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-el-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP). El modelo realiza traduccion de griego moderno a ingles dentro de la familia OPUS-MT, basada en la arquitectura Marian (transformer encoder-decoder) y entrenada sobre corpus paralelos multilingues de OPUS.

El repositorio no contiene pesos originales en PyTorch, sino artefactos de runtime ONNX y el tokenizador, empaquetados con la disposicion `onnx/` que consume `@huggingface/transformers` (Transformers.js). Incluye dos variantes de precision: `q8` (INT8, pensada para WASM/CPU) y `fp16` (pensada para WebGPU). Su relevancia radica en que permite ejecutar traduccion griego-ingles completamente en el cliente (navegador o entorno Node.js) sin depender de un servidor de inferencia, con un peso total de repositorio de 1,1 GB.

Al ser una exportacion de un modelo upstream, las capacidades, limitaciones y comportamiento son las del modelo Helsinki-NLP subyacente; este repositorio solo cambia el formato de pesos y la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), segun la familia OPUS-MT |
| Parametros totales | no disponible (el modelo base se etiqueta como "big" dentro de OPUS-MT; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX `q8` (INT8) y `fp16` |
| Idiomas soportados | Griego moderno (el) como origen e ingles (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |
| Libreria de despliegue | Transformers.js (`@huggingface/transformers`) |
| Tamano del repositorio | 1,1 GB |
| Modelo base | Helsinki-NLP/opus-mt-tc-big-el-en |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia OPUS-MT de Helsinki-NLP, que emplea la arquitectura Marian: un transformer encoder-decoder con atencion multi-cabeza, entrenado de forma supervisada sobre corpus paralelos extraidos de la coleccion OPUS. La nomenclatura `tc-big` indica un modelo de traduccion con cobertura multilingue ("tc") y tamano "big" dentro de la escala de OPUS-MT, orientado a pares de idiomas de recursos medios o bajos como el griego.

Este repositorio concreto no aporta entrenamiento nuevo: es una exportacion a ONNX con fusion y deduplicacion de grafos del decoder cuando aplica, seguida de cuantizacion para inferencia en cliente. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni de si se aplicaron tecnicas de ajuste como RLHF o DPO; en modelos de traduccion OPUS-MT lo habitual es entrenamiento supervisado puro sobre corpus paralelos, pero este dato no esta confirmado en la ficha del repositorio.

## Capacidades

- Traduccion de texto de griego moderno a ingles, en modo texto a texto (`text2text-generation`).
- Ejecucion en navegador mediante Transformers.js, con backend WASM/CPU (variante `q8`) o WebGPU (variante `fp16`).
- Inferencia en cliente sin servidor, apta para aplicaciones web, extensiones y entornos Node.js.
- Traduccion por segmentos o frases; no se documenta soporte de documentos largos ni de contexto extendido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al par griego-ingles; no hay indicacion de otros pares en este repositorio.

## Casos de uso

- Traduccion en el navegador de contenido griego para usuarios angloparlantes: se cargaria la variante `q8` con Transformers.js y se traducirian parrafos de una web o de un formulario sin enviar texto a un servidor, lo que reduce latencia de red y costes de infraestructura.
- Extension de navegador para lectura de noticias griegas: el modelo se ejecutaria en el cliente con WebGPU (`fp16`) para traducir titulares y cuerpos de articulo bajo demanda, manteniendo el contenido en el dispositivo.
- Procesamiento de documentos griegos en pipelines offline: en un entorno Node.js se podria integrar la variante `q8` para traducir lotes de texto extraido de PDFs o correos antes de indexarlos en un buscador.
- Atencion al cliente en entornos con usuarios griegos: traduccion de mensajes entrantes al ingles para que un sistema posterior (clasificador, bot o agente humano) los procese, siempre que los mensajes se dividan en segmentos manejables.
- Traduccion de contenido generado por usuarios en foros o comentarios: el modelo permite mostrar traducciones aproximadas en tiempo real en el cliente, con la ventaja de no almacenar texto sensible en servidores externos.
- Prototipado e investigacion en traduccion automatica de bajo recurso: el par griego-ingles es un caso tipico de recursos medios, y disponer de una version ONNX facilita experimentos de evaluacion sin montar infraestructura GPU.
- Educacion y aprendizaje de idiomas: integracion en aplicaciones de estudio para mostrar equivalencias griego-ingles de frases cortas, con la advertencia de que no sustituye a una traduccion profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 1,1 GB e incluye las variantes `q8` y `fp16`, por lo que la huella en memoria es del orden de cientos de MB a ~1 GB segun la variante cargada.
- GPU recomendadas: no se especifican; al estar orientado a Transformers.js, el objetivo principal es CPU via WASM y GPU via WebGPU en el navegador.
- Cabe en GPU de consumo: si, en principio cualquier GPU con soporte WebGPU puede ejecutar la variante `fp16`; en CPU se usaria la variante `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; al ser ONNX, tambien podria cargarse con ONNX Runtime en otros entornos, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-tc-big-el-en | no disponible ("big" en OPUS-MT) | no disponible | el -> en | CC-BY-4.0 | ONNX (q8, fp16) | Exportacion para Transformers.js |
| Helsinki-NLP/opus-mt-tc-big-el-en | no disponible | no disponible | el -> en | CC-BY-4.0 | PyTorch/safetensors | Modelo upstream original |
| Helsinki-NLP/opus-mt-el-en | no disponible | no disponible | el -> en | CC-BY-4.0 | PyTorch/safetensors | Variante OPUS-MT estandar, presumiblemente menor que la "big" |
| Otros modelos de traduccion multilingue (p. ej. familia NLLB) | no disponible en esta ficha | no disponible | multilingue | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa se limita a modelos de la misma familia; no se han encontrado en la informacion proporcionada datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Es una exportacion de terceros (`client-onnx-hub`), no el repositorio oficial de Helsinki-NLP; la calidad de la cuantizacion y de la fusion de grafos no esta verificada en la informacion disponible.
- El modelo solo cubre el par griego moderno -> ingles; no traduce en sentido inverso ni a otros idiomas.
- No se documenta la longitud maxima de contexto; las traducciones de textos largos deberian segmentarse.
- Riesgo de alucinacion y de traducciones imprecisas en terminologia especializada, nombres propios o textos tecnicos, como es habitual en modelos de traduccion neuronal de recursos medios.
- Sesgos potenciales heredados de los corpus OPUS de entrenamiento (dominio, registro y sesgo de genero), no evaluados en esta ficha.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar la atribucion al modelo upstream y cumplir los terminos del repositorio original.
- Al ejecutarse en cliente, el rendimiento dependera del dispositivo del usuario; la variante `q8` puede degradar ligeramente la calidad frente a `fp16`.
- No apta para traduccion jurada o legal sin revision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-el-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-el-en
- Libreria Transformers.js: https://github.com/huggingface/transformers.js
- Documentacion de OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT-train

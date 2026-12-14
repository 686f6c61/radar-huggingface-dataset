# alphaedge-ai/granite-4.0-1b-spa-16384

## Resumen

`granite-4.0-1b-spa-16384` es una variante podada (*trimmed*) del modelo `ibm-granite/granite-4.0-1b` de IBM Research, publicada por el usuario `alphaedge-ai` y especializada en espanol mediante reduccion de vocabulario. El proceso de *trimming* elimina del tokenizador todos aquellos tokens poco frecuentes en un corpus en espanol, reduciendo el vocabulario de 100.352 a 16.384 tokens (un 83,67% menos) y el numero total de parametros de 1.631.750.144 a 1.459.783.680 (un 10,54% menos).

El modelo conserva la arquitectura original Granite MoE Hybrid (etiqueta `granitemoehybrid` en el Hub), con 1,46 mil millones de parametros totales, y esta pensado para generacion de texto conversacional en espanol con una huella de memoria notablemente menor que el modelo base. Su relevancia radica en que permite desplegar un modelo de la familia Granite 4.0 en entornos con recursos limitados (GPU de consumo, CPU, edge) manteniendo un comportamiento cercano al original en espanol, a costa de perder cobertura en otros idiomas.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (etiqueta `granitemoehybrid`), transformer con mezcla de expertos |
| Parametros totales | 1.459.783.680 (1,46 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo `16384` del nombre sugiere 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se listan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales del Hub: tamano del repositorio 2,9 GB, 60 descargas, 0 likes, creado el 2026-03-09 y actualizado el 2026-12-14. Modelo base: `ibm-granite/granite-4.0-1b` (relacion `quantized`). Dataset de mineria del vocabulario: `lbourdois/fineweb-2-trimming`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `ibm-granite/granite-4.0-1b`, un modelo de lenguaje de tipo Granite MoE Hybrid, es decir, un transformer con capas de mezcla de expertos (MoE) combinadas con componentes hibridos. No se dispone en la informacion proporcionada del numero de expertos, del numero de parametros activos por token ni del detalle exacto de las capas hibridas.

El entrenamiento del modelo base (IBM Granite 4.0) no se documenta en esta ficha. La unica intervencion propia de esta variante es el *trimming* del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` (en espanol) para identificar los tokens mas frecuentes y se recorto el vocabulario del tokenizador de 100.352 a 16.384 tokens. Como consecuencia, las matrices de embedding y de proyeccion de salida se reducen, lo que explica la bajada del 10,54% en parametros totales. No se indica si hubo reentrenamiento posterior, ajuste fino o calibracion tras el recorte, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en espanol, con plantilla de chat (`apply_chat_template`) y formato de mensajes `user`/`assistant`.
- Razonamiento y generacion de codigo: hereda las capacidades del modelo base Granite 4.0, aunque no se documentan resultados especificos tras el trimming.
- Soporte multilingue limitado: solo espanol de forma fiable; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el corpus de mineria.
- Capacidad de *tool calling* / *function calling*: no disponible en la informacion proporcionada para esta variante.
- Modo de razonamiento (*thinking mode*): no disponible.
- Vision, audio u otras modalidades: no disponibles; el pipeline declarado es `text-generation`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Atencion al cliente automatizada en espanol: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat nativa y un vocabulario optimizado para espanol, lo que reduce el numero de tokens por mensaje y el coste de inferencia en produccion.
- Despliegue en entornos con recursos limitados: al tener 1,46 B de parametros y un vocabulario de 16.384 tokens, cabe en GPU de consumo y en CPU, lo que permite servir chatbots internos o asistentes locales sin infraestructura dedicada.
- Generacion de texto en aplicaciones de escritorio o edge: su huella de memoria reducida (repo de 2,9 GB en safetensors) facilita integraciones en aplicaciones locales en espanol, como asistentes de redaccion o resumen de documentos.
- Prototipado rapido de pipelines de generacion de texto: al ser compatible con `transformers` y con endpoints del Hub, sirve para validar flujos de generacion conversacional en espanol antes de escalar a modelos mayores.
- Clasificacion y etiquetado de textos en espanol: el modelo puede usarse como base para tareas de generacion condicionada (resumen, reescritura, extraccion de informacion) en corpus en espanol, aprovechando el vocabulario recortado.
- Investigacion sobre trimming de vocabularios: el modelo es un caso de estudio reproducible del metodo de trimming aplicado a Granite 4.0, util para medir el impacto del recorte de vocabulario en calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni similares, ni comparativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,46 B de parametros, en fp16 se necesitan aproximadamente 2,9 GB de pesos; en cuantizacion de 8 bits, alrededor de 1,5 GB; en 4 bits, alrededor de 0,8 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; tambien en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en consumer GPU: si, en cualquier GPU con 4 GB o mas de VRAM en fp16, y en GPUs de 2-4 GB con cuantizacion.
- Opciones de despliegue: `transformers` (soporte oficial en la model card), endpoints del Hub (`endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no estan documentados para esta variante, aunque al ser un modelo `transformers` en safetensors podria convertirse a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/granite-4.0-1b-spa-16384` | 1,46 B | no disponible (sufijo sugiere 16.384) | es | Apache 2.0 | Hugging Face, 60 descargas |
| `ibm-granite/granite-4.0-1b` (base) | 1,63 B | no disponible | multilingue | Apache 2.0 | Hugging Face (modelo oficial IBM) |
| Otras variantes trimmed de Granite 4.0 | no disponible | no disponible | segun idioma | Apache 2.0 | Hugging Face (familia de trimming de lbourdois) |

La comparativa se limita al modelo base y a la familia de variantes trimmed, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores. La diferencia principal frente al base es el vocabulario (16.384 frente a 100.352 tokens) y el 10,54% menos de parametros, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del espanol: el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el corpus de mineria.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser un modelo de 1,46 B, el riesgo es inherentemente alto en tareas de conocimiento factual.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del modelo base ni de la variante trimmed.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `ibm-granite/granite-4.0-1b` y del dataset `lbourdois/fineweb-2-trimming`.
- Caveat de produccion: no se documenta si hubo reentrenamiento tras el recorte de vocabulario; el comportamiento en tareas complejas (codigo, matematicas, tool calling) puede diferir del modelo base y no esta medido.
- Longitud de contexto: no confirmada en la model card; el sufijo `16384` del nombre sugiere 16.384 tokens, pero debe verificarse en la configuracion del modelo antes de usarlo en produccion.
- Popularidad baja: 60 descargas y 0 likes en el Hub; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-spa-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Repositorio Granite 4.0 Language Models: https://github.com/ibm-granite/granite-4.0-language-models
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-4.0-1b-16384.png

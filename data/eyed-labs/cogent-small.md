# eyed-labs/cogent-small

## Resumen

Cogent-Small es un modelo encoder de tipo ModernBERT disenado especificamente para resolver decisiones tipadas de multiples preguntas sobre un estado textual o JSON. Lo desarrolla el equipo de eyed-labs (publicado tambien bajo el espacio glim-oss) y forma parte de una familia de cuatro tamanos (Nano, Small, Base y Large). A diferencia de un LLM generativo, el modelo no produce texto libre: recibe un estado y una lista de preguntas con opciones tipadas, y devuelve una distribucion de probabilidad sobre las opciones de cada pregunta.

El modelo cuenta con 68,1 millones de parametros en el backbone y una cabeza lectora de menos de 1 millon, con una arquitectura ModernBERT de 19 capas, dimension oculta 512 y 8 cabezas de atencion. Su innovacion principal es el uso de una mascara de atencion en arbol que garantiza que cada opcion solo lea su propio estado, su pregunta y a si misma, de modo que una pregunta formulada en solitario obtiene exactamente la misma respuesta que si se formula junto a otras, en cualquier orden.

Es relevante ahora porque ofrece una alternativa determinista y ligera (143 MB en bf16) a los LLM generativos para tareas de enrutamiento, moderacion y toma de decisiones estructuradas en produccion, con capacidad de ejecucion en CPU y sin necesidad de GPU. La licencia es GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (19 capas, hidden 512, 8 cabezas) con mascara de atencion en arbol y cabeza lectora con cross-attention |
| Parametros totales | 68.144.640 (backbone 68,1M; cabeza <1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (con [CLS] y [SEP]); pregunta: 512 tokens; opcion: 128 tokens. Solicitudes de mas de 1.024 tokens se dividen en varias secuencias |
| Tipos de cuantizacion | bf16 (por defecto) y fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (model.safetensors para el backbone, head.safetensors para la cabeza) |

## Arquitectura y entrenamiento

Cogent-Small es un encoder de estilo ModernBERT con 19 capas, dimension oculta 512 y 8 cabezas de atencion, ejecutado bajo una mascara de atencion en arbol. Su backbone desciende del encoder publico del reranker Ettin de este tamano, `cross-encoder/ettin-reranker-68m-v1`. Una solicitud se serializa en una unica secuencia de tokens: primero el estado, despues cada pregunta seguida de sus opciones. El estado solo se lee a si mismo, por lo que se codifica una vez y se comparte entre todas las preguntas. Una pregunta lee el estado y a si misma. Una opcion lee el estado, su propia pregunta y a si misma, y nunca otra opcion ni otra pregunta.

La cabeza lectora agrupa los tokens de cada opcion en un unico vector, lo hace leer el estado agrupado mediante dos capas de cross-attention y emite un logit por opcion; un softmax sobre las opciones de cada pregunta produce las probabilidades. La propiedad de invariancia respecto al orden y a la agrupacion de preguntas es exacta en aritmetica exacta y, en fp32, la mayor distancia de variacion total medida en la familia es de 2,5e-6. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el paper esta pendiente de publicacion.

## Capacidades

- Clasificacion de texto estructurada: devuelve una probabilidad por cada opcion de cada pregunta, con suma 1 por pregunta.
- Tres tipos de pregunta: `choice` (elegir entre opciones arbitrarias), `score` (escala ordenada de niveles) y `noul` (afirmacion si/no con opciones `["false", "true"]`).
- Entrada de estado flexible: acepta texto plano o cualquier valor JSON, que se serializa a texto.
- Multiples preguntas por solicitud sin limite en el numero de preguntas ni de opciones.
- Invariancia al orden y a la agrupacion de preguntas gracias a la mascara de atencion en arbol.
- Ejecucion en CPU sin GPU, con soporte nativo de bf16 en CPUs con `avx512_bf16` y fallback a fp32.
- No soporta generacion de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento de trazas de agentes: dado un estado JSON con la tarea y la ultima accion, decidir entre `continue`, `human_review` o `stop`. La cabeza tipada devuelve probabilidades calibradas que permiten fijar umbrales de escalado.
- Moderacion de contenido: clasificar un texto en categorias mutuamente excluyentes mediante preguntas de tipo `choice`, con la ventaja de que la decision es determinista y reproducible.
- Evaluacion de calidad de respuestas: usar preguntas de tipo `score` para puntuar una respuesta generada en una escala ordenada, integrable en pipelines de evaluacion automatica.
- Verificacion de afirmaciones: formular preguntas de tipo `noul` para comprobar si una condicion se cumple sobre un estado dado, con salida booleana probabilistica.
- Enrutamiento de atencion al cliente: clasificar tickets con multiples preguntas simultaneas (categoria, urgencia, requiere humano) compartiendo una unica codificacion del estado, lo que reduce el coste frente a multiples llamadas a un LLM.
- Clasificacion por lotes en CPU: al caber en 143 MB en bf16 y ejecutarse sin GPU, es adecuado para servicios de clasificacion de bajo coste en entornos con hardware limitado.
- Filtrado previo en pipelines RAG: decidir si un documento recuperado es relevante y si requiere revision humana antes de pasarlo a un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta disenado para ejecutarse en CPU.
- Tamano en disco: 143,1 MB en bf16 (model.safetensors de 136,3 MB) y 279,4 MB en fp32 (model.safetensors de 272,6 MB).
- CPU recomendada para bf16: procesadores con soporte `avx512_bf16`; en otras CPUs debe usarse la carpeta `fp32`, ya que bf16 resulta lento y con respuestas ligeramente distintas.
- GPU: no necesaria; no se documentan requisitos de GPU.
- Opciones de despliegue: paquete `cogent` (https://github.com/glim-oss/cogent-infer), que requiere Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`. El modelo no funciona solo con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el modelo base del que deriva es `cross-encoder/ettin-reranker-68m-v1` (encoder de 68M para reranking), pero no se han facilitado metricas comparativas.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Cogent-Small | 68,1M | Estado 2.048 tokens | Decisiones tipadas multi-pregunta | GPL-3.0 |
| cross-encoder/ettin-reranker-68m-v1 | ~68M | no disponible | Reranking | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- No es un modelo generativo: no produce texto libre ni razona de forma multi-paso.
- Requiere el paquete `cogent` para la inferencia; no funciona con `transformers` de forma aislada.
- En bf16 necesita CPU con `avx512_bf16`; en otras CPUs la fidelidad y la velocidad se degradan y debe usarse fp32.
- Los estados de mas de 2.048 tokens se truncan por la derecha, lo que puede perder informacion relevante.
- Las solicitudes de mas de 1.024 tokens se dividen en varias secuencias, cada una con el estado completo, lo que aumenta el coste computacional.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios fuera de la distribucion de entrenamiento.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion; el backbone deriva de un encoder Apache-2.0, pero la licencia del modelo publicado es GPL-3.0.
- No se han publicado resultados de benchmarks ni el paper, por lo que no hay evidencia publica de rendimiento frente a alternativas.
- El modelo tiene 66 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/eyed-labs/cogent-small
- Codigo de inferencia: https://github.com/glim-oss/cogent-infer
- Paper: pendiente de publicacion (se anunciara en la model card)
- Otros tamanos de la familia: `glim-oss/cogent-nano`, `glim-oss/cogent-base`, `glim-oss/cogent-large`

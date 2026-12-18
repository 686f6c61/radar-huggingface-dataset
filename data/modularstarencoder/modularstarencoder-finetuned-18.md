# modularStarEncoder/ModularStarEncoder-finetuned-18

## Resumen

ModularStarEncoder-finetuned-18 (MoSE, Retrieval at layer 18) es un modelo de extraccion de caracteristicas orientado a recuperacion de codigo y texto, desarrollado por el equipo modularStarEncoder. Se trata de un recorte del checkpoint de recuperacion de 36 capas: conserva los primeros 18 bloques transformer y la cabeza de proyeccion 2, omitiendo la LayerNorm final del backbone para coincidir con el estado intermedio correspondiente. El resultado es un encoder bidireccional de 552.965.121 parametros con una anchura oculta de 1.024 y una ventana de contexto de 2.048 tokens.

El modelo resuelve el problema de generar embeddings densos de 1.024 dimensiones para busqueda semantica y recuperacion (retrieval) sobre fragmentos de codigo y descripciones en lenguaje natural, usando una instruccion especifica para consultas textuales y el nombre del lenguaje en minusculas para consultas de codigo. Su relevancia actual radica en que implementa la tecnica de destilacion jerarquica auto-supervisada descrita en el articulo MoSE (arXiv:2503.03008), que mejora la calidad de los embeddings de capas tempranas, permitiendo exportar un modelo mas pequeno y rapido que el checkpoint completo sin reentrenar desde cero.

Esta revision concreta corrige la atencion bidireccional en lotes con padding, la serializacion de la configuracion y el manejo de salidas respecto a exportaciones standalone anteriores. Se distribuye en formato safetensors con pesos en BF16 y licencia BigCode OpenRAIL-M v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con GQA (18 bloques) |
| Parametros totales | 552.965.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M v1) |
| Formato de pesos | safetensors (BF16) |

Datos adicionales de arquitectura: anchura oculta de 1.024, anchura intermedia de 12.288, 16 cabezas de consulta y 4 cabezas clave-valor, RoPE theta de 999999.4420358813, atencion bidireccional con GQA, salida proyectada de 1.024 dimensiones por muestra.

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 18 bloques con atencion bidireccional y Grouped Query Attention (16 cabezas de consulta, 4 de clave-valor), anchura oculta de 1.024 y anchura intermedia de 12.288. Usa RoPE con theta 999999.4420358813 y una ventana de contexto de 2.048 tokens. La salida se obtiene aplicando una cabeza de proyeccion (projection head 2) antes de un mean pooling sobre el ultimo separador valido hasta el token `<cls>`, inclusive, y normalizando cada vector dividiendolo por max(1, su norma L2). El resultado es un tensor de forma batch x 1024.

El fine-tuning se realizo con un tamano de lote de 2.048 muestras contrastivas durante 20.000 pasos de entrenamiento, sobre el dataset modularStarEncoder/SynthCoNL-neardedup. El preentrenamiento y el fine-tuning se llevaron a cabo en 512 GPU NVIDIA Ampere de 64 GB en el superordenador Leonardo, con un coste aproximado de 450.000 horas de GPU. La innovacion tecnica principal es la destilacion jerarquica auto-supervisada (MoSE) descrita en arXiv:2503.03008, que permite que las capas tempranas produzcan embeddings de calidad comparable a los de capas mas profundas, lo que justifica la exportacion de solo 18 de las 36 capas del checkpoint de recuperacion original.

Esta exportacion omite la LayerNorm final del backbone para coincidir con el estado intermedio del modelo completo. Respecto a versiones standalone anteriores, que aplicaban una norm final y reutilizaban la primera cabeza, esta revision preserva los pesos de entrenamiento del modelo de recuperacion completo y corrige la atencion bidireccional en lotes con padding.

## Capacidades

- Generacion de embeddings densos de 1.024 dimensiones para recuperacion (retrieval) de codigo y texto.
- Recuperacion texto-a-codigo: acepta consultas en lenguaje natural con la instruccion "Represent this code description for retrieving supporting snippets of code:" antes del segundo separador.
- Recuperacion codigo-a-codigo: acepta fragmentos de codigo con el nombre del lenguaje en minusculas.
- Atencion bidireccional con GQA, adecuada para tareas de representacion y no para generacion autoregresiva.
- Soporte de lotes con padding mediante attention mask y pooling_mask explicita.
- Inspeccion de pesos de atencion cargando con attn_implementation="eager" y output_attentions=True.
- Salida opcional de estados ocultos sin proyectar mediante output_hidden_states=True.
- Similitud por coseno entre vectores normalizados para puntuar recuperaciones.
- No dispone de tool calling, modo thinking, vision ni audio: es un modelo de extraccion de caracteristicas, no un modelo generativo.

## Casos de uso

- Busqueda semantica de codigo en repositorios: indexar funciones y fragmentos con el modelo y recuperar los mas relevantes ante una consulta en lenguaje natural usando similitud por coseno sobre los embeddings de 1.024 dimensiones.
- Asistentes de autocompletado y sugerencia de snippets: dado un contexto de codigo, recuperar fragmentos similares del propio repositorio para alimentar un sistema de sugerencias en el IDE.
- RAG sobre documentacion tecnica y bases de codigo: generar embeddings de fragmentos de documentacion y de ejemplos de codigo para construir un indice vectorial que alimente a un LLM generativo en pipelines de respuesta aumentada.
- Deduplicacion y agrupacion de codigo: comparar embeddings de funciones o ficheros para detectar duplicados, clones o codigo redundante en una base de codigo grande.
- Enrutado de consultas a documentacion relevante: clasificar y recuperar la seccion de documentacion o el ejemplo de API mas proximo a una pregunta tecnica del usuario.
- Deteccion de similitud entre lenguajes o migracion de codigo: al usar el nombre del lenguaje en minusculas en la consulta, permite recuperar implementaciones equivalentes entre lenguajes para asistir en tareas de traduccion de codigo.
- Filtrado previo en pipelines de agentes: actuar como recuperador de primera etapa que selecciona fragmentos candidatos antes de pasarlos a un modelo generativo con contexto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de recuperacion no se han vuelto a medir para esta revision y remite al articulo arXiv:2503.03008 para los benchmarks historicos del modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,1 GB solo para pesos (552.965.121 parametros x 2 bytes), mas el overhead de activaciones y el tokenizador; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 (RTX 30xx/40xx, A10, A100, H100). Para lotes grandes de indexacion se recomienda A100 o H100 de 40/80 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con trust_remote_code=True y attn_implementation="sdpa" (referencia: PyTorch 2.6.0 y Transformers 4.57.6). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de extraccion de caracteristicas, el despliegue tipico es via transformers o un servidor de embeddings propio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio checkpoint base modularStarEncoder/ModularStarEncoder-finetuned (36 capas) es la alternativa directa dentro de la misma familia, con el doble de bloques transformer y mayor coste de inferencia, mientras que esta exportacion de 18 capas reduce el coste a cambio de preservar los pesos de entrenamiento del modelo completo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset SynthCoNL-neardedup y el entrenamiento en el superordenador Leonardo no detallan composicion ni sesgos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones irrelevantes si la consulta no sigue el formato esperado (instruccion para texto, nombre de lenguaje en minusculas para codigo).
- Limitacion de contexto: la entrada completa debe limitarse a 2.048 tokens; hay que truncar el contenido antes de anadir `<cls>` y conservar los delimitadores del prompt.
- Un separador ausente es un error; para inputs_embeds o codigo que contenga un separador literal hay que pasar una pooling_mask 2-D que seleccione explicitamente el tramo deseado.
- Restricciones de licencia: se aplica el acuerdo BigCode OpenRAIL-M v1, que incluye restricciones de uso; revisar LICENSE.md antes de uso comercial.
- Al cambiar de version hay que recalcular tanto los vectores de consulta como los del corpus, ya que las exportaciones standalone anteriores aplicaban una norm final y reutilizaban la primera cabeza.
- Es necesario revisar el codigo del modelo antes de habilitar trust_remote_code, y fijar una revision concreta del repositorio en el Hub para ambas cargas.
- El modelo no es generativo: no produce texto, solo representaciones vectoriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Checkpoint base: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Checkpoint fuente (revision 4e674c0e12f3bd56b71d639e5b02a1e314a9380c): https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/tree/4e674c0e12f3bd56b71d639e5b02a1e314a9380c
- Dataset: https://huggingface.co/datasets/modularStarEncoder/SynthCoNL-neardedup
- Articulo MoSE (arXiv:2503.03008): https://arxiv.org/abs/2503.03008
- Articulo del superordenador Leonardo (arXiv:2307.16885): https://arxiv.org/abs/2307.16885
- Licencia BigCode OpenRAIL-M v1: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18/blob/main/LICENSE.md

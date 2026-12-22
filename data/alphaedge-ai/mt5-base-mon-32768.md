# alphaedge-ai/mt5-base-mon-32768

## Resumen

`alphaedge-ai/mt5-base-mon-32768` es una version podada (trimmed) de `google/mt5-base`, el transformer text-to-text multilingue de Google presentado en el paper mT5 (arXiv:2010.11934). El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 32.768 tokens especializandolo en mongol (`mn`), lo que elimina el 86,90 % de las entradas del vocabulario y reduce el numero de parametros de 582.401.280 a 248.560.896 (un 57,32 % menos).

La motivacion es de eficiencia: al recortar el vocabulario se reduce el tamano del repositorio (2,0 GB), la memoria necesaria para inferencia y el coste de despliegue, manteniendo la arquitectura y los pesos del modelo base. Es relevante para quien necesite un modelo de generacion de texto en mongol con huella reducida y licencia permisiva, aunque el propio autor advierte de que el rendimiento en otros idiomas se degrada porque se han eliminado tokens poco frecuentes en la seleccion.

El modelo se publica con licencia Apache 2.0, en formato safetensors y compatible con la libreria transformers. El pipeline declarado en el Hub es `fill-mask`, aunque la arquitectura mT5 es de tipo encoder-decoder para text-to-text generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tag `base_model:quantized` indica que es una version reducida del base, no una cuantizacion de precision) |
| Idiomas soportados | Mongol (`mn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card:

| Metrica | Original (google/mt5-base) | Trimmed | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 250.112 tokens | 32.768 tokens | 86,90 % |
| Parametros | 582.401.280 | 248.560.896 | 57,32 % |

## Arquitectura y entrenamiento

La arquitectura es la de mT5: un transformer encoder-decoder con atencion completa, disenado para tareas text-to-text (el mismo modelo recibe una tarea como texto y genera la respuesta como texto). El modelo no se ha reentrenado desde cero: parte de los pesos de `google/mt5-base` y aplica la tecnica de *trimming* de vocabulario documentada en el blog de Hugging Face "Introduction to Trimming".

El proceso de poda selecciona los tokens mas relevantes para el mongol a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. No se dispone de informacion sobre el numero de tokens de entrenamiento original de mT5, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; la model card no los detalla. Tampoco se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en mongol mediante formulacion text-to-text (tareas de traduccion, resumen, respuesta a preguntas, etc. expresadas como prompts).
- Rellenado de mascaras (`fill-mask`), pipeline declarado en el Hub.
- Tareas de clasificacion y puntuacion de secuencias al estilo mT5, siempre que se formulen como texto a texto.
- Capacidad multilingue limitada al mongol: el autor advierte de que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (etiquetas think), vision ni audio.
- No se documenta capacidad de contexto largo; la longitud de contexto no esta disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de texto en mongol con recursos limitados: el modelo reduce el vocabulario un 86,90 % y los parametros un 57,32 %, por lo que puede desplegarse en entornos con poca memoria donde `google/mt5-base` no cabria.
- Rellenado de huecos y autocorreccion en mongol: el pipeline `fill-mask` permite completar frases o sugerir tokens en editores y formularios para hablantes de mongol.
- Generacion de resumenes o reescritura de documentos en mongol: al ser un modelo text-to-text, se le puede pedir mediante prompt que resuma o parafrasee textos en `mn`.
- Traduccion y normalizacion de contenido en mongol: util para preprocesar corpus o normalizar texto antes de indexarlo en buscadores o bases de datos.
- Clasificacion de textos en mongol formateada como text-to-text: por ejemplo, etiquetar resenas o tickets como positivos/negativos generando la etiqueta como salida.
- Prototipado e investigacion en PLN para mongol: el modelo sirve como base ligera para fine-tuning en tareas especificas (NER, analisis de sentimiento, QA) con menor coste de computo que el mT5 completo.
- Experimentos de eficiencia de vocabulario: util como referencia para estudiar el impacto del trimming en calidad frente a tamano, dado que el autor publica las estadisticas de reduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de reduccion de vocabulario y parametros, sin metricas de calidad (MMLU, XNLI, traduccion, etc.) ni comparaciones numericas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,5 M de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 1 GB, y en fp16/bf16 alrededor de 0,5 GB, mas el espacio de activaciones y el vocabulario reducido.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien en A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, por el tamano reducido de parametros y vocabulario (2,0 GB de repo).
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-mon-32768 | 248.560.896 | 32.768 | Mongol (`mn`) | Apache 2.0 | Version trimmed de mT5-base |
| google/mt5-base | 582.401.280 | 250.112 | Multilingue (101 idiomas) | Apache 2.0 | Modelo base original |
| google/mt5-small | No disponible en la informacion proporcionada | No disponible | Multilingue | Apache 2.0 | Alternativa de menor tamano de la familia mT5 |

La comparativa se limita a la familia mT5 porque la informacion proporcionada no incluye datos de otros modelos comparables en mongol. Frente a `google/mt5-base`, el modelo trimmed tiene un 57,32 % menos de parametros y un 86,90 % menos de vocabulario, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del mongol: el autor advierte explicitamente de que los tokens poco frecuentes en la seleccion se eliminaron del vocabulario.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad; como todo modelo generativo, puede producir texto plausible pero incorrecto, especialmente en tareas abiertas.
- Sesgos conocidos: no se documentan en la model card; al derivar de mT5-base, hereda los sesgos del preentrenamiento original.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveat de produccion: el pipeline declarado es `fill-mask`, pero la arquitectura es encoder-decoder text-to-text; conviene verificar la tarea y el formato de entrada antes de integrarlo.
- Longitud de contexto no disponible: no se puede planificar el uso en documentos largos sin verificarla.
- Modelo poco validado: 7 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia publica de evaluaciones independientes.
- El tag `base_model:quantized` hace referencia a la relacion con el modelo base (version reducida), no a una cuantizacion de precision; no confundir con pesos en int8/int4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mon-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-32768.png

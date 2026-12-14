# K1llseeker98/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8

## Resumen
DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 es una variante del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek en la que se ha eliminado el comportamiento de rechazo (abliteration) a nivel de pesos, manteniendo intactas las capacidades originales de vision, video, razonamiento y tool calling. Lo distribuye el usuario K1llseeker98 en Hugging Face, con atribucion al proyecto dealignai, y se apoya en el checkpoint base de DeepSeek.

Se trata de un modelo MoE de 40 capas con contexto nativo de 1 millon de tokens, pesos nativos FP8 (e4m3) con escalas de bloque ue8m0 y expertos en FP4. La modificacion es exclusivamente a nivel de pesos: no hay cambios en el tokenizador, en la plantilla de chat ni en el system prompt, y el bundle es byte-compatible con el motor de inferencia de referencia de DeepSeek. Esto lo hace relevante para quienes necesitan un modelo multimodal de contexto muy largo sin restricciones de rechazo y con despliegue directo sobre la infraestructura upstream.

El repositorio ocupa 510,3 GB y se publica bajo licencia MIT, con soporte declarado para ingles, chino, espanol, frances, ruso, italiano y tailandes. La model card advierte de que el acceso esta condicionado a una compuerta de edad y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41) con atencion nativa para contexto largo y decodificacion especulativa DSpark |
| Parametros totales | no disponible (el recuento del hub esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (e4m3) nativo con escalas de bloque ue8m0; expertos MoE en FP4; 8-bit |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), compatible con transformers y con el motor `inference/` de DeepSeek |

## Arquitectura y entrenamiento
El modelo es un transformer con mezcla de expertos (MoE) de 40 capas. Los pesos se distribuyen en precision nativa FP8 e4m3 con escalas de bloque ue8m0, mientras que los expertos MoE se almacenan en FP4. Incorpora decodificacion especulativa DSpark y conserva la ventana de contexto de 1 millon de tokens del modelo base. El pipeline declarado es image-text-to-text, por lo que el modelo procesa imagenes y video ademas de texto.

No se ha realizado ningun entrenamiento adicional: la model card indica explicitamente que no hay SFT, RLHF, DPO, LoRA ni adaptadores. La unica intervencion es una edicion a nivel de pesos para eliminar el comportamiento de rechazo (abliteration), aplicada directamente sobre la fuente nativa FP8. El tokenizador y la plantilla de chat son byte-identicos al modelo upstream, y el bundle carga con el motor de referencia de DeepSeek sin cambios de codigo. La model card advierte de que cuantizar este checkpoint a bits bajos de forma ingenua acumula error sobre la edicion de abliteration y puede degradar el cumplimiento; para versiones de baja precision recomienda rehacer el pipeline sobre la precision objetivo.

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Comprension de imagenes y video (pipeline image-text-to-text).
- Tool calling y function calling.
- Razonamiento multi-paso y flujos de agente.
- Contexto de 1 millon de tokens para documentos y conversaciones extensas.
- Capacidades multilingues en ingles, chino, espanol, frances, ruso, italiano y tailandes.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Comportamiento sin rechazo por temas, gracias a la edicion de pesos.

## Casos de uso
- Analisis de documentos extensos: con 1M tokens de contexto puede ingerir informes, expedientes o bases de codigo completas en una sola pasada sin fragmentacion.
- Procesamiento de video y vision: al ser un modelo image-text-to-text, sirve para describir, resumir o extraer informacion de imagenes y secuencias de video en pipelines de monitorizacion o catalogacion.
- Agentes autonomos con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan calculos y encadenan acciones.
- Investigacion y redaccion tecnica sin restricciones tematicas: util para entornos donde se necesita tratar temas sensibles o controvertidos con fines academicos o creativos.
- Atencion al cliente multilingue: cubre conversaciones multi-turno en siete idiomas con contexto largo para historiales completos.
- Generacion y revision de codigo: integrable en pipelines de desarrollo para explicar, refactorizar o auditar fragmentos extensos de codigo.
- Moderacion y analisis de contenido: su comportamiento sin rechazo permite clasificar y analizar contenido que otros modelos declinarian procesar.

## Benchmarks y rendimiento
La model card incluye una evaluacion interna de MMLU en modo logit (57 asignaturas x 20 preguntas, 1140 en total), con decodificacion greedy T=0 y el mismo prompt en ambos casos. La ejecucion del bundle modificado se hizo sobre 4xH200 con TP4 mediante el motor upstream; la del base, contra la API oficial de DeepSeek.

| Modelo | MMLU (20x57) | Delta vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | referencia |
| DeepSeek-V4.1-Flash-1017 UNCENSORED FP8 (este repo) | no disponible en la informacion proporcionada | no disponible |

No se han publicado en la informacion disponible resultados del bundle modificado en otros benchmarks como HumanEval o GSM8K.

## Requisitos de hardware
- El repositorio ocupa 510,3 GB, por lo que la inferencia en FP8 nativo requiere un nodo multi-GPU de alta capacidad.
- La model card reporta ejecucion en 4xH200 con tensor parallelism 4 (TP4) para las pruebas internas.
- No cabe en GPUs de consumo como la RTX 4090 en su formato nativo FP8; seria necesaria una cuantizacion adicional, con la advertencia de perdida de calidad indicada por el autor.
- Despliegue recomendado con el motor `inference/` de referencia de DeepSeek, que carga el bundle sin cambios; la libreria declarada es transformers.
- No se han publicado datos de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (este) | no disponible | 1M | MIT | Variante sin rechazo, FP8 nativo, multimodal |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | 1M | no disponible | Modelo original con comportamiento de rechazo |
| DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | no disponible | 1M | no disponible | Version de baja precision (2,9 bpw) con abliteration rehecha de extremo a extremo |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion: como cualquier modelo generativo, puede producir informacion incorrecta con aparente seguridad.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Comportamiento sin rechazo: la eliminacion del rechazo implica que el modelo puede generar contenido inapropiado, ilegal o danino; el autor exige confirmar mayoria de edad y responsabilidad total sobre las salidas.
- Cuantizacion: derivar cuantizaciones de baja precision directamente de este checkpoint degrada la calidad y puede revertir el efecto de la abliteration.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado en su jurisdiccion.
- Acceso restringido mediante compuerta (gated) con verificacion de edad y caso de uso.
- Cobertura idiomatica limitada a los siete idiomas declarados; el rendimiento en otros idiomas no esta documentado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/K1llseeker98/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Alias del mismo repo: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Version EXL3 2,9 bpw: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor del proyecto: https://twitter.com/dealignai
- Twitter del proveedor de computo: https://twitter.com/jordanschenck
- Apoyo al desarrollo: https://ko-fi.com/dealignai

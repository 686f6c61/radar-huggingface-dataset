# ITLL/OpenELM-3B-Instruct

## Resumen

OpenELM-3B-Instruct es la variante de 3.000 millones de parametros, ajustada por instrucciones, de la familia OpenELM (Open Efficient Language Models) desarrollada por Apple. El modelo emplea una estrategia de escalado capa a capa (layer-wise scaling) que distribuye los parametros de forma no uniforme entre las capas del transformer, lo que segun sus autores mejora la precision por parametro frente a una asignacion uniforme. Se entrena desde cero sobre aproximadamente 1,8 billones de tokens procedentes de RefinedWeb, PILE deduplicado, un subconjunto de RedPajama y un subconjunto de Dolma v1.6.

La relevancia de OpenELM reside en su caracter completamente abierto: Apple publica no solo los pesos preentrenados y ajustados por instrucciones (270M, 450M, 1,1B y 3B), sino tambien el framework de entrenamiento (CoreNet), los procedimientos de preparacion de datos, fine-tuning y evaluacion, y los logs de entrenamiento. Esto lo convierte en una referencia util para investigacion sobre eficiencia de parametros y recetas de entrenamiento reproducibles.

El checkpoint concreto de esta ficha es una copia alojada por el usuario ITLL del modelo original `apple/OpenELM-3B-Instruct`, con 3.036.647.424 parametros en formato safetensors y un tamano de repositorio de 6,1 GB. Requiere codigo personalizado (`custom_code`) para cargarse, ya que la arquitectura no esta integrada de forma nativa en todas las versiones de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con escalado de parametros capa a capa (layer-wise scaling) |
| Parametros totales | 3.036.647.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no la especifica; el modelo base se entrena con contexto corto, tipicamente 2K tokens, pero este dato no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card; al ser safetensors en fp16/bf16 es convertible a GGUF/AWQ mediante herramientas externas, pero no se confirma) |
| Idiomas soportados | no disponible (los datasets de entrenamiento son mayoritariamente en ingles) |
| Licencia | apple-amlr (Apple Sample Code License) |
| Formato de pesos | safetensors con `custom_code` |

## Arquitectura y entrenamiento

OpenELM es un transformer decoder-only que introduce una estrategia de escalado capa a capa: en lugar de mantener el mismo ancho (dimensión de embedding y de las capas FFN) en todas las capas, el modelo asigna un numero variable de cabezas de atencion y de neuronas en la FFN segun la capa, de modo que las capas intermedias concentran mas parametros. Segun el paper (arXiv:2404.14619), esta asignacion no uniforme mejora la precision global con el mismo presupuesto de parametros. El modelo se entrena con la libreria CoreNet de Apple, que cubre preparacion de datos, preentrenamiento, fine-tuning y evaluacion.

El preentrenamiento usa aproximadamente 1,8 billones de tokens compuestos por RefinedWeb, PILE deduplicado, un subconjunto de RedPajama y un subconjunto de Dolma v1.6. La variante Instruct se obtiene mediante ajuste por instrucciones sobre el checkpoint preentrenado; la model card no detalla el volumen ni la composicion exacta del dataset de instrucciones ni si se empleo RLHF o DPO. Como innovaciones practicas, la model card documenta soporte para decodificacion especulativa basada en lookup de tokens (`prompt_lookup_num_tokens`) y generacion especulativa con modelo asistente (`assistant_model`), ambas orientadas a reducir latencia de inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles principalmente, con calidad limitada por su tamano (3B) y su receta de entrenamiento.
- Ajuste por instrucciones: responde a prompts en formato instruct, aunque sin plantilla de chat documentada de forma explicita en la model card.
- Razonamiento basico y respuesta a preguntas de conocimiento general (ver benchmarks en la seccion correspondiente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues no confirmadas; los datasets de preentrenamiento son predominantemente en ingles.
- Compatible con decodificacion especulativa (lookup de tokens y modelo asistente) para acelerar la generacion.

## Casos de uso

- Investigacion sobre eficiencia de parametros: replicar o extender el analisis de layer-wise scaling comparando el rendimiento por parametro de OpenELM-3B frente a transformers de asignacion uniforme, usando los logs y el framework CoreNet publicados.
- Fine-tuning academico con recursos limitados: al ser un modelo de 3B con pesos abiertos y framework completo, sirve como base para experimentos de ajuste supervisado en una unica GPU de 24 GB en precision reducida o cuantizado.
- Generacion de texto en ingles para tareas acotadas: resumen, reescritura o clasificacion de documentos cortos donde la ventana de contexto corta del modelo sea suficiente.
- Prototipado de pipelines de inferencia con decodificacion especulativa: usar `prompt_lookup_num_tokens` o un modelo asistente para medir ganancias de throughput en entornos de investigación.
- Educacion y divulgacion: estudiar de forma reproducible el ciclo completo de entrenamiento de un LLM (datos, preentrenamiento, instruccion, evaluacion) gracias a la publicacion de logs y recetas.
- Evaluacion comparativa de checkpoints abiertos: emplear el modelo como baseline de 3B en suites como ARC, HellaSwag, PIQA o MMLU dentro de estudios de escalado.
- No recomendado como motor de produccion en atencion al cliente ni en agentes: la ausencia de tool calling documentado, contexto corto y calidad limitada lo desaconsejan para esos escenarios.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card para OpenELM-3B-Instruct (fila correspondiente al modelo de 3B ajustado por instrucciones):

| Benchmark | OpenELM-3B-Instruct | OpenELM-3B (base) |
|---|---|---|
| ARC-c | 39,42 | 35,58 |
| ARC-e | 61,74 | 59,89 |
| BoolQ | 68,17 | 67,40 |
| HellaSwag | 76,36 | 72,44 |
| PIQA | 79,00 | 78,24 |
| SciQ | 92,50 | 92,70 |
| WinoGrande | 66,85 | 65,51 |
| Promedio (zero-shot) | 69,15 | 67,39 |

Resultados de la suite LLM360 publicados en la model card:

| Benchmark | OpenELM-3B-Instruct | OpenELM-3B (base) |
|---|---|---|
| ARC-c | no disponible en el extracto (la tabla aparece truncada) | 42,24 |
| HellaSwag | no disponible en el extracto (la tabla aparece truncada) | no disponible en el extracto |
| MMLU | no disponible en el extracto | no disponible en el extracto |
| TruthfulQA | no disponible en el extracto | no disponible en el extracto |
| WinoGrande | no disponible en el extracto | no disponible en el extracto |

La tabla LLM360 de la model card llega truncada en la informacion proporcionada, por lo que solo se reproduce el dato de ARC-c del modelo base; no se inventan el resto de valores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3-4 GB de pesos; en 4 bits, alrededor de 2 GB de pesos (conversion no documentada por el autor, requiere herramientas externas).
- GPU recomendadas: A100 o H100 para entrenamiento y fine-tuning; RTX 4090, RTX 3090 o A10 para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 en adelante y RTX 4090; en 8 GB solo con cuantizacion.
- Opciones de despliegue: carga nativa via transformers con `trust_remote_code=True` (requiere `custom_code`); el script `generate_openelm.py` del repositorio original; conversion a GGUF para llama.cpp u Ollama no documentada por el autor pero tecnicamente posible. vLLM y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona que la decodificacion especulativa (lookup de tokens o modelo asistente) acelera la inferencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenELM-3B-Instruct (este) | 3,04B | no disponible | Apple Sample Code License | Pesos abiertos en HF, requiere custom_code | Framework y logs publicados; foco en eficiencia de parametros |
| OpenELM-1_1B-Instruct | 1,1B | no disponible | Apple Sample Code License | Pesos abiertos en HF | Misma familia; promedio zero-shot 65,50 frente a 69,15 del 3B |
| OpenELM-450M-Instruct | 450M | no disponible | Apple Sample Code License | Pesos abiertos en HF | Misma familia; promedio zero-shot 59,95 |
| Otros modelos de ~3B de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

La comparativa se limita a la propia familia OpenELM porque la informacion suministrada no incluye resultados de modelos externos de tamano similar; no se aportan cifras de terceros para no inventar datos.

## Limitaciones y advertencias

- Sesgos: el preentrenamiento usa RefinedWeb, PILE, RedPajama y Dolma v1.6, con predominio de contenido en ingles y sesgos propios de datos web; no se documenta ninguna mitigacion especifica.
- Alucinacion: como todo LLM de 3B, la tasa de afirmaciones incorrectas es elevada, especialmente en conocimiento factual; TruthfulQA no esta disponible en el extracto para cuantificarlo.
- Contexto e idioma: la longitud de contexto no se documenta en la model card y el soporte multilingue no esta confirmado; se asume uso principal en ingles y con prompts cortos.
- Licencia: Apple Sample Code License (apple-amlr) no es una licencia de codigo abierto estandar; conviene revisar el texto de LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones.
- Dependencia de codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.
- Repositorio espejo: este checkpoint pertenece al usuario ITLL, no a Apple; conviene verificar la integridad de los pesos frente al original `apple/OpenELM-3B-Instruct`.
- No apto para produccion exigente: sin tool calling documentado, contexto corto y calidad limitada; no recomendado para agentes, RAG de contexto largo ni atencion al cliente automatizada.
- Datos de benchmarks incompletos: la tabla LLM360 aparece truncada en la informacion disponible; no deben extrapolarse los valores faltantes.

## Enlaces

- Repositorio de este checkpoint: https://huggingface.co/ITLL/OpenELM-3B-Instruct
- Modelo original: https://huggingface.co/apple/OpenELM-3B-Instruct
- Paper: https://arxiv.org/abs/2404.14619
- Framework CoreNet: https://github.com/apple/corenet
- Documentacion de decodificacion especulativa (lookup de tokens): https://huggingface.co/docs/transformers/generation_strategies
- Blog sobre generacion asistida: https://huggingface.co/blog/assisted-generation
- Tokens de acceso de Hugging Face: https://huggingface.co/docs/hub/security-tokens

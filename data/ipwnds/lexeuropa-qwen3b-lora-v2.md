# iPwnds/lexeuropa-qwen3b-lora-v2

## Resumen

lexeuropa-qwen3b-lora-v2 es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo instructivo Qwen2.5-3B-Instruct, desarrollado por el usuario iPwnds en el contexto del proyecto LexEuropa, una herramienta de investigación jurídica sobre derecho de la Unión Europea con verificación de citas. El adaptador no busca mejorar el razonamiento jurídico general del modelo base, sino imponer una disciplina concreta de formato y de citación: responder a partir de extractos de fuentes suministradas en el prompt, estructurando la respuesta como afirmaciones JSON, cada una asociada a un identificador de fuente (S1 a S8), y rechazar la respuesta cuando las fuentes no cubren la pregunta.

El entrenamiento se realizó mediante SFT con la librería TRL sobre 506 ejemplos construidos de forma determinista a partir de texto real del RGPD y de las sentencias del TJUE C-131/12 y C-136/17, en inglés, con una partición de validación a nivel de provisión. El modelo base Qwen2.5-3B-Instruct aporta una ventana de contexto de 32.768 tokens, capacidad multilingüe y soporte de tool calling, aunque el adaptador solo declara inglés como idioma.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy específico de ajuste fino (formato de salida y citación verificable en dominios regulados); por otro lado, su propia model card es inusualmente honesta y reconoce que la versión v2 no es mediblemente mejor que la v1, que sigue siendo la versión por defecto del proyecto. El autor lo describe explícitamente como un prototipo de investigación, no como asesoramiento jurídico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen2.5-3B-Instruct tiene 3.090 millones de parámetros; el adaptador LoRA añade un subconjunto no especificado (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base y del proceso de fusión) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; existe una versión fusionada independiente, lexeuropa-qwen3b-merged) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. El ajuste se realizó con SFT mediante TRL, con rango LoRA 16 y alpha 32, durante 2 épocas, alcanzando una pérdida final de entrenamiento de 0,011. El repositorio ocupa 0,3 GB, coherente con un adaptador de bajo rango más los ficheros de configuración y tokenizador.

El conjunto de datos consta de 506 ejemplos (422 positivos y 84 de rechazo) generados de forma determinista a partir de texto real del RGPD y de las sentencias C-131/12 y C-136/17 del TJUE, en inglés, con partición de validación a nivel de provisión. No se emplearon objetivos generados por modelos. La versión v2 se entrenó sobre un dataset reconstruido con una corrección del separador de afirmaciones (claim-splitter), que en la versión anterior partía algunas afirmaciones a mitad de frase en referencias cruzadas del tipo "point (a) of Article 6(1)". El autor advierte que la mejora respecto a v1 no es medible y que v1 sigue siendo la versión por defecto del proyecto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de respuestas estructuradas en JSON compuestas por afirmaciones (claims), cada una con un identificador de fuente S1 a S8.
- Disciplina de citación: el modelo asocia cada afirmación a un extracto suministrado en el contexto.
- Rechazo controlado: devuelve una respuesta de negativa cuando las fuentes proporcionadas no cubren la pregunta.
- Ajuste al formato de salida y a la política de citación, no al razonamiento jurídico general.
- Herencia del modelo base: comprensión lectora, generación de texto en inglés, seguimiento de instrucciones y capacidad multilingüe de Qwen2.5-3B-Instruct (aunque el adaptador solo se ha entrenado y validado en inglés).
- No se documenta soporte específico de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Respuesta con citas verificables en un pipeline RAG jurídico: dado un índice de fragmentos (el proyecto usa 6.872 chunks), el adaptador recibe los extractos recuperados y devuelve afirmaciones JSON con el handle de la fuente, lo que permite auditar cada frase contra el documento original.
- Rechazo ante cobertura insuficiente: en un asistente de consulta normativa, el modelo puede negarse a responder cuando los fragmentos recuperados no contienen la información, reduciendo respuestas inventadas en un dominio de alto riesgo.
- Validación automática de citas en revisión documental: el formato de salida permite comprobar de forma programática que cada afirmación apunta a un fragmento existente del corpus.
- Prototipado de asistentes de cumplimiento del RGPD: con el reglamento como corpus, el adaptador puede responder preguntas factuales sobre provisiones concretas citando el artículo correspondiente.
- Extracción estructurada de afirmaciones desde sentencias del TJUE: el modelo convierte extractos de resoluciones en claims con referencia, útil para construir bases de conocimiento jurídico.
- Evaluación de pipelines de recuperación: al medir precisión y recall de las fuentes citadas, el adaptador sirve como componente de un banco de pruebas para comparar recuperadores, índices y rerankers.
- Integración como paso de post-procesado en un sistema mayor: el adaptador se puede fusionar con el modelo base (versión merged) o cargarse como adaptador PEFT junto a Qwen2.5-3B-Instruct en un servicio de inferencia.

## Benchmarks y rendimiento

La model card reporta una evaluación con el índice actual de 6.872 fragmentos, sin reranker y con Qwen2.5-7B-Instruct como juez, midiendo precisión y recall de las fuentes citadas.

| Conjunto | Modelo | Precisión | Recall |
|---|---|---|---|
| 42 preguntas plantilla (held-out) | Qwen2.5-7B stock | 0,92 | 0,98 |
| 42 preguntas plantilla (held-out) | v1 | 1,00 | 1,00 |
| 42 preguntas plantilla (held-out) | v3 | 0,95 | 0,95 |
| 25 preguntas en lenguaje natural sobre instrumentos no vistos | Qwen2.5-7B stock | 0,63 | 0,84 |
| 25 preguntas en lenguaje natural sobre instrumentos no vistos | v1 | 0,76 | 0,76 |
| 25 preguntas en lenguaje natural sobre instrumentos no vistos | v3 | 0,56 | 0,56 |

No se publican resultados para v2 en la información disponible; el autor indica que v2 no es mediblemente mejor que v1. Las preguntas del primer conjunto son plantillas y el segundo conjunto tiene solo 25 preguntas, por lo que el autor califica los números absolutos de optimistas y las diferencias de pocos puntos como ruido. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks estándar de razonamiento.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,3 GB; el coste real de inferencia lo determina el modelo base Qwen2.5-3B-Instruct.
- VRAM estimada para el modelo base en FP16: aproximadamente 6-7 GB de pesos, más KV cache y overhead, en torno a 8-10 GB en la práctica.
- En cuantización de 8 bits: unos 3-4 GB de pesos. En 4 bits (GGUF Q4_K_M o GPTQ/AWQ): unos 2 GB de pesos, viable en GPUs de consumo con 6-8 GB de VRAM.
- GPUs de consumo compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090. En 4 bits cabe también en tarjetas de 6-8 GB.
- GPUs de datacenter: A100, H100, L40S, A10G; sobredimensionadas para un modelo de 3B salvo que se despliegue con mucho paralelismo o contexto muy largo.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI para servir la versión fusionada, llama.cpp y Ollama si se convierte la versión merged a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lexeuropa-qwen3b-lora-v2 | Adaptador sobre 3B | No especificado (base: 32.768) | Formato JSON y citación jurídica UE | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face, ampliamente desplegado |
| lexeuropa-qwen3b-lora-v1 | Adaptador sobre 3B | No especificado | Igual que v2, versión por defecto del proyecto | Apache 2.0 | Referenciado en el proyecto LexEuropa |
| lexeuropa-qwen3b-merged | 3,09B fusionado | No especificado | Versión standalone del adaptador | Apache 2.0 | Referenciado en la model card |

No se dispone de datos de benchmarks comparables con modelos de ajuste jurídico de terceros en la información proporcionada.

## Limitaciones y advertencias

- Corpus de entrenamiento de solo tres documentos en inglés (RGPD, C-131/12 y C-136/17): el modelo puede rechazar preguntas que requieran sintetizar una norma y una sentencia, o responder de forma incompleta fuera de ese dominio.
- El adaptador está entrenado para formato y citación, no para razonamiento jurídico; no debe interpretarse su salida como análisis legal.
- Riesgo de alucinación persistente: aunque el entrenamiento incluye ejemplos de rechazo, el modelo base puede generar afirmaciones no respaldadas por las fuentes si el prompt no las delimita con claridad.
- La evaluación se apoya en 42 preguntas plantilla y 25 preguntas en lenguaje natural, con un juez automático (Qwen2.5-7B-Instruct); el propio autor advierte que los números son optimistas y las diferencias pequeñas son ruido.
- v2 no mejora de forma medible a v1, que sigue siendo la versión por defecto; no hay justificación empírica para preferir v2 en producción.
- Idioma: solo inglés declarado; el rendimiento en castellano no está validado.
- Sesgos: no documentados por el autor; al heredar Qwen2.5-3B-Instruct, arrastra los sesgos del modelo base y de los textos jurídicos utilizados.
- Licencia Apache 2.0 permite uso comercial, pero el autor describe el modelo como prototipo de investigación y no como asesoramiento jurídico; cualquier uso en producción requiere validación humana.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iPwnds/lexeuropa-qwen3b-lora-v2
- Proyecto LexEuropa en GitHub: https://github.com/lumenworksco/-LexEuropa
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct

# armstrong64/Wicked-Irrlicht-Untied-26B-A4B

## Resumen

Wicked-Irrlicht-Untied-26B-A4B es un modelo de lenguaje multimodal (texto e imagen) resultado de un merge 50/50 entre dos derivados de Gemma 4 de 26B de parametros con arquitectura MoE (26B-A4B, es decir, 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token segun la nomenclatura del autor). Lo publica el usuario armstrong64 en Hugging Face y esta pensado para escritura creativa y conversacion, con enfasis en preservar una cabeza de salida no atada (untied `lm_head.weight`) entrenada de forma independiente.

El merge se realizo con el metodo Karcher Mean sobre la hiperesfera unitaria, implementado en mergekit, fusionando todas las capas del cuerpo (atencion, routers, MLPs densos compartidos, expertos MoE, normalizaciones, torre de vision y embeddings de entrada) en precision FP32 y convirtiendo despues a bfloat16. La peculiaridad tecnica mas relevante es que uno de los modelos base usa embeddings atados y el otro tiene una cabeza de salida separada; el autor verifico que ambas tablas de embeddings eran identicas bit a bit y decidio conservar integramente la cabeza no atada del modelo Irrlicht en lugar de diluirla en el merge.

Es relevante ahora porque ejemplifica una practica creciente en la comunidad open source: merges especializados de modelos grandes con arquitectura MoE que preservan componentes concretos (en este caso la cabeza de salida) para no degradar tareas especificas como la generacion creativa de ficcion, y porque documenta el impacto medible de esa decision en perplejidad sobre un conjunto de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con torre de vision y cabeza de salida no atada |
| Parametros totales | 26B (segun nomenclatura del autor; recuento sin verificar) |
| Parametros activos | 4B (segun nomenclatura A4B del autor; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el autor recomienda fijar `output.weight` en Q8_0 o Q6_K al generar GGUF |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), compatible con conversion a GGUF mediante `convert_hf_to_gguf.py` |

## Arquitectura y entrenamiento

El modelo es un merge de dos modelos base: ReadyArt/Wicked-Stuff-26B-A4B-Final y Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B. Ambos derivan de la familia Gemma 4 de Google con arquitectura MoE y capacidad de vision (pipeline image-text-to-text). El cuerpo completo se fusiono con Karcher Mean en FP32 sobre la hiperesfera unitaria con pesos iguales 50/50, y se convirtio a bfloat16. El metodo Karcher Mean se referencia al paper arXiv:2603.04972 e implementado en mergekit.

La innovacion destacable es el tratamiento de la cabeza de salida. Wicked-Stuff usa embeddings atados (`tie_word_embeddings: true`) mientras que Irrlicht tiene un `lm_head.weight` no atado entrenado por separado. El autor comprobo que `model.language_model.embed_tokens.weight` era identico bit a bit en ambos modelos (diferencia L2 = 0.0), de modo que solo la cabeza de Irrlicht divergia de la tabla base (diferencia L2 = 4.2447). Evaluo tres niveles de retencion en BF16 sobre ficcion creativa de validacion de 4K tokens: merge Karcher 50/50 plano (perplejidad 18.7183 ± 0.7450), injerto al 85% de la cabeza de Irrlicht (18.7993 ± 0.7491) y cabeza de Irrlicht 100% intacta (18.8508 ± 0.7516). Aunque la perplejidad es ligeramente superior con la cabeza intacta, el autor selecciono esta ultima opcion, presumiblemente por fidelidad al comportamiento creativo del modelo original. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO, ya que el modelo es un merge y no un entrenamiento nuevo.

## Capacidades

- Generacion de texto y conversacion multi-turno, orientada a escritura creativa y ficcion.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision incluida en el merge.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Plantilla de chat oficial de Google Gemma 4 (`chat_template.jinja`) incluida.
- Cabeza de salida no atada preservada, lo que puede favorecer estilos de generacion especificos del modelo Irrlicht.

## Casos de uso

- Escritura creativa y ficcion larga: el modelo esta explicitamente orientado a creative-writing y fue evaluado sobre ficcion de 4K tokens; su cabeza no atada preserva el estilo del modelo base Irrlicht, adecuado para relatos, novelas y guiones.
- Asistente conversacional con imagenes: al soportar image-text-to-text, puede describir imagenes, responder preguntas sobre capturas o documentos escaneados y mantener conversaciones multi-turno con contexto visual.
- Generacion de descripciones de producto con imagen: combinando la torre de vision y la generacion de texto, sirve para redactar fichas de producto a partir de fotos.
- Prototipado de narrativa interactiva: la plantilla de chat de Gemma 4 y el enfasis en conversacion permiten construir personajes y dialogos consistentes en aplicaciones de rol o juegos de texto.
- Experimentacion en investigacion sobre merges: el modelo documenta una metodologia reproducible (Karcher Mean con preservacion selectiva de cabeza) que puede servir de referencia para estudiar el efecto de merges en modelos MoE multimodales.
- Evaluacion comparativa de cuantizaciones GGUF: al estar documentada la recomendacion de fijar `output.weight` en Q8_0 o Q6_K, es un caso util para medir el impacto de la cuantizacion en cabezas no atadas.
- Base para fine-tuning de estilo: al conservar una cabeza de salida diferenciada, puede ser punto de partida para ajustes finos orientados a estilo literario o registro concreto.

## Benchmarks y rendimiento

La model card solo reporta perplejidad sobre un conjunto de validacion de ficcion creativa de 4K tokens en BF16, comparando variantes de la cabeza de salida:

| Variante de cabeza de salida | Perplejidad en ficcion 4K |
|---|---:|
| Merge Karcher 50/50 plano (50% cabeza Irrlicht) | 18.7183 ± 0.7450 |
| Injerto al 85% de la cabeza no atada de Irrlicht | 18.7993 ± 0.7491 |
| Cabeza no atada de Irrlicht 100% intacta (seleccionada) | 18.8508 ± 0.7516 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de 26B en bfloat16 requiere del orden de 52 GB solo para pesos, por lo que no cabe en GPUs de consumo en precision completa; en cuantizaciones de 4 bits el requisito se reduce aproximadamente a 13-16 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles. Por tamano, encajaria en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU seria necesario cuantizar a 4-5 bits para caber en tarjetas de 16-24 GB.
- Cabe en consumer GPU: no confirmado; previsiblemente solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria indicada), conversion a GGUF con `convert_hf_to_gguf.py` (el autor confirma que preserva `output.weight` sin ediciones manuales, 659 tensores GGUF), y por tanto llama.cpp y derivados. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Wicked-Irrlicht-Untied-26B-A4B | 26B totales / 4B activos (segun autor) | no disponible | no disponible | Merge Karcher de dos derivados de Gemma 4; cabeza no atada preservada |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B-A4B | no disponible | no disponible | Modelo base; embeddings atados |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B-A4B | no disponible | no disponible | Modelo base; cabeza de salida no atada entrenada por separado |
| Gemma 4 (familia oficial de Google) | no disponible | no disponible | no disponible | Arquitectura original sobre la que se construyen los derivados |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del merge, lo que impide confirmar si el uso comercial esta permitido; conviene revisar las licencias de los modelos base (Gemma 4 de Google y los derivados) antes de usarlo en produccion.
- Modelo derivado de merge, no entrenado desde cero: sus capacidades y sesgos heredan los de los modelos base, y el merge puede introducir degradaciones no medidas fuera del conjunto de validacion de ficcion.
- Evaluacion limitada: solo se reporta perplejidad en ficcion de 4K tokens; no hay datos de razonamiento, codigo, matematicas, multilingue ni vision.
- Longitud de contexto no documentada: no se puede asumir la ventana de contexto de Gemma 4 sin verificarla en la configuracion.
- Riesgo de alucinacion: no evaluado; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Idiomas soportados no disponibles: no hay garantia de calidad multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia: modelo muy reciente y sin validacion de la comunidad.
- La recomendacion de fijar `output.weight` en Q8_0 o Q6_K al cuantizar a GGUF implica que cuantizaciones mas agresivas pueden degradar la fidelidad de la cabeza no atada.

## Enlaces

- Hugging Face: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B
- Modelo base 1: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo base 2: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Paper del metodo Karcher Mean: https://arxiv.org/abs/2603.04972
- Repositorio mergekit: https://github.com/arcee-ai/mergekit

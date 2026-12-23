# nassimjp/Dachai-khial-7B

## Resumen

Qehwa (publicado en el Hub como `nassimjp/Dachai-khial-7B`) es un modelo de lenguaje causal de 7.615.616.512 parametros construido por un desarrollador individual a partir de Qwen2.5-7B, orientado especificamente al pashto pakistani en el dialecto de Peshawar. El entrenamiento se realizo en dos fases: un preentrenamiento continuado (CPT) sobre 3,4 millones de documentos en pashto pakistani limpio y un ajuste supervisado (SFT) sobre 126.519 pares instruccion-respuesta de alta calidad en pashto de Peshawar.

Su relevancia radica en que se presenta como el primer LLM dedicado al pashto pakistani, una lengua con mas de 60 millones de hablantes y practicamente sin cobertura en modelos abiertos de proposito general. El modelo responde en pashto a instrucciones en pashto, ingles y urdu, y se distribuye como modelo fusionado (fully merged) listo para usar con `transformers` estandar, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2, base Qwen/Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de Unsloth usa `max_seq_length = 2048`) |
| Tipos de cuantizacion | 4-bit NF4 con `bitsandbytes` (doble cuantizacion); cuantizaciones GGUF no disponibles |
| Idiomas soportados | ps (pashto, dialecto peshawari), en, ur |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer causal denso de la familia Qwen2, y se somete a dos etapas de entrenamiento. La primera es un preentrenamiento continuado (CPT) sobre 3,4 millones de documentos en pashto pakistani limpio, con el objetivo de adaptar la representacion del idioma al dialecto de Peshawar. La segunda es un ajuste supervisado (SFT) sobre 126.519 pares instruccion-respuesta en pashto de Peshawar, con plantilla de prompt estilo Alpaca (`### Instruction:` / `### Response:`).

Las herramientas declaradas en las etiquetas del modelo son Unsloth y TRL, lo que indica que el SFT se realizo con el stack de fine-tuning eficiente de Unsloth sobre TRL. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio contiene el modelo completamente fusionado, por lo que no requiere librerias adicionales para su uso con `transformers`.

## Capacidades

- Generacion de texto en pashto de Peshawar con caracteres especificos del idioma (ښ ږ ټ ډ ړ ځ).
- Responde en pashto a instrucciones formuladas en ingles y en urdu.
- Conversacion natural en pashto.
- Escritura creativa y poesia en pashto.
- Temas islamicos en pashto.
- Historia, cultura y geografia de KPK (Khyber Pakhtunkhwa).
- Tradiciones y etica del pashtunwali.
- Correccion gramatical en pashto.
- Traduccion de ingles a pashto (y, segun la evaluacion, tambien de urdu a pashto).
- No se declara soporte de tool calling, function calling, modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Atencion al ciudadano en pashto: el modelo puede gestionar consultas en pashto de Peshawar sobre salud, tramites y vida diaria, un ambito en el que la evaluacion del autor reporta un 90 % de acierto en la categoria de salud y vida diaria.
- Traduccion ingles-pashto y urdu-pashto: util para localizar contenidos, avisos o documentacion hacia el pashto pakistani, con un 90 % y un 84 % respectivamente en las categorias de traduccion del benchmark del autor.
- Educacion y divulgacion cultural: generacion de material sobre historia, cultura y geografia de KPK y sobre el pashtunwali, areas evaluadas con un 90 % de acierto.
- Correccion y normalizacion de texto en pashto: revision gramatical y ortografica de textos, incluyendo el uso correcto de caracteres propios del pashto.
- Contenido editorial y creativo: redaccion de poesia y textos creativos en pashto para medios locales o proyectos culturales.
- Asistentes conversacionales en pashto para comunidades de la diaspora: al responder a instrucciones en ingles y urdu con salida en pashto, permite a usuarios no nativos del pashto interactuar con el modelo.
- Investigacion en PLN de bajos recursos: punto de partida para experimentos de adaptacion dialectal, evaluacion de modelos en pashto o generacion de datos sinteticos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 150 pruebas en 15 categorias, revisada por humanos, ejecutada en una A100 de 40 GB. No existe un benchmark estandar publico de pashto, por lo que estas cifras no son directamente comparables con otros modelos.

| Categoria | Resultado |
|---|---|
| Ingles a pashto | 90 % |
| Urdu a pashto | 84 % |
| Salud y vida diaria en pashto | 90 % |
| Cultura e historia | 90 % |
| Geografia y naturaleza | 90 % |
| Media global (15 categorias) | 85,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 15-16 GB para los pesos (el repo ocupa 15,2 GB), mas overhead de activaciones y cache KV.
- VRAM estimada en 4-bit NF4 con `bitsandbytes`: aproximadamente 5-6 GB, lo que permite ejecucion en GPU consumer de 8 GB.
- GPU recomendadas: A100 40 GB (usada por el autor para la evaluacion), H100, o GPUs consumer de 24 GB (RTX 3090, RTX 4090) en bfloat16.
- Cabe en GPU consumer: si, en RTX 3090/4090 a bfloat16 y en GPUs de 8 GB con cuantizacion 4-bit.
- Opciones de despliegue: `transformers` con `accelerate`, `bitsandbytes` para 4-bit, Unsloth para inferencia acelerada (el autor declara hasta 2x mas rapida). El modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`, por lo que es compatible con TGI y con endpoints de inferencia del Hub. No se mencionan soporte de vLLM, llama.cpp ni Ollama ni pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables dedicados al pashto en la informacion proporcionada. El autor afirma que no existe publicamente ningun modelo comparable de pashto pakistani. Como referencia de la misma categoria (modelos base de 7B multilingues), se puede situar frente a su propio modelo base:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qehwa (nassimjp/Dachai-khial-7B) | 7,6 B | no disponible | Pashto pakistani (peshawari), SFT + CPT | Apache 2.0 | Hugging Face |
| Qwen2.5-7B (modelo base) | 7,6 B | no disponible en esta ficha | Multilingue general | Apache 2.0 | Hugging Face |
| Otros modelos dedicados a pashto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que el modelo rinde mejor en pashto pakistani/peshawari y que su rendimiento puede ser inferior en el dialecto pashto afgano.
- La evaluacion se basa en un benchmark propio de 150 pruebas en 15 categorias, sin comparacion con terceros ni validacion externa; las cifras deben tomarse con cautela.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de alucinacion ni evaluaciones de robustez.
- No se documentan sesgos conocidos, pero el entrenamiento esta sesgado hacia contenido pakistani, islamico y cultural de KPK, lo que puede condicionar las respuestas en otros dominios.
- No se declara soporte de tool calling, agentes, vision ni modo de razonamiento; no debe asumirse su disponibilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card incluye referencias a un identificador distinto (`junaid008/qehwa-pashto-llm`) en los ejemplos de codigo, lo que conviene verificar antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni terminos de uso aceptable mas alla de la licencia.
- No se dispone de pesos GGUF ni de cuantizaciones listas para llama.cpp/Ollama, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Dachai-khial-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Identificador alternativo citado en los ejemplos de la model card: https://huggingface.co/junaid008/qehwa-pashto-llm
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl

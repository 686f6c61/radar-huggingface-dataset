# aideven/e2e-docs-qwen3-8b

## Resumen
e2e-docs-qwen3-8b es un ajuste fino completo (full-parameter SFT) de Qwen/Qwen3-8B desarrollado por aideven para responder preguntas sobre la documentacion de E2E Cloud, concretamente las plataformas MyAccount y TIR y sus API. Resuelve el problema de consulta tecnica sobre una base de conocimiento acotada adoptando el estilo de la propia documentacion: pasos numerados para procedimientos, etiquetas de interfaz en negrita y parametros, valores y endpoints entre comillas invertidas.

El modelo mantiene la arquitectura y el tamano del Qwen3-8B original: 8.190.735.360 parametros en bf16 (repositorio de 16,4 GB) y una ventana de contexto operativa de 8192 tokens en las configuraciones de despliegue recomendadas, aunque el entrenamiento se hizo con 2048 tokens. Es relevante porque ejemplifica el patron de adaptar un modelo abierto de 8B a un dominio documental concreto mediante SFT de parametros completos, servible con vLLM desde el propio repositorio y con endpoint compatible con la API de OpenAI.

La model card advierte de forma explicita de que el modelo fue entrenado sobre pares pregunta-respuesta sinteticos y de que sus respuestas no deben tratarse como autoritativas: en la evaluacion del autor puntuo 4 o 5 sobre 5 en aproximadamente el 30 % de las preguntas reservadas y fallo en cerca del 18 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino completo del modelo base Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens en los comandos de despliegue documentados (`--max-model-len 8192`); entrenamiento con 2048 tokens; se sugiere bajarlo a 4096 en GPU de 24 GB |
| Tipos de cuantizacion | bf16 (checkpoint publicado); no se documentan cuantizaciones GGUF, AWQ ni GPTQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; checkpoint estandar de Qwen3) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de parametros completos de Qwen/Qwen3-8B, un transformer decoder-only de 8.190.735.360 parametros. Los pesos se publican en bf16 con el formato estandar de Qwen3, lo que permite cargarlo directamente en transformers y en vLLM (el soporte de Qwen3 en vLLM comenzo en la version 0.8.5; los comandos de la model card se probaron con vLLM 0.11.0 sobre una NVIDIA B200).

El entrenamiento consistio en SFT supervisado sobre el dataset aideven/e2e-cloud-docs-qa, compuesto por pares de pregunta y respuesta sinteticos generados a partir de la documentacion de MyAccount y TIR. La model card no indica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales de alineamiento como RLHF o DPO. El ajuste ensena el estilo de la documentacion (pasos numerados, etiquetas de interfaz en negrita, parametros y endpoints en comillas invertidas) y el modelo no fue entrenado para el modo de razonamiento: la plantilla de chat incluida desactiva el pensamiento por defecto y no es necesario pasar `enable_thinking`.

## Capacidades
- Generacion de texto conversacional en ingles orientada a documentacion tecnica.
- Respuesta a preguntas sobre las plataformas MyAccount y TIR de E2E Cloud y sus API, con formato de procedimiento paso a paso.
- Reproduccion del estilo de la documentacion: pasos numerados, etiquetas de interfaz en negrita y parametros, valores y endpoints en comillas invertidas.
- Conversaciones multiturno mediante plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Servicio del modelo con vLLM en modo servidor OpenAI-compatible e inferencia por lotes sin servidor.
- Modo de pensamiento desactivado por defecto en la plantilla de chat incluida; el modelo no fue entrenado para pensar.
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades multimodales (vision, audio) y multilingues: no disponibles; el modelo esta documentado solo para ingles.

## Casos de uso
- Asistente de documentacion en un portal de producto: actuaria como capa conversacional sobre las guias de MyAccount y TIR, devolviendo procedimientos numerados. Es adecuado por el ajuste especifico al estilo y al vocabulario de estas dos plataformas.
- Primer nivel de soporte tecnico: gestionaria preguntas frecuentes sobre creacion de proyectos, lanzamiento de notebooks o adjuntado de volumenes de bloque, siempre con temperatura 0 y el prompt de sistema con el que fue entrenado.
- Integracion en RAG sobre la documentacion viva: la model card recomienda explicitamente combinarlo con recuperacion sobre las guias actualizadas y enlazar al usuario a las paginas fuente, ya que el modelo conoce la estructura pero falla en hechos concretos.
- Generacion de borradores de documentacion: redactaria guias internas o notas de version siguiendo el formato de pasos numerados, negritas y backticks, que despues revisaria un editor humano.
- Evaluacion comparativa de SFT de dominio: sirve como referencia reproducible (dataset, prompt de sistema, temperatura 0, despliegue vLLM) para medir cuanto aporta un ajuste fino completo sobre un Qwen3-8B en una tarea documental acotada.
- Clasificacion y enrutado de consultas de soporte en un pipeline mayor: al estar servido con endpoint OpenAI-compatible, puede encadenarse con otros servicios para responder solo las consultas de producto y derivar el resto.
- Procesamiento por lotes de preguntas frecuentes: mediante la API offline de vLLM (`LLM.chat` con `SamplingParams(temperature=0)`), generando respuestas candidatas a partir de listas de preguntas de usuarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es la del propio autor sobre el conjunto reservado, sin cifras de referencia:

| Metrica (evaluacion del autor) | Resultado |
|---|---|
| Preguntas reservadas con puntuacion de 4 o 5 sobre 5 | Aproximadamente el 30 % |
| Preguntas reservadas con respuesta incorrecta | Aproximadamente el 18 % |
| Comparacion con MMLU, HumanEval, GSM8K u otros | No disponible |

## Requisitos de hardware
- VRAM estimada en bf16: el repositorio ocupa 16,4 GB, por lo que se necesita una GPU con 24 GB o mas para cargar los pesos y dejar margen para la cache KV; la model card recomienda reducir `--max-model-len` a 4096 en GPU de 24 GB.
- GPUs recomendadas: L4 o A10G de 24 GB para contexto corto; A100, H100, H200 o B200 para rendimiento; los comandos documentados se probaron en una NVIDIA B200 con vLLM 0.11.0.
- Despliegue multi-GPU: con dos GPU menores se usa `--tensor-parallel-size 2`.
- Cabe en GPU de consumo: no se documenta soporte en GPU de consumo; con 16,4 GB de pesos en bf16 no es viable en tarjetas de 16 GB o menos y no se publican cuantizaciones GGUF ni AWQ para llama.cpp u Ollama.
- Opciones de despliegue: vLLM 0.11.0 (servidor OpenAI-compatible via `vllm serve`, Docker `vllm/vllm-openai:v0.11.0` y Slurm con Pyxis/enroot) e inferencia offline con la API `LLM`. La libreria transformers tambien aparece como libreria del modelo.
- Ajustes de servicio documentados: `--gpu-memory-utilization 0.90`, `--max-num-seqs 64` para limitar picos de memoria con carga alta y `--api-key` para exigir cabecera Bearer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aideven/e2e-docs-qwen3-8b | 8.190.735.360 | 8192 tokens en el despliegue documentado (2048 en entrenamiento) | SFT completo sobre documentacion de E2E Cloud (MyAccount y TIR) | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en la informacion disponible |
| Qwen/Qwen3-8B (modelo base) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo generalista de proposito multiple | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de 8B ajustados para asistencia documental | No disponible | No disponible | Dominio especifico | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion: el modelo fue entrenado sobre pares de pregunta y respuesta sinteticos, conoce la estructura y el estilo de la documentacion pero incurre en errores de hechos concretos; el autor indica que fallo en aproximadamente el 18 % de las preguntas reservadas y solo acerto con 4 o 5 sobre 5 en cerca del 30 %.
- Uso en produccion: las respuestas no deben considerarse autoritativas; se recomienda combinarlo con recuperacion sobre la documentacion viva (RAG) y enlazar al usuario a las paginas fuente.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Prompt de sistema obligatorio: las peticiones deben incluir el prompt de sistema con el que se entreno (asistente de documentacion de E2E Cloud para MyAccount y TIR) y usar temperatura 0, que es la configuracion de evaluacion.
- Modo de razonamiento: el modelo no fue entrenado para pensar; no debe asumirse razonamiento multi-paso elaborado ni fiarse de la calidad fuera del dominio documental.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Ambito: el conocimiento esta restringido a las plataformas MyAccount y TIR de E2E Networks; las preguntas fuera de ese dominio no estan cubiertas.
- Licencia: Apache 2.0, sin restricciones adicionales declaradas para uso comercial en la informacion disponible; el modelo base Qwen/Qwen3-8B tiene su propia licencia que conviene verificar.
- Adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de su calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aideven/e2e-docs-qwen3-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: aideven/e2e-cloud-docs-qa (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Documentacion de E2E Cloud: https://docs.e2enetworks.com

# mseo3/klear8b-planswap-pcdpo-h256-sft-v1-final

## Resumen

klear8b-planswap-pcdpo-h256-sft-v1-final es un ajuste fino por preferencias (DPO) del modelo mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, publicado por el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo parte de una familia Qwen3 (etiqueta qwen3 en el repositorio) con 8.190.735.360 parámetros en formato safetensors (bf16), lo que lo situa en la franja de 8B. El objetivo declarado del entrenamiento es alinear la generacion de un "plan" previo con el cuerpo de respuesta que le sigue, mediante pares construidos por intercambio de planes (plan swap).

El entrenamiento aplica DPO con contraste de planes (pcdpo) durante 169 pasos sobre 5.427 pares verificados por un juez, usando beta 2.0, learning rate constante de 1e-6 y 32 pares por paso. La innovacion principal es que la perdida DPO se calcula solo sobre los primeros 256 tokens del cuerpo de respuesta tras la cabecera de plan, de modo que el modelo aprende a que el contenido generado sea coherente con el plan que lo precede. El modelo de referencia e inicializacion es el checkpoint s800 del autor.

Se trata de un modelo experimental de investigacion, con muy poca traccion en la comunidad (23 descargas, 0 likes) y sin model card publica mas alla de la descripcion tecnica del run de entrenamiento. No se documentan idiomas soportados, pipeline ni resultados de evaluacion, por lo que su uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun etiqueta del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez se etiqueta como qwen3 y contiene 8,19 mil millones de parametros en bf16. El ajuste consiste en una fase de DPO con contraste de planes (pcdpo) sobre el checkpoint s800, que actua tanto como inicializacion como modelo de referencia. Los pares de preferencia se generan tomando el mismo cuerpo de respuesta verificado por un juez y emparejandolo con el plan que realmente lo precede (elegido) frente a un plan de contraste (rechazado), lo que ensena al modelo a condicionar el contenido al plan declarado.

El entrenamiento se ejecuto en 4 nodos con GPU H200 (configuracion brewster), con FSDP para el reparto de pesos y fusion posterior a formato Hugging Face mediante verl.model_merger en CPU. Hiperparametros clave: beta 2.0, learning rate 1e-6 constante, normalizacion de la perdida DPO por media (plan_dpo_norm=mean) y computo sobre tokens de respuesta (plan_dpo_tokens=response), sin termino KL, 32 pares por paso, 1 epoca equivalente a 169 pasos. La perdida se restringe a los primeros 256 tokens del cuerpo tras la cabecera de plan (arm h256), lo que focaliza el aprendizaje en la coherencia plan-cuerpo en la fase inicial de la respuesta. El codigo del run es mopdRL 8d0c8da5 (train_plan_format_grpo.sh con replay de agente de respuesta fija).

## Capacidades

- Generacion de texto autoregresiva propia de un modelo Qwen3 de 8B, condicionada a la produccion de un plan previo estructurado.
- Alineacion plan-respuesta: el modelo ha sido entrenado para que el cuerpo de la respuesta sea coherente con el plan que lo precede, lo que favorece el razonamiento multi-paso explicito.
- Razonamiento estructurado: la cabecera de plan sugiere un formato de descomposicion de tareas antes de la respuesta final.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la model card; se heredarian, en su caso, del modelo base Qwen3.
- Tool calling / function calling: no documentado.
- Soporte de agentes: el run de entrenamiento usa un agente de respuesta fija (fixed_response_agent), lo que sugiere un pipeline orientado a entornos agénticos, aunque no se detalla el soporte final.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados.

## Casos de uso

- Investigacion en alineacion plan-respuesta: el modelo sirve como banco de pruebas para estudiar como el DPO con contraste de planes afecta a la coherencia entre descomposicion y ejecucion de tareas, comparando con el checkpoint s800 de referencia.
- Generacion de respuestas con planificacion explicita: en asistentes tecnicos donde se requiere que el modelo exponga primero un plan y luego lo ejecute de forma consistente, el ajuste h256 refuerza la fidelidad de los primeros 256 tokens del cuerpo.
- Razonamiento multi-paso en dominios acotados: para tareas de resolucion de problemas donde la traza de plan es auditable, el modelo permite inspeccionar la coherencia entre plan y pasos ejecutados.
- Evaluacion de metodologias DPO: util para replicar o comparar variantes de DPO (con y sin contraste de planes, distintas ventanas de perdida) en un tamano de 8B desplegable en hardware moderado.
- Fine-tuning posterior como base: al estar en safetensors bf16 y licencia Apache 2.0, puede servir de punto de partida para SFT adicional en dominios especificos con requisitos de trazabilidad de plan.
- Despliegue experimental en pipelines de investigacion: con 16,4 GB de pesos en bf16, se puede servir en una GPU de 24 GB o superior para experimentos internos, siempre con validacion propia de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta hiperparametros del entrenamiento (beta 2.0, lr 1e-6, 169 pasos, 5.427 pares) y no incluye metricas de evaluacion como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos; con cache KV y overhead de serving, prever 20-24 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos, aunque no se publican pesos cuantizados oficiales.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB de pesos, si se generan GGUF/AWQ propias.
- GPU recomendadas para entrenamiento o inferencia de referencia: H200 (usadas en el run), A100 80 GB y H100 80 GB para servir con contexto largo.
- GPU consumer: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 (16-24 GB) con cuantizacion.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp u Ollama si se generan pesos GGUF; transformers para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-sft-v1-final | 8,19B | no disponible | Apache 2.0 | Hugging Face (23 descargas) | Ajuste DPO experimental sobre Qwen3 8B |
| Qwen3 8B (upstream) | ~8B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Base de la familia; referencia de capacidades generales |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19B | no disponible | Apache 2.0 | Hugging Face | Checkpoint base e inicializacion del DPO |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: sin benchmarks publicados ni evaluacion independiente; la calidad real no esta verificada.
- Traccion minima en la comunidad (23 descargas, 0 likes) y sin model card detallada mas alla del run de entrenamiento.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue solido.
- Longitud de contexto no especificada; el ajuste se limita a los primeros 256 tokens del cuerpo, por lo que la alineacion plan-respuesta puede degradarse en respuestas largas.
- Riesgo de alucinacion inherente a los modelos de 8B, agravado por la ausencia de evaluacion de fidelidad.
- Sesgos desconocidos: no se documenta composicion del dataset de preferencias ni proceso de filtrado de sesgos.
- Uso comercial permitido por Apache 2.0, pero sin garantias del autor; conviene auditar antes de integrar en produccion.
- El modelo depende de un formato de plan concreto (cabecera de plan seguida de cuerpo); fuera de ese formato el comportamiento puede ser impredecible.
- Sin pesos cuantizados oficiales publicados; cualquier cuantizacion debe validarse contra el modelo en bf16.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-sft-v1-final
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Repositorio de codigo mopdRL: no disponible como enlace publico (referencia interna 8d0c8da5)
- Paper o blog: no disponible
- Demo: no disponible

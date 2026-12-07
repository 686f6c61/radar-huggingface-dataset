# Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora

## Resumen

agent3-qwen3-4b-intent-lora es un adaptador LoRA (con entrenamiento en QLoRA de 4 bits) publicado por el grupo Agentic-AI-Group-8 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion es actuar como clasificador de intenciones para un asistente de escrow por hitos (milestone escrow assistant) llamado Accord Agent 3: recibe el mensaje del usuario junto con el estado del contrato y devuelve un objeto JSON con la intencion detectada, el identificador de hito afectado y el idioma normalizado de salida.

Se trata de un piloto muy acotado: el adaptador se entreno sobre 24 ejemplos de entrenamiento y 5 de validacion, todos derivados de un unico acuerdo de desarrollo. El repositorio contiene unicamente los pesos del adaptador PEFT (0,1 GB), no los pesos fusionados. El autor remite a una version formal posterior (500 ejemplos) y a un modelo fusionado en BF16 para uso directo en Transformers.

Su relevancia es principalmente metodologica: demuestra el flujo completo de adaptacion de un modelo Instruct de 4B a una tarea de clasificacion estructurada con recursos minimos (una sola RTX 3090, rango 16, tres epocas). No obstante, sus propios resultados de validacion no constituyen una medida de generalizacion, ya que el conjunto de validacion mide ajuste al mismo acuerdo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de rango 16 |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 0,1 GB (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; pesos del adaptador en safetensors (BF16 en el modelo fusionado formal) |
| Idiomas soportados | en, es, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento utilizo LoRA de rango 16 con cuantizacion 4-bit NF4 sobre una unica RTX 3090, tasa de aprendizaje 0,0001 y cuatro ejemplos por actualizacion del optimizador. Con 24 ejemplos de entrenamiento y tres epocas se produjeron 18 actualizaciones del optimizador.

El dataset piloto partio de 11 semillas etiquetadas que cubren ocho intenciones (query, deposit, acceptMilestone, submitDelivery, requestChanges, claimMilestone, unsupported, unclear) sobre un unico acuerdo de desarrollo. Cuatro semillas adaptaron situaciones de tres paginas de ayuda de Upwork y siete fueron generadas. Un generador de candidatos reescribio las peticiones en ingles, espanol y chino, reteniendo 29 peticiones y descartando cuatro por redaccion demasiado similar. La division se hizo por semilla para evitar fuga entre variantes: dos semillas aportaron las cinco peticiones de validacion y el resto los 24 ejemplos de entrenamiento. Cada fila contiene el system prompt de produccion, un turno de usuario que combina la peticion con el estado del contrato y una etiqueta JSON del asistente. No se documenta RLHF ni DPO; el ajuste es supervisado sobre etiquetas estructuradas.

## Capacidades

- Clasificacion de intenciones en ocho categorias predefinidas para peticiones de escrow.
- Extraccion del identificador de hito (milestoneId) a partir de referencias del lenguaje natural, incluidas referencias indirectas como "beta" para el segundo hito.
- Normalizacion del idioma de salida (en, es, zh) dentro del JSON generado.
- Generacion de salida estructurada en JSON con las claves kind, milestoneId y language.
- Manejo de peticiones ambiguas (unclear) y de acciones no soportadas (unsupported).
- Capacidad multilingue limitada a ingles, espanol y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Clasificacion de peticiones en asistentes de escrow: el adaptador recibe el mensaje y el estado del contrato y devuelve la intencion y el hito afectado, de modo que la aplicacion pueda aplicar reglas fijas antes de que el usuario confirme una transaccion.
- Enrutamiento de consultas de saldo: preguntas como "How much is in escrow?" se clasifican como query con milestoneId nulo, lo que permite dirigirlas a un modulo de solo lectura sin riesgo de ejecutar acciones.
- Deteccion de aprobaciones de hitos: mensajes de aceptacion se mapean a acceptMilestone con el identificador correcto, habilitando un flujo de confirmacion con validacion previa del estado.
- Gestion de entregas y solicitudes de cambios: submitDelivery y requestChanges permiten separar el handoff del proveedor de las peticiones de revision del cliente en un mismo hilo conversacional.
- Filtrado de acciones no soportadas: la categoria unsupported permite rechazar peticiones fuera del alcance del contrato antes de llegar a la logica de negocio.
- Normalizacion de idioma en pipelines multilingues: la etiqueta language permite enrutar la respuesta al recurso de idioma adecuado en ingles, espanol o chino.
- Base para prototipos de clasificacion estructurada: el flujo QLoRA con 24 ejemplos y una RTX 3090 sirve como plantilla para validar rapidamente una tarea de extraccion JSON sobre un modelo Instruct de 4B.

## Benchmarks y rendimiento

El autor solo publica perdida de validacion sobre los cinco ejemplos del piloto, no exactitud retenida.

| Checkpoint | Perdida media en los 5 ejemplos de validacion |
|---|---:|
| Antes del entrenamiento | 1,1342 |
| Epoca 1 | 0,0198 |
| Epoca 2 | 0,0000 (redondeado) |
| Epoca 3 | 0,0000 (redondeado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion 32/80/40 entre Qwen base, LoRA formal v1 y GPT alojado corresponde a la version formal posterior, no a este adaptador piloto.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se aplica sobre Qwen3-4B-Instruct-2507; en BF16 el modelo base ronda los 8 GB de pesos, a los que se suma el adaptador (0,1 GB). En cuantizacion 4-bit el conjunto cabe en aproximadamente 3-4 GB.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3090 con QLoRA 4-bit NF4. Para inferencia son suficientes GPU consumer con 8 GB o mas en BF16 y con 4-6 GB en 4-bit.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: Transformers con PEFT (flujo documentado con transformers==4.57.6, accelerate y peft), vLLM y TGI tras fusionar el adaptador, y llama.cpp/Ollama si se convierte a GGUF el modelo fusionado. El repositorio solo contiene el adaptador, por lo que requiere cargar el base por separado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent3-qwen3-4b-intent-lora (este) | 4B base + LoRA r16 | no disponible | Clasificador de intenciones de escrow, 24 ejemplos | no disponible | Adaptador PEFT en HF |
| agent3-qwen3-4b-intent-merged-formal-v1 | 4B | no disponible | Version fusionada BF16 del modelo formal (500 ejemplos) | no disponible | Pesos completos en HF |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo Instruct generalista, sin ajuste a la tarea | no disponible | Pesos completos en HF |
| GPT alojado (referencia del autor) | no disponible | no disponible | Modelo propietario usado como baseline en la evaluacion formal | propietaria | API |

La comparacion directa con alternativas de la misma categoria (clasificadores de intenciones especializados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un unico acuerdo de desarrollo: la generalizacion a otros contratos, dominios o esquemas de hitos no esta demostrada.
- El conjunto de validacion mide ajuste al mismo acuerdo; no hay medida de exactitud retenida para estos pesos.
- La perdida de validacion de 0,0000 en las epocas 2 y 3 es senal de sobreajuste severo con 24 ejemplos, no de rendimiento real.
- Solo cubre ocho intenciones predefinidas; cualquier accion fuera de ese conjunto debe caer en unsupported o unclear.
- Idiomas limitados a en, es y zh; no se documenta comportamiento en otras lenguas.
- Licencia no disponible: no puede confirmarse el uso comercial del adaptador ni del modelo base sin consultar sus terminos.
- Riesgo de alucinacion en la generacion de JSON: el autor indica que la aplicacion valida la prediccion y comprueba el estado del escrow antes de permitir confirmaciones, por lo que el modelo no debe usarse como unica barrera de seguridad.
- El repositorio solo contiene el adaptador; requiere descargar el modelo base con revision fijada (cdbee75f17c01a7cc42f958dc650907174af0554) y el adaptador con revision 7a39c12473f70ffceb973afbf44b8cadd5415a90.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version formal v1 (model card): https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1
- Modelo fusionado BF16 formal v1: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-merged-formal-v1
- Original personal del adaptador: https://huggingface.co/luyuanxu/agent3-qwen3-4b-intent-lora
- Notas de entrenamiento del piloto: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/finetune/agent3/PILOT_TRAINING.md
- Filas de entrenamiento originales: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/f0e6ef8/finetune/agent3/data/train.jsonl
- Filas de validacion originales: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/f0e6ef8/finetune/agent3/data/valid.jsonl

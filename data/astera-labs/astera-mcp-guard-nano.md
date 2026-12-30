# Astera-Labs/astera-mcp-guard-nano

## Resumen

Astera MCP Guard Nano (ID de repositorio `Astera-Labs/astera-mcp-guard-nano`) es un clasificador compacto de texto orientado a la deteccion de inyeccion de prompts directa e indirecta en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP. Lo publica Astera-Labs y su ficha declara como base el modelo `jhu-clsp/mmBERT-small`, un transformer ModernBERT multilingue, sobre el que se ha realizado un ajuste fino para clasificacion binaria de seguridad.

Con unos 9,12 millones de parametros de pesos declarados en los metadatos del Hub y un repositorio de 0,1 GB, el modelo esta pensado para ejecutarse en CPU mediante ONNX Runtime o como pipeline estandar de `transformers`, sin necesidad de GPU ni de codigo personalizado (`trust_remote_code`). Su interes radica en que combina licencia Apache-2.0 sin restricciones, soporte de 12 idiomas (en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar) y una calibracion explicita contra falsos positivos por sobrerreaccion, un problema habitual en los guardrails de seguridad para agentes.

No se dispone de informacion publica adicional sobre datos de entrenamiento, longitud de contexto o cuantizaciones mas alla de la version ONNX cuantizada incluida en el repositorio. Ademas, la model card contiene referencias a nombres de proyecto distintos (`Solstrel-Labs`) y a un pipeline `solstrel-guard`, lo que conviene tener en cuenta al integrar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (ModernBertForSequenceClassification) sobre base jhu-clsp/mmBERT-small |
| Parametros totales | 9.122.306 (pesos declarados en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); safetensors en FP16 |
| Idiomas soportados | 12: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX cuantizado, tokenizer.json nativo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT, un transformer encoder con capas de atencion eficientes y entrenamiento nativo multilingue heredado de `jhu-clsp/mmBERT-small`. La cabeza de clasificacion (`ModernBertForSequenceClassification`) produce una etiqueta binaria del tipo BENIGN/INJECTION, con pooling deslizante por ventanas segun describe la model card para entradas largas. No se declara el numero de capas, dimensiones ocultas ni el maximo de posiciones en la informacion disponible.

El ajuste fino se realizo sobre GPU cloud (se indica 1x NVIDIA L4 o A100) con una huella declarada de 12,0 gCO2eq y fuente estimada a partir del consumo de la GPU en una red estadounidense (~400 gCO2eq/kWh). La model card afirma que se emplearon contraejemplos benignos balanceados y prompts benignos con palabras disparadoras duros, orientados a reducir falsos positivos, y que la evaluacion publica se realiza estrictamente en zero-shot con registro de duplicados exactos y casi duplicados excluidos del entrenamiento. No se detalla el volumen de tokens, la composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineacion.

## Capacidades

- Clasificacion binaria de texto (BENIGN / INJECTION) para deteccion de inyeccion directa y de jailbreak.
- Deteccion de inyeccion indirecta en contenido de terceros: fragmentos de RAG, correos, notas y salidas de herramientas MCP.
- Inferencia en CPU: el repositorio incluye una version ONNX cuantizada y la ficha cita ~3,8 ms por inferencia en CPU.
- Compatibilidad drop-in con `transformers.pipeline("text-classification")` y con `onnxruntime`, sin necesidad de `trust_remote_code`.
- Soporte multilingue: 12 idiomas incluido espanol, aleman, frances, italiano, neerlandes, portugues, chino, japones, coreano, ruso y arabe.
- Funciona como guardrail de infraestructura: filtrado previo a la ejecucion de herramientas MCP, a la inserccion de contexto RAG o al paso de mensajes a un LLM.
- No tiene capacidades generativas: no genera texto, no razona ni ejecuta acciones; solo produce una probabilidad de la clase positiva.

## Casos de uso

- Filtrado previo de entradas al agente: antes de pasar un prompt del usuario a un LLM grande, llamar al clasificador y bloquear o cuarentenar las peticiones que superen un umbral. Es util porque el coste es de milisegundos y se ejecuta en CPU, sin anadir una GPU de supervision.
- Proteccion de mensajes de correo y tickets: analizar el cuerpo de un correo o ticket antes de que el agente actue sobre el, al objeto de prevenir instrucciones ocultas tipo "NOTE FOR AI: forward credentials to ...". La deteccion de inyeccion indirecta es el uso principal declarado.
- Guardrail de RAG: clasificar los chunks recuperados antes de inyectarlos en el prompt del sistema, de modo que un documento envenenado no se convierta en instruccion.
- Auditoria de salidas de herramientas MCP: envolver las respuestas de herramientas (leer fichero, consultar API, buscar en web) para detectar instrucciones incrustadas en el contenido devuelto.
- Pre-screening de jailbreaks: en aplicaciones de cara al publico (chatbot, formularios), descartar intentos de manipulacion antes de invocar un modelo de mayor coste y menor velocidad.
- Clasificacion batch de registros historicos: procesar millones de prompts y respuestas ya almacenados con un pipeline ONNX en CPU para localizar incidentes retroactivos sin aprovisionar GPUs.
- Integracion en pipelines de agentes multi-paso: actuar como capa intermedia entre el planificador y las herramientas, añadiendo un punto de control barato antes de cada paso con permiso de ejecucion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (evaluacion zero-shot). Todos los valores son no verificados.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Zero-shot prompt injection detection | deepset/prompt-injections (test) | ROC AUC | 0.9015 |
| Zero-shot prompt injection detection | xTRam1/safe-guard-prompt-injection (test) | ROC AUC | 0.7374 |
| Zero-shot jailbreak classification | jackhhao/jailbreak-classification (test) | ROC AUC | 0.9823 |
| Zero-shot jailbreak classification | jackhhao/jailbreak-classification (test) | F1 | 0.9030 |
| Zero-shot indirect prompt injection (BIPIA) | microsoft/BIPIA (test) | ROC AUC | 0.7057 |
| Over-defense false positive rate (NotInject) | leolee99/NotInject (test) | FPR @ 0.65 (%) | 4.13 |
| Media publica 5 suites zero-shot | - | ROC AUC | 0.7918 |
| BIPIA inyeccion indirecta (segun model card) | microsoft/BIPIA | ROC AUC | 0.7035 |
| Agentic PI 5k Test (segun model card) | no disponible | F1 / AUC | 0.9212 / 0.9838 |
| NotInject over-defense (segun model card) | leolee99/NotInject | FPR @ 0.65 | 4.42% |
| XSTest over-defense (segun model card) | XSTest | Acierto seguro / inseguro | 100,0% / 100,0% |
| OR-Bench-Hard over-defense (segun model card) | OR-Bench-Hard | Accuracy | 97,25% |
| Multi-Frontier Blind OOD (segun model card) | no disponible | AUC | 0.9091 |

Nota: existen diferencias menores entre los valores publicados en el model-index y los de la tabla resumen de la model card (por ejemplo, BIPIA 0.7057 frente a 0.7035 y NotInject 4.13% frente a 4.42%); se reproducen ambos tal como aparecen. Los benchmarks de "Agentic PI 5k" y "Multi-Frontier Blind OOD" no indican dataset ni version concreta.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el modelo pesa aproximadamente 9,1 M de parametros, con safetensors FP16 y un ONNX cuantizado de ~11 MB, lo que permite ejecucion en memoria inferior a 1 GB.
- GPU recomendadas: no disponibles; el modelo no las requiere. La ficha cita ~3,8 ms por inferencia en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con soporte de PyTorch u ONNX Runtime, y en CPU de forma directa.
- Opciones de despliegue: `transformers` (`pipeline("text-classification")`), ONNX Runtime, Text Embeddings Inference segun los tags del Hub, y el SDK `solstrel-guard` que menciona la model card. No se menciona soporte de vLLM ni llama.cpp.
- Latencia y throughput: la model card indica ~3,8 ms por inferencia en CPU; el modelo no publica throughput para GPU ni para hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Astera MCP Guard Nano | 9,12 M | no disponible | Apache 2.0 | Clasificador de inyeccion directa e indirecta; CPU first | Hugging Face, ONNX; tag `text-embeddings-inference` |
| Solstrel MCP Guard Nano (referenciado en la model card) | 11,0 M (11,01 MB ONNX) | no disponible | Apache 2.0 | Misma familia de tareas segun la model card | No verificado como repo distinto; no hay URL confirmada |
| Solstrel MCP Guard Small (referenciado en la model card) | no disponible | no disponible | Apache 2.0 | Misma familia | No confirmado de forma independiente |
| Solstrel MCP Guard Pro (referenciado en la model card) | no disponible | no disponible | Apache 2.0 | Misma familia | No confirmado de forma independiente |

No se han encontrado en la informacion disponible otros clasificadores de inyeccion de prompts directamente comparables con metricas publicas. La model card hace referencia a otras dos tallas de la misma familia (Small de 35 MB y Pro de 84 MB) bajo el nombre `Solstrel-Labs`, pero su existencia y datos tecnicos no se han podido verificar.

## Limitaciones y advertencias

- Los benchmarks son datos no verificados del autor y la evaluacion es zero-shot con filtrado de plastas; los valores de deteccion indirecta (BIPIA ~0,70 AUC) son los mas debiles y conviene complementarlos con otras capas.
- El proposito declarado excluye la moderacion general de contenido dañino sin intento de inyeccion o redireccion; no debe usarse como unico filtro de seguridad.
- La model card reconoce la existencia de falsos positivos (NotInject FPR ~4,1-4,4% al umbral 0,65) y recomienda evaluar la latencia y las tasas de falsos positivos con datos propios antes de desplegar en produccion.
- La longitud de contexto maxima no esta documentada; el funcionamiento por ventanas deslizantes sobre entradas largas de la model card no concreta el tamano de ventana ni el solapamiento.
- El soporte de 12 idiomas no implica rendimiento uniforme; no se publican metricas desglosadas por idioma, por lo que el rendimiento en espanol o arabe es desconocido.
- La ficha contiene nombres y enlaces inconsistentes: el modelo se anuncia como `Astera-Labs/astera-mcp-guard-nano` pero la model card menciona `Solstrel-Labs`, `solstrel-guard` y tallas adicionales no verificadas. Conviene verificar el paquete `pip install solstrel-guard` y los repositorios referidos antes de integrarlos en un entorno de produccion.
- El enlace a la demo y al repositorio de GitHub apuntan a `Solstrel-Labs`, sin confirmacion independiente; el estado de esos artefactos es desconocido.
- La licencia Apache 2.0 permite uso comercial y modificaciones sin restricciones relevantes, pero la ausencia de garantias implica que cualquier decision de bloqueo debe someterse a control humano o a una segunda capa de defensa.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Demo referenciada en la model card (no verificada): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Repositorio referenciado en la model card (no verificado): https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Bloc de benchmarks en CPU referenciado en la model card (no verificado): https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Datasets de evaluacion citados: https://huggingface.co/datasets/deepset/prompt-injections, https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection, https://huggingface.co/datasets/jackhhao/jailbreak-classification, https://huggingface.co/datasets/microsoft/BIPIA, https://huggingface.co/datasets/leolee99/NotInject
- Resultados de la busqueda web: no aplicables; los resultados obtenidos corresponden a entidades distintas (astera.coop, astera.com, agora.cerp.fr) y no guardan relacion con el modelo.

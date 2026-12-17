# ibm-granite/granite-switch-4.2-preview

## Resumen

Granite Switch 4.2 8B Preview es un modelo de lenguaje modular desarrollado por IBM dentro de la familia Granite. Su particularidad es que compone en un unico checkpoint un modelo base (`granite-4.2-8b`, 8.000 millones de parametros y 128.000 tokens de contexto), un adaptador Shadow Residual denominado `guardian-core` y once sondas de activacion (probes) lineales. El adaptador y las sondas se activan bajo demanda mediante tokens de control en la plantilla de chat, de modo que un mismo endpoint alojado puede alternar entre generacion de lenguaje natural, juicios de seguridad y clasificacion rapida de una sola etiqueta.

La propuesta resuelve un problema operativo habitual en despliegues de LLM: evitar levantar varios modelos especializados (uno generativo, otro juez, otros clasificadores) para tareas de moderacion, deteccion de alucinaciones, enrutado de peticiones o control de privacidad. Con Granite Switch, todas esas funciones comparten pesos y servidor, lo que reduce huella de memoria y complejidad de infraestructura.

Es relevante ahora porque el modelo base es de tipo razonador, con etiquetas think activadas por defecto y desactivables mediante `enable_thinking=False`, y porque la licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La version 4.2 sustituye los adaptadores aLoRA de la 4.1 por un Shadow Residual y anade once sondas nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `granite-4.2-8b`) con adaptador Shadow Residual y 11 sondas de activacion lineales |
| Parametros totales | 8.000 millones (modelo base); numero exacto de parametros del adaptador y las sondas no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `bfloat16`) |
| Idiomas soportados | No disponible; existe una sonda de seguridad multilingue, pero el listado de idiomas no se detalla |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo se construye sobre `ibm-granite/granite-4.2-8b`, un transformer de 8.000 millones de parametros con 128.000 tokens de ventana de contexto y modo de razonamiento que emplea la plantilla ChatML (`<|im_start|>` / `<|im_end|>`) junto con un bloque de etiquetas think. Sobre esa base se anaden 12 ranuras: un adaptador Shadow Residual llamado `guardian-core` y once sondas de activacion. El Shadow Residual ejecuta una segunda corriente de adaptador a traves de las mismas capas, en paralelo a una corriente base congelada, a diferencia de los adaptadores aLoRA empleados en Granite Switch 4.1.

Las sondas son cabezas lineales pequenas aplicadas sobre un estado oculto concreto; no son generadores. Cada peticion dispara una sonda y recibe exactamente una palabra de etiqueta. El adaptador `guardian-core`, en cambio, es generativo: evalua una conversacion frente a criterios en texto libre (dano, fundamentacion, alucinacion en llamadas a funciones o criterios propios) y responde con un veredicto JSON de si o no. La seleccion de adaptador o sonda se realiza por peticion con `chat_template_kwargs={"adapter_name": ...}`; sin ese parametro se ejecuta el modelo base puro sobre los mismos pesos y servidor.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO para esta version.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (bloque de etiquetas think) y desactivable mediante `enable_thinking=False`.
- Juicio generativo de conversaciones frente a criterios en texto libre con `guardian-core`, devolviendo un veredicto JSON de si o no.
- Clasificacion de seguridad en ingles (`safety_guard_en_probe`) y multilingue (`safety_guard_multilingual_probe`), con etiquetas `unsafe` / `safe`.
- Evaluacion de respondibilidad: determina si una pregunta puede contestarse con los documentos aportados (`answerability_probe`).
- Deteccion de alucinacion en la ultima respuesta del asistente (`hallucination_detection_probe`).
- Deteccion de alucinacion en llamadas a herramientas (`tool_hallucination_probe`).
- Medida de relevancia del contexto aportado respecto a la consulta (`context_relevance_probe`).
- Deteccion de informacion privada en el contexto (`context_privacy_probe`).
- Deteccion de sicofancia: si la ultima respuesta del asistente acepto una vision erronea del usuario (`sycophancy_probe`).
- Enrutado de peticiones a seis categorias de habilidad: `reason`, `math`, `code`, `lang`, `data`, `follow` (`category_routing_probe`).
- Enrutado fino de peticiones matematicas a `gcd`, `matrix`, `solve`, `stats`, `std`, `var` o `none` (`math_routing_probe`).
- Enrutado de subtareas con 18 etiquetas (`subtask_routing_probe`), incluida generacion de codigo, resumen, formato, ortografia y otros.
- Lectura de puntuaciones por etiqueta mediante logprobs, habilitando `--max-logprobs 20` en vLLM para cubrir las sondas de hasta 18 etiquetas.
- Separacion del bloque de razonamiento en `reasoning_content` mediante el parser `granite_thinking_parser.py` incluido en el repositorio.

## Casos de uso

- Moderacion de contenido en produccion: `safety_guard_en_probe` y `safety_guard_multilingual_probe` clasifican conversaciones como seguras o no seguras con una sola etiqueta, evitando desplegar un segundo modelo dedicado a moderacion y compartiendo endpoint con el generador.
- RAG con control de calidad: antes de generar, `answerability_probe` indica si la pregunta es respondible con los documentos recuperados; despues de generar, `hallucination_detection_probe` marca si la respuesta contiene contenido inventado. Ambas comprobaciones se lanzan sobre el mismo servidor vLLM.
- Agentes con llamadas a herramientas: `tool_hallucination_probe` verifica si la llamada a funcion generada es alucinada, lo que permite bloquear ejecuciones erroneas en pipelines de agentes antes de invocar servicios externos.
- Enrutado de peticiones en una plataforma multi-skill: `category_routing_probe` clasifica cada consulta en razonamiento, matematicas, codigo, idioma, datos o seguimiento, y `subtask_routing_probe` refina en 18 subtareas para despachar a flujos especializados o seleccionar prompts.
- Cumplimiento de privacidad: `context_privacy_probe` detecta si el contexto recuperado contiene informacion privada, lo que permite redactar o rechazar la peticion antes de enviarla al generador.
- Auditoria de asistentes conversacionales: `sycophancy_probe` identifica respuestas en las que el asistente cedio ante una afirmacion erronea del usuario, util para evaluar calidad de dialogo en revisiones periodicas.
- Evaluacion de politicas personalizadas: `guardian-core` acepta criterios en texto libre, por lo que puede usarse como juez configurable para politicas internas de una organizacion sin reentrenar el modelo.
- Clasificacion matematica de bajo coste: `math_routing_probe` decide si una consulta requiere operaciones de tipo `gcd`, `matrix`, `stats`, `std`, `var` o `solve`, y enruta a la herramienta adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 19,1 GB, consistente con pesos en `bfloat16` de un modelo de 8.000 millones de parametros mas adaptador y sondas.
- VRAM estimada para inferencia en `bfloat16`: aproximadamente 16-20 GB solo para pesos, mas margen para cache KV y overhead del servidor. La informacion disponible no detalla cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, cabria en GPU de centro de datos tipo A100 o H100 y en GPUs de consumo con 24 GB o mas, aunque no se confirma soporte ni rendimiento.
- Opciones de despliegue: HuggingFace Transformers y vLLM (segun la model card). El paquete `granite-switch[vllm]>=0.1.2` facilita el servido.
- Comando de servido documentado: `vllm serve ibm-granite/granite-switch-4.2-preview --dtype bfloat16 --max-logprobs 20 --port 8000`.
- Parser de razonamiento opcional: `--reasoning-parser granite_thinking_parser --reasoning-parser-plugin ./granite_thinking_parser.py`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Granite Switch 4.2 8B Preview | 8B (base) + adaptador y 11 sondas | 128K | Apache 2.0 | LLM modular con juicio y clasificacion integrados |
| Granite 4.2 8B | 8B | 128K | Apache 2.0 | Modelo base generativo, sin adaptadores ni sondas |
| Granite Switch 4.1 | No disponible | No disponible | No disponible | Version previa con adaptadores aLoRA en lugar de Shadow Residual |

No se dispone en la informacion proporcionada de resultados de benchmarks ni de modelos comparables de otras familias con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Las sondas emiten exactamente una palabra de etiqueta; no generan texto libre y no deben usarse como generadores.
- La calidad de `guardian-core` depende de los criterios en texto libre que se le pasen; criterios ambiguos o mal redactados degradaran el veredicto.
- `sycophancy_probe` requiere un turno final de instruccion para funcionar correctamente, segun la model card.
- El modo de razonamiento esta activado por defecto; sin `enable_thinking=False` o sin el parser de razonamiento, el bloque de etiquetas think aparecera en la salida.
- La sonda de seguridad multilingue existe, pero el listado concreto de idiomas soportados no se detalla en la informacion disponible.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- Es una version preview (fecha de lanzamiento 17 de diciembre de 2026), por lo que el comportamiento y las interfaces pueden cambiar.
- Para leer las puntuaciones por etiqueta de las sondas es necesario habilitar `--max-logprobs 20` en vLLM; sin ello, las sondas con hasta 18 etiquetas no seran completamente legibles.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos del modelo base `granite-4.2-8b` por si anaden condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-switch-4.2-preview
- Repositorio de la libreria granite-switch: https://github.com/generative-computing/granite-switch
- Modelo base: `ibm-granite/granite-4.2-8b` (referenciado en la model card)
- Documento BUILD.md del repositorio del modelo (composicion y detalles)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

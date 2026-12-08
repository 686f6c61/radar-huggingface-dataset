# lieberlee/annotune-qwen3.5-4b-gguf

## Resumen

annotune-qwen3.5-4b-gguf es un ajuste fino (LoRA) del modelo Qwen/Qwen3.5-4B, publicado por el usuario lieberlee, orientado a una tarea muy concreta de bioinformatica: la anotacion de tipos celulares a nivel de cluster en datos de scRNA-seq (RNA de celula unica). Dado un conjunto de evidencias a nivel de cluster, el modelo devuelve una etiqueta de tipo celular o, alternativamente, se abstiene o escala la decision cuando la evidencia es insuficiente. Esta concebido como asistente complementario a comprobaciones basadas en reglas, no como un scorer autonomo.

El modelo es de tipo texto unicamente (sin vision) y se distribuye en formato GGUF listo para ejecutar con llama.cpp, ademas del adaptador LoRA en formato PEFT (safetensors) y en formato LoRA GGUF. El repositorio incluye el modelo fusionado en cuantizacion Q6_K (unos 3,56 GB) y el adaptador (unos 170 MB en safetensors, 85 MB en LoRA GGUF). Los pesos base suman 4.326.350.848 parametros.

La relevancia actual del modelo reside en su enfoque de "abstencion calibrada": en lugar de forzar siempre una etiqueta, el modelo aprende a reconocer cuando no tiene evidencia suficiente, lo que es critico en pipelines de anotacion celular donde un falso positivo silencioso puede propagarse a analisis posteriores. Su licencia Apache-2.0, heredada del modelo base, facilita su integracion en flujos de trabajo academicos e industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B); ajuste fino mediante LoRA |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server con `-c 4096`) |
| Tipos de cuantizacion | Q6_K (modelo fusionado); adaptador LoRA en f16 GGUF y safetensors PEFT |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q6_K), safetensors (adaptador PEFT), GGUF LoRA (adaptador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.300 millones de parametros. Sobre esa base se aplica un ajuste fino con LoRA (Low-Rank Adaptation), cuyos adaptadores se distribuyen tanto en formato PEFT (safetensors) como en formato LoRA GGUF compatible con llama.cpp. El repositorio incluye ademas una version fusionada del modelo base con el adaptador ya integrado, cuantizada en Q6_K, que es la opcion lista para ejecutar.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo fue entrenado para la tarea de anotacion de tipos celulares a partir de evidencia a nivel de cluster, con un comportamiento de abstencion o escalado cuando la evidencia es insuficiente. El entrenamiento se evaluo sobre un conjunto de test retenido de 999 filas con prompts identicos para todos los modelos comparados. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Anotacion de tipos celulares en datos de scRNA-seq a nivel de cluster: dado un conjunto de evidencias, devuelve una etiqueta de tipo celular.
- Abstencion calibrada: el modelo puede rehusar emitir una etiqueta cuando la evidencia es insuficiente, o escalar la decision.
- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Ejecucion via llama.cpp con soporte de plantilla Jinja (`--jinja`) y modo de razonamiento desactivable (`--reasoning off`).
- Aplicacion del adaptador LoRA sobre el modelo base Qwen3.5-4B mediante `--lora` en llama.cpp.
- Soporte de KV-cache cuantizada (`-ctk q8_0 -ctv q8_0`) para GPUs con poca VRAM.
- Modelo texto unicamente: no soporta vision.
- Capacidades multilingues: no disponible.

## Casos de uso

- Anotacion asistida de clusters en pipelines de scRNA-seq: el modelo recibe la evidencia agregada de un cluster (genes marcadores, expresion diferencial, etc.) y propone una etiqueta de tipo celular, que se contrasta con comprobaciones basadas en reglas antes de aceptarse.
- Triaje de clusters ambiguos: cuando la evidencia es debil, el modelo se abstiene o escala la decision a revision manual, reduciendo falsos positivos en la anotacion automatica.
- Integracion en flujos de analisis single-cell existentes: al distribuirse en GGUF y ejecutarse con llama.cpp, puede desplegarse en servidores locales o estaciones de trabajo sin dependencia de APIs externas.
- Prototipado rapido de anotadores: el adaptador LoRA en formato PEFT permite reentrenar o ajustar sobre el modelo base para nuevas taxonomias celulares.
- Despliegue en GPUs de consumo: la cuantizacion Q6_K (3,56 GB) y la opcion de KV-cache q8_0 permiten ejecutar el modelo en GPUs consumer con VRAM limitada.
- Evaluacion comparativa de anotadores: sirve como referencia frente a lineas base basadas en reglas, con metricas de exactitud, cobertura y recall de abstencion ya publicadas.
- Asistencia a investigadores en la revision de anotaciones: el modelo actua como segundo par de ojos que sugiere etiquetas y senala casos dudosos para revision humana.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (999 filas, mismos prompts para todos los modelos):

| Modelo | Exact | Exact cuando nombra | Cobertura | Recall de abstencion | Invalidos |
|---|---|---|---|---|---|
| v10.2 | 77,0% | 76,1% | 82,2% | 57,4% | 0 |
| v10.1 | 76,1% | 75,9% | 81,0% | 58,2% | 0 |
| Linea base de reglas | 62,7% | 64,1% | 85,1% | 32,3% | 0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado Q6_K ocupa unos 3,56 GB en disco; en GPU se requiere aproximadamente esa cantidad mas la KV-cache. Con contexto de 4096 tokens y KV-cache en f16 puede superar los 5-6 GB; con `-ctk q8_0 -ctv q8_0` se reduce aproximadamente a la mitad la memoria de KV-cache.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM para el modelo fusionado Q6_K con KV-cache cuantizada; GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) ofrecen margen comodo. Para el adaptador LoRA sobre el base se requiere ademas cargar el modelo base Qwen3.5-4B.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con KV-cache cuantizada; en GPUs de 6 GB puede requerir contextos mas cortos o cuantizaciones adicionales no incluidas en el repositorio.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--jinja`, `--reasoning off`, `--lora` y KV-cache cuantizada. No se mencionan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| annotune-qwen3.5-4b-gguf (v10.2) | 4,33 B | 4096 | Exact 77,0%, cobertura 82,2%, recall abstencion 57,4% | Apache-2.0 | Hugging Face (GGUF + LoRA) |
| annotune v10.1 | 4,33 B (base) | 4096 | Exact 76,1%, cobertura 81,0%, recall abstencion 58,2% | Apache-2.0 | Version anterior del mismo autor |
| Linea base de reglas | no aplica | no aplica | Exact 62,7%, cobertura 85,1%, recall abstencion 32,3% | no disponible | Referencia interna del estudio |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (anotacion de tipos celulares en scRNA-seq) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: esta disenado exclusivamente para anotacion de tipos celulares en scRNA-seq; su uso fuera de ese dominio no esta validado.
- No es un scorer autonomo: la model card lo describe como asistente complementario a comprobaciones basadas en reglas, no como sustituto de las mismas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir etiquetas plausibles pero incorrectas; el mecanismo de abstencion mitiga pero no elimina este riesgo (recall de abstencion del 57,4%).
- Cobertura limitada: en el 17,8% de los casos el modelo no emite etiqueta (cobertura 82,2%), lo que requiere un flujo de escalado o revision manual.
- Solo texto: no soporta vision ni otras modalidades.
- Idiomas soportados: no disponible; no se especifica el rendimiento en idiomas distintos del ingles.
- Restricciones de licencia: Apache-2.0, permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del modelo base Qwen/Qwen3.5-4B.
- El repositorio incluye el modelo base fusionado con el adaptador; para usar el adaptador LoRA por separado es necesario descargar el modelo base Qwen3.5-4B.
- No se han publicado datos sobre sesgos conocidos ni sobre el comportamiento del modelo con datos de scRNA-seq de tejidos o especies no representados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lieberlee/annotune-qwen3.5-4b-gguf
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE

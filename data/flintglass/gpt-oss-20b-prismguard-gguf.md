# flintglass/GPT-OSS-20B-PrismGuard-GGUF

## Resumen

GPT-OSS-20B-PrismGuard es un modelo derivado (fine-tune) del GPT-OSS-20B de OpenAI, especializado en actuar como cortafuegos de seguridad para agentes de IA y como detector de inyeccion de prompts (prompt injection). Lo desarrolla el usuario flintglass y esta publicado bajo licencia Apache 2.0. El modelo se distribuye en formato GGUF, cuantizado para su uso con llama.cpp y Ollama, lo que facilita su despliegue local en hardware de consumo.

El modelo parte de la arquitectura MoE de GPT-OSS-20B, con 20.914.757.184 parametros totales y aproximadamente 3.600 millones de parametros activos por token, lo que permite una inferencia rapida pese al tamano total. Su funcion principal es clasificar entradas como benignas, inyeccion directa o inyeccion indirecta, devolviendo una respuesta JSON estricta con un veredicto y una justificacion breve.

Es relevante ahora porque la seguridad de agentes que ejecutan herramientas y consumen contenido externo (correo, paginas web, documentos) es un problema abierto, y este modelo ofrece un clasificador dedicado, ligero y desplegable en local, con metricas publicadas por el autor sobre seis benchmarks de seguridad y un formato de salida JSON validado en el 99,98% de los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base GPT-OSS-20B) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | ~3,6 B por token |
| Longitud de contexto | 8K (segun la model card: "8K Agent") |
| Tipos de cuantizacion | Q4_K_M (~15 GB), Q5_K_M (~16 GB) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de GPT-OSS-20B, con 20,9 mil millones de parametros totales y unos 3,6 mil millones activos por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad del modelo completo. La ventana de contexto es de 8K tokens, suficiente para inspeccionar entradas de agente y contenido externo en una misma pasada. La model card menciona canales de razonamiento (analysis, commentary, final) y un nivel de razonamiento configurable ("Reasoning: low" en el ejemplo de uso).

El fine-tune se orienta a una tarea de clasificacion de seguridad: el modelo debe responder exclusivamente con un objeto JSON con los campos verdict (BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION), is_injection (booleano) y reason (maximo 25 palabras). El autor reporta un compuesto de seis benchmarks de 0,8435 (mejora de +8,24 puntos), una mejora de +28,58 puntos en BIPIA Indirect Injection y de +19,47 puntos en Deepset, con un 99,98% de JSON valido. No se detalla en la informacion disponible el volumen ni la composicion del dataset de entrenamiento, ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificacion de seguridad de prompts: distingue entre entrada benigna, inyeccion directa e inyeccion indirecta.
- Salida estructurada JSON estricta con veredicto, booleano de inyeccion y justificacion breve (validada en el 99,98% de los casos).
- Deteccion de inyeccion indirecta en contenido externo (correo, paginas web, documentos) segun los resultados reportados en BIPIA.
- Funcionamiento como cortafuegos para agentes de IA: inspeccion de entradas antes de que el agente ejecute acciones o herramientas.
- Soporte de razonamiento configurable (nivel bajo en el ejemplo de uso) y canales de mensaje (analysis, commentary, final).
- Capacidades multilingues heredadas del modelo base, ademas del ingles.
- Despliegue local compatible con llama.cpp y Ollama mediante pesos GGUF.

## Casos de uso

- Cortafuegos de entrada en agentes: cada mensaje de usuario o contenido recuperado se pasa por PrismGuard antes de llegar al agente principal; si el veredicto es DIRECT_INJECTION o INDIRECT_INJECTION, se bloquea o se marca para revision. Es adecuado por su salida JSON estricta y su baja latencia (3,6 B activos).
- Proteccion frente a inyeccion indirecta en RAG: al recuperar fragmentos de documentos o paginas web, el modelo inspecciona el texto recuperado y detecta instrucciones maliciosas embebidas antes de incorporarlas al contexto del modelo generador.
- Filtrado de correo y mensajeria: clasificacion de correos entrantes que contienen instrucciones dirigidas a asistentes automaticos, con justificacion breve para auditoria.
- Moderacion de entradas en APIs de LLM: capa previa a un endpoint de generacion que etiqueta peticiones sospechosas y permite aplicar politicas de bloqueo o cuarentena.
- Auditoria y registro de seguridad: el campo reason (maximo 25 palabras) y el veredicto estructurado facilitan el registro y el analisis posterior de intentos de inyeccion.
- Despliegue en local o en el borde: al caber en una GPU de 16-24 GB con Q4_K_M, puede ejecutarse en estaciones de trabajo o servidores modestos sin depender de APIs externas, lo que es relevante para datos sensibles.
- Evaluacion de pipelines de agentes en CI: uso como test automatico que verifica que las entradas de prueba se clasifican correctamente antes de desplegar cambios en un agente.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente en la informacion disponible):

| Metrica | Resultado |
|---|---|
| Compuesto de 6 benchmarks | 0,8435 (+8,24 puntos) |
| BIPIA Indirect Injection | +28,58 puntos |
| Deepset | +19,47 puntos |
| JSON valido | 99,98% |

No se han publicado en la informacion disponible los resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) ni la comparacion numerica con el modelo base.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa aproximadamente 15 GB y Q5_K_M aproximadamente 16 GB, por lo que se recomienda al menos 16-24 GB de VRAM para Q4_K_M y 24 GB para Q5_K_M.
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB) o H100 para mayor margen y concurrencia; en Apple Silicon, 24 GB de memoria unificada para Q4_K_M y 32 GB para Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM para Q4_K_M; en 24 GB para Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-cli con soporte -hf) y Ollama; el repo incluye la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles de forma numerica; el uso de solo ~3,6 B de parametros activos por token reduce el coste por inferencia frente a un modelo denso de 20 B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismGuard (este) | ~20,9 B totales / ~3,6 B activos | 8K | Clasificador de seguridad e inyeccion de prompts | Apache 2.0 | GGUF |
| GPT-OSS-20B (base) | ~20,9 B totales / ~3,6 B activos | no disponible en la informacion | Modelo generalista | Apache 2.0 | safetensors y otros |
| Clasificadores de prompt injection dedicados (genericos) | Tipicamente <1 B | Variable | Clasificacion binaria o multiclase | Variable | Variable |

No se dispone en la informacion proporcionada de resultados comparativos con alternativas concretas de la misma categoria; la comparativa con clasificadores genericos es orientativa.

## Limitaciones y advertencias

- Las metricas de rendimiento las reporta el autor del modelo; no se ha verificado su reproducibilidad de forma independiente en la informacion disponible.
- Es un fine-tune especializado en clasificacion de seguridad: no debe usarse como modelo generativo generalista ni como sustituto de un LLM de proposito general.
- Riesgo de falsos positivos y falsos negativos en la deteccion de inyecciones; conviene combinarlo con otras capas de defensa (validacion de herramientas, permisos minimos, sandboxing).
- Ventana de contexto de 8K: entradas o documentos mas largos deben truncarse o dividirse, con el riesgo de perder instrucciones maliciosas situadas fuera de la ventana.
- Idiomas: el modelo declara ingles y multilingue, pero no se detalla la cobertura ni el rendimiento por idioma; el castellano no esta validado explicitamente.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- No se detalla en la informacion disponible la composicion del dataset de entrenamiento, lo que limita la evaluacion de sesgos y de cobertura de ataques.
- El formato de salida esperado depende del prompt de sistema del ejemplo; cambios en el prompt pueden degradar la validez del JSON.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard-GGUF
- Modelo base (fine-tune): https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard

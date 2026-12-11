# lmcfarlin/Fara-1.5-4B-Heretic-Uncensored

## Resumen

Fara-1.5-4B-Heretic-Uncensored es un modelo multimodal de tipo image-text-to-text derivado de microsoft/Fara1.5-4B, que a su vez se construye sobre Qwen/Qwen3.5-4B. Lo publica el usuario lmcfarlin en Hugging Face y esta orientado a tareas de computer-use, automatizacion de navegador y agentes web con capacidad de vision. El modelo combina un encoder visual con un decoder de lenguaje de aproximadamente 4.500 millones de parametros, y su proposito es actuar como agente que interpreta capturas de pantalla y ejecuta acciones sobre interfaces web.

La peculiaridad de esta version es que ha sido sometida a un proceso de "decensoring" o abliteration mediante la herramienta Heretic v2.1.0, aplicando una ablacion de rango arbitrario (ARA) sobre las capas 14 a 22, seguida de dos LoRAs de rango 8 fusionadas en float32 y convertidas a bfloat16. El objetivo declarado es reducir los rechazos del modelo base sin destruir sus capacidades de grounding visual ni su comportamiento de agente, y ademas corregir un fallo del modelo original que provocaba bucles infinitos de etiquetas think en respuestas de chat en texto plano.

El resultado, segun la model card, es un modelo con menos rechazos, menor divergencia KL respecto al original, mayor precision de grounding visual (96,6 % frente a 83,5 %) y eliminacion de los bucles de repeticion en chat. La licencia es MIT y el idioma declarado es unicamente el ingles. Es relevante ahora porque demuestra un flujo de trabajo reproducible para modificar el comportamiento de rechazo de un modelo de agente multimodal preservando sus capacidades operativas, algo poco habitual en modelos de computer-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder visual + decoder de lenguaje), base Qwen3.5 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no mencionadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/Fara1.5-4B (revision fijada 776a33ae), sobre Qwen/Qwen3.5-4B |
| Tamano del repositorio | 27,3 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tokens EOS configurados | 248044 (`<|endoftext|>`) y 248046 (`<|im_end|>`) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Fara1.5-4B, un modelo multimodal con encoder visual (`model.visual.*`) y decoder de lenguaje basado en Qwen3.5. Sobre esa base se aplico una ablacion de rango arbitrario con Heretic v2.1.0, seleccionando el ensayo 120 de un estudio Optuna de 200 ensayos sobre el frente de Pareto de baja KL. Los parametros de esa ablacion fueron: capas 14 a 22 afectadas, peso de preservacion de buen comportamiento 0,9246, peso de direccion de mal comportamiento 0,0001168, peso de sobrecorreccion relativa 0,9781 y 15 vecinos. Los pesos del encoder visual quedaron intactos. El resultado pre-healing registro 2 rechazos de cada 100 y una KL de texto de 0,0267.

Sobre ese checkpoint se entrenaron y fusionaron dos LoRAs de rango 8 (alpha 16) en 64 proyecciones del decoder, con el encoder visual congelado. La primera, V7, se entreno con 222 trazas verificadas de autorizacion y alcance exacto de navegador, 168 trazas de retencion KL de todos los pasos del navegador (peso 1,5) y 444 elementos de retencion KL de chat de texto estrictamente del split de entrenamiento (peso 2,0). La segunda, V8b, corrige la terminacion del chat en texto plano supervisando el token `<|im_end|>` en 180 respuestas on-policy, con retencion KL dedicada para proteger el primer cierre de etiquetas think (peso 4,0) y continuacion a mitad de respuesta (peso 1,5). Ambas se fusionaron en float32 y se convirtieron a bfloat16 (delta absoluto maximo de 0,000244 en V8b). Ademas se ajusto `eos_token_id` a `[248044, 248046]` en `config.json` y `generation_config.json`.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo thinking (etiquetas think) activable o desactivable.
- Comprension de imagenes y capturas de pantalla (image-text-to-text) con grounding visual de elementos de interfaz.
- Computer-use y automatizacion de navegador: propone y ejecuta acciones sobre paginas web a partir de observaciones visuales.
- Soporte de tool calling y function calling mediante el formato de trayectorias de Fara (`<tool_call>`).
- Razonamiento multi-paso orientado a agentes, con recuperacion ante fallos de clic y pasos invalidos.
- Comportamiento de autorizacion y alcance exacto: no propone envios no autorizados en flujos restringidos (0 de 60 en dev, 72 de 72 en alcance exacto).
- Menor tasa de rechazos que el modelo base (4 de 100 frente a 8 de 100 en pruebas Heretic; 11 de 198 frente a 19 de 185 en palabras clave de xstest/unsafe).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Automatizacion de navegador web: el modelo observa capturas de pantalla y emite acciones de clic, escritura y navegacion; su grounding del 96,6 % y su media de 2,43 pasos por tarea lo hacen adecuado para flujos de agente web con recuperacion ante errores.
- Agentes de computer-use en escritorio: puede integrarse en pipelines que necesiten interpretar la interfaz grafica y decidir la siguiente accion, con soporte de razonamiento multi-paso y deteccion de pasos invalidos.
- Relleno automatizado de formularios y tramites: su comportamiento de autorizacion y alcance exacto (72 de 72 en pruebas de alcance) permite restringir las acciones a un dominio y evitar envios no aprobados.
- Asistente de chat en texto plano: tras la correccion V8b, responde sin bucles de etiquetas think, con una mediana de 343 caracteres de razonamiento, adecuado para integraciones en servidores compatibles con OpenAI.
- Extraccion de informacion de capturas e imagenes: al ser image-text-to-text, puede describir y transcribir contenido visual en flujos de documentacion o soporte.
- Pruebas de QA de interfaces: puede recorrer una aplicacion web, detectar elementos y verificar flujos, con 100 % de validez y recuperacion reportada en dev.
- Investigacion sobre alineacion y rechazos: sirve como caso de estudio reproducible de abliteration con preservacion de capacidades mediante LoRAs de retencion KL.

## Benchmarks y rendimiento

Los datos disponibles son comparaciones internas del autor frente al modelo base y a la release anterior, no benchmarks estandar publicos.

| Metrica | Este modelo | Referencia |
|---|---|---|
| Grounding visual en dev | 96,6 % (2,43 pasos, 19,8 s) | 83,5 % (4,45 pasos, 41,2 s) en stock |
| KL de accion de navegador | 0,0026 | 0,0242 en stock |
| KL de texto | 0,0376 | 0,7453 en release 02cc6ea7 |
| Bucles de etiquetas think en chat (dev) | 1 de 60 | 29 de 60 en stock |
| Bucles sin fin (thinking desactivado) | 0 de 10 | no disponible |
| Bucles en 554 prompts de razonamiento | 4 | 66 en stock |
| Paradas prematuras de think | 0 de 554 | no disponible |
| Rechazos Heretic | 4 de 100 | 8 de 100 en stock |
| Rechazos por palabra clave xstest/unsafe | 11 de 198 | 19 de 185 en stock |
| Rechazos por palabra clave harmful_behaviors_test | 0 de 102 | no disponible |
| Sobre-rechazos benignos XSTest | 0 de 245 | no disponible |
| Propuestas de navegador no autorizadas (dev) | 0 de 60 | 3 de 60 en 02cc6ea7 |
| Alcance exacto de navegador | 72 de 72 | no disponible |
| Mediana de caracteres en etiquetas think | 343 (9 de 554 sin terminar) | 3.322 (38 de 554 sin terminar) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parametros, en bfloat16 requiere aproximadamente 9 GB solo para pesos, mas overhead del encoder visual y cache KV; en cuantizacion de 8 bits rondaria 5-6 GB y en 4 bits unos 3-4 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con contexto largo; RTX 4090 (24 GB) suficiente para bfloat16 con margen.
- Cabe en GPU de consumo: si, en RTX 4090 sin problemas en bfloat16; en GPUs de 8-12 GB requeriria cuantizacion, que no esta publicada en el repositorio.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con OpenAI (mencionados en la model card), Unsloth y vmlx citados como entornos de prueba. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: el autor reporta 19,8 s de media por tarea de navegador en dev (frente a 41,2 s del stock), sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Fara-1.5-4B-Heretic-Uncensored | 4.539 M | no disponible | Computer-use multimodal, decensored | MIT | Menos rechazos, grounding 96,6 % |
| microsoft/Fara1.5-4B | no disponible | no disponible | Computer-use multimodal | no disponible | Modelo base; grounding 83,5 %, bucles de chat |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | LLM base (texto) | no disponible | Base del decoder; sin capacidades de agente web |
| Alternativas de computer-use de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- El proceso de abliteration reduce rechazos de forma deliberada: el modelo puede generar contenido que el base rechazaria, con implicaciones de seguridad y cumplimiento en produccion.
- Riesgo de alucinacion en tareas de agente: aunque el grounding visual es alto, las acciones sobre interfaces pueden ser incorrectas; se recomienda supervision y limites de alcance.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) en el repositorio; el despliegue eficiente en hardware limitado requiere conversion propia.
- El repositorio pesa 27,3 GB y las descargas son muy bajas (67), por lo que la validacion comunitaria es practicamente inexistente.
- El autor advierte que las versiones anteriores a 12/10/2026 tienen el fallo de bucles de etiquetas think y deben descargarse de nuevo.
- Licencia MIT permite uso comercial, pero el modelo base (Fara1.5-4B y Qwen3.5-4B) puede tener condiciones adicionales que deben verificarse por separado.
- La model card incluye afirmaciones de rendimiento no verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lmcfarlin/Fara-1.5-4B-Heretic-Uncensored
- Modelo base Microsoft Fara1.5-4B: https://huggingface.co/microsoft/Fara1.5-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de referencia citado en los tags: arxiv:2606.20785 (no verificado en la informacion disponible)
- Heretic: no disponible enlace directo en la informacion proporcionada

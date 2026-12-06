# loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom

## Resumen

Loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, concretamente la variante `MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`. El autor es loom-fun y el paquete se ha generado en un AMD Ryzen AI Max+ 395 "Strix Halo" mediante el flujo de trabajo loom-skills. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de empaquetado optimizado para servir el modelo base Qwen4-35B-A3B en hardware AMD con la pila loom-serve.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, según se deduce de la nomenclatura A3B. Soporta entrada de imagen y texto (pipeline image-text-to-text), dispone de modo de razonamiento con etiquetas think siempre activo y contexto de 131.072 tokens por peticion. El paquete incluye decodificacion especulativa MTP con profundidad 3 activada por defecto.

La relevancia de esta ficha radica en que documenta un caso de despliegue de un modelo grande en un SoC AMD con memoria unificada, con mediciones de rendimiento frente a llama.cpp ROCm. Es util para desarrolladores que quieran evaluar el ecosistema Loom como alternativa a llama.cpp en GPUs AMD integradas, aunque la ausencia de evidencias de correccion (todos los gates aparecen como "no evidence") es un caveat importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun nomenclatura A3B del modelo base Qwen4-35B-A3B |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) |
| Longitud de contexto | 131.072 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (GGUF); el paquete referencia UD-Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`); proyector de vision `mmproj-BF16.gguf` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | MTP, profundidad 3, activada por defecto |
| Entrada multimodal | Imagen (OpenAI-style `image_url`) y texto |
| Audio | no soportado (not applicable) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional por token manteniendo una capacidad de representacion propia de un modelo mucho mayor. El paquete Loom no modifica los pesos: sirve el GGUF original de Unsloth (`mtp-Qwen4-35B-A3B-Q8_0.gguf`) mediante kernels generados para AMD. La innovacion tecnica principal del paquete es la integracion de decodificacion especulativa MTP (multi-token prediction) con profundidad 3, activada por defecto, que acelera la generacion al proponer varios tokens por paso y validarlos contra el modelo principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; la model card del paquete no lo detalla. El pipeline declarado es image-text-to-text, con un proyector de vision separado en BF16 (`mmproj-BF16.gguf`). El modo de razonamiento esta siempre activo y se controla mediante el parametro `reasoning_effort` con valores low, high y xhigh (por defecto high).

## Capacidades

- Generacion de texto y razonamiento con modo thinking siempre activo, ajustable mediante `reasoning_effort` (low, high, xhigh).
- Procesamiento de imagenes junto a texto: acepta partes `image_url` en el formato OpenAI y usa el proyector `mmproj-BF16.gguf`.
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- Razonamiento multi-paso y bucles de agente multi-turno con tool calling (el gate `agent` esta definido en la model card, aunque sin evidencia registrada).
- Decodificacion especulativa MTP con profundidad 3 para acelerar la generacion.
- Servicio concurrente de hasta 4 peticiones simultaneas.
- Contexto largo de 131.072 tokens por peticion, adecuado para documentos extensos.
- API compatible con OpenAI para integracion directa en clientes existentes.
- No soporta audio ni entrada/salida de voz.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite arrastrar historiales largos o documentacion de producto sin truncar; el tool calling en formato OpenAI facilita conectarlo a sistemas de ticketing o CRM.
- Generacion de codigo en produccion: con soporte de tool calling y API compatible con OpenAI, puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten invocar herramientas externas (ejecutar tests, consultar repositorios) dentro de un bucle de agente.
- Analisis de documentos con imagenes: al aceptar entradas `image_url`, sirve para extraer informacion de capturas, diagramas o formularios escaneados combinados con texto, por ejemplo en procesos de digitalizacion de facturas o revision de documentacion tecnica.
- Despliegue en hardware AMD integrado: el paquete esta pensado para Strix Halo (Ryzen AI Max+ 395) con memoria unificada; encaja en estaciones de trabajo compactas o portatiles de gama alta donde no hay GPU discreta y se quiere servir un MoE de 35B en Q8_0.
- Asistente de razonamiento con niveles de esfuerzo: el parametro `reasoning_effort` permite usar el modo low para consultas rapidas y xhigh para tareas analiticas complejas, lo que sirve para enrutar cargas segun coste y latencia en un mismo servicio.
- Procesamiento por lotes de contexto largo: con prefill medido de hasta 1.761 tok/s en documentos de 8k, es viable indexar o resumir documentos largos en pipelines offline sobre el mismo hardware.
- Prototipado de agentes multi-paso: el soporte de tool calling y thinking continuo permite construir agentes que razonan, llaman herramientas y verifican resultados en varios pasos, con la salvedad de que la correccion del bucle de agente no esta validada en la model card.

## Benchmarks y rendimiento

La model card proporciona mediciones de throughput del paquete Loom frente a llama.cpp ROCm en un AMD Ryzen AI Max+ PRO 395 con Radeon 8060S, limite de 85 W, medidas el 2026-12-05. No se aportan resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 45,0 | no registrado |
| Decode, contexto 2k | 48,3 | no registrado |
| Decode, contexto 32k | 38,5 | no registrado |
| Prefill, documento 1k | 1.292,1 | no registrado |
| Prefill, documento 2k | 1.543,3 | no registrado |
| Prefill, documento 8k | 1.761,3 | no registrado |
| Prefill, documento 16k | 1.693,9 | no registrado |
| Prefill, documento 32k | 1.588,0 | no registrado |
| 4 streams, decode agregado | 93,1 | no registrado |
| Decodificacion especulativa, tokens aceptados | — | n/a |

Notas metodologicas: la comparacion usa el mismo GGUF, el mismo runner y los mismos prompts; Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y llama.cpp con sus valores por defecto mas argumentos de servidor no registrados. En las filas de un solo stream Loom usa MTP profundidad 3 y llama.cpp no usa drafting, por lo que la comparacion no es simetrica. Los margenes frente a llama.cpp no se registraron en la informacion proporcionada. La columna de porcentaje de roofline no se calculo.

## Requisitos de hardware

- VRAM/memoria estimada: al ser un GGUF Q8_0 de un MoE de 35B, los pesos ocupan aproximadamente 35 GB; en Strix Halo se usa memoria unificada, por lo que se recomienda un equipo con al menos 64 GB de RAM compartida para dejar margen al contexto y al proyector de vision.
- GPU recomendadas: el paquete esta optimizado para AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo); no hay datos de rendimiento en GPUs discretas.
- Cabe en GPU de consumo: si, en el sentido de que el hardware objetivo es un SoC integrado de gama alta; no se dispone de datos para RTX 4090 u otras GPU de consumo discretas.
- Opciones de despliegue: loom-serve (pila hrx-loom, instalable con pipx) y Lemonade (`lemonade pull`). El modelo base GGUF tambien puede servirse con llama.cpp, pero el paquete Loom no es compatible con vLLM, TGI ni Ollama.
- Latencia y throughput: decode de 45-48 tok/s en contexto corto y 38,5 tok/s a 32k; prefill de 1.292 a 1.761 tok/s segun tamano de documento; 93,1 tok/s agregados con 4 streams. Medido a 85 W en runners de AMD DevLab.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete, Loom) | 35B | 3B | 131.072 | MIT | GGUF + Loom, loom-serve/Lemonade |
| Qwen4-35B-A3B (GGUF original de Unsloth) | 35B | 3B | 131.072 (segun modelo base) | MIT | GGUF, llama.cpp y derivados |
| llama.cpp ROCm (referencia de rendimiento en la model card) | mismo GGUF | mismo GGUF | mismo GGUF | no aplica (motor) | llama.cpp |

La comparativa de calidad frente a otros modelos de la misma categoria no esta disponible en la informacion proporcionada. La unica comparacion documentada es de rendimiento frente a llama.cpp ROCm sobre el mismo checkpoint, y los margenes numericos no se registraron.

## Limitaciones y advertencias

- Ausencia total de evidencias de correccion: los gates `kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec` y `agent` aparecen como "no evidence" en la model card. No hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- La comparacion de rendimiento no es simetrica: Loom usa decodificacion especulativa MTP en las filas de un solo stream y llama.cpp no; ademas, los argumentos de servidor de llama.cpp no se registraron.
- Mediciones con una sola sesion (mediana de 1) y runners que difieren entre sesiones, por lo que la reproducibilidad es limitada.
- La columna de porcentaje de roofline no se calculo y la aceptacion de tokens especulativos no se midio.
- El modo thinking esta siempre activo; no hay gate `agent_think_off` aplicable, lo que limita el control sobre el coste de razonamiento en bucles de agente.
- El muestreo (`sampling`) figura como "not determined": no hay garantia documentada sobre el comportamiento de temperature, top_k o seed.
- Idiomas soportados no disponibles; riesgo de menor calidad fuera de los idiomas principales del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de validacion de correccion en este paquete.
- Licencia MIT permite uso comercial, pero el paquete depende de la pila hrx-loom y de hardware AMD especifico; la portabilidad a otros motores no esta soportada.
- El paquete no incluye soporte de audio y limita la salida a 4.096 tokens por peticion en el preset.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de la pila Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Fichero de metricas crudas: info.json (incluido en el repositorio del paquete)

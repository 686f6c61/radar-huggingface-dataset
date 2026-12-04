# experimentalmachines/Llama-3.2-1B-Instruct-ExecuTorch

## Resumen

Llama-3.2-1B-Instruct-ExecuTorch es una exportación del modelo meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f5) al formato ExecuTorch, publicada por el usuario experimentalmachines. El objetivo no es ofrecer un modelo nuevo, sino empaquetar los pesos originales de Meta en ficheros .pte listos para inferencia on-device en dispositivos Android, con backends específicos para CPU (XNNPACK), GPU (Vulkan) y NPU (Qualcomm QNN y MediaTek NeuroPilot).

El modelo base es un transformer decoder-only de 1.200 millones de parámetros, entrenado por Meta con una ventana de contexto nativa de 128.000 tokens. Esta exportación, sin embargo, fija ventanas de contexto más pequeñas dentro de cada fichero (2k, 4k, 8k, 16k y 32k según backend), porque el runtime de ExecuTorch reserva la totalidad del KV cache en el momento de la carga. El resultado es un paquete de 44,3 GB que contiene múltiples variantes del mismo modelo cuantizado en 8da4w (8 bits para pesos, 4 bits para activaciones) con GPTQ.

La relevancia de esta ficha radica en que permite ejecutar un LLM de Meta completamente offline en un teléfono Android, sin depender de la nube, con ficheros de entre 0,96 GB y 1,39 GB por ventana. Es una pieza útil para quien quiera prototipar asistentes locales, clasificadores de texto o generadores de respuestas en dispositivos móviles con aceleración por NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.200 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun fichero; ventana fija por fichero |
| Tipos de cuantizacion | 8da4w (8 bits pesos, 4 bits activaciones) con GPTQ; a16w4kv8-gptq en las variantes MediaTek |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.2 es multilingue) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | .pte (ExecuTorch); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado por Meta mediante preentrenamiento a gran escala seguido de ajuste supervisado y optimización con preferencias (RLHF/DPO, según la documentación pública de Llama 3.2). Esta exportación no modifica el entrenamiento; solo transforma los pesos a un grafo ExecuTorch.

La innovación técnica de esta publicación está en el pipeline de exportación y cuantización: los pesos se cuantizan a 8da4w con GPTQ y se compilan para cuatro backends distintos. XNNPACK cubre CPU arm64 con ficheros de 0,96-0,98 GB; Vulkan cubre GPU con 1,20-1,27 GB; Qualcomm QNN HTP apunta al Snapdragon 8 Elite (SM8750) con 1,36-1,39 GB; y MediaTek NeuroPilot apunta a Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991) con ficheros fragmentados en chunks de 0,12-0,26 GB. Cada carpeta incluye un config.json con una estimación fits_phone_budget contra un presupuesto de 5 GB.

## Capacidades

- Generación de texto conversacional e instructivo, heredada de Llama-3.2-1B-Instruct.
- Razonamiento básico y respuesta a preguntas sobre contexto corto o medio.
- Generación de código sencillo y explicaciones técnicas, limitada por el tamaño del modelo.
- Seguimiento de instrucciones y formato de chat (system/user/assistant) del modelo base.
- Comprensión multilingüe limitada, sujeta a las capacidades del modelo base; la model card no detalla idiomas.
- Inferencia completamente offline en Android, sin llamadas a red.
- Aceleración por hardware específico: CPU, GPU y NPU según el fichero elegido.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en esta exportación.

## Casos de uso

- Asistente de texto offline en Android: integrado en la app openweights o en cualquier runtime ExecuTorch 1.5.1, permite responder consultas y redactar textos sin conexión, usando la variante XNNPACK de 2k o 4k para minimizar el consumo de memoria.
- Clasificación y etiquetado de textos en el dispositivo: con una ventana de 2k tokens y 0,96 GB, se puede ejecutar en segundo plano para categorizar correos, notas o mensajes sin enviar datos a servidores externos.
- Generación de resúmenes de conversaciones cortas: la variante de 8k permite resumir hilos de chat o correos de longitud media manteniendo el contexto completo dentro del fichero.
- Prototipado de agentes locales simples: el modelo puede encadenar respuestas a partir de plantillas de prompt y contexto recuperado, útil para demos de asistentes personales en ferias o entornos sin red.
- Pruebas de rendimiento en NPU móvil: los ficheros QNN para Snapdragon 8 Elite y NeuroPilot para Dimensity 9300/9400 permiten medir latencia y throughput de un LLM de 1B en aceleradores móviles, comparando backends.
- Educación e investigación en inferencia on-device: sirve como referencia reproducible para estudiar el efecto de la cuantización 8da4w y de la ventana de contexto fija sobre la calidad de las respuestas en hardware móvil.
- Generación de texto en aplicaciones de accesibilidad: respuestas y descripciones breves generadas localmente para usuarios con conectividad limitada o requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un smoke test textual ("Paris") superado en las variantes XNNPACK; el resto de backends indica "structure checked (no host NPU runtime)", es decir, verificacion estructural sin ejecucion real en NPU.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,96 GB (XNNPACK, 2k) y 1,39 GB (QNN SM8750, 16k) por fichero; el runtime reserva el KV cache completo al cargar, por lo que la memoria necesaria es fija y conocida de antemano.
- Presupuesto de referencia: la model card usa un presupuesto de 5 GB por dispositivo (fits_phone_budget) para decidir que ventana cabe.
- CPU: cualquier arm64 con backend XNNPACK; no requiere GPU.
- GPU: cualquier arm64 con soporte Vulkan; ficheros de 1,20-1,27 GB.
- NPU Qualcomm: Snapdragon 8 Elite (SM8750) con backend QNN HTP; ventanas de 2k a 16k.
- NPU MediaTek: Dimensity 9300 (MT6989) hasta 4k y Dimensity 9400 (MT6991) hasta 16k, con backend NeuroPilot; ficheros fragmentados en chunks.
- No cabe en GPU de escritorio convencionales mediante este formato: los .pte están pensados para runtime ExecuTorch en Android, no para vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: runtime ExecuTorch 1.5.1 o la app openweights (github.com/alpharomercoma/openweights); no se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-ExecuTorch (esta ficha) | 1,2B | 2k-32k fijo por fichero | .pte, ExecuTorch Android | llama3.2 | Hugging Face, 1.277 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k | safetensors, PyTorch/vLLM | llama3.2 | Hugging Face, oficial de Meta |
| Gemma 2 2B Instruct | 2,6B | 8k | safetensors, GGUF | Gemma Terms | Hugging Face, Google |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k | safetensors, GGUF | Apache 2.0 | Hugging Face, Alibaba |

La comparativa es aproximada: esta exportación no compite en contexto ni en formatos estándar, sino en despliegue móvil con NPU. Frente al modelo base, pierde la ventana de 128k y los formatos convencionales, pero gana ejecución offline en Android con aceleración hardware específica. Frente a Qwen2.5-1.5B, la licencia Llama 3.2 impone restricciones adicionales y el ecosistema ExecuTorch es más reducido que GGUF.

## Limitaciones y advertencias

- La ventana de contexto es fija por fichero y no se puede ampliar en tiempo de ejecución; elegir una ventana grande consume más memoria desde la carga.
- El modelo base de 1B tiene capacidad limitada de razonamiento y puede alucinar con facilidad en tareas de conocimiento factual o matemáticas complejas.
- La cuantización 8da4w con GPTQ introduce degradación adicional respecto a los pesos originales en fp16/bf16.
- Los ficheros Vulkan, QNN y MediaTek solo han pasado una comprobación estructural; no hay evidencia publicada de ejecución correcta en NPU real.
- La model card no detalla idiomas soportados ni sesgos conocidos; se heredan los del modelo base Llama 3.2, que no están documentados en esta publicación.
- La licencia llama3.2 impone condiciones para uso comercial (política de uso aceptable de Meta, obligaciones de atribución y restricciones para entidades con más de 700 millones de usuarios mensuales).
- El repositorio pesa 44,3 GB por incluir múltiples variantes; descargar solo la carpeta del backend necesario.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere ExecuTorch 1.5.1 o la app openweights.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Llama-3.2-1B-Instruct-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- App openweights: https://github.com/alpharomercoma/openweights
- ExecuTorch (documentación oficial): https://github.com/pytorch/executorch
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.

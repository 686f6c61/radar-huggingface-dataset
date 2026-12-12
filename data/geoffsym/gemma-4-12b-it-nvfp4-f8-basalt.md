# geoffsym/gemma-4-12B-it-NVFP4-F8-basalt

## Resumen

Gemma 4 12B NVFP4-MLP para Basalt es un empaquetado cuantizado del modelo google/gemma-4-12B-it, publicado por el usuario geoffsym. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint oficial de Google a un formato propietario del motor de inferencia Basalt, con las capas MLP cuantizadas a NVFP4 (W4A4 sobre tensor cores FP4) y atención/cabeza en FP8. El paquete incluye además el drafter google/gemma-4-12B-it-assistant para decodificación especulativa.

El modelo base es un transformer de 12.000 millones de parámetros, text-only (sin torre de visión), orientado a generación de texto y conversación. La conversión reduce el peso del paquete a 9,94 GiB, lo que permite servir hasta 262.144 tokens de contexto con KV en FP8 dentro de una GPU consumer de 16 GB, algo que el pack F8 oficial no consigue (no cabe 128k en 16 GB de VRAM).

Su relevancia radica en la eficiencia: combina cuantización agresiva de las MLP con decodificación especulativa, logrando tasas de decodificación en torno a 85-86 tokens por segundo y prefill de unos 4.900 tokens por segundo en una RTX 5060 Ti. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), MLP en NVFP4, atención y cabeza en FP8 |
| Parametros totales | 12.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (configuración de servicio documentada) |
| Tipos de cuantizacion | NVFP4 (W4A4) en MLP, FP8 en atención/cabeza, KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer denso de 12.000 millones de parámetros. Esta ficha no dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card del modelo original de Google, no incluida en la información proporcionada.

La innovación de este paquete es la cuantización: las capas MLP se convierten a NVFP4 mediante la opción `--mlp-nvfp4` del conversor de Basalt, lo que ejecuta multiplicaciones W4A4 sobre tensor cores FP4 de arquitecturas NVIDIA Blackwell (`sm_120`). La atención y la cabeza de salida se mantienen en FP8. Además, el pack incorpora el drafter gemma-4-12B-it-assistant para decodificación especulativa, con una tasa de aceptación de borradores medida entre el 54,8 % y el 56,6 % según la profundidad de contexto. Requiere Basalt 0.6.0 o superior para servir y se construyó con Basalt 0.6.2.

## Capacidades

- Generación de texto conversacional e instructiva (variante -it del modelo base).
- Razonamiento y respuesta multi-turno con ventanas de hasta 262.144 tokens.
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas en esta ficha).
- Text-only: no incluye torre de visión; debe servirse sin flags de visión.
- Decodificación especulativa integrada mediante drafter, lo que acelera la generación.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el pack sostiene 262.144 tokens con KV FP8 en 10 GiB de VRAM, lo que permite mantener historiales de conversación muy extensos o documentos completos en memoria sin truncar.
- Procesamiento de documentos largos en local: informes, contratos o expedientes de decenas de miles de tokens pueden analizarse en una única GPU consumer de 16 GB, algo inviable con el pack F8 oficial a 128k.
- Despliegue en estaciones de trabajo con GPU Blackwell consumer: la combinación de NVFP4 y decodificación especulativa ofrece unos 85 tokens por segundo de decodificación, suficiente para interfaces interactivas en tiempo real.
- Generación aumentada por recuperación (RAG) con contexto masivo: la ventana de 262k tokens permite inyectar muchos fragmentos recuperados sin recortes agresivos, reduciendo la pérdida de información relevante.
- Prototipado e investigación en cuantización: sirve como referencia reproducible para evaluar el impacto de NVFP4 en MLP frente a FP8 en tareas de generación, con métricas de prefill, decode y aceptación de drafter publicadas.
- Inferencia de bajo coste en hardware único: al caber en 16 GB de VRAM con margen (9,63-10,01 GiB según contexto), permite servir el modelo en una sola GPU sin clúster ni parallelism.
- Evaluación comparativa de motores: útil para medir el rendimiento del motor Basalt frente a vLLM, llama.cpp u otros en el mismo modelo base y hardware.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de drafter | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 65.536 | fp8 | 2.048 | 4.942,6 | 85,6 | 55,3 % | 9,63 | 4,08 |
| 131.072 | fp8 | 2.048 | 4.934,5 | 85,5 | 54,8 % | 9,76 | 4,08 |
| 262.144 | fp8 | 2.048 | 4.903,0 | 86,5 | 56,6 % | 10,01 | 4,08 |

Comparación con el pack F8 oficial a 64k de contexto: 4.213,6 t/s de prefill y 67,9 t/s de decode, con 13,38 GiB de VRAM; el pack F8 no puede servir 128k con KV FP8 en 16 GB.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,63 GiB a 64k de contexto, 9,76 GiB a 128k y 10,01 GiB a 262k, con KV en FP8 y reserva de 1.024 MiB.
- RAM del sistema: aproximadamente 4,08 GiB en las mediciones publicadas.
- GPU recomendadas: NVIDIA Blackwell con `sm_120`; el fabricante valida en RTX 5060 Ti de 16 GB. Otras GPU Blackwell (por ejemplo, serie RTX 50 superior o datacenter Blackwell) deberían funcionar, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: sí, en RTX 5060 Ti de 16 GB y, por extensión, en cualquier GPU Blackwell con al menos 11-12 GiB de VRAM para contexto completo.
- Opciones de despliegue: exclusivamente el motor Basalt (versión 0.6.0 o superior; mediciones con 0.7.1.327) mediante `basalt-inference serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato .basalt es propietario.
- Latencia y throughput: prefill en torno a 4.900 t/s y decode en torno a 85-86 t/s con profundidad de prompt de 2.048 tokens; la aceptación del drafter se mantiene estable entre 54,8 % y 56,6 % en todos los contextos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | VRAM a 64k | Licencia |
|---|---|---|---|---|---|
| gemma-4-12B-it-NVFP4-F8-basalt (este) | 12B | 262.144 | .basalt / Basalt | 9,63 GiB | Apache 2.0 |
| gemma-4-12B-it pack F8 oficial (Basalt) | 12B | 64k en 16 GB (128k no cabe) | .basalt / Basalt | 13,38 GiB | Apache 2.0 |
| google/gemma-4-12B-it (original) | 12B | no disponible en esta ficha | safetensors / múltiples motores | no disponible | Apache 2.0 |

La comparación con alternativas de otros formatos (GGUF, AWQ, GPTQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU NVIDIA Blackwell (`sm_120`); no funciona en arquitecturas anteriores (Ampere, Ada) ni en CPU.
- Dependencia de motor: solo se sirve con Basalt 0.6.0 o superior; el formato .basalt no es portable a otros motores de inferencia.
- Calidad tras cuantización: no se han publicado evaluaciones de calidad (perplejidad, benchmarks de razonamiento o código) que cuantifiquen la degradación frente al modelo original en FP16/BF16.
- Sin visión: es un pack text-only; no debe servirse con flags de visión.
- Idiomas: la información disponible no detalla los idiomas soportados; conviene verificar en la model card del modelo base.
- Sesgos y alucinación: no hay información específica en la documentación proporcionada; se heredan los riesgos del modelo base de Google.
- Licencia: Apache 2.0 según la model card, coincidente con el modelo base; no obstante, conviene revisar los términos de uso de Gemma publicados por Google para el modelo original.
- Repositorio de terceros: el pack lo publica un usuario individual (geoffsym), no Google; la integridad debe verificarse con el SHA-256 indicado (`1ea4bcbf...d5c25`).

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/gemma-4-12B-it-NVFP4-F8-basalt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter: https://huggingface.co/google/gemma-4-12B-it-assistant
- Pack de referencia del mismo autor de Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md

# jesdga/Qwen3.6-35B-A3B-Basalt

## Resumen

Qwen3.6-35B-A3B-Basalt es un paquete de pesos cuantizados y reempaquetados del modelo Qwen3.6-35B-A3B de Qwen, preparado por el desarrollador independiente jesdga para su uso con Basalt, un motor de inferencia local orientado a GPUs NVIDIA Blackwell (sm_120). No se trata de un fine-tuning ni de un modelo nuevo: es una conversión del checkpoint oficial en BF16 a un formato propietario que integra en un único fichero los pesos, el tokenizador, la plantilla de chat, la torre de visión y el drafter MTP del propio modelo. El objetivo es permitir ejecutar el modelo completo, con todos los pesos residentes en una sola tarjeta Blackwell, sin fragmentación ni descarga parcial de capas.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del nombre. La conversión emplea cuantización NVFP4 para los expertos enrutados y Q8_0 para las matrices de atención, GDN y expertos compartidos, lo que reduce el peso del repositorio a 22,6 GB (21,1 GiB). El contexto máximo soportado es de 262.144 tokens, configurable mediante el parámetro `--max-context`, con un valor por defecto de 8.192.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: motores de inferencia especializados que publican sus propios artefactos cuantizados para hardware concreto, en este caso Blackwell, con API compatible con OpenAI y Anthropic. Esto permite a desarrolladores desplegar un MoE de 35B en una única GPU de consumo profesional (RTX 5090) con velocidades de decodificación superiores a 500 tokens por segundo en prosa y más de 1.000 en salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con torre de visión y drafter MTP integrados |
| Parametros totales | 35B (aproximado, segun nomenclatura del nombre) |
| Parametros activos | ~3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (atencion, GDN, expertos compartidos), BF16 (router, gate, embeddings), F8_E4M3 con escala FP32 por fila (cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo MoE con 256 expertos enrutados por capa y top-8 en la selección de expertos, segun se detalla en la tabla de composición del fichero. La arquitectura incluye componentes GDN (probablemente un mecanismo de atención lineal o híbrido, aunque la model card no lo desarrolla), matrices de atención y expertos compartidos. El paquete Basalt conserva el drafter MTP (multi-token prediction) del propio modelo, que se emplea para decodificación especulativa con verificación de tokens, de modo que la salida final es la del modelo original y no la del drafter.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la model card de esta conversión no los detalla. La innovación técnica destacable de este artefacto es el esquema de cuantización mixta: los expertos enrutados se redondean a NVFP4 en la GPU desde BF16, mientras que las partes sensibles (router, gate, embeddings) se mantienen en BF16 y la cabeza de salida usa F8_E4M3 con escala FP32 por fila. El resultado declarado es una divergencia media de KLD de 0,0119 ± 0,0004 y una concordancia top-1 del 96,82 ± 0,10 % frente al modelo BF16 en vLLM, con una ratio de perplejidad de 1,0113.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento y resolución de problemas, con modo de pensamiento (thinking) que puede desactivarse; la suite de calidad se evaluó con thinking off.
- Generación de código y salida estructurada, con aceptación de borrador del 98,3 % en decodificación estructurada.
- Capacidades de visión, al incluirse la torre de visión en el fichero.
- Soporte de tool calling y function calling, evaluado en la suite de calidad con conversaciones de tool-call.
- Capacidades multilingües, evaluadas en la suite de calidad con conversaciones multilingües (aunque no se detallan los idiomas concretos).
- Decodificación especulativa mediante el drafter MTP integrado, activado por defecto y desactivable con `--spec 0`.
- Servido mediante API compatible con OpenAI y Anthropic a través del motor Basalt.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno de hasta 262.144 tokens, adecuado para atención al cliente o asistentes personales que necesitan recordar documentación extensa sin truncar.
- Generación de código en producción: la alta aceptación de borrador en salida estructurada (98,3 %) y la velocidad de 1.005 tok/s lo hacen apto para pipelines de generación de código con formato fijo, integrables vía API compatible con OpenAI.
- Agentes autónomos con tool calling: el soporte de function calling y el modo de razonamiento multi-paso permiten construir agentes que invocan herramientas externas y planifican tareas, con la ventaja de ejecutarse íntegramente en local.
- Análisis de documentos con imágenes: la torre de visión integrada permite procesar capturas, diagramas o PDFs escaneados junto con texto en un mismo contexto, útil para extracción de información estructurada.
- Despliegue en estación de trabajo con una sola GPU: al caber en una RTX 5090 con todos los pesos en la tarjeta, es viable para equipos de investigación que no disponen de clústeres multi-GPU.
- Prototipado rápido con API compatible: al exponer endpoints compatibles con OpenAI y Anthropic, se puede sustituir un proveedor cloud por este modelo local sin reescribir el código de integración.
- Evaluación de precisión cuantizada: el paquete incluye referencias de calidad y comandos de benchmark, lo que permite a investigadores medir el impacto de NVFP4 frente a BF16 en sus propias tareas.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y de calidad frente al modelo BF16 en vLLM, pero no benchmarks estándar tipo MMLU, HumanEval o GSM8K.

| Prueba | Resultado |
|---|---|
| Lectura de prompt, 16K tokens | 25.517 tok/s |
| Decodificación, conversación | 544 tok/s (aceptación de borrador 68,3 %) |
| Decodificación, salida estructurada | 1.005 tok/s (aceptación de borrador 98,3 %) |
| Decodificación, prosa | 503 tok/s (aceptación de borrador 62,3 %) |
| KLD media vs BF16 | 0,0119 ± 0,0004 |
| Concordancia top-1 vs BF16 | 96,82 ± 0,10 % |
| Ratio de perplejidad vs BF16 | 1,0113 |

Las pruebas se ejecutaron con `basalt-bench --seed 1 -r 2` en una RTX 5090 a 400 W, con `--kv int8` y el drafter MTP en su configuración por defecto. La suite de calidad consta de 417 conversaciones (chat, código, razonamiento, multilingüe, tool-call y contexto largo) con 190.794 tokens puntuados, en modo greedy y con thinking desactivado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,6 GB (21,1 GiB) para los pesos en NVFP4; la caché KV adicional depende de `--kv int8` o `--kv nvfp4` y de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA Blackwell (sm_120), en concreto una RTX 5090 según los benchmarks publicados. El motor rechaza modos multi-GPU para este modelo.
- Cabe en GPU de consumo: sí, en RTX 5090 (Blackwell). No es compatible con arquitecturas anteriores (Ampere, Ada) según la restricción sm_120 del motor.
- Opciones de despliegue: exclusivamente el motor Basalt (versión 0.6.1 o posterior), con API compatible con OpenAI y Anthropic. No se soportan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: 25.517 tok/s en lectura de prompt de 16K tokens; 503-1.005 tok/s en decodificación según el tipo de salida, con aceptación de borrador entre 62,3 % y 98,3 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Basalt (este) | 35B totales, ~3B activos | 262.144 | Apache-2.0 | `.basalt`, solo Basalt | Hugging Face, 18.698 descargas |
| Qwen3.6-35B-A3B (original) | 35B totales, ~3B activos | no disponible en esta ficha | Apache-2.0 | BF16 (safetensors), vLLM y otros | Hugging Face (Qwen oficial) |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras alternativas MoE de 30-40B no está disponible en la información proporcionada. La diferencia principal frente al original es el formato y el motor: el paquete Basalt solo se ejecuta en GPUs Blackwell mediante el motor Basalt, mientras que el original en BF16 requiere más VRAM y es compatible con motores estándar.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el formato `.basalt` no es portable a vLLM, llama.cpp, Ollama, TGI ni otras herramientas estándar.
- Restricción de hardware: solo funciona en NVIDIA Blackwell (sm_120); no hay soporte multi-GPU para este modelo.
- No es una versión oficial de Qwen: es una conversión no oficial, distribuida bajo la misma licencia Apache-2.0 pero sin respaldo del equipo de Qwen.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez en la información disponible.
- Idiomas soportados no especificados: aunque la suite de calidad incluye pruebas multilingües, no se detallan los idiomas cubiertos.
- La cuantización NVFP4 introduce una divergencia medible frente a BF16 (KLD 0,0119, concordancia top-1 del 96,82 %), aceptable para la mayoría de usos pero no despreciable en tareas de alta precisión.
- El modo thinking debe desactivarse explícitamente para reproducir las condiciones de la suite de calidad; el comportamiento con thinking activado no se documenta en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y del motor Basalt (MIT) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesdga/Qwen3.6-35B-A3B-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen36-35b-a3b.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Dataset de referencia de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Sitio web de Basalt: https://basaltllm.com

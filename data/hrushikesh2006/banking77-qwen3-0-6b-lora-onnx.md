# hrushikesh2006/banking77-qwen3-0.6b-lora-onnx

## Resumen

`hrushikesh2006/banking77-qwen3-0.6b-lora-onnx` es una exportación ONNX cuantizada a 4 bits de Qwen/Qwen3-0.6B ajustado con un adaptador LoRA sobre el conjunto de datos Banking77 (PolyAI) para clasificación de intenciones en dominio bancario. Lo publica el usuario hrushikesh2006 y está pensado para ejecutarse íntegramente en el navegador mediante Transformers.js, con backend WebGPU o WASM, sin servidor ni cuotas de API.

El modelo resuelve una tarea acotada: asignar una consulta de cliente bancario a una de las 77 intenciones canónicas de Banking77. Frente a la alternativa de exponer un LLM grande vía API, propone una inferencia local de ~405 MB con latencia estimada de ~0,21 s por mensaje en CPU, lo que lo hace adecuado para demos, prototipos y aplicaciones web con requisitos de privacidad.

Técnicamente es un transformer decoder-only de Qwen3 con 0,6B parámetros, adaptado con LoRA (rango 16, alpha 32, 10,09M parámetros entrenables), fusionado y cuantizado en peso 4 bits simétrico (block_size=64) para ONNX Runtime. El repositorio, creado el 26 de diciembre de 2026, registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado; exportación ONNX |
| Parametros totales | ~0,6B (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3-0.6B; no se indica en la model card) |
| Tipos de cuantizacion | 4-bit simétrico weight-only (block_size=64, MatMulNBits + GatherBlockQuantized); tag de cuantización `q4` en Transformers.js |
| Idiomas soportados | No disponibles (el dataset Banking77 es en inglés; la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx` de 1,4 MB + `onnx/model_q4.onnx_data` de 403,4 MB; ~404,8 MB totales) |
| Parametros del adaptador LoRA | 10,09M entrenables (rango 16, alpha 32) |
| Libreria | transformers.js |
| Pipeline declarado | text-classification |
| Revision del modelo base | c1899de289a04d12100db370d81485cdf75e47ca |
| Fecha de creacion | 2026-12-26T15:05:17Z |
| Ultima actualizacion | 2026-12-26T15:39:27Z |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parámetros. Sobre él se entrenó un adaptador LoRA con rango 16 y alpha 32 (10,09M parámetros entrenables) sobre el dataset PolyAI/banking77, orientado a clasificación de intenciones. Posteriormente el adaptador se fusionó en el modelo base y se exportó a ONNX con cuantización de pesos a 4 bits simétricos por bloques de 64, usando los operadores `MatMulNBits` y `GatherBlockQuantized` de ONNX Runtime.

Como se trata de un ajuste supervisado sobre un dataset de clasificación, la model card no menciona fases de RLHF, DPO ni preentrenamiento adicional. La generación se realiza en modo greedy (`do_sample: false`) con la plantilla de chat de Qwen3 y las etiquetas think desactivadas (`enable_thinking: false`), de forma que el modelo emite directamente el nombre de la intención con un máximo de 20 tokens nuevos. No se documentan innovaciones técnicas adicionales más allá de la propia exportación cuantizada para el navegador.

## Capacidades

- Clasificación de intenciones bancarias en una de las 77 etiquetas canónicas de Banking77 mediante instrucción en lenguaje natural.
- Generación de texto autoregresiva heredada del modelo base (Qwen3-0.6B), orientada aquí a la emisión de la etiqueta de intención.
- Ejecución de la tarea de clasificación en inferencia local sin servidor, con backend WebGPU o WASM en el navegador.
- Cumplimiento de plantilla de chat (system + user) con las etiquetas think desactivadas para evitar razonamiento intermedio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la model card).

## Casos de uso

- Enrutado de consultas en una demo de banca online en el navegador: la consulta del usuario se clasifica localmente en una de las 77 intenciones y se redirige al flujo correspondiente, sin enviar datos a un servidor.
- Triaje previo en atención al cliente: el modelo clasifica tickets o mensajes de chat antes de escalarlos a un agente humano o a un bot específico, con ~0,21 s por mensaje en CPU.
- Aplicaciones web con privacidad estricta: al ejecutarse vía Transformers.js en WebGPU/WASM, los mensajes del cliente no salen del cliente, útil en contextos regulados donde no se permite enviar texto a una API externa.
- Prototipado rápido de clasificadores de dominio: el patrón Qwen3-0.6B + LoRA + ONNX q4 sirve como plantilla reutilizable para otros dominios cambiando el dataset, con un presupuesto de ~405 MB de descarga.
- Clasificación por lotes en el cliente: la misma API de Transformers.js permite procesar mensajes de forma secuencial para generar etiquetas en paneles de análisis sin coste de API.
- Validación offline de cuentas de intenciones: dado el 90,9% de acierto exacto sobre `examples.json` y el 97,4% de etiquetas válidas, es utilizable en pruebas y QA de pipelines de clasificación antes de llevar el modelo a producción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / notas |
|---|---|---|
| Accuracy del adaptador LoRA original (BF16/FP32) | 92,60% | Test de Banking77, 3.080 filas |
| Macro F1 del adaptador LoRA original | 0,9271 | Test de Banking77 |
| Etiquetas validas del adaptador LoRA original | 99,74% | Test de Banking77 |
| Exact match de esta exportacion ONNX q4 | 70/77 (90,9%) | `examples.json`, 77 intenciones canónicas |
| Etiquetas validas de la exportacion ONNX q4 | 75/77 (97,4%) | `examples.json` |
| Latencia | ~0,21 s/mensaje en CPU | Exportacion ONNX q4 |
| Comprobacion en `@huggingface/transformers@4.3.2` | Coincidencia greedy exacta en `lost_or_stolen_card`, `transaction_charged_twice`, `passcode_forgotten` | — |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~404,8 MB para los dos ficheros ONNX (`onnx/model_q4.onnx` 1,4 MB + `onnx/model_q4.onnx_data` 403,4 MB).
- VRAM/RAM en inferencia: no disponible de forma explícita; dado que el peso cuantizado a 4 bits ocupa ~405 MB, cabe en cualquier GPU de consumo y en un portátil, y funciona en CPU (WASM) con la latencia reportada.
- GPU recomendadas: no se listan GPU concretas en la model card; el backend WebGPU puede ejecutarse en cualquier navegador compatible, y en servidor con GPU de NVIDIA/AMD estándar mediante ONNX Runtime.
- Consumer GPU: cabe en tarjetas de consumo actuales (cualquier GPU con ~0,4 GB disponibles para pesos) y en CPU.
- Opciones de despliegue: Transformers.js en navegador (WebGPU o WASM) y ONNX Runtime en servidor; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI porque el formato es ONNX con pesos cuantizados q4 específicos.
- Latencia y throughput: ~0,21 s por mensaje en CPU (dato único publicado); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking77-qwen3-0.6b-lora-onnx (este) | 0,6B | No disponible | 90,9% exact match en `examples.json`; 92,60% accuracy del LoRA original en test | Apache-2.0 | Hugging Face, formato ONNX q4 |
| Qwen/Qwen3-0.6B (base) | 0,6B | Depende del base; no disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Clasificadores clásicos (TF-IDF + regresión / DistilBERT) sobre Banking77 | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos comparativos verificados para otras alternativas de la misma categoría dentro de la información proporcionada; la única comparación documentada es la del propio adaptador LoRA frente a su exportación cuantizada (92,60% → 90,9% de exact match en los ejemplos canónicos).

## Limitaciones y advertencias

- Dominio estricto: solo reconoce las 77 intenciones de Banking77; cualquier consulta fuera de dominio o plantilla resultará en una etiqueta potencialmente incorrecta.
- Cuantización con pérdida: el paso a q4 reduce el rendimiento respecto al LoRA original (92,60% de accuracy en test frente a 90,9% de exact match en `examples.json`), y el 2,6% de etiquetas inválidas (2/77) implica que el pipeline debe validar la cadena devuelta contra la lista de 77 intenciones.
- Riesgo de alucinación: al ser un modelo generativo que emite texto libre, puede devolver etiquetas no canónicas o texto extra; se debe limitar `max_new_tokens` (la model card usa 20) y validar la salida.
- Idiomas: no se declaran; el dataset Banking77 está en inglés, por lo que el comportamiento en castellano no está garantizado.
- Contexto: la model card no documenta la longitud de contexto efectiva; las consultas largas pueden truncarse según la configuración del tokenizador.
- Formato específico: los pesos ONNX q4 con operadores `MatMulNBits` y `GatherBlockQuantized` no son portables a otros runtimes sin reconversión; el uso se limita a Transformers.js y ONNX Runtime.
- Licencia: Apache-2.0 en el repositorio, heredada del modelo base Qwen3-0.6B; el dataset PolyAI/banking77 se cita como CC BY 4.0, por lo que debe respetarse la atribución del dataset.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay evidencia de uso en producción ni de una evaluación extensa más allá de `examples.json` y el test de Banking77 reportado por el autor.
- No se mencionan sesgos específicos ni consideraciones éticas en la model card; al tratarse de un modelo de dominio acotado, los sesgos relevantes son los del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hrushikesh2006/banking77-qwen3-0.6b-lora-onnx
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset PolyAI/banking77: https://huggingface.co/datasets/PolyAI/banking77
- Repositorio fuente en GitHub: https://github.com/Legend2006H/LORA-the-AUTOMATION-GOAT-OF-THE-AI

# loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantización `UD-Q6_K_XL`. No es un modelo entrenado desde cero ni un fine-tune de pesos: es un artefacto de empaquetado y optimización de inferencia orientado a hardware AMD, concretamente a la APU Ryzen AI Max+ 395 "Strix Halo", generado con el flujo de trabajo loom-skills.

El modelo subyacente es Qwen4-35B-A3B, un modelo de la familia Qwen con 35.000 millones de parámetros totales y 3.000 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE). El paquete incluye capacidades multimodales (pipeline image-text-to-text), decodificación especulativa mediante MTP (multi-token prediction) y un preset de contexto largo de hasta 1.048.576 tokens.

La relevancia de este paquete es doble: por un lado, demuestra que es posible servir un MoE de 35B con cuantización Q6_K en una APU consumer con memoria unificada; por otro, publica mediciones comparativas frente a llama.cpp ROCm que muestran mejoras de entre el 46 % y el 227 % en decodificación y prefill según el escenario. La licencia es MIT y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el nombre del modelo (A3B); detalles internos no disponibles |
| Parametros totales | 35B (aproximado, según nomenclatura) |
| Parametros activos | 3B (aproximado, según nomenclatura) |
| Longitud de contexto | Hasta 1.048.576 tokens (preset `chat-1m`) |
| Tipos de cuantizacion | GGUF `UD-Q6_K_XL` (Q6_K con mezcla de capas); MTP en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf`), empaquetado como `.loom` |
| Pipeline | image-text-to-text (multimodal) |
| Decodificacion especulativa | Sí, mediante MTP (`mtp-Qwen4-35B-A3B-Q8_0.gguf`), profundidad de borrador 2 |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (memoria unificada) |
| Backend | loom-serve sobre ROCm (`amdgpu://`) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, con 35.000 millones de parámetros totales y 3.000 millones activos por token. El paquete Loom no modifica los pesos: toma el GGUF de Unsloth en cuantización dinámica `UD-Q6_K_XL` y lo acompaña de programas `.loom` y presets de servicio que configuran el reparto de memoria, el pool de memoria fijo o elástico, y la decodificación especulativa.

La innovación técnica del paquete no está en el entrenamiento sino en el runtime. Loom utiliza espera activa para las completaciones de GPU (`completion_spin_ns=4294967295`), lo que consume CPU mientras hay trabajo en vuelo en la GPU pero reduce la latencia de sincronización. Además integra decodificación especulativa con MTP, con una tasa de aceptación de tokens borradorados del 71 % en una sola secuencia y del 66 % en cuatro secuencias. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento opcional controlable mediante `enable_thinking` en la plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con imágenes y texto.
- Decodificación especulativa con MTP para acelerar la generación en una y varias secuencias.
- Servicio de contexto largo: preset `chat-1m` con hasta 1.048.576 tokens por petición.
- Servicio multi-stream: soporte de al menos 4 peticiones paralelas con agregación de throughput.
- API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con el preset `chat-1m` se pueden enviar hasta 1.048.576 tokens en una sola petición, lo que permite analizar libros completos, expedientes o bases de código extensas sin fragmentación. La medición publicada de una petición de 1.048.488 tokens completada en 854 s respalda la viabilidad.
- Asistente multimodal en estación de trabajo: al ser un modelo image-text-to-text servido sobre una APU con memoria unificada, resulta adecuado para flujos que combinan capturas de pantalla, diagramas o documentos escaneados con preguntas en lenguaje natural.
- Servicio de chat de baja latencia en hardware consumer: con 69,5 tok/s de decodificación en prompt corto y muestreo recomendado, es viable para atención al cliente o asistentes interactivos en una única máquina Strix Halo.
- Inferencia por lotes con múltiples usuarios: el rendimiento agregado de 154,7 tok/s con 4 streams permite servir a varios usuarios concurrentes en una sola APU, útil para equipos pequeños o entornos de desarrollo internos.
- Evaluación y prototipado de modelos MoE de 35B sin GPU dedicada: el paquete permite probar un MoE grande en una APU con memoria unificada, reduciendo la barrera de entrada frente a soluciones que requieren A100 o H100.
- Investigación en decodificación especulativa: al incluir MTP con tasas de aceptación medidas (71 % en una secuencia, 66 % en cuatro), sirve como banco de pruebas para estudiar el equilibrio entre profundidad de borrador, aceptación y throughput.
- Sustitución de llama.cpp en pipelines ROCm existentes: al ofrecer API compatible con OpenAI y mejoras medidas de hasta el 227 % en prefill, puede integrarse en infraestructuras que ya usan llama.cpp ROCm sin cambiar la interfaz de cliente.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1397` con el mismo GGUF y los mismos prompts:

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 69,5 | +46 % | 87 % |
| Decode tok/s, prompt corto, greedy | 76,2 | +57 % | 86 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 67,5 | +59 % | 81 % |
| Decode tok/s, contexto 2k, greedy | 83,4 | +89 % | 79 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 71,9 | no disponible | 84 % |
| Decode tok/s, contexto 32k, greedy | 80,9 | +112 % | 84 % |
| Prefill tok/s, documento 1k | 2533,6 | +196 % | 34 % |
| Prefill tok/s, documento 2k | 2872,5 | +208 % | 39 % |
| Prefill tok/s, documento 8k | 3083,9 | +215 % | 45 % |
| Prefill tok/s, documento 16k | 2824,0 | +206 % | 46 % |
| Prefill tok/s, documento 32k | 2698,1 | +227 % | 52 % |
| 4 streams, decode agregado, muestreo recomendado | 154,7 | +69 % | 42 % |
| 4 streams, decode agregado, greedy | 159,9 | +54 % | 42 % |
| Tokens borradorados aceptados (especulativa) | 71 % | n/a | n/a |

Mediciones adicionales del preset `chat-1m`: 76,5 tok/s de decode, 79,3 tok/s a 32k de contexto, 158,5 tok/s con 4 streams, y una petición de 1.048.488 tokens completada en 854 s. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: la cuantización `UD-Q6_K_XL` de un modelo de 35B ocupa aproximadamente 25-30 GB en disco y en memoria; el preset `chat-1m` con `--pool_backing=elastic` se lanzó con `--memory_bytes=100000000000` (100 GB), lo que refleja el requisito para contexto de un millón de tokens.
- GPU/APU recomendada: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada, que es el hardware sobre el que se midieron todos los datos publicados.
- GPU dedicadas: no se han publicado mediciones en A100, H100 ni RTX 4090; el paquete está orientado a ROCm y a memoria unificada.
- ¿Cabe en GPU consumer?: sí, en APUs con memoria unificada suficiente (Strix Halo); en GPUs dedicadas de 24 GB como la RTX 4090 no cabría en Q6_K sin offloading parcial.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), con soporte de instalación vía `pipx`; también disponible mediante Lemonade (`lemonade pull loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom`).
- Latencia y throughput: 69,5-83,4 tok/s de decode según muestreo y contexto; 2533-3083 tok/s de prefill; 154,7-159,9 tok/s agregados con 4 streams; 854 s para una petición de 1.048.488 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q6_K_XL-loom | 35B totales / 3B activos | 1.048.576 tokens | 69,5-83,4 tok/s decode; 2533-3083 tok/s prefill en Strix Halo | MIT | Hugging Face (paquete Loom) |
| Mismo GGUF en llama.cpp ROCm b1397 | 35B totales / 3B activos | Configurado por el servidor | Inferior en todas las métricas medidas (margen de +46 % a +227 % para Loom) | MIT (modelo base) | llama.cpp |
| Mismo GGUF en Gufo | 35B totales / 3B activos | no disponible | Loom +2 % a +55 % según métrica | MIT (modelo base) | Gufo |

No se dispone de datos de benchmarks académicos ni de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está optimizado y medido exclusivamente para AMD Ryzen AI Max+ 395 "Strix Halo"; el rendimiento en otras GPUs o APUs no está documentado.
- No es un modelo nuevo ni un fine-tune: es un empaquetado del GGUF de Unsloth, por lo que hereda los sesgos y limitaciones del modelo base Qwen4-35B-A3B.
- Los benchmarks publicados son de rendimiento de inferencia, no de calidad; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación.
- El preset `chat-1m` requiere `--pool_backing=elastic` y del orden de 100 GB de memoria; no es viable en configuraciones con menos memoria unificada.
- Las mediciones comparativas con llama.cpp se tomaron en jobs distintos y en fechas distintas (llama.cpp el 2026-12-06, Loom el 2026-12-07), con una sola medición de llama.cpp reutilizada; la metodología reconoce que no hubo barrido de tuning en ninguno de los dos motores.
- Los idiomas soportados no están declarados en la información disponible, lo que impide garantizar calidad multilingüe.
- No hay información sobre tool calling, capacidades de agente ni restricciones de uso comercial más allá de la licencia MIT.
- La licencia MIT del paquete no necesariamente cubre los términos del modelo base; conviene verificar la licencia de `unsloth/Qwen4-35B-A3B-GGUF` antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q6_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks Loom (DevLab Dispatch 47724691973): https://github.com/loom-fun/loom-skills/actions/runs/47724691973
- Run de benchmarks llama.cpp (DevLab Dispatch 47683490344): https://github.com/loom-fun/loom-skills/actions/runs/47683490344

# casanovalonso/Ember-2B-base-Trellis-LDLQ-RCO

## Resumen
Ember-2B-base-Trellis-LDLQ-RCO es una cuantización de precisión mixta del modelo base Ember-2B-base, publicada por el usuario casanovalonso mediante la herramienta Pumita. El checkpoint ocupa 1,07 GB en disco y mantiene la arquitectura original de 1,97 mil millones de parámetros totales, con unos 390 millones activos por token al tratarse de un modelo MoE. Se distribuye bajo licencia Apache 2.0 y está orientado a la generación de texto y completado de código en inglés.

El interés de esta ficha radica en que ilustra una técnica de compresión agresiva (códigos Trellis de 2 bits combinados con Q4_0, Q8_0 y asignación guiada por RCO) aplicada a un modelo MoE, con resultados de evaluación medidos frente al modelo en FP32. No es un modelo conversacional ni instruido: carece de plantilla de chat y de ajuste por instrucciones, y su carga requiere el lector específico de Pumita, no siendo compatible con Transformers estándar, llama.cpp ni herramientas GGUF convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 24 capas con 23 bloques enrutados de 32 expertos |
| Parámetros totales | 1,97 mil millones |
| Parámetros activos | ~390 millones por token |
| Longitud de contexto | No disponible explícitamente (la validación de recuperación en contexto largo no se realizó para esta exportación) |
| Tipos de cuantización | Trellis 2 bits por peso (escala cada 64 pesos), Q4_0, Q8_0, filas afinas de 4 bits en tablas Engram; media de 3,008 bits por peso en proyecciones enrutadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con diseño empaquetado propio que requiere el lector de Pumita |

## Arquitectura y entrenamiento
El modelo subyacente, Ember-2B-base (desarrollado por Liquor-06), es un transformer con arquitectura de mezcla de expertos (MoE) de 24 capas y 23 bloques enrutados con 32 expertos cada uno. La versión cuantizada aplica LDLQ por experto: 488 expertos codificados con códigos Trellis de 2 bits con una escala por cada 64 pesos, otros 248 expertos en Q4_0, y una adaptación binaria de RCO en 960 pasos seleccionó la asignación de precisión usando 276.480 posiciones de calibración con enrutamiento activo. Las dos tablas Engram emplean filas afinas de 4 bits, las matrices elegibles usan Q8_0 y el resto de tensores conservan sus tipos originales.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni procesos de RLHF o DPO del modelo base. El checkpoint es una cuantización, no un reentrenamiento, y no se proporciona información sobre el proceso de entrenamiento original más allá de los datos de evaluación.

## Capacidades
- Generación de texto en inglés y completado de código (modelo base, sin instrucciones).
- Razonamiento de sentido común y comprensión de lenguaje que admiten evaluación en tareas de opción múltiple.
- Capacidad matemática limitada (GSM8K: 9,70 % en el split completo; 25 % de azar en MMLU).
- Código en Python: genera soluciones funcionales en HumanEval (23,17 %) y MBPP (30,00 %).
- No soporta tool calling ni function calling (no hay ajuste para ello).
- No está diseñado para agentes ni razonamiento multi-paso estructurado.
- Multilingüismo: solo inglés.
- No incluye modo de pensamiento (thinking), visión ni audio.

## Casos de uso
- Completado de código en editores locales: el modelo puede autocompletar fragmentos de Python e inglés con baja huella en disco, aunque su calidad en HumanEval y MBPP es limitada y requiere revisión manual.
- Evaluación de técnicas de cuantización MoE: sirve como referencia para estudiar el impacto de LDLQ y RCO sobre un MoE de 2B, con datos de perplejidad y benchmarks comparativos publicados.
- Docencia e investigación sobre descriptores Trellis: muestra cómo se distribuye la precisión entre expertos y cómo afecta al rendimiento en tareas específicas.
- Prototipado en hardware AMD/ROCm: está evaluado en Radeon RX 9070 XT con PyTorch ROCm, por lo que es útil para entornos con GPU AMD donde no se dispone de CUDA.
- Pruebas de despliegue con lector personalizado: permite verificar el flujo de carga con Pumita en Windows, con verificación de hashes SHA-256.
- Generación de texto de continuación en inglés: el modelo puede usarse para tareas de continuación de prosa en inglés, con advertencia sobre su bajo nivel de acierto en MMLU (27,23 %).

## Benchmarks y rendimiento

| Tarea | Ítems emparejados | Autor FP32 | RCO emparejado | RCO split completo |
|---|---:|---:|---:|---:|
| HellaSwag | 1.000 | 50,60 | 48,40 | 50,58 (5.079/10.042) |
| ARC-Easy | 1.000 | 64,40 | 64,30 | 65,61 (1.559/2.376) |
| ARC-Challenge | 1.000 | 31,60 | 32,40 | 32,42 (380/1.172) |
| PIQA | 1.000 | 71,20 | 70,60 | 69,64 (1.280/1.838) |
| WinoGrande | 1.000 | 56,20 | 56,50 | 56,83 (720/1.267) |
| MMLU | 570 | 23,86 | 25,96 | 27,23 (3.823/14.042) |
| GSM8K | 100 | 15,00 | 11,00 | 9,70 (128/1.319) |
| HumanEval | 164 | 28,66 | 23,17 | 23,17 (38/164) |
| MBPP | 500 | 34,40 | 30,00 | 30,00 (150/500) |

Perplejidad en 65.024 objetivos de siguiente token (512 ventanas de desarrollo): FP32 = 14,89054; RCO = 15,25201. Divergencia KL media desde FP32: 0,028304 nats por objetivo. Las mayores pérdidas se observan en generación de código (HumanEval: nueve problemas menos; MBPP: 22 problemas menos). MMLU permanece cerca del 25 % de azar.

## Requisitos de hardware
- RAM: al menos 16 GB de RAM de sistema para el ejemplo CPU corto (el lector expande pesos a FP32 en memoria).
- VRAM: no se proporciona una cifra específica, pero el tamaño del archivo (1,07 GB) no refleja el consumo de inferencia; el lector expande pesos a FP32.
- GPU recomendada: Radeon RX 9070 XT con PyTorch ROCm (evaluada por el autor). En GPUs NVIDIA se podría usar PyTorch CUDA con el mismo lector, aunque no está documentado.
- Compatibilidad con GPU de consumo: no se confirma, dado que la expansión a FP32 eleva los requisitos de memoria.
- Despliegue: exclusivamente mediante el runner incluido de Pumita (no compatible con llama.cpp, GGUF, vLLM ni TGI estándar).
- Latencia y throughput: no se indican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, más allá de la comparación del propio cuantizado con su versión FP32 del modelo base Ember-2B-base (recogida en la sección de benchmarks).

## Limitaciones y advertencias
- Es un modelo base sin plantilla de chat ni ajuste por instrucciones: no responde de forma conversacional y no sigue instrucciones.
- La calidad en generación de código se degrada notablemente tras cuantizar (HumanEval y MBPP); el código generado puede ser incorrecto o inseguro y debe revisarse antes de usarse.
- MMLU permanece cerca del nivel de azar (27,23 %), lo que indica capacidad de razonamiento muy limitada.
- Solo soporta inglés.
- La recuperación en contexto largo no fue validada para esta exportación.
- Requiere el lector de Pumita: no funciona con Transformers estándar ni con herramientas GGUF/llama.cpp.
- Para ejecutar el runner se descargan fuentes Git fijadas por commit; el autor recomienda revisarlas antes de ejecutarlas.
- La licencia Apache 2.0 permite uso comercial, pero procede verificar la compatibilidad con el modelo base original.
- No se reclama ninguna mejora de throughput respecto al modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/casanovalonso/Ember-2B-base-Trellis-LDLQ-RCO
- Modelo base: https://huggingface.co/Liquor-06/Ember-2B-base
- Repositorio Pumita: https://github.com/casanovaalonso/pumita
- Lector empaquetado de referencia: https://github.com/casanovaalonso/pumita/blob/da61f9b6215f330a75354fd3cbc5a6c59586f36a/tests/reference/ember_packed.py
- Runtime de Ember: https://github.com/Zihao-Wu06/Ember-2B-base/tree/0a490ae4a41762ec437693d39aed460c231e6a61
- Resultados de evaluación del autor (FP32): https://github.com/Zihao-Wu06/Ember-2B-base/tree/0a490ae4a41762ec437693d39aed460c231e6a61/runs/mac_eval
- Códecs GGML (llama.cpp): https://github.com/casanovaalonso/llama.cpp/tree/3b72f5d9390999bf31b2484505f71a2c08d704c5/gguf-py
- Benchmark numérico (hashes): https://huggingface.co/casanovalonso/Ember-2B-base-Trellis-LDLQ-RCO/blob/main/benchmarks.json
- Paper RCO: https://arxiv.org/abs/2605.00649

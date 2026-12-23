# casanovalonso/Ember-2B-base-Trellis-LDLQ-RCO

## Resumen

Ember-2B-base-Trellis-LDLQ-RCO es una cuantización mixta de precisión del modelo base Ember-2B-base, un transformer de tipo mixture-of-experts (MoE) con 1,97 mil millones de parámetros totales y unos 390 millones activos por token. Lo publica el usuario casanovalonso mediante su herramienta propia quantizame-esta, y ocupa 1,07 GB en disco gracias a una combinación de códigos Trellis de 2 bits, cuantización Q4_0 y Q8_0 según la matriz.

El interés de esta ficha radica en que muestra una técnica agresiva de compresión (LDLQ por experto, asignación de precisión guiada por RCO) aplicada a un MoE pequeño, con una evaluación empírica honesta frente al modelo original en FP32. No es un modelo listo para producción con loaders estándar: requiere el lector incluido en el repositorio, que expande los pesos a FP32 antes de la inferencia, por lo que el ahorro en disco no se traduce en ahorro de memoria en ejecución.

Es relevante ahora porque documenta un enfoque de cuantización sub-3 bits por peso en proyecciones enrutadas, con pérdidas medidas y cuantificadas, en un momento en el que la compresión de MoE es una línea activa de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 24 capas, 23 bloques enrutados de 32 expertos |
| Parametros totales | 1,97 mil millones (modelo base) |
| Parametros activos | ~390 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2 bits (488 expertos, escala por 64 pesos), Q4_0 (248 expertos), Q8_0 (matrices elegibles), filas afines de 4 bits (tablas Engram), tipos originales en el resto |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout empaquetado propio; requiere el lector de quantizame-esta |

## Arquitectura y entrenamiento

El modelo base Ember-2B-base emplea una arquitectura transformer con mezcla de expertos: 24 capas y 23 bloques enrutados, cada uno con 32 expertos. Sobre ese modelo, esta exportación aplica una cuantización mixta de precisión: 488 expertos se codifican con códigos Trellis de 2 bits y una escala cada 64 pesos, 248 expertos adicionales usan Q4_0, las tablas Engram emplean filas afines de 4 bits, otras matrices elegibles pasan a Q8_0 y el resto conserva su tipo original. Las proyecciones enrutadas promedian 3,008 bits por peso incluyendo escalas, aunque el autor advierte que esa cifra no representa la tasa del modelo completo.

La asignación de precisión se seleccionó con una adaptación binaria de 960 pasos del método RCO (referenciado en el paper arXiv:2605.00649), usando 276.480 posiciones de calibración con enrutamiento activo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y completado de código.
- Razonamiento básico y respuesta a preguntas de opción múltiple (rendimiento medido en MMLU, ARC, HellaSwag, PIQA y WinoGrande).
- Resolución de problemas aritméticos elementales (GSM8K) y generación de funciones Python (HumanEval, MBPP), con rendimiento degradado respecto al modelo FP32.
- Modelo base sin plantilla de chat ni ajuste por instrucciones: no soporta diálogo estructurado ni seguimiento de instrucciones.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en cuantización de MoE: el checkpoint permite reproducir y auditar la asignación de precisión por experto (Trellis 2 bits frente a Q4_0) y comparar perplejidad y KL frente a FP32, útil para validar métodos de compresión sub-3 bits.
- Evaluación de pipelines de cuantización propia: sirve como caso de estudio de la herramienta quantizame-esta y de su lector empaquetado, para equipos que desarrollan codecs de pesos.
- Completado de código en entornos de desarrollo interno: el modelo puede autocompletar funciones Python (con pass@1 de 23,17 en HumanEval), siempre con revisión humana y sin uso en producción crítica.
- Prototipado de modelos base en hardware AMD con ROCm: el autor documenta ejecución en Radeon RX 9070 XT con PyTorch ROCm, lo que permite experimentar con inferencia en GPU AMD sin depender de CUDA.
- Generación de texto de bajo coste en disco: con 1,07 GB de checkpoint, es adecuado para distribuir y archivar en repositorios pequeños, aunque la inferencia requiera expandir a FP32.
- Docencia y formación: ilustra de forma concreta el compromiso entre tamaño en disco, memoria de inferencia y pérdida de calidad en benchmarks, con cifras publicadas y verificables.
- Validación de reproducibilidad: el runner incluye comprobación de SHA-256 del checkpoint, tokenizador y metadatos, lo que facilita auditorías de integridad en entornos de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes). Las columnas "Matched items" y "RCO matched" usan el mismo número de muestras y prompts; "RCO full split" cubre el split completo.

| Tarea | Matched items | Autor FP32 | RCO matched | RCO full split |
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

Perplejidad en 65.024 objetivos de siguiente token sobre 512 ventanas de desarrollo: 14,89054 en FP32 y 15,25201 en RCO. KL media directa desde FP32: 0,028304 nats por objetivo.

Las mayores pérdidas se observan en generación de código: HumanEval resuelve 9 problemas menos y MBPP 22 menos. MMLU permanece cerca del nivel de azar (25 %). El autor indica que no se validó la recuperación en contexto largo para esta exportación.

## Requisitos de hardware

- Memoria de sistema: al menos 16 GB de RAM disponible para el ejemplo corto en CPU, ya que el lector expande los pesos a FP32 antes de la inferencia. El tamaño del archivo (1,07 GB) no representa la memoria de inferencia.
- GPU: el autor documenta ejecución en Radeon RX 9070 XT con PyTorch ROCm. No se publican requisitos para GPU NVIDIA ni estimaciones de VRAM específicas.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo NVIDIA; el ejemplo oficial usa CPU PyTorch o AMD con ROCm.
- Despliegue: no es compatible con Transformers estándar, llama.cpp, herramientas GGUF ni widgets de inferencia alojados. Requiere el runner run_ember.py del repositorio, que descarga fuentes fijadas por Git en .ember-runtime y verifica hashes SHA-256.
- Latencia y throughput: el autor no reclama ninguna ganancia de throughput; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember-2B-base-Trellis-LDLQ-RCO | 1,97 B totales / ~390 M activos (MoE) | no disponible | Apache 2.0 | Hugging Face, loader propio | Cuantización mixta Trellis 2 bits / Q4_0 / Q8_0; 1,07 GB en disco |
| Ember-2B-base (FP32) | 1,97 B totales / ~390 M activos (MoE) | no disponible | no disponible en la información | Hugging Face (Liquor-06) | Modelo de referencia; HumanEval 28,66, MBPP 34,40 |
| Modelos densos de ~2 B (p. ej. familia Qwen2.5-1.5B/3B) | ~1,5-3 B | no disponible | variable | Hugging Face, llama.cpp, Ollama | No se dispone de comparación directa medida en esta información |

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat ni ajuste por instrucciones: no debe usarse como asistente conversacional sin un ajuste posterior.
- Degradación medible en código y matemáticas frente a FP32: HumanEval baja de 28,66 a 23,17 y MBPP de 34,40 a 30,00; GSM8K cae de 15,00 a 11,00 en muestras emparejadas.
- MMLU ronda el 25 % (nivel de azar), lo que limita su uso en tareas de conocimiento general.
- El código generado puede ser incorrecto o inseguro; el autor recomienda revisarlo antes de usarlo.
- No se validó la recuperación en contexto largo para esta exportación.
- Incompatibilidad con loaders estándar: Transformers, llama.cpp, GGUF y widgets alojados no pueden cargarlo directamente; requiere el runner y las fuentes fijadas por Git, que deben revisarse antes de ejecutar.
- El runner descarga código de terceros en .ember-runtime durante la primera ejecución; conviene auditar el runner y las fuentes.
- Requiere al menos 16 GB de RAM para el ejemplo en CPU, pese al tamaño reducido del archivo.
- Solo inglés.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones técnicas de carga y la falta de ajuste por instrucciones limitan su aplicación directa en producción.
- Las diferencias pequeñas en subconjuntos de evaluación no establecen mejoras; el autor lo advierte explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/casanovalonso/Ember-2B-base-Trellis-LDLQ-RCO
- Modelo base: https://huggingface.co/Liquor-06/Ember-2B-base
- Herramienta quantizame-esta: https://github.com/casanovaalonso/quantizame-esta
- Lector empaquetado de referencia: https://github.com/casanovaalonso/quantizame-esta/blob/da61f9b6215f330a75354fd3cbc5a6c59586f36a/tests/reference/ember_packed.py
- Runtime de Ember: https://github.com/Zihao-Wu06/Ember-2B-base/tree/0a490ae4a41762ec437693d39aed460c231e6a61
- Resultados S3 del autor: https://github.com/Zihao-Wu06/Ember-2B-base/tree/0a490ae4a41762ec437693d39aed460c231e6a61/runs/mac_eval
- Codecs GGML: https://github.com/casanovaalonso/llama.cpp/tree/3b72f5d9390999bf31b2484505f71a2c08d704c5/gguf-py
- Paper RCO: https://arxiv.org/abs/2605.00649

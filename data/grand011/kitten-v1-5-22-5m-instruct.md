# Grand011/Kitten-V1.5-22.5M-Instruct

## Resumen

Kitten-V1.5-22.5M-Instruct es un modelo de lenguaje conversacional de 22,52 millones de parámetros desarrollado por Grand011, afinado a partir de su modelo base Kitten-V1.5-22.5M-Base. Está diseñado para generación de texto en inglés con soporte nativo de diálogo multi-turno, razonamiento paso a paso en matemáticas y lógica (mediante etiquetas think) y generación de código Python.

Su rasgo diferencial es la arquitectura de recurrencia latente elástica ("High-Loop Elastic Latent Recurrence"): un transformer con repetición de capas cuyos bucles pueden ajustarse en tiempo de inferencia entre k=1 y k=12, lo que equivale a entre 8 y 52 capas efectivas sin cambiar los pesos. Además incorpora decodificación especulativa automática sin pérdida (bit-exact), que acelera la generación entre 1,54x y 2,22x según la configuración.

Es relevante ahora por su combinación inusual de tamaño mínimo (apto para CPU, dispositivos de borde y navegador vía ONNX Runtime Web) con capacidades de razonamiento estructurado (96,7 % en aritmética y álgebra estructurada vista no durante el entrenamiento) y técnicas de inferencia adaptativa normalmente reservadas a modelos mucho mayores. Se publica con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia latente elástica (looped transformer, profundidad elástica k ∈ {1, 2, 4, 8, 12}, 8–52 capas efectivas), código personalizado (`trust_remote_code`) |
| Parámetros totales | 22.516.864 (22,52 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (el repositorio distribución en safetensors; la demo en navegador usa ONNX Runtime Web, cuantización concreta no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea un transformer con repetición de bloques (looped transformer): un núcleo de 8 capas se ejecuta un número variable de veces (k loops) en tiempo de inferencia, dando lugar a profundidades efectivas de 12, 20, 36 o 52 capas. El autor etiqueta la técnica como "elástico de profundidad" e incluye tags de JEPA (joint embedding predictive architecture) y autodestilación, aunque el detalle exacto de la función de pérdida y la composición del dataset de entrenamiento no está disponible en la información proporcionada.

El checkpoint Instruct deriva del modelo base Grand011/Kitten-V1.5-22.5M-Base mediante ajuste fino supervisado conversacional (el autor cita un checkpoint EMA y métricas de perplejidad en un conjunto de validación de chat). No se especifica si hubo RLHF, DPO u otras fases de alineamiento posteriores. La innovación técnica destacada es la decodificación especulativa automática sin pérdida (bit-exact, con borrador y verificador en el mismo modelo a distintas profundidades k), que alcanza 1,54x de aceleración con k=1→4 (73,5 % de aceptación) y 2,22x con k=1→12 (70,3 % de aceptación). El formato de prompt es texto plano con turnos `User:` / `Assistant:`.

## Capacidades

- Generación de texto en inglés y diálogo multi-turno nativo con memoria de turnos anteriores dentro de la ventana de 512 tokens.
- Razonamiento paso a paso mediante etiquetas think antes de la respuesta final.
- Aritmética estructurada y álgebra: suma/resta, multiplicación más suma, álgebra lineal sencilla, problemas de palabras de varios pasos, comparaciones transitivas de orden.
- Generación de funciones Python cortas (por ejemplo, `min_of_two`).
- Comprensión de sentido común básica y comparaciones (cubierta por benchmarks ARC, PIQA, HellaSwag, WinoGrande).
- Profundidad de cómputo adaptable en inferencia: k=1 para máxima velocidad, k=4–12 para mayor calidad.
- Decodificación especulativa automática sin pérdida (bit-exact) para acelerar la generación.
- No dispone de tool calling, function calling, capacidades de agente explícitas, visión, audio ni razonamiento multimodal según la información disponible.

## Casos de uso

- Tutor de aritmética escolar en local: el modelo resuelve problemas estructurados de suma, resta, multiplicación y álgebra con un 96,7 % de acierto en 150 problemas no vistos, ejecutándose en CPU sin GPU y con k=4.
- Asistente de chat embebido en navegador: la demo oficial corre 100 % en el navegador con ONNX Runtime Web, lo que permite integraciones ligeras sin servidor para prototipos y demos interactivas.
- Generación de funciones Python auxiliares: puede producir funciones cortas y bien formadas para tareas de scripting sencillas dentro de pipelines de datos.
- Aplicaciones de borde y dispositivos con poca memoria: con 22,5 M de parámetros y licencia Apache 2.0 puede desplegarse en Raspberry Pi, móviles o entornos con RAM restringida para clasificación y respuesta de preguntas cortas.
- Investigación sobre transformers recurrentes y profundidad elástica: el modelo sirve como banco de pruebas reproducible (22,5 M) para estudiar decodificación especulativa sin pérdida y trade-offs calidad/velocidad en distintos valores de k.
- Chat multi-turno con recordatorio de hechos: gestiona conversaciones cortas en inglés con recuperación de datos previos (por ejemplo, nombres de ciudades o resultados de operaciones anteriores), útil para tutoriales de agentes conversacionales ligeros.

## Benchmarks y rendimiento

Perplejidad asistente en ChatVal retenido:

| Profundidad | Capas efectivas | CE ChatVal | PPL ChatVal |
|---|---:|---:|---:|
| k=1 | 8L | 2,4259 | 11,31 |
| k=2 | 12L | 2,3561 | 10,55 |
| k=4 | 20L | 2,3338 | 10,32 |
| k=8 | 36L | 2,3395 | 10,38 |
| k=12 | 52L | 2,3321 | 10,30 |

Suite zero-shot de 5 benchmarks (n=200):

| Profundidad | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | WinoGrande | Media |
|---|---:|---:|---:|---:|---:|---:|
| k=1 | 29,5 % | 25,0 % | 61,5 % | 31,0 % | 51,0 % | 39,60 % |
| k=4 | 28,5 % | 23,0 % | 61,0 % | 33,5 % | 54,0 % | 40,00 % |

Otros resultados publicados:
- Matemáticas estructuradas no vistas (n=150): 96,0 % con k=1 y 96,7 % con k=4.
- GSM8K real (n=60): 3,3 % con k=1 y 0,0 % con k=4; 75,0 % de formato válido.
- Decodificación especulativa sin pérdida (gamma=4, bit-exact): k=1→4 alcanza 56,5 tok/s frente a 36,7 tok/s (1,54x, 73,5 % de aceptación); k=1→12 alcanza 30,8 tok/s frente a 13,9 tok/s (2,22x, 70,3 % de aceptación).

Comparación publicada con Kitten-V1-12M-Instruct (mismo autor): el modelo actual mejora la PPL en ChatVal de 17,08 a 10,32 (k=4) y la media zero-shot de 37,00 % a 40,00 %.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB en fp32 (22,5 M × 4 bytes ≈ 90 MB); en fp16 ≈ 45 MB; cuantizado a int8 ≈ 23 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU, cualquier GPU consumer (RTX 3060, RTX 4090) y incluso en navegador con ONNX Runtime Web.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos con RAM muy limitada.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime Web (demo oficial), y otros runners siempre que soporten 32 / 8 / 12 capas. No se menciona soporte nativo en vLLM, llama.cpp u Ollama.
- Rendimiento: 36,7 tok/s (k=4, greedy) y 56,5 tok/s con especulación en el hardware del autor; 13,9 tok/s (k=12) y 30,8 tok/s con especulación. La latencia concreta por token no se detalla más allá de estas cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kitten-V1.5-22.5M-Instruct | 22,52 M | 512 | Apache 2.0 | Profundidad elástica k ∈ {1,2,4,8,12}; 96,7 % en matemáticas estructuradas; especulación bit-exact |
| Kitten-V1-12M-Instruct | 11,84 M | 256 | Apache 2.0 (asumida, mismo autor) | Generación anterior; PPL ChatVal 17,08; media zero-shot 37,00 % |
| Kitten-V1.5-22.5M-Base | 22,52 M | no disponible | Apache 2.0 | Modelo base sin ajuste conversacional |
| Modelos de ~20 M parámetros de tipo GPT-2 pequeño | ~20–30 M | 512–1024 | Variable | No hay datos comparativos proporcionados; comparación cualitativa no disponible |

No se dispone de datos de benchmarks frente a modelos externos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Capacidad limitada por tamaño: en GSM8K real retenido el acierto es 3,3 % (k=1) y 0,0 % (k=4), con solo un 75,0 % de formato válido, por lo que no es fiable en problemas de palabras libres complejos.
- Riesgo de repetición de frases en preguntas enciclopédicas abiertas bajo decodificación greedy.
- Solo inglés; la ventana de 512 tokens restringe diálogos largos y el seguimiento de instrucciones extensas.
- El modelo requiere `trust_remote_code=True` y código personalizado para cargar; conviene auditar el código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, atribución y redistribución con aviso; no se aplican restricciones adicionales conocidas más allá de las obligaciones de la licencia.
- Advertencia de sesgos: el dataset de entrenamiento y su composición no están disponibles, por lo que no puede evaluarse el sesgo del modelo.
- Idoneidad de producción: adecuado para tareas acotadas (aritmética estructurada, chat corto en inglés, scripting auxiliar); no recomendado para razonamiento complejo, conocimiento abierto fiable ni asistencia multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Instruct
- Modelo base: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Base
- Demo interactiva en navegador (Space): https://huggingface.co/spaces/Grand011/Kitten-V1.5-22.5M-Demo

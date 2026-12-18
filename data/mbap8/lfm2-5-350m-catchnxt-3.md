# MBap8/LFM2.5-350M-CatchNxt-3

## Resumen

LFM2.5-350M-CatchNxt-3 es un modelo de lenguaje de 350 millones de parámetros, derivado de LiquidAI/LFM2.5-350M mediante un ajuste fino con LoRA (rango 16) y posterior conversión a ONNX de 4 bits para su ejecución en el navegador. Lo publica el usuario MBap8 con el objetivo concreto de convertir peticiones de viaje escritas en lenguaje natural sobre el transporte público de Melbourne y Victoria en un objeto JSON estructurado que consume la aplicación CatchNxt, una app de horarios offline.

El modelo no consulta horarios ni elige paradas: solo interpreta el texto de la petición y extrae campos como origen, destino, tipo de hora (salir o llegar), restricciones de modos (excluir autobuses, accesibilidad, límites de caminata o transbordos) y preferencias. Todo el procesamiento ocurre en el dispositivo del usuario, de modo que el texto introducido no sale del navegador. Su relevancia radica en mostrar un caso de uso muy acotado de un modelo pequeño (350M) cuantizado a 4 bits y ejecutado con Transformers.js y WebGPU, con una tasa de acierto declarada de 290/300 peticiones generadas fuera de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer de LiquidAI, base LFM2.5-350M); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 354.483.968 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (ONNX `model_q4f16.onnx`); pesos safetensors en 32 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | LFM Open License v1.0 (limitación de uso comercial por umbral de ingresos); el archivo ONNX Runtime Web en `web/` es MIT |
| Formato de pesos | safetensors (32 bits) y ONNX (`model_q4f16.onnx` + `model_q4f16.onnx_data`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ajusta con LoRA de rango 16, fusionado posteriormente en los pesos. El entrenamiento se realizó durante una época, con tamaño de lote 16, tasa de aprendizaje 0,0004 y precisión de 32 bits. El conjunto de datos consta de 24.000 ejemplos de entrenamiento y 800 de validación, todos sintéticos y generados a partir de plantillas. Los nombres de lugar provienen de los horarios GTFS de Transport Victoria (CC BY 4.0) y de una lista revisada de hitos de Melbourne; no se utilizaron peticiones reales de viajeros.

La salida del modelo es un JSON con los campos `from`, `to`, `time`, `require` y `prefer`, y omite cualquier campo que la petición no especifique. En la aplicación, cada respuesta se valida en Rust y cualquier lugar ambiguo se deja para que lo elija el usuario. El modelo se distribuye también como ONNX de 4 bits para Transformers.js y WebGPU, y en la carpeta `web/` se fragmenta en partes de como máximo 24 MiB con un `pack.json` que lista el SHA-256 de cada parte.

## Capacidades

- Generación de texto orientada a la extracción estructurada: convierte una petición en lenguaje natural en JSON con esquema fijo.
- Comprensión de fechas y horas relativas en inglés ("tomorrow", "by 9", "leave at").
- Extracción de restricciones de transporte: modos excluidos, accesibilidad, límites de caminata y de transbordos, preferencias de conexión.
- Ejecución en el dispositivo mediante ONNX de 4 bits, Transformers.js y WebGPU.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente según la información disponible.
- Monolingüe: solo inglés.

## Casos de uso

- Conversión de peticiones de viaje en la app CatchNxt: el modelo recibe el texto del usuario y devuelve el JSON que la app usa para planificar el trayecto; es adecuado porque su esquema de salida es fijo y validable en Rust.
- Asistentes de transporte público offline: al ejecutarse en el navegador con WebGPU, permite interpretar peticiones sin enviar datos a un servidor, útil en apps de horarios sin conexión.
- Extracción de entidades y restricciones en formularios conversacionales: el patrón de salida JSON con campos opcionales sirve para sustituir formularios rígidos en apps móviles.
- Prototipos de interfaces de voz o texto para planificación de rutas: el modelo solo interpreta la intención y deja la lógica de planificación a la aplicación.
- Filtrado de preferencias del usuario (menos transbordos, menos caminata, evitar modos): el campo `prefer` permite traducir lenguaje natural en parámetros de búsqueda.
- Despliegue en entornos con recursos muy limitados: un modelo de 350M en 4 bits cabe en el navegador y evita infraestructura de servidor.
- Evaluación de pipelines de extracción estructurada con modelos pequeños: sirve como referencia de hasta dónde llega un modelo de 350M en una tarea acotada.

## Benchmarks y rendimiento

Resultados declarados por el autor con el modelo de 4 bits en Chrome con WebGPU:

| Prueba | Resultado |
|---|---|
| Peticiones escritas a mano | 40 de 40 correctas |
| Peticiones generadas no usadas en entrenamiento | 290 de 300 correctas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 354M de parámetros en 4 bits el peso ronda los 180-200 MB, más el archivo ONNX Runtime Web.
- GPU recomendadas: no disponible; el autor indica ejecución en Chrome con WebGPU.
- Compatibilidad con GPU de consumo: sí, al ser un modelo de 350M en 4 bits es apto para GPUs de consumo con WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web y WebGPU; también safetensors con la librería `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-350M-CatchNxt-3 | 354M | no disponible | LFM Open License v1.0 | Hugging Face, ONNX 4 bits |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos de extracción JSON de ~350M | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; el único comparable claro es el modelo base del que deriva.

## Limitaciones y advertencias

- Solo inglés y solo ámbito de Melbourne y Victoria; no es un modelo generalista.
- Puede malinterpretar frases poco habituales, especialmente cuando aparecen dos horas en una misma frase (por ejemplo, una hora de reunión después de una hora de salida).
- No conoce qué lugares existen: copia los nombres de lugar tal como se escriben.
- Entrenado únicamente con datos sintéticos generados por plantillas, sin peticiones reales; el rendimiento en lenguaje natural espontáneo puede degradarse.
- Licencia LFM Open License v1.0 con límite de uso comercial para organizaciones por encima de un umbral de ingresos; revisar antes de uso comercial.
- Riesgo de alucinación en campos JSON: la app lo mitiga validando cada respuesta en Rust y dejando la elección de lugares ambiguos al usuario.
- El modelo no consulta horarios ni planifica trayectos; cualquier expectativa de funcionalidad de planificación queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBap8/LFM2.5-350M-CatchNxt-3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Aviso de licencia del archivo ONNX Runtime Web: https://huggingface.co/MBap8/LFM2.5-350M-CatchNxt-3/blob/main/web/lfm2.5-350m-catchnxt-3/NOTICE.md
- Datos de horarios de Transport Victoria (GTFS, CC BY 4.0): no disponible en la información proporcionada.

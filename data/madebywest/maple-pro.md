# madebywest/maple-pro

## Resumen

Maple Pro es un empaquetado comunitario en GGUF de Maple-Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 20.214.030.336 parámetros totales y aproximadamente 1.000 millones activos por token, distribuidos en 256 expertos con 8 activos. Lo publica el usuario madebywest a partir de los pesos oficiales de deepgrove/maple-preview, sin fine-tuning ni adaptadores fusionados, y está pensado para su despliegue en llama.cpp con cuantización ternaria.

El paquete mantiene el cuerpo del modelo en TQ2_0 (ternario, 2 bits), las embeddings y la cabeza de salida en F16 y las normas y puertas en F32, lo que reduce el fichero a 5,91 GiB y el consumo del servidor a unos 7,0 GB en Metal. Se sirve con una ventana de contexto de 262.144 tokens y un presupuesto de razonamiento (thinking budget) de 1.024 tokens configurable en el servidor.

Es relevante porque demuestra que un MoE de 20B con ventana de 262K puede ejecutarse en un equipo de consumo con 16 GB de memoria unificada (Apple M4) a velocidades prácticas (78,5 tokens/s en un flujo y 196-207 tokens/s agregados con 8 peticiones), algo que lo sitúa en la categoría de modelos on-device con capacidades de razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, 8 activos por token) |
| Parametros totales | 20.214.030.336 |
| Parametros activos | ~1.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | TQ2_0 (ternario, 2 bits) en el cuerpo; F16 en embeddings y cabeza; F32 en normas y puertas |
| Idiomas soportados | Ingles, italiano, espanol |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos: 256 expertos en total, de los que 8 se activan por token, lo que da un ratio de activación de en torno al 3 % y explica que un modelo de 20B se comporte, en coste de inferencia, como uno de aproximadamente 1B. El empaquetado Maple Pro no modifica los pesos de Maple-Preview: no hay fine-tuning ni adaptadores fusionados. La única diferencia operativa frente a los pesos originales es el presupuesto de razonamiento de 1.024 tokens que aplica el servidor llama.cpp mediante la opción `--reasoning-budget`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta que el modelo emplea etiquetas think para separar el razonamiento interno de la respuesta final, y que el presupuesto de razonamiento se gestiona en el servidor: cuando se agota, se inyecta un mensaje que fuerza al modelo a cerrar la planificación y emitir la respuesta final respetando las restricciones de la petición. El formato GGUF requiere una versión de llama.cpp que soporte la arquitectura `maple`, los tensores `TQ2_0` y la opción `--reasoning-budget` (build 12858 o posterior).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento con modo de pensamiento acotado por presupuesto configurable (1.024 tokens por defecto).
- Tool calling y function calling mediante la API compatible con OpenAI, con los tools en el campo `tools=`.
- Tool calling con restricción gramatical (grammar-constrained).
- Capacidades multilingües en inglés, italiano y español, con evaluación específica por idioma.
- Razonamiento matemático (evaluado con GSM8K).
- Seguimiento de instrucciones con restricciones verificables (evaluado con IFEval strict).
- Ejecución on-device con Metal en Apple Silicon y despliegue en llama.cpp.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con 7,0 GB de memoria del servidor y 78,5 tokens/s de generación, el modelo puede atender conversaciones multi-turno en un Mac de 16 GB sin depender de la nube.
- Atención al cliente multilingüe en inglés, italiano y español: el modelo obtiene 74,0 / 62,5 / 60,0 en IFEval strict por idioma, lo que lo hace adecuado para respuestas que deben cumplir restricciones de formato y contenido en los tres idiomas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, informes o expedientes completos en una sola pasada, con 1.011 tokens/s de procesamiento de prompt (pp512) en M4.
- Agentes con tool calling: la API `tools=` y el soporte de llamadas restringidas por gramática permiten integrar el modelo en flujos de automatización que invocan funciones externas (66,0 en argumentos exactos con `tools=`, 63,3 con gramática).
- Resolución de problemas matemáticos y razonamiento paso a paso: con 94,0 en GSM8K zero-shot (200 problemas) y un presupuesto de pensamiento acotado, encaja en escenarios de tutoría o verificación de cálculos donde interesa limitar la latencia.
- Servidor de inferencia de bajo coste con concurrencia: con 8 slots paralelos y 196-207 tokens/s agregados, puede servir varias peticiones simultáneas en un único equipo de consumo.
- Generación de código y tareas de instrucción en pipelines internos: el soporte de la API OpenAI-compatible (`/v1/chat/completions`) permite sustituir endpoints en herramientas existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Datos comparativos entre Maple-Preview stock y Maple Pro, medidos en un Apple M4 con 16 GB, llama.cpp con Metal, decodificación greedy y los mismos prompts y runtime; la única diferencia es el presupuesto de razonamiento de 1.024 tokens.

| Benchmark | Maple-Preview (stock) | Maple Pro |
|---|---|---|
| IFEval strict, inglés | 67,5 | 74,0 |
| IFEval strict, italiano | 52,0 | 62,5 |
| IFEval strict, español | 54,0 | 60,0 |
| GSM8K (200 problemas, zero-shot) | 91,5 | 94,0 |
| Respuestas completadas en 3.072 tokens (EN / IT / ES) | 81,0 / 71,0 / 75,0 % | 90,0 / 87,5 / 83,5 % |
| Tokens medios por respuesta (EN / IT / ES) | 1172 / 1414 / 1269 | 943 / 1059 / 1096 |
| Tool calls, API `tools=`, argumentos exactos (150 prompts) | 67,3 | 66,0 |
| Tool calls, restringido por gramática, argumentos exactos | 65,3 | 63,3 |

Rendimiento medido (Apple M4, 16 GB, llama.cpp build 12858, Metal, greedy, 8 slots paralelos):

| Métrica | Valor |
|---|---|
| Procesamiento de prompt (pp512) | 1.011 tokens/s |
| Generación (tg128, un flujo) | 78,5 tokens/s |
| Throughput agregado (8 peticiones) | 196-207 tokens/s |
| Memoria del servidor | 7,0 GB |
| Latencia de respuesta típica (~1.000 tokens) | ~13 s |

## Requisitos de hardware

- VRAM/memoria: 7,0 GB de memoria del servidor en Metal (Apple M4, 16 GB); el fichero GGUF ocupa 5,91 GiB.
- GPU recomendadas: Apple Silicon con Metal (M4 con 16 GB validado); no se han publicado mediciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Apple Silicon con 16 GB de memoria unificada; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: llama.cpp (build 12858 o superior, con soporte de arquitectura `maple`, tensores `TQ2_0` y `--reasoning-budget`), servidor `llama-server` con API compatible con OpenAI; se incluye `run.sh` para arrancar el servidor en el puerto 8080.
- Latencia y throughput: 78,5 tokens/s en un flujo, 196-207 tokens/s con 8 peticiones paralelas, 1.011 tokens/s de procesamiento de prompt y ~13 s por respuesta de ~1.000 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros ni de modelos comparables en la información proporcionada. La única comparación documentada es frente a los pesos originales de Maple-Preview (ver tabla de benchmarks), que comparten arquitectura, tamaño y licencia MIT, y difieren únicamente en el presupuesto de razonamiento aplicado por el servidor.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maple Pro (madebywest) | 20.214.030.336 totales, ~1B activos | 262.144 | MIT | GGUF en Hugging Face |
| Maple-Preview (deepgrove) | 20B totales, ~1B activos | 262.144 | MIT | Pesos oficiales en Hugging Face |

## Limitaciones y advertencias

- No es una release oficial de DeepGrove: es un empaquetado comunitario de los pesos de Maple-Preview para llama.cpp.
- El tool calling empeora ligeramente respecto a los pesos stock: 66,0 frente a 67,3 en argumentos exactos con la API `tools=`, y 63,3 frente a 65,3 con restricción gramatical.
- El presupuesto de razonamiento es una opción del servidor: si el loader no la configura, se sirve el comportamiento stock, con respuestas más largas (1.172-1.414 tokens medios frente a 943-1.096) y menor tasa de finalización dentro de 3.072 tokens.
- Requiere una build específica de llama.cpp (12858 o superior) con soporte de arquitectura `maple` y tensores `TQ2_0`; versiones anteriores no cargarán el modelo.
- Idiomas limitados a inglés, italiano y español; no hay evaluación en otras lenguas.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento fuera de los benchmarks citados.
- Las mediciones de rendimiento provienen de un único equipo (Apple M4, 16 GB); no hay datos para otras plataformas.
- La cuantización ternaria TQ2_0 puede degradar la precisión frente a los pesos originales, aunque no se documenta una comparación directa de perplejidad.

## Enlaces

- Hugging Face: https://huggingface.co/madebywest/maple-pro
- Modelo base: https://huggingface.co/deepgrove/maple-preview

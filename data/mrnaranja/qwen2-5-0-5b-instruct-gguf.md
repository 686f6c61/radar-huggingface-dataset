# MrNaranja/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

`MrNaranja/Qwen2.5-0.5B-Instruct-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario MrNaranja. No es un modelo nuevo: se trata de una conversión a formato GGUF y reducción de precisión de los pesos originales en safetensors BF16 de Qwen/Qwen2.5-0.5B-Instruct, sin reentrenamiento ni ajuste adicional. El autor lo realizó como práctica académica (RA3 de Fundamentos de IA Generativa, 2º DAM, curso 2026-2027).

El repositorio ofrece dos variantes: Q8_0 (506,5 MiB) y Q4_K_M (379,4 MiB). Ambas incluyen tokenizador y plantilla de chat de Qwen, usan la arquitectura `qwen2`, contienen 290 tensores y declaran un contexto máximo de 32768 tokens. El modelo base tiene 494.032.768 parámetros.

Su relevancia es práctica: permite ejecutar un modelo instructivo de 0,5B en CPU o en hardware muy modesto mediante llama.cpp, LM Studio u Ollama, con una huella en disco inferior a 0,5 GB. Es útil para prototipado, pruebas de pipelines de inferencia local y despliegues con recursos muy limitados, no para tareas que requieran razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (generadas desde F16 intermedio) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base) |

Detalle de ficheros publicados:

| Fichero | Tipo | Tamano | Bits por peso efectivos |
|---|---|---|---|
| qwen05-Q8_0.gguf | Q8_0 | 506,5 MiB (531,1 MB) | 8,50 |
| qwen05-Q4_K_M.gguf | Q4_K_M | 379,4 MiB (397,8 MB) | 6,35 |

Composicion de tensores:

| Tipo de tensor | Q8_0 | Q4_K_M |
|---|---|---|
| Q8_0 | 169 | 13 |
| Q6_K | – | 12 |
| Q5_0 | – | 132 |
| Q4_K | – | 12 |
| F32 (sesgos y normalizaciones) | 121 | 121 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 con 494 millones de parámetros. El autor del repositorio no ha entrenado ni ajustado el modelo: únicamente ha convertido los pesos safetensors BF16 a GGUF con `convert_hf_to_gguf.py` (llama.cpp b13548) y ha generado dos cuantizaciones desde el F16 intermedio con `llama-quantize`.

Un detalle técnico relevante es que el tamaño oculto del modelo (896) no es múltiplo de 256, por lo que `llama-quantize` avisa de que 144 de los 290 tensores requieren cuantización de respaldo. En la variante Q4_K_M esto eleva el coste efectivo a 6,35 bits por peso, frente a los ~4,89 habituales, y reduce el ahorro frente a Q8_0 a aproximadamente un 25 %. Este comportamiento es esperable en modelos pequeños.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Instrucciones básicas de formato (JSON, listas, resúmenes) según la batería de validación del autor.
- Traducción entre español e inglés.
- Operaciones aritméticas simples y cultura general a nivel básico.
- Generación de código Python elemental.
- Plantilla de chat incluida en el GGUF (no requiere configuración manual).
- Compatible con endpoints de LM Studio y `llama-server`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado local en CPU: ejecutar un asistente conversacional en un portátil sin GPU usando LM Studio o `llama-server`, gracias a que Q4_K_M ocupa menos de 400 MB en disco y funciona con llama.cpp en CPU.
- Pruebas de pipelines de inferencia: validar integraciones con la API compatible de OpenAI que expone LM Studio (`lms server start --port 1234`) antes de migrar a modelos mayores.
- Clasificación y etiquetado ligero de texto en español e inglés: tareas de resumen corto, extracción de campos o generación de JSON en lotes pequeños donde el coste por token importa más que la precisión.
- Educación y demostraciones: ilustrar el flujo completo de conversión HF a GGUF y cuantización con llama.cpp en un contexto docente, como en la práctica RA3 para la que se creó.
- Asistente de operaciones aritméticas y cultura general en entornos sin conectividad: el modelo responde correctamente a preguntas simples (5 x 5 = 25 en las pruebas del autor) en un equipo de escritorio modesto.
- Traducción bidireccional español-inglés de frases cortas en herramientas internas, aprovechando que la plantilla de chat viene embebida y no requiere configuración adicional.
- Generación de esqueletos de código Python para prototipos, con la advertencia de que el modelo puede renombrar identificadores solicitados (falló la prueba de conservar exactamente `area`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta una validación propia con una batería de ocho preguntas (operaciones, cultura general, traducción, Python, JSON, APIs y resumen), temperatura 0 y máximo 200 tokens por respuesta, ejecutada una sola vez por versión en un Intel Core Ultra 7 255H con 32 GB de RAM y solo CPU:

| Version | Tamano en disco | Aciertos | Velocidad media | Pregunta 5 x 5 |
|---|---|---:|---:|---|
| Q8_0 | 506,5 MiB | 7/8 | 35,5 tokens/s | Correcta (48,23 tokens/s en la prueba aislada) |
| Q4_K_M | 379,4 MiB | 7/8 | 40,6 tokens/s | Correcta (53,82 tokens/s en la prueba aislada) |

Ambas versiones fallaron la pregunta de corrección de código: Q8_0 respondió `def área` y Q4_K_M `def calcular_area` en lugar de conservar el nombre `area`. El autor advierte de que la batería comprueba palabras esperadas y no evalúa semánticamente toda la respuesta, y que los resultados provienen de una sola ejecución en un único equipo, por lo que no son concluyentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU basta con menos de 1 GB de RAM adicional para cargar los pesos (506,5 MiB en Q8_0, 379,4 MiB en Q4_K_M).
- GPU recomendadas: no se documentan; el autor ejecutó todo en CPU con Intel Core Ultra 7 255H.
- Cabe en cualquier GPU consumer, incluso integradas, y en Raspberry Pi o equipos con poca memoria, dado el tamaño inferior a 0,5 GB de los ficheros.
- Opciones de despliegue: llama.cpp (b13548 usado por el autor), LM Studio (`lms import` y `lms server start`), `llama-server -m qwen05-Q4_K_M.gguf`, y en general cualquier runtime compatible con GGUF (Ollama, llama-cpp-python).
- Latencia y throughput estimados: 35,5 tokens/s de media en Q8_0 y 40,6 tokens/s en Q4_K_M sobre el equipo de referencia, solo CPU, una ejecución por versión. No se midió el consumo de RAM del proceso ni el rendimiento en red o con varios usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MrNaranja/Qwen2.5-0.5B-Instruct-GGUF | 494 M | 32768 | apache-2.0 | GGUF (Q8_0, Q4_K_M) | Cuantizaciones del base; sin benchmarks estandar publicados |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32768 | apache-2.0 | safetensors BF16 | Modelo base oficial; requiere conversión para llama.cpp |
| Qwen2.5-1.5B-Instruct (GGUF comunitarias) | ~1,5 B | 32768 | apache-2.0 | GGUF | Mayor calidad a cambio de ~3x tamano en disco |
| Llama-3.2-1B-Instruct (GGUF comunitarias) | ~1,2 B | 131072 | Llama 3.2 Community License | GGUF | Licencia con restricciones comerciales; contexto mayor |

La comparativa se limita a datos de parametros, contexto y licencia; no hay benchmarks publicados en la información disponible para comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Con 0,5B de parámetros, el modelo puede inventar información, fallar en cálculos o código y no seguir bien instrucciones complejas, incluso sin cuantizar.
- La cuantización Q4_K_M no se comporta como una Q4_K_M típica: por el tamaño oculto de 896, necesita tensores de respaldo Q5_0 y Q8_0 (6,35 bits por peso efectivos en lugar de ~4,89), por lo que ocupa más de lo esperado y el ahorro frente a Q8_0 es solo del ~25 %.
- Las pruebas del autor se hicieron solo en CPU, en un único equipo, con una batería de ocho preguntas y una ejecución por versión; no miden calidad de forma concluyente ni rendimiento en red o con varios usuarios.
- La batería de validación comprueba palabras esperadas y no evalúa semánticamente la respuesta completa.
- No se documenta soporte de tool calling, function calling, agentes ni visión; no asumir estas capacidades en producción.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar el cumplimiento de la licencia de Qwen y de llama.cpp en el despliegue concreto.
- El repositorio tiene 633 descargas y 0 likes en el momento de la consulta; es un trabajo académico sin mantenimiento declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrNaranja/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- LM Studio: https://lmstudio.ai

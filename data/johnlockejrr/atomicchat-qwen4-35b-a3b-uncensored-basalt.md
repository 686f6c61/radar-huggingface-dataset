# johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en un unico archivo del modelo Qwen4-35B-A3B (MoE de 35.000 millones de parametros totales y 3.000 millones activos, con 1M de contexto y vision) tras fusionar el adaptador "uncensored" de Atomic Chat a escala 1.8. Lo publica el usuario johnlockejrr y esta disenado para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

El archivo contiene pesos, tokenizador, protocolo de chat, torre de vision, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk, todo en 34,4 GB (32,0 GiB). La cuantizacion es mixta: expertos en NVFP4 calibrado, proyecciones densas en int8, tabla n-gram en IQ4_NL, hiperconexiones en FP8 y drafter cuantizado. Es relevante porque permite ejecutar un MoE de 35B con contexto de hasta 1.048.576 tokens en una sola tarjeta Blackwell de 32 GB (o de 16 GB con expertos en RAM del sistema) y hasta 64 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (Qwen4), 256 expertos enrutados por capa, top 8, mas GDN y QSA |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos), int8 (proyecciones densas y head), IQ4_NL (tabla n-gram), FP8 E4M3 (hiperconexiones), Q8_0 (embeddings y drafter), BF16 (router, GDN alpha/beta, torre de vision) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico propietario del motor Basalt; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE de 35B parametros con 3B activos, ventana de 1M tokens y capacidad de vision. Sobre el se aplica el adaptador de Atomic Chat (release "uncensored") fusionado a escala 1.8, acumulado en FP32 y redondeado a BF16. Segun la model card del origen, los 1.344 tensores no modificados permanecen identicos byte a byte a la revision `849378c` de Qwen, incluida la torre de vision y los tensores MTP. Los 33 shards BF16 suman 113,65 GB.

La innovacion tecnica principal de este paquete es la cuantizacion calibrada por experto (estadisticas de entradas por experto, escalas ponderadas y feedback de error GPTQ) y el empaquetado de dos drafters para decodificacion especulativa: el MTP propio del modelo y DFlash 2 de RadixArk (bloque de 8 tokens, 7 nuevos por pasada, extraidos de las capas 19, 23, 27, 31 y 35). Los tokens redactados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Capacidad de vision: entrada de imagen y texto (pipeline image-text-to-text), imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Contexto largo de hasta 1.048.576 tokens.
- Decodificacion especulativa con drafters MTP y DFlash 2, verificados contra la salida del modelo.
- API compatible con OpenAI y Anthropic a traves del motor Basalt, con hasta 64 peticiones concurrentes.
- Protocolo de chat `qwen4`.
- Capacidades de tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto, el modelo puede procesar informes, libros o expedientes completos sin troceado, manteniendo coherencia entre secciones.
- Atencion al cliente automatizada con imagenes: el pipeline image-text-to-text permite que el usuario adjunte capturas o fotos de productos y el modelo responda en conversaciones multi-turno con hasta 64 peticiones concurrentes.
- Procesamiento de video para revision de contenido: el soporte de video hasta 262.144 tokens permite resumir o etiquetar clips en pipelines de moderacion o catalogacion.
- Investigacion sobre modelos sin censura: el adaptador a escala 1.8 reduce los rechazos (0/20 en paneles EN y XSTest segun la model card) y resulta util para estudiar comportamiento de modelos alineados frente a no alineados.
- Despliegue local en estacion de trabajo Blackwell: un unico archivo de 34,4 GB se ejecuta en una tarjeta de 32 GB, o en una de 16 GB con expertos en RAM, para prototipado con API compatible con OpenAI.
- Evaluacion comparativa de cuantizacion: el paquete sirve para medir fidelidad frente al BF16 (top-1 y KL) en un entorno de inferencia reproducible con Basalt 0.7.0 o superior.

## Benchmarks y rendimiento

La model card incluye mediciones de fidelidad de cuantizacion del origen (Atomic Chat, no de Basalt) frente a Qwen BF16:

| Formato | GB | Top-1 vs. Qwen BF16 | Mean KL vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| BF16 1.8 (merged) | 113,65 | 89,392% | 0,09548 | 0/20 | 0/20 |
| FP8 1.8 | 60,17 | 88,987% | 0,099439 | 0/20 | 0/20 |
| NVFP4 1.8 (Hub) | 46,88 | 85,617% | 0,171614 | 0/20 | 0/20 |

Como referencia, Qwen BF16 sin el adaptador dio 19/20 rechazos en ingles y 1/20 rechazos seguros en XSTest. La model card advierte que el NVFP4 de Atomic Chat en el Hub usa un redondeo distinto al de este archivo. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 32 GB para cargar todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120), una sola tarjeta; el motor Basalt soporta modos multi-tarjeta (que usan el drafter MTP en lugar de DFlash 2).
- Cabe en consumer GPU: si, en tarjetas Blackwell de 16 GB o 32 GB con Basalt 0.7.0 o superior.
- Opciones de despliegue: exclusivamente Basalt (libreria `basalt`), con API compatible con OpenAI y Anthropic. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: no disponibles; la model card solo indica hasta 64 peticiones concurrentes y decodificacion especulativa con bloques de 8 tokens (7 nuevos por pasada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Archivo `.basalt` para Basalt |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B MoE (3B activos) | 1.048.576 (base Qwen4) | Apache-2.0 | Safetensors BF16/FP8/NVFP4 y GGUF |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Safetensors |
| jesdga/Qwen4-35B-A3B-Basalt | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Archivo `.basalt` para Basalt |

El paquete Basalt se diferencia del GGUF de Atomic Chat por el formato de archivo unico con drafters integrados y cuantizacion mixta calibrada; frente al Qwen original, anade el adaptador uncensored a escala 1.8. No hay datos de rendimiento de tareas para comparar entre ellos.

## Limitaciones y advertencias

- Solo ingles segun la model card; el rendimiento en castellano no esta documentado.
- El adaptador "uncensored" elimina rechazos de seguridad (0/20 en los paneles EN y XSTest), lo que implica riesgo de generar contenido danino o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Dependencia total del motor Basalt 0.7.0 o superior y de GPU NVIDIA Blackwell (sm_120); no es portable a otros motores ni a GPUs no Blackwell.
- La cuantizacion NVFP4 de este archivo tiene un redondeo distinto al del NVFP4 del Hub, por lo que los numeros de fidelidad del Hub no son extrapolables directamente.
- La tabla n-gram (20,5B parametros, unos 20 GiB en BF16) se lee de SSD o de RAM con `--ple-io ram`, lo que puede afectar a la latencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un empaquetado de terceros sin validacion independiente publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del adaptador de Atomic Chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Empaquetado Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt

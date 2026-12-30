# ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini

## Resumen

M5 Ultra 256 - CVQ - Inkling 2 Mini es un checkpoint cuantizado del modelo thinkingmachines/Inkling-2-Mini (una arquitectura de mezcla de expertos de 26.4B de parámetros) generado por ciruai mediante su formato propietario CVQ (Ciru Vector Quantization), diseñado en exclusiva para el motor Ciru RCS sobre Apple M5 Ultra con 256 GiB de memoria unificada. Incluye los pesos de los expertos de las 24 capas en dos precisiones (3.13 y 4.13 bits por peso), de modo que una única descarga de 21 GiB permite tres configuraciones distintas.

El modelo resuelve la inferencia local de un MoE de 26.4B en silicio de Apple sin depender de CUDA ni de infraestructura cloud, con ventanas de contexto de hasta 1M de tokens y decodificación especulativa por lotes. Es relevante ahora porque demuestra un formato de cuantización extremo (por debajo de 4 bits reales) que mantiene calidad cercana al original: KL medio de 0.013 en la variante de 4.13 bits frente al modelo sin cuantizar.

No obstante, el propio autor ha retirado el checkpoint el 26 de diciembre de 2026: en M5 Ultra la variante CVQ-4 solo ahorra 0.35 GiB (1.2 % de RAM) frente a los modos nativos `w8b16` o `source`, a cambio de +59 % de KL en la evaluación de 100 tokens y -4 % de velocidad de decodificación con M=1. El repositorio se mantiene archivado por trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, 24 capas (según la estructura de ficheros L0..L23); detalles internos del modelo base no disponibles |
| Parametros totales | 26.4B (modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (presets de 256K y 1M); 47 a 50 GiB en uso con 1M |
| Tipos de cuantizacion | CVQ-3 (3.13 bits/peso), CVQ-3/4 mix (3.46 bits/peso), CVQ-4 (4.13 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario CVQ: `.vq4`, `.g4`, `.sc` (escalas float32), `.tiers` (4-bit gain tiers) y `codebook256.u8`; no carga en Transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26.4B de parámetros de thinkingmachines. El checkpoint de ciruai no contiene el modelo completo, sino únicamente los pesos de los expertos de las 24 capas: las proyecciones de entrada (`w13`) y de salida (`w2`) de cada capa, en dos precisiones. El resto del modelo (embeddings, atención, normalizaciones) lo lee el motor Ciru RCS directamente del checkpoint original `thinkingmachines/Inkling-2-Mini` en el commit `c9d02830`.

El mecanismo de cuantización CVQ emplea un codebook compartido de 256 entradas (`codebook256.u8`). Los ficheros `.vq4` almacenan 12 bytes por cada 32 pesos (ocho índices de 8 bits del codebook más 32 bits de signo), lo que da 3.13 bits/peso; los `.g4` almacenan un código de 4 bits por peso (4.13 bits/peso). Cada matriz se acompaña de un fichero `.sc` de escalas float32 y un `.tiers` de cuatro niveles de ganancia. No hay cifrado ni ofuscación. No se dispone de información sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; tampoco sobre innovaciones de atención o decodificación en el modelo original más allá de que el motor Ciru RCS implementa decodificación especulativa con kernels de verificación por lotes en Metal 4.1.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto configurable de 256K o 1M tokens.
- Soporte de tool calling y function calling: la model card reporta resultado "pass" en la prueba de tool calling para las tres configuraciones.
- Capacidad de recuperación de información en contexto largo (prueba needle-in-a-haystack con resultado "pass" en las tres configuraciones).
- Decodificación especulativa que produce los mismos tokens que la decodificación normal (256 de 256 en la comprobación de 4 streams).
- Servicio de inferencia con hasta 8 streams concurrentes mediante el motor Ciru RCS.
- API compatible con OpenAI en `http://127.0.0.1:18753/v1` con el identificador de modelo `main`.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local sobre documentos extensos: con contexto de hasta 1M tokens y 47-50 GiB de memoria en uso, el modelo puede cargar corpus completos (contratos, manuales técnicos, bases de código) y responder preguntas sin fragmentación, todo sobre hardware Apple local sin salida de datos a la nube.
- Servidor de inferencia privado para equipos de desarrollo: Ciru RCS expone una API compatible con OpenAI en localhost, de modo que herramientas que ya hablan el protocolo OpenAI (IDEs, clientes de chat, scripts) pueden apuntar a `http://127.0.0.1:18753/v1` sin cambios de código y sin coste por token.
- Atención al cliente y procesamiento por lotes: con 403-773 tok/s en 8 streams con decodificación especulativa por lotes (CVQ-3), el modelo puede atender varias conversaciones o trabajos de clasificación simultáneos en una única máquina M5 Ultra, apropiado para flujos internos con volumen medio y requisitos de privacidad.
- Agentes con uso de herramientas: el resultado "pass" en tool calling y el contexto de 1M tokens permiten construir agentes multi-paso que consulten APIs, ejecuten comandos locales y mantengan el historial completo de la tarea en el prompt.
- Prefill rápido para aplicaciones interactivas con prompts largos: 11.118 tok/s de prefill en prompts de 4K y 9.488 tok/s en 32K (CVQ-3) hacen viable reenviar documentos largos en cada turno de una sesión interactiva sin esperas perceptibles.
- Evaluación e investigación en cuantización extrema: el repositorio incluye métricas de fidelidad frente al modelo original (perplejidad, KL medio y máximo, top-1, top-10) y tres presets de bits por descarga, lo que lo convierte en material de estudio reproducible para investigar el compromiso bits/calidad en modelos MoE.
- Prototipado de generación de código en estaciones de trabajo Mac: el modelo atiende prompts mixtos y de programación (las rangos de velocidad se midieron sobre prompts variados y de código) con 168-239 tok/s en un stream, suficiente para autocompletado y generación de funciones en herramientas locales.

## Benchmarks y rendimiento

Evaluación de fidelidad frente al modelo original, teacher-forced sobre 100 posiciones reservadas, en un Apple M5 Ultra ocioso con Ciru RCS:

| Configuracion | Bits/peso | Perplejidad | KL medio (max) | Top-1 | Top-10 | Needle / tool calling |
|---|---|---|---|---|---|---|
| CVQ-4 | 4.13 | 16.799 | 0.01329 (0.1059) | 95.0% | 91.9% | pass / pass |
| CVQ-3/4 mix | 3.46 | 15.977 | 0.02060 (0.1535) | 87.0% | 90.9% | pass / pass |
| CVQ-3 | 3.13 | 16.130 | 0.03522 (0.1867) | 87.0% | 89.3% | pass / pass |

La fila del mix procede de una versión anterior del motor que las otras dos.

Velocidad en tok/s sobre prompts reales variados, generaciones de 256 tokens, ejecuciones emparejadas:

| Medicion | CVQ-3 | CVQ-4 |
|---|---|---|
| Prefill, prompt de 4K | 11.118 | 11.016 |
| Prefill, prompt de 32K | 9.488 | 9.428 |
| Decode, 1 stream | 170,6 | 168,8 |
| Decode, 1 stream, especulativo | 225 a 236 | 234 a 238 |
| Decode, 4 streams | 288,4 | 271,6 |
| Decode, 4 streams, especulativo por lotes | 403 a 460 | 325 a 410 |
| Decode, 8 streams | 403,1 | 383,9 |
| Decode, 8 streams, especulativo por lotes | 539 a 773 | 472 a 657 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cinco métricas de fidelidad anteriores comparan el checkpoint cuantizado contra el modelo original, no contra terceros.

## Requisitos de hardware

- Hardware mínimo: Apple M5 Ultra con 256 GiB de memoria unificada. No es ejecutable en otras plataformas.
- Memoria en uso en la configuración de benchmark: 25,8 GiB con CVQ-3 y 28,6 GiB con CVQ-4; con contexto de 1M tokens, 47 a 50 GiB.
- Descarga: 22,2 GB de este repositorio (21 GiB, 289 ficheros) más 20,2 GB del checkpoint original si no se tiene ya.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) porque el formato CVQ solo lo carga Ciru RCS sobre Apple Silicon; no hay soporte en CUDA.
- Opciones de despliegue: exclusivamente Ciru RCS 0.2.0-beta.23 o posterior, en local o mediante API compatible con OpenAI en `127.0.0.1:18753/v1`. No hay soporte en vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Latencia y throughput: ver tabla de rendimiento; 170,6 tok/s (CVQ-3) y 168,8 tok/s (CVQ-4) en un stream sin especulación, y hasta 773 tok/s con 8 streams y decodificación especulativa por lotes en CVQ-3.

## Comparativa con modelos similares

| Aspecto | Este checkpoint (CVQ Inkling-2-Mini) | Inkling-2-Mini original (w8b16 / source) | Checkpoint CVQ de GLM-5.3-Flash |
|---|---|---|---|
| Parametros | 26.4B (solo expertos almacenados) | 26.4B | no disponible |
| Contexto | Hasta 1M tokens | No disponible | No disponible |
| Precision | 3.13 a 4.13 bits/peso | Nativo (w8b16/source) | CVQ |
| Calidad | KL medio 0.013 a 0.035 sobre el original | Referencia | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible |
| Hardware | Apple M5 Ultra 256 GiB, Ciru RCS | Apple M5 Ultra, Ciru RCS | Apple M5 Ultra, Ciru RCS |
| Estado | Retirado y archivado (26-12-2026) | Recomendado en M5 Ultra | Activo |

El propio autor recomienda el modelo base en modo `w8b16` o `source` frente a este checkpoint en M5 Ultra, dado el escaso ahorro de memoria (0.35 GiB, 1.2 %) y el coste en calidad (+59 % de KL) y velocidad (-4 % en M=1). Frente al checkpoint CVQ de Amazon Ergo 1.1T (M5 Ultra 512) no hay datos comparativos disponibles; el tamaño de máquina requerido (512 GiB) es el doble.

## Limitaciones y advertencias

- Estado retirado: el autor lo marca como "Retired / Superseded" desde el 26 de diciembre de 2026; no debe usarse en nuevos despliegues en M5 Ultra, donde el modelo base sin cuantizar en modo `w8b16` o `source` es mejor opción.
- Dependencia total de un motor propietario: los pesos no cargan en Transformers, MLX, llama.cpp ni ninguna herramienta estándar; sin Ciru RCS son inservibles.
- Checkpoint incompleto: solo contiene los pesos de los expertos de las 24 capas; requiere el checkpoint original de Inkling-2-Mini y la versión 0.2.0-beta.23 o posterior de Ciru RCS.
- Hardware único: exige Apple M5 Ultra con 256 GiB; no hay ruta de ejecución en GPU NVIDIA ni AMD, lo que impide su uso en infraestructura cloud estándar.
- Restricciones de contexto: los presets de 1M tokens consumen 47-50 GiB; el preset mix (CVQ-3/4) no tiene preset en la aplicación y sus métricas proceden de una versión anterior del motor.
- Riesgo de alucinación: no evaluado en la información disponible; la perplejidad y las métricas KL indican fidelidad al original, no corrección factual.
- Sesgos: no disponibles; no se ha publicado análisis de sesgos ni de composición del dataset del modelo base.
- Idiomas: no se especifican los idiomas soportados; conviene validar el idioma de uso real antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero los ficheros `.vq4`, `.g4`, `.sc` y `.tiers` son un formato específico de un solo motor, por lo que la portabilidad es la limitación práctica, no la legal.
- Nube de descarga de 22,2 GB más 20,2 GB del modelo base: verificar los SHA-256 que comprueba la aplicación, ya que la integridad de los pesos no es auditable externamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

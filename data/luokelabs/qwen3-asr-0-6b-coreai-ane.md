# luokelabs/Qwen3-ASR-0.6B-CoreAI-ANE

## Resumen

Qwen3-ASR-0.6B-CoreAI-ANE es una cuantización y adaptación del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B de Qwen, publicada por Luoke Labs como versión de investigación para ejecutar el pipeline completo de audio a texto sobre el Apple Neural Engine (ANE) en macOS 27 e iOS 27 mediante el framework Core AI de Apple. El paquete ocupa 643 MB e incluye un codificador de audio de 18 capas, un decodificador de texto dividido en cuatro bloques de 7 capas y una tabla de embeddings mapeada en memoria, sin uso de la GPU.

El modelo resuelve la transcripción de voz en dispositivo (on-device) en hardware Apple, con soporte para ocho idiomas (chino, inglés, japonés, coreano, francés, alemán, español e italiano) y una ventana de contexto de 512 tokens en el historial KV, suficiente para una intervención de unos 25 a 30 segundos. Su relevancia radica en que demuestra que un modelo ASR de 0,6B puede ejecutarse íntegramente en el ANE con precisión prácticamente idéntica a una referencia INT8 de 1,1 GB, con menor consumo energético y menor huella de memoria que las alternativas en GPU.

La ficha se basa en la model card y los datos publicados por el autor; se trata de una versión de investigación sin garantías de soporte ni actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 18 capas (ventana de 8 s, 104 tokens con máscara de clave) y decodificador de texto en 4 bloques de 7 capas, con tabla de embeddings de tokens; ejecución en Core AI sobre ANE |
| Parametros totales | 0,6B (modelo base Qwen3-ASR-0.6B); el paquete cuantizado ocupa 643 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el historial KV (una intervención de unos 25-30 s) |
| Tipos de cuantizacion | Codificador: GPTQ 4-bit (capas 0-5) y 6-bit (capas 6-17), proyecciones de salida 8-bit; decodificador: GPTQ 4-bit, `down_proj` 6-bit, `k_proj` INT8; embeddings: uint8 con escalas y sesgos bf16 (expande a fp16) |
| Idiomas soportados | chino, inglés, japonés, coreano, francés, alemán, español, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (`x6.aimodel/`, `cai_d6k8n/`), `embed.q8`, `vocab.json`, `merges.txt` y JSON de configuración |

## Arquitectura y entrenamiento

El modelo es una adaptación del Qwen3-ASR-0.6B de Qwen, cuantizado y empaquetado para Core AI de Apple con el objetivo de ejecutar todo el pipeline en el Apple Neural Engine. La arquitectura consta de un codificador de audio de 18 capas con ventana de 8 segundos y 104 tokens con máscara de clave, y un decodificador de texto organizado en cuatro bloques (`chunk0` a `chunk3`) de 7 capas cada uno, más una cabeza de salida (`head`) con entradas `v1` y `v64`. La tabla de embeddings (151.936 × 1.024) se distribuye como códigos uint8 más escalas y sesgos bf16, pensada para `mmap` y expansión exacta a la tabla fp16.

La cuantización emplea GPTQ con tabla de consulta en el codificador (4-bit en capas 0-5, 6-bit en capas 6-17, proyecciones de salida 8-bit) y en el decodificador (4-bit general, `down_proj` 6-bit, `k_proj` INT8). La model card menciona decodificación especulativa como técnica asociada al pipeline, aunque no se detallan los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos quedan como no disponibles en esta ficha.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en ocho idiomas: chino, inglés, japonés, coreano, francés, alemán, español e italiano.
- Transcripción de audio completo y transcripción en directo (live transcription), con re-transcripción periódica usando el texto previo como borrador.
- Detección automática de idioma (`--language auto`).
- Manejo de code-switching en chino (pruebas con AISHELL, Common Voice y ASCEND).
- Ejecución íntegra en el Apple Neural Engine sin uso de GPU, con memoria mapeada para embeddings.
- Compatibilidad con macOS 27 en Apple silicon e iOS 27 mediante Core AI.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking en la información disponible.

## Casos de uso

- Transcripción en directo en apps de iOS: el modelo puede re-transcribir el clip aproximadamente una vez por segundo usando el texto previo como borrador, con 59 ms de mediana desde el fin del habla hasta el texto final en iPhone 17 Pro Max y 38 ms en Mac mini M6.
- Dictado y notas de voz en dispositivo: con 609 MiB de memoria pico en iPhone 17 Pro Max y sin uso de GPU, es adecuado para apps que deben funcionar sin conexión y con bajo consumo (4,7 J por clip de 6,3 s en transcripción en directo).
- Transcripción de grabaciones completas: procesa clips completos con 213 ms de mediana en iPhone 17 Pro Max y 136 ms en Mac mini M6, útil para convertir grabaciones de reuniones o entrevistas en texto.
- Subtitulado y accesibilidad multilingüe: al cubrir ocho idiomas con detección automática, puede generar subtítulos para contenido en chino, inglés, japonés, coreano, francés, alemán, español e italiano.
- Aplicaciones de investigación en ASR sobre ANE: el paquete permite reproducir experimentos de cuantización y comparar ANE frente a GPU (MLX Swift) con scripts de construcción publicados en el repositorio.
- Integración en apps de transcripción en vivo junto a un modelo de hablante: en iPhone 15 Plus (A16) se ejecutó junto a un modelo de hablante durante una grabación de 17 minutos con 577 MB de memoria ANE para ambos modelos y 86 ms de mediana por frase terminada.
- Procesamiento por lotes en Mac: en Mac mini M6 el modelo completo tarda 136 ms por clip en ANE, adecuado para pipelines de transcripción masiva en escritorio.

## Benchmarks y rendimiento

Precisión frente a la referencia (mismo modelo con decodificador INT8 y codificador de 8 bits, 1,1 GB, en ANE de un M3 Pro):

| Prueba | Referencia | Esta versión |
|---|---:|---:|
| Chino, 1.500 clips de Common Voice | 92,60% | 92,51% |
| Chino + code-switched, 300 clips (AISHELL, Common Voice, ASCEND) | 94,91% | 94,63% |
| 7 idiomas extranjeros, 525 clips de FLEURS | 92,76% | 92,19% |

Rendimiento y memoria en iPhone 17 Pro Max (iOS 27, 300 clips):

| Métrica | Valor |
|---|---:|
| Memoria pico de la app | 609 MiB (ANE 479) |
| Uso de GPU | 0 |
| Primera carga (compila para ANE) | unos 60 s |
| Cargas posteriores | 0,06 s |
| Clip completo, mediana | 218 ms |

Comparativa ANE frente a GPU (MLX Swift):

| Mediana | iPhone 17 Pro Max ANE | GPU 8-bit | GPU mixed | Mac mini M6 ANE | GPU 8-bit | GPU mixed |
|---|---:|---:|---:|---:|---:|---:|
| Transcripción en directo, fin de habla a texto final | 59 ms | 115 ms | 141 ms | 38 ms | 52 ms | 53 ms |
| Transcripción en directo, energía por clip (6,3 s) | 4,7 J | 8,1 J | 6,9 J | 6,9 J | 11,3 J | 10,8 J |
| Clip completo, 300 clips | 213 ms | 234 ms | 202 ms | 136 ms | 94 ms | 75 ms |
| Clip completo, energía por clip (6,3 s) | 2,0 J | 2,1 J | 1,9 J | 3,2 J | 3,0 J | 2,8 J |
| Memoria pico | 0,6 GB | 1,3 GB | 1,0 GB | 0,7 GB | 1,5 GB | 1,2 GB |

La GPU 8-bit corresponde a `mlx-community/Qwen3-ASR-0.6B-8bit`, con 94,93% en los 300 clips chinos frente a 94,63% de esta versión. La variante GPU mixed obtuvo 88,08%, con un clip atascado en repetición (94,67% sin ese clip, frente a 94,98% en ANE). En iPhone 17 Pro Max, el modelo produjo exactamente el mismo texto que en Mac en los 300 clips chinos y los 525 extranjeros.

## Requisitos de hardware

- Memoria: 609 MiB de pico en iPhone 17 Pro Max (479 MiB en ANE); 0,6 GB en iPhone y 0,7 GB en Mac mini M6 según la tabla comparativa; 577 MB de memoria ANE para el modelo junto a un modelo de hablante en iPhone 15 Plus (A16).
- Hardware compatible: Apple silicon con macOS 27 o dispositivos con iOS 27 y framework Core AI; el modelo se ejecuta en el Apple Neural Engine, sin GPU.
- Cabe en hardware de consumo Apple: iPhone 17 Pro Max, iPhone 15 Plus (A16) y Mac mini M6 aparecen en las mediciones; no se documentan requisitos para GPUs NVIDIA ni AMD.
- Despliegue: scripts de construcción y ejecución en `luokelabs/qwen3-asr-0.6b-ane` (`scripts/setup.sh`, `scripts/download.sh`, `transcribe.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: primera carga de unos 60 s (compilación para ANE) y 0,06 s en cargas posteriores en iPhone 17 Pro Max; 67 s de primera carga en iPhone 15 Plus; 218 ms de mediana por clip completo en iPhone 17 Pro Max y 136 ms en Mac mini M6; 86 ms de mediana por frase terminada en iPhone 15 Plus.
- Energía: 4,7 J por clip de 6,3 s en transcripción en directo en iPhone 17 Pro Max; 2,0 J por clip completo; en Mac mini M6, 6,9 J en directo y 3,2 J por clip completo. La energía se mide como potencia total del dispositivo menos reposo, con posible desviación del 10-20% en iPhone.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (300 clips chinos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-CoreAI-ANE (esta versión) | 0,6B | 512 tokens KV | 94,63% | Apache 2.0 | Hugging Face, 643 MB |
| Referencia INT8 (mismo modelo, 1,1 GB) | 0,6B | 512 tokens KV | 94,91% | Apache 2.0 | Referencia interna del autor |
| `mlx-community/Qwen3-ASR-0.6B-8bit` (GPU) | 0,6B | no disponible | 94,93% | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-CoreAI-ANE | 1,7B | no disponible | no disponible | Apache 2.0 | Hugging Face (versión hermana) |

La diferencia entre esta versión y la referencia INT8 (94,63% frente a 94,91%) y frente a la variante MLX 8-bit (94,93%) está dentro del ruido según el autor. El modelo hermano de 1,7B no publica cifras de precisión en la información disponible.

## Limitaciones y advertencias

- Longitud: el historial KV admite 512 tokens, suficiente para una intervención de unos 25-30 segundos; el audio más largo debe cortarse en pausas.
- Chino: el modelo a veces escribe caracteres tradicionales; la puntuación se calcula tras convertir ambos lados a simplificado, por lo que una app debería convertir su salida.
- Repetición descontrolada: no se observó en las pruebas de esta versión, pero se recomienda limitar la longitud de salida en la aplicación.
- Hot words con idioma automático: en el modelo de 1,7B podía confundir habla con silencio y responder con idioma "None"; no ocurrió en 903 clips con esta versión, aunque el runtime de Python sigue bloqueando esa respuesta.
- `nilError` al cargar suele indicar que el sistema purgó el programa compilado; no se detalla más en la información disponible.
- No medido: grabaciones de micrófono en salas ruidosas y idiomas distintos de los ocho soportados.
- Versión de investigación de Luoke Labs sin garantías de soporte ni actualizaciones; requiere macOS 27 o iOS 27 y Core AI, lo que restringe su uso a plataformas Apple muy recientes.
- La energía medida en iPhone proviene del indicador de batería y puede desviarse un 10-20%; el teléfono estaba caliente durante las pruebas.
- No se documentan sesgos conocidos ni tasas de alucinación más allá de la repetición descontrolada mencionada.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-0.6B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión hermana 1.7B: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Repositorio de scripts: https://github.com/luokelabs/qwen3-asr-0.6b-ane
- Resultados por paso y energía: https://github.com/luokelabs/qwen3-asr-0.6b-ane/blob/main/docs/results.md#ane-against-gpu
- Variante MLX 8-bit citada: `mlx-community/Qwen3-ASR-0.6B-8bit`

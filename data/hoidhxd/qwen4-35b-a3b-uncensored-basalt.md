# hoidhxd/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en formato Basalt (v2, archivo único `.basalt`) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una versión del Qwen/Qwen4-35B-A3B con las negativas eliminadas mediante ablación direccional. El autor del empaquetado es el usuario de Hugging Face hoidhxd, y el motor de inferencia Basalt lo desarrolla jesdga95. El modelo resuelve el problema de desplegar un modelo MoE de 35B parámetros totales con capacidades de visión y decodificación especulativa en hardware de consumo, concretamente GPUs NVIDIA Blackwell de la serie RTX 50.

La relevancia de este empaquetado es doble: por un lado, comprime los 256 expertos enrutados por capa (40 capas) a NVFP4 (16,9 GiB), las proyecciones densas y la cabeza de salida a int8, y las matrices de hiperconexión a FP8 E4M3, logrando un archivo de 34,4 GB que cabe en una sola RTX 5060 Ti de 16 GB con caché de expertos en RAM. Por otro lado, incluye tanto la capa MTP (multi-token prediction) propia del modelo como el borrador DFlash 2 de RadixArk, lo que permite decodificación especulativa con tasas de aceptación del 71-74%.

El modelo es de tipo vision-language (pipeline image-text-to-text), con torre de visión incluida, y se sirve mediante la API compatible con OpenAI de Basalt. Requiere Basalt ≥ 0.7.1 y una GPU con sm_120 (RTX 50-series). La licencia es Apache 2.0, igual que todas las piezas de las que deriva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas de atención, GDN (gated delta network) y expertos compartidos; incluye torre de visión y capa MTP |
| Parámetros totales | 35B (según nombre del modelo base) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | 65.536 tokens configurados con `--max-context 65536` (valor máximo no disponible) |
| Tipos de cuantización | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 E4M3 (matrices de hiperconexión), IQ4_NL (tabla n-gram PLE), Q8_0 (embeddings de tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato v2, archivo único de 34.384.266.248 bytes, SHA-256 `61b0479de6b665c3f9d1a617cbda6ab16a79f1932c9821eb2d89e156869122ef`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa en 40 capas, proyecciones de atención, GDN y expertos compartidos, además de una cabeza de salida y matrices de hiperconexión. Incluye una torre de visión para entrada de imágenes y una capa MTP (multi-token prediction) propia que actúa como borrador para decodificación especulativa. El empaquetado Basalt distribuye estos componentes en secciones: `experts` (NVFP4, 16,9 GiB), `dense_i8`, `head_i8`, `hc_fp8`, `gguf` (tabla n-gram PLE en IQ4_NL y embeddings en Q8_0), `mtp/*`, `dflash2`, `vision/*`, `tokenizer/*` y `meta`.

Sobre el entrenamiento original del modelo Qwen4-35B-A3B no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). La innovación técnica destacable de este empaquetado es la cuantización NVFP4 de los expertos enrutados sin estadísticas de calibración: cada bloque de 16 valores usa escala UE4M3 con el mínimo error cuadrático, a diferencia del pack oficial que emplea redondeo con retroalimentación de error estilo GPTQ contra estadísticas de activación de vLLM. El autor advierte que esto puede producir una fidelidad ligeramente inferior a la del pack oficial, con la misma velocidad. La ablación direccional que elimina las negativas afecta solo a 78 tensores (capas 8-33); la cabeza MTP, la tabla n-gram, los routers y la torre de visión son idénticos byte a byte a la release de Qwen, por lo que ambos borradores (MTP y DFlash 2) conservan su tasa de aceptación.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (la salida incluye el razonamiento interno, según los ejemplos de benchmark).
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripción de imágenes, incluyendo composiciones de múltiples paneles (se probó con una rejilla 2×2 de ilustraciones).
- Decodificación especulativa integrada mediante dos borradores: la capa MTP del propio modelo y el borrador de bloques DFlash 2 de RadixArk.
- Generación de código y contenido estructurado (el benchmark usa como prompt una escena SVG animada en HTML).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modelo "uncensored": las negativas fueron eliminadas mediante ablación direccional, por lo que responde a peticiones que el modelo original rechaza.

## Casos de uso

- Despliegue local en GPU de consumo: el archivo de 34,4 GB cabe en una RTX 5060 Ti de 16 GB con caché de expertos en RAM (unos 35 GiB de RAM en uso), lo que permite ejecutar un MoE de 35B en un PC de escritorio con 64 GB de DDR4.
- Generación de código y contenido web en local: el benchmark del autor usa como caso real la generación de una escena SVG animada en HTML; el modelo produce entre 5.000 y 9.000 tokens de salida con razonamiento incluido, adecuado para tareas de generación de código extenso.
- Descripción y análisis de imágenes: con `--vision dynamic` procesa imágenes y describe con precisión los paneles de una composición 2×2 (928 tokens de prompt, prefill de 1.028 tok/s y decodificación de 159 tok/s en una RTX 5060 Ti).
- Servicio de inferencia compatible con OpenAI: el servidor Basalt expone `/v1/chat/completions`, por lo que puede integrarse como backend en aplicaciones existentes que usen el SDK de OpenAI sin cambios de código.
- Investigación sobre alineación y seguridad: al ser una versión ablacionada, sirve para estudiar el comportamiento de modelos sin capa de rechazo, comparando respuestas con el modelo original Qwen4-35B-A3B.
- Evaluación de cuantización NVFP4: el pack permite medir el impacto de la cuantización sin calibración frente al pack oficial con GPTQ, con la misma velocidad de inferencia, útil para estudiar la fidelidad de esquemas de cuantización de bajo bit.
- Prototipado de decodificación especulativa: incluye dos borradores (MTP y DFlash 2) y permite comparar tasas de aceptación y throughput entre ambos con los flags `--drafter mtp` y `--drafter dflash2`.

## Benchmarks y rendimiento

Los datos publicados por el autor se obtuvieron en un mismo PC: RTX 5060 Ti 16 GB (una o dos tarjetas), 64 GB DDR4, Windows 10, Basalt v0.7.1, con `--kv int8 --max-context 65536 --ple-io ram`. Prompt único (escena SVG animada en HTML), temperatura 0,6, top-p 0,95, top-k 20, semilla 42. "Oficial" es el pack oficial en el mismo PC y con el mismo prompt.

| GPUs | Flags | Borrador | tok/s salida (este pack) | tok/s salida (oficial) | Tokens generados (este / oficial) | Aceptación de borrador (este / oficial) | VRAM pico GPU0 / GPU1 (MiB) |
|---|---|---|---|---|---|---|---|
| 1× 5060 Ti | `--gpu 0` | DFlash 2 (por defecto) | 210,7 | 237,4 | 9.215 / 3.615 | 74% / 76% | 15.733 / — |
| 1× 5060 Ti | `--gpu 0 --drafter mtp` | MTP | 165,1 | 190,0 | 6.125 / 4.151 | 72% / 69% | 15.385 / — |
| 1× 5060 Ti | `--gpu 0 --vision dynamic` | DFlash 2 | 203,7 | 233,0 | 4.962 / 4.064 | 72% / 75% | 15.715 / — |
| 2× 5060 Ti | `--gpu 0,1 --gpu-mode peer --drafter dflash2` | DFlash 2 | 184,0 | 240,2 | 9.091 / 3.929 | 73% / 77% | 15.411 / 6.527 |
| 2× 5060 Ti | `--gpu 0,1 --gpu-mode split` | MTP (único en split) | 180,8 | 188,4 | 7.674 / 3.414 | 71% / 69% | 11.313 / 11.986 |

Entrada de imagen (1× 5060 Ti, `--vision dynamic`, rejilla 2×2 de ilustraciones, 928 tokens de prompt): prefill 1.028 tok/s, decodificación 159 tok/s, 7,0 s en total (oficial: 1.325 / 163 tok/s). La descripción fue precisa para los cuatro paneles.

Notas del autor: todas las ejecuciones terminaron por sí solas (`stop`); el tiempo de carga fue de unos 350 s desde un HDD. Este modelo escribe respuestas más largas para el mismo prompt (5.000-9.000 tokens frente a 3.400-4.100 del oficial) y la decodificación se ralentiza a medida que crece el contexto, por lo que los tok/s no son una comparación directa. La aceptación de borrador es similar a la del pack oficial (71-74% frente a 69-77%).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 34,4 GB; con una RTX 5060 Ti de 16 GB, el pico de VRAM es de 15.733 MiB en GPU0 y los expertos que no caben permanecen en RAM (unos 35 GiB de RAM en uso). Con dos tarjetas en modo peer: 15.411 MiB en GPU0 y 6.527 MiB en GPU1; en modo split: 11.313 / 11.986 MiB.
- GPU recomendadas: NVIDIA Blackwell con sm_120, es decir, RTX 50-series (el autor probó con RTX 5060 Ti de 16 GB, una o dos). No se mencionan A100 ni H100, y el requisito sm_120 excluye arquitecturas anteriores.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB (una o dos), con 64 GB de RAM de sistema.
- Opciones de despliegue: exclusivamente el motor Basalt (≥ 0.7.1), mediante `basalt serve` con flags `--gpu`, `--gpu-mode peer|split`, `--drafter mtp|dflash2`, `--kv int8`, `--max-context`, `--ple-io ram` y `--vision dynamic`. El servidor habla la API de OpenAI (`/v1/chat/completions`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 210,7 tok/s de salida con DFlash 2 en una RTX 5060 Ti; 165,1 tok/s con MTP; prefill de 1.028 tok/s y decodificación de 159 tok/s en entrada de imagen. Tiempo de carga de unos 350 s desde HDD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este) | 35B totales, ~3B activos | 65.536 configurado | 210,7 tok/s (1× 5060 Ti, DFlash 2); aceptación de borrador 74% | Apache 2.0 | Hugging Face, formato `.basalt` |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales, ~3B activos | 65.536 configurado | 237,4 tok/s (1× 5060 Ti, DFlash 2); aceptación 76% | Apache 2.0 | Hugging Face, formato `.basalt` |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base) | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

El pack oficial es la alternativa más directa: misma estructura de 20 secciones y mismos tamaños de byte, con cuantización GPTQ con estadísticas de activación de vLLM, lo que según el autor le da mayor fidelidad a igual velocidad. Este pack, en cambio, cuantiza sin calibración y produce respuestas más largas, lo que explica parte de la diferencia de tok/s.

## Limitaciones y advertencias

- Las negativas fueron eliminadas mediante ablación direccional: el modelo responde a peticiones que el original rechaza. El autor advierte explícitamente de no desplegarlo ante usuarios finales sin una capa de seguridad propia y de la responsabilidad legal del uso.
- La cuantización NVFP4 de los expertos se hizo sin estadísticas de calibración (máquina solo con CPU), usando escala UE4M3 con mínimo error cuadrático por bloque de 16 valores; se espera una fidelidad ligeramente inferior a la del pack oficial con GPTQ.
- Requiere Basalt ≥ 0.7.1 y una GPU NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores ni con otros motores de inferencia.
- El pico de VRAM se acerca intencionadamente al tamaño de la tarjeta porque Basalt llena la VRAM libre con caché de expertos; los expertos que no caben quedan en RAM (unos 35 GiB), lo que exige 64 GB de RAM de sistema en el caso probado.
- La decodificación se ralentiza a medida que crece el contexto, y el modelo genera respuestas más largas que el oficial (5.000-9.000 tokens frente a 3.400-4.100), lo que afecta a la latencia percibida.
- El tiempo de carga es de unos 350 s desde HDD.
- Idiomas soportados: no disponible; no se documenta el comportamiento multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo ablacionado, la eliminación de negativas puede alterar el comportamiento en dominios sensibles más allá de la simple eliminación de rechazos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente (creado el 2026-12-09) sin validación comunitaria.

## Enlaces

- Hugging Face del pack: https://huggingface.co/hoidhxd/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base ablacionado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack oficial de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Guía de Basalt para Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md

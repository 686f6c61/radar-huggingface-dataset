# loom-draft/DavidAU-Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP` de DavidAU, cuantizado en Q4_K_M. El objetivo es permitir la ejecución de ese GGUF sin modificar sobre hardware AMD (en concreto, Strix Halo) mediante el runtime `loom-serve` del ecosistema hrx-system, en lugar de usar llama.cpp.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros con ajuste fino de tipo "uncensored" y una mezcla de técnicas declaradas en el nombre (TURBO, Cold Fusion, NEO, MTP), de las que no se aporta documentación técnica verificable en la información disponible. El paquete es relevante ahora porque demuestra una alternativa de inferencia para GPUs AMD con ganancias de prefill de hasta el 43 % frente a llama.cpp ROCm en documentos de 2k-8k tokens, con una decodificación prácticamente empatada.

El repositorio es un borrador ("Draft runtime") con fecha de creación de diciembre de 2026, 113 descargas y 0 likes, y sus programas requieren una revisión concreta de `loom-port` que todavía no está incluida en ninguna release publicada de hrx-loom ni es servida por Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27B (según el nombre del modelo y del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (única cuantización empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (según la API de Hugging Face) |
| Modelo base | DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo subyacente: no se detallan número de capas, cabezales, tipo de atención, ni si emplea mezcla de expertos. El nombre del checkpoint sugiere un Qwen3.8 de 27B con ajuste fino sobre el que se han aplicado varias técnicas propietarias del autor (TURBO, Cold Fusion, Fable, NEO, MTP), pero no se aporta ninguna descripción de las mismas, ni datos de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o algún otro método de alineamiento.

El paquete Loom en sí tampoco modifica los pesos: se indica explícitamente que el GGUF se usa "sin modificar". Lo que aporta `loom-port` es la generación de kernels y programas de ejecución específicos para el runtime hrx-system, con requisitos de compilación documentados (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) para la revisión `85a695125d` de loom-port sobre hrx-system `cffb8e5e85`. Como innovación de despliegue, el preset admite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con degradación moderada de la decodificación a 32k (11,1 tok/s frente a 13,5 tok/s en prompt corto).
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma el uso de etiquetas think.
- Decodificación especulativa: no aplicable en este paquete (no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Concurrencia: limitada a 1 petición simultánea en el preset.

## Casos de uso

- Procesado de documentos largos en local sobre Strix Halo: con 40.960 tokens de contexto y un prefill de 503,5 tok/s en documentos de 2k y 505,4 tok/s en 8k, el paquete es adecuado para resumir o extraer información de contratos, informes o transcripciones sin salir del equipo.
- Asistente conversacional de un solo usuario en estación de trabajo AMD: la decodificación de 13,5 tok/s en contexto corto permite uso interactivo con un único hilo de conversación, coherente con la concurrencia de 1 petición del preset.
- Evaluación comparativa de runtimes AMD: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner de DevLab Dispatch.
- Prototipado de aplicaciones con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDK de OpenAI, frameworks de agentes) cambiando únicamente la URL base a `http://127.0.0.1:8080`.
- Generación de texto creativo o sin filtros de contenido: el checkpoint base está etiquetado como "Uncensored", por lo que encaja en escenarios donde se quiere evitar rechazos del modelo, siempre que el uso cumpla la licencia MIT y la legislación aplicable.
- Investigación sobre cuantización Q4_K_M en GPUs integradas: el paquete permite estudiar el equilibrio entre calidad de cuantización y rendimiento en un SoC con memoria unificada, con datos de roofline pendientes de cálculo.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento del runtime, no de calidad del modelo. Medidos el 2026-12-19 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S04-D04) a 85 W, con `llamacpp-rocm/b1412` como referencia y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,3 | +2 % |
| Decode tok/s, contexto 32k | 11,1 | -3 % |
| Prefill tok/s, documento 1k | 476,0 | +39 % |
| Prefill tok/s, documento 2k | 503,5 | +43 % |
| Prefill tok/s, documento 8k | 505,4 | +42 % |
| Prefill tok/s, documento 16k | 427,2 | +24 % |
| Prefill tok/s, documento 32k | 301,8 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; sin drafting en las filas de un stream; márgenes dentro de ±3 % considerados empate. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 27B ocupa aproximadamente 15-17 GB, aunque el paquete no publica la cifra y el repo figura con 0,0 GB en la API.
- GPU objetivo: AMD Strix Halo (memoria unificada), medido en runners DevLab Dispatch a 85 W.
- Otras GPU: no se documentan pruebas en A100, H100 ni RTX 4090; el runtime es específico de AMD (`--device=amdgpu://`).
- Despliegue: `loom-serve` de hrx-loom (requiere compilar desde loom-port `85a695125d`), o Lemonade mediante `lemonade pull` (aunque las releases publicadas de hrx-loom 0.3.0 todavía no sirven estos programas).
- Throughput medido: 13,5 tok/s de decodificación en prompt corto y 503,5 tok/s de prefill en documentos de 2k sobre Strix Halo a 85 W.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.8 27B Q4_K_M) | 27B | 40.960 tokens | 13,5 tok/s decode, 503,5 tok/s prefill (Strix Halo, 85 W) | MIT | Borrador, requiere build propia de loom-serve |
| Mismo GGUF en llama.cpp ROCm b1412 | 27B | 65.536 tokens configurados (`-c 65536`) | Inferior en prefill (+39 % a +43 % para Loom en 1k-8k), empate en decode | MIT (checkpoint base) | Disponible |
| Qwen3 27B / Qwen3 32B oficiales | 27B / 32B | No disponible en esta información | No disponible en esta información | No disponible en esta información | No disponible en esta información |

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo subyacente con alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete es un borrador: las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- El repositorio figura con 0,0 GB en la API de Hugging Face, lo que sugiere que los artefactos pueden no estar completos o que el tamaño no se reporta correctamente.
- Concurrencia de 1 petición y salida máxima de 4.096 tokens: insuficiente para cargas de producción multiusuario.
- Tool calling, razonamiento y parámetros de muestreo figuran como "no determinados": no hay garantía de que funcionen correctamente.
- La entrada de imagen del modelo upstream no está soportada por Loom.
- El checkpoint base está etiquetado como "Uncensored": puede producir contenido que otros modelos rechazarían, con los riesgos legales y reputacionales asociados en producción.
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que impide evaluar riesgos de alucinación o cobertura lingüística.
- El margen frente a llama.cpp en contexto de 32k es negativo (-3 % en decode, -5 % en prefill), por lo que Loom no es la mejor opción para cargas de contexto muy largo.
- Las mediciones se hicieron en runners de DevLab Dispatch que varían entre sesiones, con una sola muestra en la mayoría de las filas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50547248419

# loom-draft/tencent-Hy-MT2-1.8B-loom

## Resumen

Hy-MT2-1.8B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Hy-MT2-1.8B-Q4_K_M.gguf` del modelo `tencent/Hy-MT2-1.8B`, publicado por el usuario `loom-draft`. No se trata de un modelo entrenado por el autor: es una portabilidad generada automáticamente con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm/hrx-system, orientada a ejecutar el GGUF sin modificar sobre GPUs AMD (en concreto, los runners Strix Halo de AMD DevLab).

El interés de esta ficha no está en el modelo base —del que la información disponible no detalla arquitectura ni datos de entrenamiento— sino en el formato de empaquetado y en las mediciones de rendimiento publicadas frente a llama.cpp ROCm sobre el mismo GGUF. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), admite 40.960 tokens de contexto por petición y una única petición concurrente, con un máximo de 4.096 tokens de salida fijado por preset.

Es relevante ahora porque documenta una alternativa de runtime para inferencia en hardware AMD con un modelo pequeño (1.8B) cuantizado en Q4_K_M, con cifras de decodificación competitivas frente a llama.cpp en contextos cortos y medios, aunque con un prefill claramente inferior en documentos largos. El estado es de borrador: los programas requieren una revisión concreta de `hrx-loom` que todavía no está en la release pública 0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `tencent/Hy-MT2-1.8B`; el paquete solo describe el runtime) |
| Parametros totales | 1,8 mil millones (según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Hy-MT2-1.8B-Q4_K_M.gguf`) empaquetado como programa `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `tencent/Hy-MT2-1.8B` ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, número de capas, dimensiones de atención, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo único que se puede afirmar con rigor es que el checkpoint es un GGUF cuantizado en Q4_K_M de un modelo de 1,8B parámetros, y que el paquete publicado no modifica los pesos: se limita a generar programas `.loom` a partir del GGUF original mediante `loom-port`.

La innovación técnica documentada pertenece al runtime, no al modelo. `loom-port` compila el grafo de inferencia a kernels ejecutables sobre ROCm/hrx-system, y el servidor `loom-serve` permite dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa espera activa (spin) para las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elástica. Las mediciones publicadas usan ambas opciones.

## Capacidades

- Generacion de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con soporte medido de documentos de 1k a 32k tokens en las pruebas de prefill.
- Salida limitada a 4.096 tokens por preset.
- Tool calling / function calling: no aplicable según la tabla de features del paquete.
- Razonamiento o modo thinking: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen o audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Muestreo: estado no determinado en la documentación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete se sirve con `loom-serve --device=amdgpu://...` y expone un endpoint compatible con OpenAI, por lo que se puede conectar cualquier cliente que hable el protocolo de chat completions sin adaptadores adicionales.
- Evaluación comparativa de runtimes ROCm: al usar exactamente el mismo GGUF y las mismas peticiones que llama.cpp ROCm, el paquete sirve como banco de pruebas reproducible para medir decode y prefill en hardware AMD con el límite de potencia de 85 W de los runners DevLab.
- Prototipado de aplicaciones con contexto medio (hasta ~2k tokens): con 136,1 tok/s de decodificación en contexto de 2k, es adecuado para asistentes conversacionales y tareas de resumen breve en local.
- Procesamiento de documentos moderados con prefill por lotes: aunque el prefill cae frente a llama.cpp, 2.447,4 tok/s en documentos de 2k permiten indexar o resumir lotes pequeños en entornos con una sola GPU.
- Integración vía Lemonade: el comando `lemonade pull loom-draft/tencent-Hy-MT2-1.8B-loom` permite desplegar el paquete desde el gestor de Lemonade para pruebas de integración con el ecosistema Loom.
- Base para portar otros GGUF al formato Loom: el flujo `loom-port` → `loom-fetch` → `loom-serve` documentado aquí es replicable para otros checkpoints del mismo tamaño y cuantización.

## Benchmarks y rendimiento

Mediciones publicadas por el autor el 20 de diciembre de 2026 en runners AMD DevLab Dispatch Strix Halo (límite de 85 W), comparando Loom contra llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, mismas peticiones y sin barrido de ajuste en ninguno de los dos motores. Valores en tokens por segundo; mediana de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 144,5 | +4 % |
| Decode, contexto 2k | 136,1 | +8 % |
| Decode, contexto 32k | 57,4 | -3 % |
| Prefill, documento 1k | 3.373,9 | -28 % |
| Prefill, documento 2k | 2.447,4 | -43 % |
| Prefill, documento 8k | 929,4 | -73 % |
| Prefill, documento 16k | 468,2 | -83 % |
| Prefill, documento 32k | 232,5 | -88 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

Notas metodológicas: un margen dentro de ±3 % se considera empate (ruido del mismo runner). llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`. Loom se cronometró desde el cliente y llama.cpp desde su servidor. El techo roofline no se calculó. Las métricas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tabla de correctness del paquete.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un GGUF Q4_K_M de 1,8B parámetros ocupa del orden de 1,1 GB de pesos, más el pool de memoria reservado por el preset (`--pool_backing=fixed`).
- GPU objetivo documentada: AMD Strix Halo (runners AMD DevLab Dispatch; dispositivo X2-LA03-S03-D02 en las mediciones).
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a ROCm/hrx-system y no se documenta soporte para GPUs NVIDIA ni para GPUs AMD de escritorio distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/tencent-Hy-MT2-1.8B-loom`). Requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` mientras no haya una release de `hrx-loom` que incluya esa revisión.
- Latencia y throughput: 144,5 tok/s de decode en prompt corto y 136,1 tok/s a 2k de contexto; prefill de 3.373,9 tok/s en 1k y 232,5 tok/s en 32k. Sin datos de latencia extremo a extremo.
- Restricción de concurrencia: una sola petición simultánea.

## Comparativa con modelos similares

La información disponible no permite comparar el modelo base con alternativas de la misma categoría (no hay datos de arquitectura, calidad ni benchmarks de `tencent/Hy-MT2-1.8B`). La única comparación documentada es de runtime sobre el mismo checkpoint:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 |
|---|---|---|
| Modelo y cuantización | Hy-MT2-1.8B Q4_K_M | Hy-MT2-1.8B Q4_K_M |
| Decode, prompt corto | 144,5 tok/s | ~139 tok/s (Loom +4 %) |
| Decode, 2k | 136,1 tok/s | ~126 tok/s (Loom +8 %) |
| Decode, 32k | 57,4 tok/s | ~59 tok/s (Loom -3 %, empate) |
| Prefill, 1k | 3.373,9 tok/s | ~4.686 tok/s (Loom -28 %) |
| Prefill, 32k | 232,5 tok/s | ~1.937 tok/s (Loom -88 %) |
| API | OpenAI-style `/v1/chat/completions` | servidor propio de llama.cpp |
| Estado de madurez | borrador, requiere build desde commit | release estable |

Los valores de llama.cpp de la columna derecha se derivan de los márgenes porcentuales publicados y son aproximados.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía y es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la tabla de correctness del paquete, por lo que no hay garantía publicada de equivalencia numérica con la referencia de llama.cpp.
- Prefill muy inferior a llama.cpp en documentos largos (hasta -88 % en 32k), lo que penaliza cargas de trabajo con prompts extensos.
- Concurrencia limitada a una única petición simultánea; no apto para servir varios usuarios en paralelo sin replicar instancias.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Sin soporte de tool calling, razonamiento, visión ni audio según la tabla de features.
- Muestreo no determinado en la documentación: no se especifican parámetros de sampling recomendados.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Licencia MIT declarada en el paquete, pero la información disponible no detalla las condiciones del modelo base `tencent/Hy-MT2-1.8B`; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Sesgos y riesgo de alucinación: no documentados en la información disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/tencent-Hy-MT2-1.8B-loom
- Modelo base (GGUF): https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50646659702

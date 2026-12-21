# loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom

## Resumen

Loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3.6-35B-A3B-GGUF`, en su variante Q4_K_M. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad que traduce los pesos GGUF originales a un formato ejecutable sobre el runtime Loom de ROCm (`hrx-system`), orientado a aceleradores AMD como Strix Halo.

El paquete está pensado para ejecutar el modelo Qwen3.6-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos por token según la nomenclatura del modelo base) en GPUs AMD mediante `loom-serve` o Lemonade, ofreciendo una API compatible con OpenAI en `/v1/chat/completions`. Su interés radica en que demuestra una ruta alternativa a llama.cpp para inferencia local en hardware AMD, con mejoras de rendimiento declaradas de entre el 4 % y el 22 % en decodificación y prefill.

El artefacto se publica como borrador ("draft runtime") y todavía no es servible con la versión estable publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el commit concreto de `loom-port`. La licencia declarada es MIT y el repositorio ocupa 0,1 GB, lo que confirma que contiene únicamente los programas generados y la tarjeta, no los pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del modelo base Qwen3.6-35B-A3B); runtime Loom sobre ROCm |
| Parámetros totales | 35 000 millones (según nombre del modelo base) |
| Parámetros activos | 3 000 millones (según nombre del modelo base) |
| Longitud de contexto | 40 960 tokens por petición (límite del preset Loom) |
| Tipos de cuantización | Q4_K_M (heredada del GGUF base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |
| Modelo base | lmstudio-community/Qwen3.6-35B-A3B-GGUF |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4 096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3 000 millones activos por token, según la convención de nombres del checkpoint base. Este paquete no entrena ni modifica el modelo: `loom-port` (commit `85a695125d`) compila los pesos GGUF Q4_K_M a programas `.loom` ejecutables sobre `hrx-system` (commit `cffb8e5e85`), el runtime de ROCm para el ecosistema Loom. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información proporcionada.

La innovación técnica relevante no está en el modelo, sino en el runtime: Loom ofrece espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignación fija (`--pool_backing=fixed`) que reserva la memoria por adelantado. Según las mediciones del autor frente a llama.cpp ROCm `llamacpp-rocm/b1412`, Loom alcanza 76,9 tok/s en decodificación con prompt corto (+7 %), 73,9 tok/s con contexto de 2k (+4 %), y entre 1 241 y 1 747 tok/s en prefill para documentos de 1k a 32k tokens (+6 % a +22 %). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por petición y hasta 4 096 tokens de salida por defecto.
- Tool calling: estado "no determinado" según la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado" según la tarjeta del autor.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo base sí la admite según la tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles como característica verificada en este paquete.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está diseñado específicamente para ejecutarse en aceleradores AMD mediante `loom-serve` o Lemonade, aprovechando la espera activa de finalizaciones de GPU para maximizar el rendimiento de decodificación (76,9 tok/s en prompt corto según el autor).
- Servidor de chat compatible con OpenAI en estaciones de trabajo: al exponer `/v1/chat/completions`, permite sustituir directamente un endpoint de OpenAI en herramientas cliente existentes sin reescribir el código de integración.
- Procesamiento de documentos largos en local: con 40 960 tokens de contexto y un prefill de 1 241 a 1 747 tok/s para documentos de 1k a 32k tokens, es adecuado para resumir, extraer información o responder preguntas sobre documentos extensos en una única máquina.
- Evaluación comparativa de runtimes AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar el rendimiento de Loom en un modelo MoE de 35B con cuantización Q4_K_M.
- Prototipado de agentes de código en hardware AMD: aunque el tool calling no está determinado, el modelo base Qwen3.6-35B-A3B está orientado a tareas de código y razonamiento, y este paquete permite experimentar con esas capacidades en GPUs AMD sin depender de CUDA.
- Investigación sobre formatos de compilación de modelos: al ser un artefacto generado por `loom-port` a partir de un GGUF sin modificar, resulta útil para estudiar la portabilidad de checkpoints GGUF a representaciones nativas de runtime.
- Despliegue de bajo consumo en el borde: con 35B totales y 3B activos en Q4_K_M, el modelo cabe en la memoria unificada de un Strix Halo y permite inferencia local con un límite de potencia de 85 W, como en las pruebas del autor.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D01, Linux, límite de potencia de 85 W, 2026-12-20) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decodificación, prompt corto | 76,9 | +7 % | — |
| Decodificación, contexto 2k | 73,9 | +4 % | — |
| Decodificación, contexto 32k | — | — | — |
| Prefill, documento 1k | 1 562,1 | +12 % | — |
| Prefill, documento 2k | 1 729,1 | +22 % | — |
| Prefill, documento 8k | 1 747,4 | +19 % | — |
| Prefill, documento 16k | 1 514,2 | +13 % | — |
| Prefill, documento 32k | 1 241,3 | +6 % | — |
| 4 streams, decodificación agregada | — | — | — |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

Notas metodológicas del autor: valores medianos de 3 sesiones; Loom con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen dentro de ±3 % considerado empate; roofline no calculado. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tarjeta.

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base tiene 35 000 millones de parámetros en Q4_K_M, lo que sitúa el peso de los pesos en torno a 20 GB, pero el paquete no publica una cifra de memoria requerida.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch con límite de 85 W. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el runtime Loom está orientado a ROCm y a `amdgpu://`, por lo que no se documenta soporte en GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con Bazel), Lemonade (`lemonade pull loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom`) y `loom-fetch` para descarga. La tarjeta advierte de que la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: decodificación de 76,9 tok/s con prompt corto y 73,9 tok/s con 2k de contexto; prefill de 1 562 a 1 747 tok/s para documentos de 1k a 8k tokens y de 1 241 tok/s para 32k, medidos en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset publicado; no se reportan mediciones de 4 streams.
- Memoria: opción `--pool_backing=fixed` para reservar el pool de memoria por adelantado en lugar de crecimiento elástico.

## Comparativa con modelos similares

| Aspecto | Loom Qwen3.6-35B-A3B (este paquete) | llama.cpp ROCm b1412 sobre el mismo GGUF | Qwen3.6-35B-A3B GGUF original (lmstudio-community) |
|---|---|---|---|
| Parámetros | 35B totales / 3B activos | 35B totales / 3B activos | 35B totales / 3B activos |
| Contexto | 40 960 tokens por petición (preset) | Configurable vía `-c` (en pruebas, 65 536) | Depende del runtime y del GGUF |
| Rendimiento (decodificación, prompt corto) | 76,9 tok/s | Referencia (Loom declara +7 %) | No medido en esta tarjeta |
| Prefill (documento 2k) | 1 729,1 tok/s | Referencia (Loom declara +22 %) | No medido en esta tarjeta |
| Licencia | MIT | MIT (llama.cpp) | MIT (según el paquete) |
| Formato | Paquete Loom (`.loom` + `model.json`) | GGUF | GGUF |
| Disponibilidad | Borrador; requiere compilar `loom-serve` desde un commit concreto | Estable y ampliamente disponible | Disponible en Hugging Face |
| Concurrencia | 1 petición | Configurable (`-np`) | Depende del runtime |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: la tarjeta advierte de que `hrx-loom` 0.3.0 publicado y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y modo de razonamiento sin determinar; no se recomienda asumir su funcionamiento en producción.
- Entrada de imagen no soportada por Loom, aunque el modelo base sí la admite.
- Concurrencia limitada a una petición simultánea en el preset publicado.
- Contexto efectivo limitado a 40 960 tokens por petición, inferior al que puede configurarse en llama.cpp.
- Decodificación especulativa no disponible (sin cabecera MTP en el GGUF ni drafter publicado).
- Orientado a hardware AMD (ROCm, `amdgpu://`); no se documenta soporte en GPUs NVIDIA.
- Idiomas soportados no disponibles en la información del paquete.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; deben evaluarse sobre el modelo base Qwen3.6-35B-A3B.
- Licencia MIT declarada, sin restricciones comerciales conocidas en la información proporcionada.
- Los benchmarks provienen del propio autor, con runners que varían entre sesiones y sin cálculo de roofline; el margen de ruido declarado es de ±3 %.
- El repositorio no contiene los pesos completos (0,1 GB), solo los programas y la tarjeta; el GGUF base debe descargarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3.6-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50585568062): https://github.com/loom-fun/loom-port/actions/runs/50585568062

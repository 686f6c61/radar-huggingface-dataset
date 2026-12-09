# foobarbif/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (drafter) RadixArk/Qwen4-35B-A3B-Dflash2, pensada para decodificación especulativa en llama.cpp junto al modelo principal Qwen/Qwen4-35B-A3B. Lo publica el usuario foobarbif y su interés principal no reside en el modelo en sí, sino en el conjunto de recetas de ajuste verificadas para ejecutar el sistema completo en una única tarjeta Intel Arc Pro B70 de 32 GB bajo Vulkan en Windows, además de un parche que corrige un fallo de conversión en llama.cpp.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 256 expertos y top-8 en el enrutado, según se deduce de las notas del autor. El repositorio incluye dos ficheros del drafter: una versión Q8_0 de 411,2 MiB (recomendada) y una BF16 de 764,4 MiB. El tamaño total del repo es de 1,2 GB y el número de parámetros registrado en safetensors es de 395.158.784, lo que corresponde únicamente al borrador, no al modelo principal.

La relevancia actual del proyecto es práctica: documenta cómo la decodificación especulativa con DFlash-2 (un drafter que genera tokens en una pasada paralela de difusión) puede acelerar la inferencia de un MoE de 35B en hardware consumer de gama alta, con recetas concretas de longitud de borrador, caché KV y top-k del indexador de atención. Los resultados reportados incluyen paridad bit-exacta en modo greedy y ganancias de throughput de hasta un 40 % en algunas cargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B, 256 expertos top-8); este repo contiene el drafter DFlash-2 para decodificacion especulativa |
| Parametros totales | 395.158.784 (solo el drafter, segun safetensors); el modelo principal es de 35B con 3B activos segun la nomenclatura A3B |
| Parametros activos | no disponible de forma explicita (el nombre A3B sugiere ~3B activos en el modelo principal) |
| Longitud de contexto | hasta 262.144 tokens (256K) en una sola Intel Arc Pro B70 de 32 GB con cache KV f16 |
| Tipos de cuantizacion | Q8_0 (411,2 MiB) y BF16 (764,4 MiB) para el drafter; el modelo principal se usa en Q4_K_M en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base y drafter); el parche de conversion de llama.cpp es MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y enrutado top-8, según las notas del autor sobre el comportamiento del verificador al activar expertos adicionales por paso. El componente que contiene este repositorio es DFlash-2, un borrador de decodificación especulativa que, a diferencia de los drafters autoregresivos convencionales, genera todos los tokens candidatos en una única pasada paralela de difusión. Esa característica explica la advertencia del autor de no usar poda por confianza (`--spec-draft-p-min`), ya que descartaría tokens bonus que ya se han calculado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica documentada es la integración de DFlash-2 en llama.cpp mediante `--spec-type draft-dflash2`, junto con un parche que corrige un `TypeError` en `conversion/qwen4exp.py` (cambio de `super().set_vocab()` a `super(type(self), self).set_vocab()`), necesario porque `DFlashModel` delega la carga de vocabulario en `Qwen4ExpTextModel`. El autor también documenta que, al verificar `1 + n` tokens borrador, se activan más expertos distintos por paso, por lo que limitar `n_max` a 3 o 4 mejora el rendimiento frente al valor entrenado de 7.

## Capacidades

- Generación de texto y razonamiento: las pruebas cubren tareas de código, matemáticas, explicación y flujos agénticos con puntuaciones en el rango de 68 a 139 según la configuración.
- Decodificación especulativa: acelera el modelo principal Qwen4-35B-A3B manteniendo paridad bit-exacta en modo greedy con la salida del modelo plano.
- Soporte de agentes y razonamiento multi-paso: la columna "Agentic" de las pruebas mide este tipo de cargas.
- Capacidad de visión: el autor reporta que el modelo principal con `mmproj-BF16` pasa las pruebas de visión en vivo, aunque esta capacidad pertenece al modelo principal, no al drafter.
- Contexto largo: se validan pruebas NIAH (needle in a haystack) de 3 agujas a 10,6K, 42,1K y hasta 243K tokens con 3/3 aciertos.
- Modo de esfuerzo de razonamiento: se menciona `reasoning_effort=low` en las pruebas de calidad.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Aceleración de inferencia en hardware Intel: desplegar Qwen4-35B-A3B en una única Intel Arc Pro B70 de 32 GB con el drafter DFlash-2 Q8_0 y `--spec-draft-n-max 3` o 4 permite pasar de unos 78 tok/s en decodificación plana a más de 110 tok/s en tareas de código, manteniendo la coherencia de la salida.
- Servicio de chat con contexto largo: con caché KV en f16 y `-c 262144`, un solo equipo puede atender conversaciones de hasta 256K tokens, adecuado para asistentes que necesitan arrastrar documentación extensa o historiales largos.
- Procesamiento de documentación técnica: la ventana de 131K a 256K tokens y las pruebas NIAH con 3/3 aciertos a 243K permiten resumir, extraer y responder preguntas sobre manuales o bases de código completas en una sola pasada.
- Generación de código en pipelines locales: con puntuaciones de 105 a 112 en la prueba de código bajo DFlash-2, el sistema es apto para autocompletado y generación de funciones en entornos de desarrollo sin conexión a la nube.
- Razonamiento matemático asistido: la configuración `n=4` alcanza 139,4 en la prueba de matemáticas, útil para tutoría o verificación de cálculos paso a paso.
- Flujos agénticos de múltiples pasos: la columna "Agentic" con valores de 82 a 87 en las configuraciones DFlash-2 respalda su uso en orquestación de tareas con varias llamadas encadenadas.
- Despliegue en Windows con Vulkan: la receta verificada permite montar un servidor `llama-server` local en Windows 10 sin depender de SYCL, que el autor mide 33 veces más lento (2,35 tok/s) en esta carga.

## Benchmarks y rendimiento

Resultados verificados en una sola Intel Arc Pro B70 (32 GB, 456 GB/s), Vulkan nativo en Windows 10, llama.cpp 59b7165, contexto de 131K a 256K, caché KV f16, top_k=256, `-b 4096 -ub 2048`, greedy temp=0, 512 tokens de decodificación:

| Configuracion | Codigo | Matematicas | Explicacion | Agentico | NIAH 10,6K (prefill / decode) | NIAH 42,1K (prefill / decode) |
|---|---:|---:|---:|---:|---|---|
| Baseline plano | 78,6 | 78,5 | 76,7 | 77,5 | 2473 / 72,9 (3/3) | 2096 / 69,2 (3/3) |
| MTP Q4_K_M (n=3, p=0,5) | 77,5 | 79,0 | 65,6 | 73,4 | 2130 / 79,3 (3/3) | 1848 / 76,8 (3/3) |
| DFlash-2 Q8_0 (n=2) | 105,5 | 117,8 | 77,7 | 87,3 | 2369 / 80,1 (3/3) | 2020 / 84,7 (3/3) |
| DFlash-2 Q8_0 (n=3) | 109,7 | 130,5 | 74,2 | 84,7 | 2358 / 85,4 (3/3) | 2017 / 77,9 (3/3) |
| DFlash-2 Q8_0 (n=4) | 112,5 | 139,4 | 68,7 | 82,3 | 2361 / 89,8 (3/3) | 2019 / 78,3 (3/3) |
| DFlash-2 Q8_0 (n=7, 204K ctx) | 99,5 | 138,2 | 57,9 | 70,1 | 2372 / 72,5 (3/3) | 2024 / 68,3 (3/3) |

Prueba NIAH profunda con `n=4`: 243K tokens (contexto de 256K), prefill 802 tok/s y decode 53,1 tok/s con 3/3 aciertos. Con `n=7` y 192K: 1069 tok/s de prefill y 68,4 tok/s de decode con 3/3.

Resultados canónicos de `llama-bench` (una B70, Vulkan, Q4_K_M, `-ngl 99 -fa 1`, 3 repeticiones):

| Prueba | `-b 2048 -ub 512` | `-b 4096 -ub 2048` |
|---|---:|---:|
| pp512 | 2.106,77 ± 10,12 | 1.534,68 ± 17,62 |
| pp2048 | 2.187,22 ± 6,04 | 1.874,19 ± 36,02 |
| pp8192 | 2.117,19 ± 2,83 | 2.298,11 ± 20,60 |
| tg128 (plano) | 82,16 ± 0,35 | 80,09 ± 0,51 |

## Requisitos de hardware

- VRAM estimada: el sistema completo (modelo principal Q4_K_M más drafter Q8_0) cabe en 32 GB con caché KV f16 y contexto de hasta 256K tokens; el drafter por sí solo ocupa 411,2 MiB en Q8_0 y 764,4 MiB en BF16.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (verificada), con Vulkan en Windows o TensorFold Level Zero Xe2 DPAS en Linux/WSL2 según el autor.
- GPU consumer: la configuración está validada en una única tarjeta de 32 GB; no se documentan pruebas en GPUs de 24 GB o menos, por lo que la viabilidad en RTX 4090 u otras consumer no está confirmada.
- Opciones de despliegue: llama.cpp con `llama-server` y `--spec-type draft-dflash2`; SYCL en mainline se descarta por su lentitud (2,35 tok/s) en esta carga.
- Throughput: prefill de 2.361 a 2.473 tok/s a 10,6K tokens y de 2.019 a 2.096 tok/s a 42,1K con caché KV f16; decode plano de ~82 tok/s (tg128) y de 105 a 112 tok/s con DFlash-2 en tareas de código.
- Latencia: no disponible de forma directa; se puede inferir del throughput de decode reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-GGUF (este) | 395M en el drafter; 35B en el principal | hasta 256K | Decodificacion especulativa DFlash-2 para llama.cpp | Apache-2.0 | Hugging Face, 12.080 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Modelo generativo MoE sin drafter | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Drafter DFlash-2 original | Apache-2.0 | Hugging Face |
| foobarbif/Qwen4-35B-A3B-B70-GGUF | no disponible | hasta 512K | Suite GGUF mixta con imatrix para RTX 3090 | no disponible | Hugging Face, publicado el 8 de diciembre de 2026 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo las referencias internas del autor a MTP Q4_K_M y al baseline plano dentro de sus propias pruebas.

## Limitaciones y advertencias

- Este repositorio contiene únicamente el drafter: no es un modelo generativo autónomo y requiere el modelo principal Qwen4-35B-A3B para funcionar.
- La configuración óptima depende del hardware: los valores de `n_max` (2, 3 o 4) y de caché KV f16 están ajustados para una Intel Arc Pro B70; en otras GPUs los resultados pueden diferir.
- No se debe usar `--spec-draft-p-min > 0` con DFlash-2, ya que la poda por confianza descarta tokens ya calculados y ralentiza la decodificación.
- SYCL en mainline es 33 veces más lento en esta carga (2,35 tok/s); el autor recomienda Vulkan en Windows o TensorFold Level Zero Xe2 DPAS en Linux/WSL2.
- El rendimiento en contexto muy largo degrada el decode: a 256K tokens baja a 53,1 tok/s (con `n=4`), frente a 89,8 tok/s a 10,6K.
- El autor reporta una caída de calidad en explicación y agentico al aumentar `n` (por ejemplo, explicación de 77,7 con `n=2` a 68,7 con `n=4`), por lo que la elección de `n` implica un compromiso entre velocidad y calidad.
- No hay información sobre sesgos, riesgo de alucinación específico ni idiomas soportados más allá de lo que se deduce del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter original RadixArk por separado.
- El número de parámetros en safetensors (395.158.784) corresponde al drafter, no al modelo principal; no debe interpretarse como el tamaño del sistema completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF del modelo principal: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Release complementaria del autor: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
- Parche de conversión incluido en el repo: `patches/llama.cpp-qwen4-dflash2-convert-fix.patch`

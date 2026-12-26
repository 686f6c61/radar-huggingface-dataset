# bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ es un paquete de "drafter" (modelo borrador) cuantizado en formato FITQ 1.0 para decodificacion especulativa sobre el modelo meta-models/Muse-Glimmer-1.5-30B-assistant, publicado por el usuario bobmaster en Hugging Face. El paquete contiene 1.542.506.624 bytes (~1.5 GB) en el archivo `drafter.fitq` y esta pensado para emparejarse con el checkpoint objetivo cuantizado Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB (3.79991 bits por peso), que pesa 12,0805 GiB en GPU principal.

La relevancia del paquete es de infraestructura: permite servir simultaneamente el decodificador de 30B reducido a ~12,1 GiB y el borrador DFlash-2 de 5 capas a 1,2438 GiB dentro de una GPU de 16 GiB de VRAM (verificado en AMD Radeon RX 9070 XT, RDNA 4), con contexto KV escalonado de hasta 1M tokens (`q8@256K`, `q4@512K`, `q4-tiered@1M`). El autor reporta que los artefactos 4-bit oficiales (GGUF Q4_K, NVFP4, INT4) apuntan en cambio a GPUs de 24/32 GB.

Al tratarse de un paquete de borrador y no de un modelo base, su utilidad depende de la geometria del modelo objetivo: usa proyecciones `t4` con dos codebooks BF16 de selector y consume las entradas de las capas 1, 13, 25, 37 y 49 del decodificador (numeradas desde cero), con un tamano de bloque de 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador tipo DFlash-2 de 5 capas para decodificacion especulativa, con proyecciones lineales `t4`, bitmasks `signs` y dos codebooks BF16 de `CandidateSelector`; modelo objetivo basado en Qwen3 (`qwen3` en tags), con ViT-G/14 para vision |
| Parametros totales | No disponible (el modelo objetivo es de 30B; el borrador contiene 128 registros de tensor: 47 proyecciones lineales `t4`, 34 tensores `exact` BF16 y 47 bitmasks `signs`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Modelo objetivo: hasta 1M tokens con KV escalonado en 16 GiB (`q8@256K`, `q4@512K`, `q4-tiered@1M`); evaluacion realizada a 4K y 16K |
| Tipos de cuantizacion | FITQ 1.0 (contenedor `.fitq` v1), con precisiones por tensor `t3`, `t3p5`, `t4`, `t5`, `t6`, `exact` BF16 y `signs`; modelo objetivo a 3.79991 bpw |
| Idiomas soportados | No disponibles en la metadata; el set de calibracion incluye 84 prompts multilingues |
| Licencia | Apache 2.0 (los pesos son modificados de los originales de Meta; se citan LICENSE, USAGE_POLICY.md, NOTICE, TEXT_NOTICE.md y LICENSE-CC-BY-4.0) |
| Formato de pesos | `.fitq` (archivo `drafter.fitq`, 1.542.506.624 bytes); sin safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El paquete es un borrador DFlash-2 generico para el modelo Muse-Glimmer-1.5-30B-assistant. Su arquitectura de codigo consta de 128 registros de tensor: 47 proyecciones lineales en formato `t4`, 34 tensores en `exact` BF16 (normas, kernels base de convolucion causal dinamica y codebooks de seleccion) y 47 bitmasks `signs`. El borrador consume las entradas de las capas 1, 13, 25, 37 y 49 del decodificador (numeradas desde cero) y opera con un tamano de bloque de 16. Los pesos del borrador ocupan 1,2438 GiB en GPU, mientras que ambos codebooks BF16 `CandidateSelector` de forma `[202048, 256]` permanecen `mmap` en host con 0 B de VRAM.

La cuantizacion del modelo objetivo emparejado se hizo con FITQ 1.0.5 (commit 231bc88), calidad maxima, con calibracion en BF16 sobre 600 prompts a temperatura 1.0, top-p 0.95 y top-k 64, con la plantilla de chat oficial y esfuerzo bajo y medio. El conjunto de calibracion incluyo 120 prompts agenticos, 96 de codigo, 90 de chat, 84 multilingues, 78 de STEM, 72 de contexto largo y 60 estructurados; de 627 intentos se aceptaron 600, empaquetados en 408 filas de documento unico de hasta 2048 tokens. Se usaron estadisticas de entrada y salida para las 416 matrices del decodificador, con estadisticas de salida almacenadas sin perdida en segmentos de recomputacion de seis capas, ruta FP32 para logits y redondeo bilateral para V. La distribucion final seleccionada por el planificador fue de 3.79991 bpw (28 matrices `t3`, 57 `t3p5`, 173 `t4`, 137 `t5`, 13 `t6`).

## Capacidades

- Decodificacion especulativa en bloque (tamano de bloque 16) sobre el decodificador de 30B emparejado: el borrador propone candidatos que el modelo objetivo verifica.
- Seleccion de candidatos mediante `CandidateSelector` con dos codebooks BF16, comparados bit a bit con los tensores BF16 originales.
- Servicio conjunto de los dos modelos (objetivo + borrador) en 16 GiB de VRAM, con pesos de `embed_tokens`, codebooks y vision ViT-G/14 en host vía `mmap`.
- Vision multimodal sin VRAM permanente: los pesos `ViT-G/14` `int8row` van embebidos en `model.fitq` y se transmiten capa por capa con doble buffer.
- Cobertura de dominios declarada en la calibracion: agentico, codigo, chat, multilingue, STEM, contexto largo y salida estructurada.
- Soporte de contexto largo escalonado: `q8@256K`, `q4@512K` y `q4-tiered@1M`.
- Verificacion de integridad: el paquete paso las comprobaciones de fichero FITQ y las de `reader2` independiente, con hashes en `reader2.json`.
- Emparejamiento verificable: requiere coincidencia de `muse_glimmer` y del SHA-256 de configuracion `31b40c168a3f00c9ad4c4c480733b3329a11223fdd50b95d286350b3098cb30e`.
- Tool calling, agentes y modo pensamiento: no disponible (no documentado en la model card de este paquete; las etiquetas `think` del objetivo no se detallan).

## Casos de uso

- Servicio de un modelo de 30B en GPU de 16 GiB: el emparejamiento con el objetivo a 3.80 bpw (12,08 GiB) y el borrador (1,24 GiB) entra en una RX 9070 XT de 16 GiB, donde los GGUF Q4_K, NVFP4 e INT4 oficiales (17,4 a 19,3 GB) requieren 24/32 GB.
- Aceleracion de la generacion en inferencia local con decodificacion especulativa DFlash-2: el borrador de 5 capas consume las salidas de 5 capas concretas del decodificador y propone bloques de 16 tokens, reduciendo el coste por token cuando la aceptacion es alta.
- Contexto largo en estacion de trabajo: conversaciones o documentos de 256K a 1M tokens con KV escalonado (`q8` a 256K, `q4` a 512K y `q4-tiered` a 1M) dentro de 16 GiB.
- Flujos agenticos y de generacion de codigo: el informe de evaluacion cubre dominios agentico y de codigo con caida de KL minima respecto a BF16 (KL directa 0,0139 en agentico y 0,0347 en codigo), lo que respalda su uso en pipelines de asistencia a programacion.
- Despliegue multimodal ligero en VRAM: usar la vision ViT-G/14 embebida en `model.fitq` con transmision por capas y doble buffer, sin reservar VRAM permanente para el codificador visual.
- Validacion de cuantizacion en produccion: el paquete incluye `golden_oracle/` con activaciones BF16 de referencia y cabecera FP32, util para comparar la salida cuantizada frente a la original antes de desplegar.
- Investigacion sobre compresion extrema: reproducir el reparto de precisiones por capa (173 matrices en `t4`, 137 en `t5`, 13 en `t6`) y estudiar su efecto en KL por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Si hay evaluaciones de fidelidad de cuantizacion (FITQ frente a BF16) sobre 340 filas cortas y 80 largas, con ruta de activacion `a8` y longitudes reales de paso de 4096 y 14595 tokens, que cubren 1.073.440 tokens puntuados en 21 subdominios:

| Dominio | KL directa | KL inversa | Top-1 | Top-5 | PPL BF16 | PPL FITQ |
|---|---|---|---|---|---|---|
| agentic | 0,01386316 | 0,01405359 | 97,321 % | 99,875 % | 2,09663 | 2,10094 |
| chat | 0,06934382 | 0,06783218 | 93,875 % | 99,203 % | 4,23189 | 4,23488 |
| code | 0,03471084 | 0,03713430 | 97,667 % | 99,760 % | 1,54829 | 1,54747 |
| long_context | 0,01330135 | 0,01404870 | 96,715 % | 99,928 % | 3,41481 | 3,44263 |
| multilingual | 0,08204517 | 0,08058443 | 93,447 % | 99,159 % | 5,09770 | 5,10694 |
| stem | 0,002765532 | 0,002787292 | 98,247 % | 99,996 % | 1,91397 | 1,91822 |
| structured | 0,01394034 | 0,01432835 | 97,660 % | 99,937 % | 2,05130 | 2,06867 |
| Overall | 0,02338447 | 0,02373913 | 96,456 % | 99,803 % | 3,14606 | 3,16459 |

El ruido de referencia del profesor BF16 medido sobre 16 filas fue de 8,798669e-05 de KL directa. Se indica ademas que estas metricas no miden la tasa de aceptacion especulativa.

## Requisitos de hardware

- VRAM para el borrador: 1,2438 GiB en GPU; ambos codebooks `CandidateSelector` BF16 de forma `[202048, 256]` quedan en host vía `mmap` (0 B de VRAM).
- VRAM del modelo objetivo emparejado: 12,0805 GiB de pesos principales; cache KV, activaciones y sobrecarga del asignador requieren espacio adicional.
- Configuracion conjunta verificada: 16 GiB de VRAM en AMD Radeon RX 9070 XT (RDNA 4, `gfx1201`, ROCm 10.2), suficiente para 30B cuantizado mas borrador con contexto escalonado hasta 1M.
- GPU recomendadas: no se documentan modelos equivalentes de NVIDIA; los artefactos 4-bit oficiales de Meta (`GGUF Q4_K` 17,4 + 1,9 = 19,3 GB; `NVFP4` 17,4 + 1,9 = 19,3 GB; `INT4` 16,0 + 1,8 = 17,8 GB) apuntan a GPUs consumer de 24/32 GB.
- Motor de despliegue: `hibobmaster/glimmer-hip` (C++20/HIP nativo, sin Python ni PyTorch en ejecucion). vLLM, llama.cpp, Ollama o TGI no se mencionan para el formato `.fitq`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-FITQ (este paquete) | 30B (objetivo) + borrador de 5 capas; 12,08 GiB + 1,24 GiB | hasta 1M escalonado | Equivalencia FITQ vs BF16: Top-1 96,456 %, Top-5 99,803 %, KL directa 0,0234 | Apache 2.0 (derivado de Meta, con USAGE_POLICY) | Hugging Face, 99 descargas, 0 likes |
| Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB | 30B cuantizado a 3.80 bpw | no disponible | Objetivo emparejado a este borrador | Apache 2.0 | Repositorio companion en Hugging Face |
| GGUF Q4_K oficial | 30B | no disponible | no disponible | no disponible | 17,4 + 1,9 = 19,3 GB, GPU de 24/32 GB |
| NVFP4 / INT4 oficiales | 30B | no disponible | no disponible | no disponible | 19,3 GB / 17,8 GB, GPU de 24/32 GB |

## Limitaciones y advertencias

- El paquete es solo un borrador: no contiene el decodificador de 30B; hay que descargar por separado el objetivo `Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB`.
- El emparejamiento exige coincidencia exacta de `muse_glimmer` y del SHA-256 de configuracion `31b40c168a3f00c9ad4c4c480733b3329a11223fdd50b95d286350b3098cb30e`; una configuracion distinta invalida el borrador.
- Formato propietario `.fitq` v1 frente a la version `v1.0.5` de `Morrowmake/fitq`: la compatibilidad con motores estandar (llama.cpp, vLLM, Ollama) no esta documentada.
- Las metricas publicadas son de fidelidad de cuantizacion (KL y coincidencia Top-1/Top-5), no de aceptacion especulativa ni de calidad final de tarea; no hay resultados de benchmarks como MMLU, HumanEval o GSM8K.
- La degradacion es mayor en multilingue y chat: KL directa de 0,0820 y 0,0693, con Top-1 del 93,45 % y 93,88 %, frente a 0,0028 en STEM.
- Los pesos derivan de los originales de Meta con condiciones adicionales en `USAGE_POLICY.md`, `NOTICE`, `TEXT_NOTICE.md` y `LICENSE-CC-BY-4.0`, por lo que la licencia Apache 2.0 no elimina obligaciones de los artefactos originales.
- Los idiomas soportados no estan declarados en la metadata; el borrador se valido con 84 prompts multilingues dentro de un total de 600, sin lista de idiomas.
- Los requisitos de memoria no incluyen cache KV, activaciones ni sobrecarga del asignador; el margen dentro de 16 GiB depende del nivel de contexto elegido.
- El modelo se verifico en AMD RDNA 4 con ROCm 10.2; el rendimiento en NVIDIA no esta documentado.
- Cualquier limitacion del modelo base de 30B (sesgos y alucinacion) aplica igualmente a este paquete, aunque no se detalla en la model card.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ
- Checkpoint objetivo emparejado: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia: https://github.com/hibobmaster/glimmer-hip
- Formato FITQ v1.0.5: https://github.com/Morrowmake/fitq/tree/v1.0.5

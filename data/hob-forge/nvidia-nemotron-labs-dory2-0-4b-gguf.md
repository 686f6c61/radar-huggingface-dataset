# Hob-forge/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.116.202.816 parámetros (~4B) desarrollado por NVIDIA Labs dentro de la familia Nemotron, con arquitectura híbrida de tipo looped-LLM que combina capas Gated DeltaProduct (una variante de SSM con estado recurrente) y capas de atención clásica. Su rasgo distintivo es la recurrencia latente elástica: el mismo bloque recurrente de 24 capas se aplica entre 1 y 4 veces por token (parámetro `K`), lo que permite escalar la profundidad de razonamiento en inferencia sin aumentar el número de pesos. El contexto nativo es de 256K tokens.

Esta ficha corresponde a la variante cuantizada en GGUF publicada por el usuario Hob-forge (no es el repositorio oficial de NVIDIA, sino una cuantización derivada de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`). El interés técnico de esta publicación concreta está en su esquema de "precisión protegida": como la recurrencia pasa las activaciones por el mismo bloque hasta 4 veces por token, el ruido de cuantización en las proyecciones del espacio de estados (`ssm_*`) se acumula entre bucles. El autor mantiene 70 tensores sensibles en F16, la atención y los embeddings en Q8_0 y 306 tensores de normas, sesgos y vectores de estado en F32, logrando una divergencia KL media de 0,00074 frente al BF16 original en la variante Q8_0.

Es relevante ahora porque permite ejecutar un modelo con contexto de 131K–256K y razonamiento multi-bucle en una única GPU de consumo de 12 GB (verificado en una RTX 5070), algo inusual en modelos de esta ventana de contexto, aunque requiere compilar `llama.cpp` desde una rama con soporte para `dory2` (PR #32766).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida looped-LLM: Gated DeltaProduct (SSM) + atención, con Elastic Latent Recurrence (bloque recurrente de 24 capas, K = 1..4 bucles por token) |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No aplica (no es MoE); el cómputo efectivo escala con K bucles por token |
| Longitud de contexto | 256K nativo; configuraciones verificadas a 131K y 32K |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (esquema F16prot: 70 tensores en F16, atención y embeddings en Q8_0, 306 tensores en F32) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (librería llama.cpp); el modelo base de NVIDIA se distribuye también en BF16 GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 24 capas en el que conviven capas de atención y capas Gated DeltaProduct (GDP), un mecanismo de espacio de estados con estado recurrente rectangular de dimensiones `S_k=64` y `S_v=32`. Sobre ese bloque se aplica una recurrencia latente elástica: las activaciones atraviesan el bloque entre 1 y 4 veces por token (`dory2.num_loops`), de modo que el coste de cómputo y la profundidad efectiva de razonamiento se controlan en tiempo de inferencia. El modo de caché KV recurrente (`per_loop` o `last_loop`) determina cuánta memoria adicional consume cada bucle repetido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO. La model card de esta cuantización no documenta detalles de entrenamiento; solo describe el proceso de cuantización, que se realizó directamente desde el BF16 GGUF oficial de NVIDIA con `llama-quantize` y sin entrenamiento adicional, fijando por tipo de tensor los niveles de precisión. La divergencia KL se midió frente a la referencia BF16 en 4 fragmentos de calibración, con 3 sondas de vivacidad y razonamiento superadas en cada cuantización.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento activable (etiquetas think) mediante `--reasoning on` o `enable_thinking`.
- Razonamiento aritmético: probado en vivo con la operación `3602` (resultado correcto).
- Generación de código ejecutable: probado con un problema de intervalos (`merge_intervals`) en Python.
- Tool calling / function calling: probado en vivo con una llamada `get_weather` correcta.
- Recuperación en contexto largo: prueba de 3 agujas (3-needle recall) superada con el modo de pensamiento desactivado.
- Control de profundidad de razonamiento en inferencia mediante el número de bucles K (1 a 4).
- Modo directo rápido sin pensamiento para extracción, tool calls y respuestas de baja latencia (`enable_thinking: false`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento en GPU de consumo: con K=2 y 131K de contexto cabe en 12 GB de VRAM (~9,1 GiB medidos), permitiendo razonamiento multi-bucle en equipos de escritorio.
- Procesamiento de documentos largos y recuperación de información: la ventana de 256K nativa y la prueba de 3 agujas a 131K lo hacen adecuado para resúmenes y preguntas sobre contratos, informes o bases de código extensas.
- Agentes con llamadas a herramientas: el tool calling verificado y el modo directo (`enable_thinking: false`) permiten integrarlo en bucles de agente con baja latencia.
- Generación de código en pipelines locales: genera Python ejecutable; puede usarse como asistente integrado en editores o scripts de análisis sin salida a la nube.
- Extracción estructurada de datos: el modo sin pensamiento está pensado explícitamente para extracción rápida, reduciendo tokens generados en tareas de parseo.
- Turismo o tareas de razonamiento matemático acotado: la aritmética verificada lo hace utilizable para cálculos intermedios en flujos automatizados.
- Despliegue en portátiles: con Q5_K_M (4,07 GiB) y contexto de 32K puede ejecutarse en GPUs de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí constan mediciones propias de la cuantización y pruebas en vivo:

| Metrica | Q8_0 | Q6_K | Q5_K_M |
|---|---:|---:|---:|
| Tamaño | 4,65 GiB (4,99 GB) | 4,22 GiB (4,53 GB) | 4,07 GiB (4,36 GB) |
| KL media vs BF16 | 0,00074 | 0,00334 | 0,00645 |
| KL máxima vs BF16 | 0,06270 | 0,15414 | 0,10546 |
| Desglose de 774 tensores | 398 Q8_0 · 70 F16 · 306 F32 | 281 Q6_K · 117 Q8_0 · 70 F16 · 306 F32 | 264 Q5_K · 17 Q6_K · 117 Q8_0 · 70 F16 · 306 F32 |

Pruebas en vivo con Q8_0 en una RTX 5070 de 12 GB, contexto 131K, `-fa on`, KV q8_0:

| Configuracion | VRAM a 131K | Aritmetica (3602) | Tool call (get_weather) | Python (merge_intervals) | 3-needle (sin thinking) |
|---|---:|---|---|---|---|
| K=1 (`per_loop`) | 8.147–8.273 MiB | PASS, 97,9 tok/s | PASS, 98,2 tok/s | PASS, 97,7 tok/s | — |
| K=2 (`per_loop`) | 9.038–9.141 MiB | PASS, 69,3 tok/s | PASS | — | — |
| K=4 (`last_loop`) | ~8,32 GiB segun la model card | — | — | — | — |

## Requisitos de hardware

- VRAM estimada: Q8_0 a 131K con K=2 y KV `per_loop`: 9.038–9.141 MiB; K=1: 8.147–8.273 MiB. Con K=4 y KV `last_loop` el total baja a ~8,32 GiB (frente a ~10,64 GiB con `per_loop`), manteniendo la profundidad de 4 bucles.
- GPU verificado: una sola RTX 5070 de 12 GB con `-ngl 99`. Cabe en GPUs de consumo de 12 GB; para 8 GB se recomienda Q5_K_M y contexto de 32K.
- Soporte de Apple Silicon vía Metal (compilación por defecto en macOS) y CUDA en Linux/WSL2.
- Despliegue: `llama-server` de `llama.cpp` compilado desde la rama `nemotron-academia` (PR #32766) mientras no se integre en `master`. Alternativas como vLLM, TGI u Ollama: no disponibles en la información proporcionada.
- Throughput medido (Q8_0, K=1, 131K): ~98 tok/s; con K=2: ~69 tok/s.
- Nota de implementación: el estado GDP es rectangular (`S_k=64`, `S_v=32`); en backports antiguos hay que compilar `gated_delta_net.cu` con plantillas para `int S_k` e `int S_v`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (híbridos SSM+atención de ~4B con contexto largo), por lo que no se ofrece tabla comparativa con cifras que no estén verificadas.

## Limitaciones y advertencias

- Repositorio no oficial: es una cuantización de terceros (Hob-forge) del GGUF de NVIDIA; conviene verificar los SHA-256 con `SHA256SUMS.txt` tras la descarga.
- Requiere `llama.cpp` con soporte para `dory2` (PR #32766, rama `nemotron-academia`), que no está en `master` upstream según la model card.
- La recurrencia multiplica el ruido de cuantización: usar cuantizaciones más agresivas que las publicadas aquí puede degradar el razonamiento de forma notable; los KL medidos solo cubren 4 fragmentos de calibración.
- Riesgo de alucinación: no hay datos de evaluación estándar; los usos críticos requieren pruebas propias.
- Idiomas soportados no documentados; no se puede asumir calidad multilingüe.
- Modo de pensamiento: con temperatura 0,0 y thinking activado puede "sobrepensar" en prompts de código según la propia model card; se recomienda temperatura 1,0, top_p 0,95 y `max_tokens >= 2048`.
- Restricciones de licencia: aparentemente OpenMDW-1.1, pero debe consultarse el archivo `LICENSE` para condiciones de uso comercial antes de producción.
- Sin descargas ni likes significativos (1352 descargas, 0 likes) ni validación comunitaria; la fiabilidad en producción no está contrastada.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Hob-forge/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (GGUF oficial de NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- PR de soporte `dory2` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de compilación: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- Licencia en el repositorio: archivo `LICENSE` (OpenMDW-1.1)

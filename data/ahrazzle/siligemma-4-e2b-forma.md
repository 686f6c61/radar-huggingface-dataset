# ahrazzle/SiliGemma-4-E2B-FormA

## Resumen

SiliGemma-4-E2B-FormA es una versión comprimida y ligeramente adaptada de `google/gemma-4-E2B-it`, un modelo de instrucciones de la familia Gemma 4. Lo desarrolla Moissanite Labs / Foundation-0 (publicado bajo el usuario `ahrazzle` de Hugging Face) y se distribuye en un contenedor sin pérdida propio llamado `siliquant-hf-v1`, con cuantización de celosía `A_16 Block-H4` y adaptación mediante estrategias de evolución sin retropropagación.

El objetivo es ejecutar el modelo en una única GPU de consumo de 8 GiB manteniendo la tabla de embeddings por capa (PLE) en memoria de CPU, de modo que no consume VRAM. Se han eliminado las torres de visión y audio, por lo que el modelo es solo de texto. El autor reporta un pico de 5.498 MiB reservados en una RTX 3080 Laptop y una mejora de WikiText-2 NLL de 5,116801 a 4,945025 respecto a la base congelada.

Es relevante para desarrolladores que quieran desplegar un modelo de la familia Gemma 4 con requisitos de memoria reducidos y licencia Apache 2.0 heredada, aceptando un conjunto de requisitos de carga específicos (prefijo BOS obligatorio, cargador propio, `transformers >= 5.0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4; detalles internos no disponibles) |
| Parametros totales | 3.914.129.083 (metadatos del Hub); 1.876.819.968 pesos cuantizados en 276 lineales activos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `A_16 Block-H4` (Extended Hamming `[16, 11, 4]`, `g=128`, `k_bits=4`), 5,1296 bpw en lineales cuantizados; embeddings PLE en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada de `google/gemma-4-E2B-it`) |
| Formato de pesos | safetensors dentro del contenedor `siliquant-hf-v1`; carga vía `transformers` `from_pretrained` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` en su variante solo texto. Sobre esa base se aplican varias transformaciones: cuantización de los 276 lineales 2D activos con una celosía `A_16 Block-H4` basada en Extended Hamming (11 bits sistemáticos que reconstruyen 5 bits de paridad, `g=128`, `k_bits=4`, con desbordamiento disperso en CSR), poda de 60 tensores KV estructuralmente muertos (20 × `k_proj`, `v_proj`, `k_norm` en `L15..L34`, 18.880.512 parámetros), y un hub KV compartido en el que 20 capas superiores reutilizan los tensores de cinco capas centrales (`L10..L14`).

La adaptación se realiza con estrategias de evolución sin retropropagación (`zero-backprop-es`, semilla 1753, configuración `H1_L10_27_Anchor`). El autor señala que las variantes más agresivas fueron falsadas en sus propias pruebas de aceptación y por eso se publica la variante conservadora. Otras optimizaciones: hoisting de prefijo en las 10 primeras capas congeladas (`L0..L9`, 28,57 % de las capas) con aceleración de 1,265x–1,266x y error máximo de logits de 0,0, y embeddings por capa (`embed_tokens_per_layer`, 262.144 × 8.960 en BF16, 4,375 GiB) fijados en RAM de CPU con streaming de 17.920 B por token a la GPU.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y matemáticas básicas: el autor reporta resultados en Countdown y GSM8K fuera de distribución.
- Capacidad de seguir instrucciones heredada de la variante `-it` del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Sin visión ni audio: las torres correspondientes se han omitido.
- Requiere prefijo BOS (`bos_token_id = 2`) obligatorio; sin él, el NLL de WikiText-2 empeora de 4,648381 a 11,101388.

## Casos de uso

- Inferencia en GPU de consumo de 8 GiB: el modelo cabe en una RTX 3080 Laptop con 5.498 MiB reservados, manteniendo los embeddings PLE en RAM, lo que permite desplegar un modelo de la familia Gemma 4 en portátiles o equipos de gama media.
- Generación de texto en inglés para asistentes conversacionales: el modelo conserva la naturaleza instruccional de `gemma-4-E2B-it` y puede usarse en diálogos multi-turno, siempre que se anteponga el token BOS en cada secuencia.
- Evaluación de cuantización extrema: útil como referencia para investigadores que estudian cuantización de celosía, Extended Hamming y compresión de lineales en LLM, dado que el repositorio incluye métricas de NLL y pruebas de aceptación.
- Prototipado con `transformers`: se carga con `from_pretrained` estándar mediante el contenedor `siliquant-hf-v1`, lo que facilita integrarlo en pipelines de Python existentes con `torch >= 2.3` y `transformers >= 5.0`.
- Servicios de bajo presupuesto de memoria: al no consumir VRAM los embeddings PLE, libera espacio para lotes mayores o para el contexto en GPU en entornos con memoria limitada.
- Razonamiento aritmético ligero: los resultados en Countdown (11,72 % Pass@1) y GSM8K (43,75 % Pass@1) permiten usarlo en tareas de cálculo simple o como componente de pipelines de evaluación.

## Benchmarks y rendimiento

| Benchmark | SiliGemma-4-E2B-FormA | Base congelada `A_16` |
|---|---|---|
| WikiText-2 NLL | 4,945025 | 5,116801 |
| Countdown NLL | 1,240732 | 1,397878 |
| Countdown Pass@1 | 11,72 % | 10,94 % |
| GSM8K (out-of-distribution) NLL | 1,681543 | no disponible |
| GSM8K (out-of-distribution) Pass@1 | 43,75 % | no disponible |
| WikiText-2 NLL con BOS (sin BOS) | 4,648381 (11,101388) | no disponible |
| Countdown NLL con BOS (sin BOS) | 1,325589 (2,376752) | no disponible |

## Requisitos de hardware

- VRAM estimada: 5.498 MiB reservados en una RTX 3080 Laptop durante la inferencia, con los embeddings PLE (4,375 GiB) en RAM de CPU y 0 B de VRAM para ellos.
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM; el autor ha validado en RTX 3080 Laptop. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de 8 GiB o más.
- Opciones de despliegue: `transformers` `from_pretrained` (Form A, pila estándar); existe una variante hermana `Form B` con kernels nativos `sm_86` para GPU bare-metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor reporta una aceleración de 1,265x–1,266x en el sufijo gracias al hoisting de prefijo en `L0..L9`.
- Requisitos de software: `torch >= 2.3` y `transformers >= 5.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SiliGemma-4-E2B-FormA | 3.914.129.083 (1.876.819.968 cuantizados) | no disponible | apache-2.0 | Solo texto, PLE en CPU, 5.498 MiB VRAM |
| google/gemma-4-E2B-it | no disponible | no disponible | apache-2.0 | Modelo base original, sin cuantizar |
| ahrazzle/SiliGemma-4-E2B-FormB-Native | no disponible | no disponible | apache-2.0 | Variante hermana con kernels nativos `sm_86` |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en` como idioma soportado.
- Solo texto: las torres de visión y audio están omitidas; no admite entradas de imagen ni audio.
- Requisito crítico de BOS: si no se antepone el token BOS (`bos_token_id = 2`), el modelo pierde contexto de forma severa (NLL de WikiText-2 pasa de 4,648381 a 11,101388).
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; el modelo hereda los sesgos y riesgos de su base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: Apache 2.0 heredada de `google/gemma-4-E2B-it`; conviene revisar el enlace de licencia del modelo base por si existen condiciones adicionales.
- Variantes más agresivas de cuantización fueron falsadas en sus propias pruebas de aceptación, por lo que la variante publicada es la conservadora.
- Dependencia de versiones recientes: requiere `transformers >= 5.0` y `torch >= 2.3`, lo que puede limitar su integración en entornos con versiones antiguas.
- Formato propietario: el contenedor `siliquant-hf-v1` exige el cargador incluido; no es un safetensors estándar directamente consumible por otras herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormA
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia del modelo base: https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Variante hermana Form B: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormB-Native
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siligemma

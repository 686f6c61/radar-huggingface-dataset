# ckorhonen/inkling-2-mini-dflash2-v6

## Resumen

Inkling-2-Mini DFlash2 v6 es un modelo borrador (*drafter*) de decodificación especulativa, desarrollado por el usuario `ckorhonen`, diseñado para acelerar la inferencia del modelo objetivo `Inkling-2-Mini`. Se trata de una red de 5 capas en BF16 con aproximadamente 495 millones de parámetros, entrenada con la receta `DFlash2DraftModel` para proponer bloques de tokens que después se verifican de forma exacta contra los pesos del modelo objetivo. En otras palabras, no es un modelo generativo autónomo, sino un componente de servicio que no altera la calidad ni la distribución de salida del modelo verificador.

El modelo destaca por su carácter estrictamente sin pérdida: cada token propuesto se contrasta literalmente con el objetivo (`exact_greedy_parity=True`, sin primeras discrepancias en las suites de código, JSON, matemáticas y prosa), de modo que solo puede mejorar el rendimiento en tokens por segundo sin modificar el NLL ni los resultados. Su arquitectura speculativa está optimizada para pilas de servicio NVFP4 y se ha evaluado tanto en BF16 como en cuantización simulada.

El interés actual radica en que reduce el coste de decodificación de modelos grandes en entornos como NVIDIA DGX Spark / GB10, utilizando un borrador pequeño de 495 M de parámetros que permite proponer bloques de tamaño 8 con capa objetivo `[5, 23, 41, 48]`. El repositorio ocupa 1,0 GB y contiene 81 tensores en safetensors, con pesos listos para reutilización en motores de inferencia compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` de 5 capas (transformer de borrador para decodificación especulativa), modelado sobre los pesos del objetivo `Inkling-2-Mini` (familia `qwen3`) |
| Parámetros totales | 494.983.424 (metadatos del Hub); 81 tensores en BF16 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó secuencias de contexto largo de ≥1.800 tokens |
| Tipos de cuantización | BF16 nativo; entrenado además con destilación con conciencia de cuantización NVFP4 + FP8 + activaciones FP16; evaluado en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (989.975.648 bytes, 81 tensores, BF16) + `config.json` |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de 5 capas que implementa la receta `DFlash2DraftModel`. Los parámetros clave de su configuración son `block_size=8`, `target_layer_ids=[5, 23, 41, 48]`, `softcap=30.0`, corrección posterior (*after_correction*), `valid_vocab_size=200058` y RoPE global de 1e6 en las capas `[1, 3]`. El modelo se inicializó a partir de `diffbot-t5a` y se ajustó como proponente de tokens con verificación exacta frente a los pesos objetivo de `Inkling-2-Mini`.

El entrenamiento combinó tres etapas. La primera aplicó destilación adaptativa con pérdida híbrida `LK` (`eta=3.0`), un selector de candidatos corregido con KL restringido al top-16 (en lugar de forzar CE fuera del top-16) y muestreo programado del predecesor. La segunda reforzó `LK` con anclaje de errores sobre el mejor punto de control tras divergencias de KL inversa en el vocabulario completo de 200K. La tercera realizó un pulido corto de destilación con cuantización simulada NVFP4 + FP8 + FP16 en activaciones. La receta final es una sopa de pesos: `0.40 * v6_s1_ema_final + 0.40 * v6_s2_opd_ema_final + 0.20 * v52_soup`, con `candidate_selector.predecessor_codebook *= 0.75` integrado en los pesos.

El conjunto de datos de destilación se compuso de 5.783 secuencias exactas de tapetas del objetivo en BF16 (800 trazas on-policy greedy equilibradas de `Inkling-2-Mini` y 1.514 secuencias largas de ≥1.800 tokens), extraídas de 21.096 pasajes públicos de 64 fuentes, entre ellas FineWeb-Edu, UltraChat 200K, SmolTalk, OpenHermes 2.5, Tulu 3, WildChat, Wikipedia, Magpie, OpenCoder y datasets de código, SQL y matemáticas. Se aplicó una lista de bloqueo de benchmarks y evaluaciones (sin solapamiento de fuentes ni de hashes) y un limpiador de secretos y PII antes de la captura.

## Capacidades

- Propuesta de bloques de 8 tokens para decodificación especulativa sobre `Inkling-2-Mini`.
- Verificación exacta frente al modelo objetivo, con paridad greedy y sin primeras discrepancias en las suites de código, JSON, matemáticas y prosa.
- No altera la salida del modelo objetivo ni su calidad (no modifica NLL ni distribución).
- Compatible con flujos de servicio en GPU GB10 / DGX Spark y pilas NVFP4.
- No es un modelo de chat o generación autónoma: no se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.
- No se documenta soporte multilingüe ni idiomas concretos.
- Sin pérdida de exactitud tras cuantización BF16 → NVFP4 (`v6` presenta una mejora de +0,0012 en vez de la caída observada en los borradores previos).

## Casos de uso

- Servicio de alta velocidad para `Inkling-2-Mini`: desplegar el modelo como borrador en un motor especulativo (por ejemplo, vLLM o llama.cpp con soporte de *speculative decoding*) para incrementar los tokens por segundo en el modelo objetivo sin degradar sus respuestas.
- Despliegue en NVIDIA DGX Spark / GB10: utilizar la pila evaluada (`inkling-gb10`) para servir el objetivo con latencia reducida en un dispositivo de consumidor o de borde con memoria compartida.
- Inferencia en la nube con cuantización NVFP4: integrar el borrador en una pila de servicio NVFP4 y FP8, donde la exactitud se mantiene con `alpha=2.9126` y una caída nula tras cuantización.
- Verificación de regeneración determinista: en aplicaciones que requieren reproducibilidad bit a bit (código generado, JSON de configuración), el borrador garantiza paridad greedy sin alterar resultados.
- Evaluación de motores de decodificación especulativa: usar este modelo como referencia para probar la infraestructura de *drafting* y comparar la tasa de aceptación `alpha`.
- Prototipado de bajo coste: los 495 M de parámetros y el formato BF16 de 1 GB permiten cargar y validar experimentos de decodificación especulativa en GPU consumer con suficiente memoria.
- Complemento de investigación sobre destilación on-policy: reutilizar el conjunto de tapetas y la receta LK para entrenar borradores especializados en dominios concretos (SQL, código, matemáticas).

## Benchmarks y rendimiento

Evaluación retenida con pila de servicio NVFP4 simulada (1.568 bloques):

| Borrador | `alpha` global (NVFP4) | `val_test` intacto (813) | `prose` | `reasoning` | `code` | `structured` | `val_kl` (menor mejor) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `diffbot-t5a` (base) | 2,8559 | 2,9533 | 2,104 | 3,369 | 3,746 | 3,692 | 2,9606 |
| `v52-soup` (anterior) | 2,8712 | 2,9692 | 2,117 | 3,435 | 3,722 | 3,686 | 2,8785 |
| **`v6` (este modelo)** | **2,9126** | **2,9877** | **2,154** | **3,571** | 3,705 | 3,669 | **2,8791** |

Caída de cuantización BF16 → NVFP4: `diffbot-t5a -0,0172`, `v52-soup -0,0217`, `v6 +0,0012`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria para inferencia: los pesos BF16 ocupan aproximadamente 1,0 GB (989.975.648 bytes en safetensors), por lo que se necesita al menos ese espacio más las activaciones y el modelo objetivo `Inkling-2-Mini` que verifica.
- GPU recomendadas: NVIDIA DGX Spark / GB10, hardware objetivo para el que se diseñó y evaluó.
- Cabe en GPU consumer: los 495 M de parámetros en BF16 (≈1 GB) pueden caber en GPU con al menos 2-4 GB de VRAM, condicionado a que el objetivo también quepa y a que el motor soporte la decodificación especulativa.
- Opciones de despliegue: motores compatibles con `DFlash2DraftModel` y decodificación especulativa; la model card menciona la pila `inkling-gb10` y servicio NVFP4/FP8. No se documentan explícitamente vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma absoluta; la métrica `alpha` de aceptación (2,9126 en NVFP4) indica la ganancia relativa de tokens por paso frente al borrador base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (`alpha` NVFP4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `inkling-2-mini-dflash2-v6` (este) | 494.983.424 | No disponible | 2,9126 | Apache 2.0 | Hugging Face, 0 descargas al publicarse |
| `diffbot-t5a` (base) | No disponible | No disponible | 2,8559 | No disponible en la información | Usado como inicialización |
| `v52-soup` (borrador anterior) | No disponible | No disponible | 2,8712 | No disponible en la información | Modelo previo del mismo autor |

No se dispone de datos de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo funciona como proponente de tokens para `Inkling-2-Mini`; usarlo sin el objetivo carece de sentido.
- Requiere que el motor de inferencia implemente la receta `DFlash2DraftModel` y la verificación exacta contra el objetivo; la configuración depende de `block_size=8`, `target_layer_ids=[5, 23, 41, 48]`, `softcap=30.0` y `valid_vocab_size=200058`.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- No hay información sobre sesgos, alucinaciones o dominio de aplicación más allá de las suites evaluadas (prosa, razonamiento, código, estructurado), aunque el borrador no modifica la salida del objetivo.
- El rendimiento depende de la precisión del objetivo: con `alpha` en torno a 2,9 el beneficio es moderado frente a borradores de mayor aceptación no disponibles.
- Licencia Apache 2.0 para los pesos del borrador, pero los derechos de los pesos y datasets originales pertenecen a sus autores y quedan sujetos a sus licencias originales.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria ni mantenimiento demostrado.
- Los hashes SHA-256 de `model.safetensors` y `config.json` publicados deben verificarse antes de usarlo en producción.
- La evaluación se realizó con NVFP4 simulado y 1.568 bloques; no se han publicado resultados en otras pilas de servicio ni en benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ckorhonen/inkling-2-mini-dflash2-v6

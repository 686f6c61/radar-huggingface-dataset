# ahrazzle/SiliInkling-2-Mini-FormA

## Resumen

SiliInkling-2-Mini-FormA es una versión cuantizada y refinada de `thinkingmachines/Inkling-2-Mini`, un modelo de lenguaje de tipo Mixture of Experts (MoE) con núcleo recurrente. Lo publica el usuario `ahrazzle` bajo la marca Moissanite Labs / Foundation-0, y hereda la licencia Apache 2.0 del modelo base. El objetivo declarado es comprimir un modelo de 26,39B de parámetros totales (5,35B activos con K=3) hasta un tamaño que quepa en una GPU de consumo de 8 GiB, manteniendo el núcleo recurrente en BF16 para refinamiento.

La técnica central es una cuantización en retícula `A_16 Block-H4` con código Extended Hamming `[16, 11, 4]` (SECDED), que empaqueta los pesos de los expertos a 3,0 bpw (capas 0-19) y 4,5 bpw, dejando sin cuantizar 168 tensores BF16 del bucle recurrente. El autor reporta 25.481.267.712 pesos cuantizados en un payload serializado de 14.218.151.341 bytes (13,24 GiB) distribuido en 25 shards.

Es relevante porque documenta de forma inusualmente transparente un resultado negativo: la release está marcada como `KILL_FALSIFIED` con solo 1 de 4 suites de aceptación superadas. El pico de VRAM asignada fue de 6,1063 GiB (reservada 6,9629 GiB, por encima del límite de 6,5 GiB), la reducción de "chatter" en caché fue del 48,88% frente al 60% exigido, y la NLL de GSM8K a K=3 empeoró +0,008869 nats. Es, por tanto, un artefacto de investigación con métricas verificables, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (24 capas físicas, capas 6..17 ejecutadas 3 veces = 48 capas lógicas); 128 expertos enrutados por capa, top-8 |
| Parametros totales | 26,39B en el modelo base (26,07B de texto); 25.481.267.712 pesos cuantizados en esta release; metadatos del Hub: 13.319.603.645 |
| Parametros activos | 5,35B con K=3 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Retícula `A_16 Block-H4` con Extended Hamming `[16, 11, 4]` (SECDED); objetivo 3,0 bpw en expertos de capas 0-19 y 4,5 bpw; núcleo recurrente en BF16; etiqueta 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Inkling-2-Mini) |
| Formato de pesos | safetensors (25 shards, 14.218.151.341 bytes, con tablas CSR dispersas de desbordamiento) |

## Arquitectura y entrenamiento

El modelo base combina tres ideas. Primero, un núcleo recurrente: solo hay 24 capas físicas, pero las capas 6 a 17 se ejecutan tres veces, de modo que el modelo se comporta como si tuviera 48 capas lógicas almacenando menos pesos. Segundo, Mixture of Experts con 128 expertos por capa y enrutamiento top-8, lo que mantiene dormida la mayor parte de los parámetros en cada token. Tercero, "prefix hoisting": las primeras 6 capas se calculan una sola vez y se reutilizan, algo seguro porque no cambian.

Sobre esa base, la release aplica cuantización en retícula con corrección de errores: los pesos se redondean a una retícula fija y se almacenan con un código Extended Hamming `[16, 11, 4]`, de forma que el empaquetado es compacto y verificable exactamente. El autor reporta 0 errores SECDED en la verificación. Además se añade una caché de expertos `HYST_2` con pool limitado en bytes y ponderada por frecuencia de uso, y un refinamiento "zero-backprop" que ajusta únicamente los 168 tensores pequeños del bucle mediante estrategia evolutiva, sin gradientes y sin tocar ningún peso de experto (0 de 24,46B modificados, 0 bytes de backpropagation).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. El refinamiento posterior es exclusivamente vía estrategia evolutiva sobre el bucle.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento multi-paso mediante el núcleo recurrente de 3 pasadas (K=3), con la posibilidad de evaluar variantes K=4.
- Capacidad matemática evaluada parcialmente con GSM8K y Countdown (resultados en la sección de benchmarks).
- Mezcla de expertos con enrutamiento top-8 sobre 128 expertos por capa.
- Caché de expertos en tiempo de servicio con tasa de acierto reportada del 86,07%.
- Capacidad de visión: no disponible; el tower de visión fue omitido en esta release.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación en cuantización extrema: el artefacto sirve como banco de pruebas reproducible para validar retículas `A_16 Block-H4` con Extended Hamming y medir deriva de NLL frente al modelo base en BF16.
- Evaluación de modelos MoE recurrentes en hardware de consumo: permite ejecutar un modelo de 26,39B totales en una RTX 3080 Laptop de 8 GiB con 31 GiB de RAM de sistema, útil para estudiar el equilibrio entre memoria reservada y rendimiento.
- Estudio de estrategias evolutivas sin gradientes: los 168 tensores del bucle ajustados por ES son un caso concreto para comparar refinamiento zero-backprop frente a fine-tuning clásico.
- Prototipado de cachés de expertos: la caché `HYST_2` con límite en bytes y tasa de acierto del 86,07% es un ejemplo medible para diseñar políticas de eviction en servidores MoE.
- Benchmarking de corrección de errores en pesos: los 0 errores SECDED reportados permiten usar el modelo como referencia para verificar implementaciones de códigos Hamming en pipelines de carga de safetensors.
- Docencia y divulgación sobre evaluación pre-registrada: el caso `KILL_FALSIFIED` con 1/4 suites superadas es un ejemplo real de cómo reportar umbrales de aceptación fallidos sin ocultarlos.
- Generación de texto en inglés de baja concurrencia: a 3,608 tok/s en una GPU de portátil, es viable para demos interactivas y pruebas de concepto, no para servicio de producción.

## Benchmarks y rendimiento

| Metrica | Resultado | Umbral / referencia |
|---|---|---|
| Countdown NLL (K=3) | 1,237713 | 1,262549 antes del refinamiento (mejora) |
| GSM8K NLL (K=3) | +0,008869 nats | Empeora frente al modelo base |
| Contracción post-K=3 (K=4, rho4) | 0,676245 | Límite < 0,618 (falla) |
| Similitud coseno cos34 | 0,267666 | Límite >= 0,75 (falla) |
| Reducción de chatter en caché de servicio | 48,88% | Objetivo 60% (falla) |
| Tasa de acierto de caché | 86,07% | — |
| VRAM pico asignada | 6,1063 GiB | — |
| VRAM reservada | 6,9629 GiB | Límite 6,5 GiB (falla) |
| Errores SECDED `[16, 11, 4]` | 0 | — |
| Velocidad (K=3) | 3,608 tok/s | Build previo al hardening |
| Consumo energético | 11,668025 J/tok | Build previo al hardening |
| Pass@1 (muestras pequeñas) | n=4 / n=2 | Muestras muy reducidas |
| Disposición de compuertas | `KILL_FALSIFIED` | 1/4 suites superadas |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,1063 GiB de pico asignado y 6,9629 GiB reservado en la configuración medida.
- RAM de sistema: 31 GiB requeridos según la especificación objetivo del autor.
- GPU objetivo: una NVIDIA RTX 3080 Laptop (clase 80 W) de 8 GiB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GiB o más; el margen es estrecho porque la memoria reservada supera el límite de 6,5 GiB fijado como criterio de aceptación.
- Almacenamiento: 14,2 GB de repositorio (25 shards safetensors).
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code=True`; el autor menciona el toolkit de cuantización y contenedores en Moissanite-Labs/quant. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,608 tok/s con K=3 y 11,668025 J/tok, medidos en un build previo al hardening.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliInkling-2-Mini-FormA | 26,39B base / 5,35B activos (K=3); 25,48B cuantizados | no disponible | 3,608 tok/s; `KILL_FALSIFIED` 1/4 suites; Countdown NLL 1,237713; GSM8K NLL +0,008869 | Apache 2.0 | Hugging Face, 1278 descargas, 1 like |
| thinkingmachines/Inkling-2-Mini | 26,39B / 5,35B activos (K=3) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Inkling-2-Mini-A16-BlockH4-ZeroBackpropES-mlabs | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (variante hermana del mismo autor) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada. Las alternativas de la misma categoría (MoE de ~26B con cuantización para GPU de consumo) no están documentadas en las fuentes consultadas.

## Limitaciones y advertencias

- La release está marcada explícitamente como `KILL_FALSIFIED`: solo 1 de 4 suites de aceptación pre-registradas se superó. No debe tratarse como un modelo validado.
- La memoria reservada (6,9629 GiB) excede el límite de 6,5 GiB fijado por el propio autor, lo que deja muy poco margen en GPUs de 8 GiB.
- La NLL de GSM8K a K=3 empeora +0,008869 nats respecto al modelo base, es decir, la cuantización degrada el rendimiento matemático.
- La contracción a K=4 no cumple los umbrales (rho4 = 0,676245 frente a < 0,618; cos34 = 0,267666 frente a >= 0,75), lo que sugiere inestabilidad al aumentar las pasadas del bucle.
- La reducción de chatter en la caché de servicio fue del 48,88%, por debajo del 60% objetivo.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El tower de visión fue omitido, por lo que no admite entrada de imágenes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Los resultados de Pass@1 se basan en muestras muy pequeñas (n=4 y n=2), por lo que su valor estadístico es limitado.
- Riesgo de alucinación: no cuantificado en la información disponible; el rendimiento degradado en GSM8K sugiere mayor propensión a errores en tareas de razonamiento.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el estado `KILL_FALSIFIED` desaconseja su despliegue en producción sin validación adicional.
- El rendimiento de 3,608 tok/s y el consumo de 11,668025 J/tok corresponden a un build previo al hardening, no necesariamente a la versión final publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliInkling-2-Mini-FormA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Variante hermana: https://huggingface.co/ahrazzle/Inkling-2-Mini-A16-BlockH4-ZeroBackpropES-mlabs
- Colección de LLMs cuantizados: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio de cuantización: https://github.com/Moissanite-Labs/quant
- Perfil del autor: https://huggingface.co/ahrazzle

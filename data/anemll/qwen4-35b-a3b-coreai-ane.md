# anemll/Qwen4-35B-A3B-CoreAI-ANE

## Resumen

Qwen4-35B-A3B-CoreAI-ANE es un paquete de pesos híbridos publicado por anemll para ejecutar el modelo Qwen4-35B-A3B de Alibaba Cloud en hardware Apple de forma local, concretamente en el Apple A20 Pro (iPhone 18 Pro y Pro Max) y en el Apple M6. No es un modelo nuevo entrenado desde cero, sino un repackaging de pesos ya cuantizados (GGUF de ISTA-DASLab y unsloth) combinados con exportaciones CoreAI `.aimodelc` para la Neural Engine, junto con un runtime Metal 4 propio. El objetivo es permitir inferencia de un modelo de 56,4 mil millones de parámetros totales en un teléfono, algo que solo es viable gracias a la arquitectura MoE con activación dispersa y a técnicas de streaming desde SSD NVMe.

El modelo base Qwen4-35B-A3B combina una arquitectura híbrida de Gated DeltaNet, atención dispersa QSA, mezcla de expertos (MoE) con 40 capas y 256 expertos por capa, y un mecanismo Engram PLE de 20,5 mil millones de parámetros que funciona como tabla de n-gramas. A esto se suma un cabezal de predicción multi-token (MTP) que actúa como drafter especulativo. El contexto soportado por la variante para Mac M6 alcanza los 96K tokens según la model card.

La relevancia de este repositorio es fundamentalmente de ingeniería: demuestra que es posible servir un modelo de esta escala en dispositivos de consumo mediante una división del trabajo entre la Neural Engine (para las capas Gated DeltaNet en INT8) y la GPU (para el MoE enrutado), con el resto de pesos transmitidos desde el SSD. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + QSA Sparse Attention + MoE + Engram PLE + Multi-Token Prediction (MTP) |
| Parámetros totales | 56,4B (35,9B MoE + 20,5B Engram PLE) |
| Parámetros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | 96K tokens (variante Mac M6); no disponible para la variante iPhone |
| Tipos de cuantización | INT8 (ANE Mode-2), IQ2_S (2,75 bpw GSQ-RCO), IQ4_NL, Q4_K, Q5_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodelc` (CoreAI ANE), GGUF, `small_weights.bin` + manifiesto JSON |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud, emplea una arquitectura híbrida poco convencional. Combina capas de Gated DeltaNet (un tipo de atención lineal con estado recurrente) con atención dispersa QSA, y añade una capa MoE con 40 capas y 256 expertos enrutados por capa. El componente Engram PLE, de 20,5B parámetros, funciona como una tabla de n-gramas de gran tamaño que se consulta de forma dispersa. El modelo incorpora además un cabezal MTP (blk.40) que actúa como drafter para decodificación especulativa.

Este repositorio no entrena el modelo: redistribuye pesos ya cuantizados por ISTA-DASLab (cuantización GSQ-RCO mixta a 2,75 bits por peso para el MoE enrutado) y por unsloth (tabla Engram en IQ4_NL y drafter MTP en Q4_K). La innovación técnica del paquete reside en el motor de inferencia Anemll Forge: compilación de bundles CoreAI ANE en modo 2 (INT8) para las capas Gated DeltaNet, ejecución paralela del Shared Expert en la ANE mientras la GPU procesa el MoE enrutado, streaming de pesos desde SSD NVMe con caché de expertos, y un runtime Metal 4 independiente. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen4.
- Generación de código y matemáticas, con fidelidad preservada según el autor gracias a la cuantización GSQ-RCO a 2,75 bpw.
- Decodificación especulativa mediante el drafter MTP (blk.40) para acelerar la generación.
- Ejecución local en dispositivo sin conexión a red, en iPhone 18 Pro/Pro Max y Mac M6.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente personal offline en iPhone: el modelo se ejecuta íntegramente en el dispositivo con los pesos transmitidos desde el SSD, lo que permite conversaciones privadas sin enviar datos a la nube y sin depender de conectividad.
- Desarrollo de aplicaciones iOS con IA embebida: los desarrolladores pueden integrar el runtime Anemll Forge y los bundles `.aimodelc` en sus apps para ofrecer generación de texto local, aprovechando la guía de compilación de cinco pasos del repositorio.
- Prototipado de agentes en Mac M6: con 96K tokens de contexto, el modelo puede mantener conversaciones multi-turno largas y razonamiento de varios pasos en un portátil, útil para experimentación sin infraestructura de servidor.
- Investigación en inferencia eficiente: el paquete sirve como referencia para estudiar la división de trabajo entre Neural Engine y GPU, el streaming de expertos MoE desde NVMe y la compilación de bundles CoreAI en modo 2.
- Evaluación de cuantizaciones extremas: al combinar IQ2_S, IQ4_NL, Q4_K y Q5_K en un mismo pipeline, permite medir el impacto de cada nivel de compresión en la calidad de salida sobre hardware Apple.
- Demostraciones y pruebas de concepto en ferias o entornos sin infraestructura: un iPhone 18 Pro puede ejecutar el modelo de forma autónoma, lo que facilita mostrar capacidades de IA generativa sin servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos. El autor menciona verificación de paridad numérica frente al checkpoint de referencia BF16/Q4_K de antirez, pero sin cifras publicadas.

## Requisitos de hardware

- Dispositivo objetivo principal: Apple A20 Pro (`h19p`), presente en iPhone 18 Pro y iPhone 18 Pro Max.
- Dispositivo objetivo secundario: Apple M6 (`h18g`), con soporte de contexto de 96K.
- Repositorio completo: 34,4 GB de pesos y bundles.
- Componentes por destino: 1,04 GB (ANE prefill p128) + 0,21 GB (ANE decode t6) + 0,13 GB (Shared Expert) + 2,51 GB (chunks legacy) para iPhone; 2,69 GB para Mac M6.
- Pesos compartidos: 13,39 GB (MoE enrutado IQ2_S), 11,52 GB (Engram IQ4_NL) y 1,58 GB (drafter MTP Q4_K).
- Almacenamiento: se requiere SSD NVMe con espacio suficiente para el streaming de pesos; el modelo no cabe íntegramente en RAM de un teléfono.
- Opciones de despliegue: runtime propietario Anemll Forge (Metal 4 + CoreAI ANE), con app iOS distribuida vía TestFlight (aprobación pendiente) y compilación manual mediante Xcode.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CoreAI-ANE | 56,4B totales / 3B activos | 96K (Mac M6) | Apache 2.0 | Hugging Face, app iOS en TestFlight pendiente |
| Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (GGUF) |

Las alternativas listadas son las fuentes upstream del propio paquete, no modelos independientes comparables en rendimiento. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con otras familias de modelos.

## Limitaciones y advertencias

- El paquete está diseñado exclusivamente para hardware Apple específico (A20 Pro y M6); no es portable a otras plataformas.
- La app iOS aún no ha superado la revisión de Apple Beta App Review; hasta entonces es necesario compilar y ejecutar manualmente con Xcode.
- El estado del proyecto es una vista previa de investigación (`v0.1.x-alpha`), sin garantías de estabilidad para producción.
- La cuantización extrema a 2,75 bpw (IQ2_S) puede degradar la calidad en tareas sensibles, aunque el autor afirma preservar la fidelidad en código y razonamiento.
- El modelo depende del streaming desde SSD NVMe, lo que puede afectar a la latencia y al consumo energético en uso prolongado.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Anemll Forge y los bundles ANE son componentes propios del autor cuyo régimen de licencia no se detalla en la model card.
- Los pesos Engram PLE se cargan mediante `mmap` limpio; un almacenamiento lento o fragmentado puede degradar el rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anemll/Qwen4-35B-A3B-CoreAI-ANE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Código y guía de compilación iOS (rama qwen4-35B): https://github.com/Anemll/anemll-forge/tree/qwen4-35B
- TestFlight público: https://testflight.apple.com/join/Z9vasyqk
- Runtime Flash-MoE sobre llama.cpp: https://github.com/Anemll/anemll-flash-llama.cpp
- Repositorio Anemll: https://github.com/Anemll/anemll
- Repositorio Anemll Forge: https://github.com/Anemll/anemll-forge
- llama.cpp / ggml: https://github.com/ggml-org/llama.cpp
- Referencia ds4 de antirez: https://github.com/antirez/ds4
- Checkpoint de referencia de antirez: https://huggingface.co/antirez/qwen4-35b-a3b-gguf

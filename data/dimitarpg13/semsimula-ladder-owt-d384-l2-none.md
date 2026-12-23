# dimitarpg13/semsimula-ladder-owt-d384-l2-none

## Resumen

`semsimula-ladder-owt-d384-l2-none` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. Se trata de un modelo de lenguaje conservativo (*conservative language model*) basado en mecánica lagrangiana y potenciales escalares, entrenado sobre OpenWebText con una arquitectura que prescinde por completo del bloque de atención clásico del transformer. El modelo pertenece a la "escalera de mecanismos" (*mechanism ladder*) de la Generación 2, un conjunto de cinco modelos que difieren entre sí en exactamente un mecanismo cada uno para aislar el efecto de cada componente.

Esta variante concreta (`no-exchange`) elimina el campo de intercambio (*exchange field*) del mecanismo Fock-PARFLM. Tiene 384 dimensiones de modelo y 2 capas (d=384, L=2), y alcanza una perplejidad de validación de 66,98 en OpenWebText con bloques de 512 tokens. Es relevante ahora como control experimental: la model card advierte de que esta generación está superada y que sus mediciones se obtuvieron con el convenio de fuentes desacopladas (*detached sources*), por lo que las lecturas de las diferencias como "precio" de un mecanismo han sido retiradas. El modelo tiene 264 descargas y un tamaño de repositorio de 0,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; Fock-PARFLM con potenciales escalares y mecánica lagrangiana (geometría riemanniana, métrica de Jacobi) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería PyTorch; tamaño de repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es una variante de Fock-PARFLM, una arquitectura no transformer que sustituye el bloque de atención por un formalismo de espacio de Fock con registros virtuales, canal inverso (*reverse-channel*), potencial gaussiano anisotrópico y un integrador BAOAB (dinámica de Langevin) con métrica de Jacobi. La model card etiqueta explícitamente el diseño como "no-attention-block" y "physics-informed": el modelo se plantea como un sistema físico conservativo donde las fuerzas derivan de un potencial escalar, lo que en principio garantiza causalidad de cada fuerza.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con exactamente 532.480.000 tokens por brazo (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación para todas las variantes de la escalera. Esta variante concreta elimina el campo de intercambio. Un caveat crítico documentado por el autor: todos los modelos de esta generación se entrenaron con las fuentes de Vφ y ξ desacopladas (*detached*), de modo que ningún gradiente de pérdida llegaba a un token anterior a través de esos canales. Al reentrenar con gradientes de fuente vivos, la perplejidad de esta variante pasa de 66,98 a 53,12, lo que invalida las lecturas anteriores sobre el coste del mecanismo Fock o de la conservatividad.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación para estudios de ablación de mecanismos pre-registrados (*pre-registered mechanism ablation*).
- Diseñado como control experimental emparejado (*paired control*) frente a las demás variantes de la escalera.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés.
- No se documenta soporte de cuantización ni de despliegue en motores de inferencia estándar.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve para reproducir la escalera de ablación y comparar el efecto de eliminar el campo de intercambio frente a las demás variantes con el mismo presupuesto de tokens (532,48 M).
- Estudio de modelos de lenguaje conservativos: permite analizar empíricamente cómo se comporta una formulación lagrangiana con potencial escalar y métrica de Jacobi frente a un transformer emparejado (GPT-2 matched, PPL 49,81).
- Análisis de desacoplamiento de gradientes: el modelo es la evidencia empírica de la investigación documentada en `Gradient_Starvation_Investigation.md`, donde se compara la perplejidad con fuentes desacopladas (66,98) frente a gradientes vivos (53,12).
- Reproducibilidad de experimentos pre-registrados: la model card registra predicciones antes de la ejecución, por lo que el modelo sirve como material de verificación de hipótesis sobre ordenamiento de mecanismos.
- Docencia y divulgación sobre mecánica estadística aplicada a modelos de lenguaje: el formalismo (Fock, Langevin/BAOAB, potencial gaussiano anisotrópico) es un caso de estudio concreto de física computacional aplicada a NLP.
- Línea base para futuras generaciones: el autor recomienda usar la colección Gen 3 (gradientes vivos) en lugar de esta generación superada, por lo que este modelo queda como referencia histórica y control.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada; media de las últimas tres evaluaciones de 500 pasos) | 66,98 |

Comparativa dentro de la escalera de la Generación 2 (mismo presupuesto de 532,48 M de tokens):

| Brazo | Mecanismo eliminado | PPL asentada | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | la arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | la parte no conservativa del campo | 80,90 | 1,624× |
| **Fock-PARFLM, sin campo de intercambio (este modelo)** | el campo de intercambio | 66,98 | 1,345× |
| Control solo conservativo (Fock desactivado) | el mecanismo Fock | 87,93 | 1,765× |

Diferencias medidas entre brazos: GPT-2 → Fock con intercambio, +13,70 PPL (+27,5%); intercambio activo → intercambio como potencial, +17,39 PPL (+27,4%, lectura retirada); intercambio activo → sin intercambio, +3,47 PPL (+5,5%); sin intercambio → intercambio como potencial, +13,92 PPL (+20,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que sugiere un modelo pequeño (d=384, L=2), pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del repo (0,6 GB) es plausible que quepa en GPU de consumo, pero no está confirmado en la información proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch, y la arquitectura no transformer (sin bloque de atención) probablemente no sea compatible con los motores estándar optimizados para transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **semsimula-ladder-owt-d384-l2-none** (este) | no disponible (d=384, L=2) | no disponible | 66,98 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible (d=384, L=2) | no disponible | 49,81 | no disponible | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, gradientes vivos) | no disponible (d=384, L=2) | no disponible | 53,12 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | no disponible | 63,51 | no disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría fuera de la colección SemSimula.

## Limitaciones y advertencias

- Generación superada: la model card indica explícitamente que esta es la Generación 2 de 3 y que está superseded; se recomienda la colección Gen 3 con gradientes vivos.
- Convenio de fuentes desacopladas: las perplejidades publicadas son mediciones correctas de ese convenio, pero las lecturas de las diferencias como "precio" del mecanismo Fock o de la conservatividad han sido retiradas por el propio autor.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de investigación con PPL de 66,98 (1,345× el baseline GPT-2), su calidad de generación es limitada.
- Idioma: solo inglés.
- Contexto: no se documenta la longitud máxima; las evaluaciones usan bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Compatibilidad: al no ser transformer y no documentarse soporte de motores de inferencia estándar, la integración en producción requeriría código propio en PyTorch.
- Benchmarks no verificados: el `model-index` marca `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo con campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda de ruta de gradiente: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Versión con gradientes vivos (Gen 3, sin intercambio): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Versión con gradientes vivos (Gen 3, campo como potencial): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Versión con gradientes vivos (Gen 3, solo conservativo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Control solo conservativo (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre el desacoplamiento de gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext

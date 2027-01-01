# a-rk-0n/arkon

## Resumen
Arkon (a-rk-0n/arkon) es una distribución GGUF de inferencia en punto fijo cuantizado (Q14.18) del modelo base BlinkDL/rwkv7-g1, con 7.200.194.560 parámetros de pesos completos y un diseño orientado a ejecución libre de operaciones en coma flotante (zero-mul) en x86_64, ARM64 con NEON/AVX2 y RISC-V con extensión RVV. Lo desarrolla el autor a-rk-0n y se publica bajo licencia Apache 2.0 en formato GGUF, tamaño de repositorio 14,3 GB y 16.507 descargas en el momento de la consulta.

Su relevancia radica en que propone un motor de inferencia local para CPU sin coma flotante y con cuantización de punto fijo Q14.18, junto a un ecosistema de herramientas (arkond, OMRI y el formato de plugins .arkplug) documentado en preprints depositados en CERN Zenodo. El modelo admite 16 idiomas, entre ellos español, ruso, chino, japonés y árabe, y está etiquetado como compatible con endpoints conversacionales.

La arquitectura base es RWKV-7 (recurrente lineal de tipo State Space Model), con 7,2B parámetros y sin atención cuadrática clásica. No hay información disponible sobre longitud de contexto máxima, número de tokens de entrenamiento ni esquema de cuantizaciones soportadas más allá de GGUF.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente lineal RWKV-7 (base BlinkDL/rwkv7-g1), incorpora optimizaciones zero-mul y aritmética de punto fijo Q14.18 |
| Parametros totales | 7.200.194.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; cuantizaciones adicionales no disponibles (la model card menciona Q14.18 en el motor y paneles ARKTPN01 a 1.60 bpw, pero no se detallan tipos GGUF concretos) |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo deriva de BlinkDL/rwkv7-g1 y conserva la arquitectura RWKV-7, un modelo de espacio de estados lineal recurrente con evolución de estado sigilo ideológica que evita la atención cuadrática y permite inferencia con memoria constante. La contribución de a-rk-0n se centra en el motor y el cómputo: arkond, implementado en Rust y C11 con aritmética de punto fijo Q14.18, sin operaciones en coma flotante en x86_64 y ARM64 (full-ELF zero-float). La model card menciona además optimizaciones zero-mul, soporte RISC-V RVV, y formatos experimentales como ARKTPN01 (paneles Base-3 a 1.60 bpw), ARKEMB01 y ROSA-256 para decodificación especulativa con paridad de argmax.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Los preprints referenciados documentan mejoras de infraestructura (streaming sub-2GiB, cuantización zero-RAM, especulación ROSA, memoria direccionable y grabable), pero no requisitos de entrenamiento del modelo base. Se han publicado 8 preprints autodepositados en Zenodo, no sujetos a revisión por pares, que describen estos componentes.

## Capacidades
- Generación de texto conversacional en 16 idiomas, incluidos español, inglés, ruso, chino, japonés, coreano, árabe, hindi, hebreo y vietnamita.
- Inferencia con memoria constante propia de modelos recurrentes RWKV-7, adecuada para secuencias largas sin atención cuadrática.
- Soporte de cuantización y ejecución GGUF, con motor arkond en CPU (x86_64, ARM64 con NEON/AVX2 y RISC-V RVV).
- Decodificación especulativa ROSA con paridad de argmax (según la documentación del proyecto).
- Mecanismos de memoria y parcheado de estado mediante ARKQL y plugins .arkplug (declarados en los preprints).
- Compatibilidad con endpoints de tipo OpenAI (tag endpoints_compatible).
- Capacidades de tool calling / agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional local en CPU sin GPU: el modelo en GGUF puede ejecutarse con arkond en estaciones de trabajo x86_64 o ARM64 sin operaciones de coma flotante, ideal para entornos aislados con requisitos de reproducibilidad numérica.
- Generación de texto en 16 idiomas: clúster de redacción multilingüe para medios o soporte con detección y generación en español, inglés, árabe o hindi usando un único punto de inferencia.
- Despliegue en dispositivos ARM64 (Raspberry Pi, servidores ARM, SoC con NEON): el motor nativo con cuantización GGUF permite servir un modelo de 7,2B en hardware limitado sin dependencias de CUDA.
- Investigación en arquitecturas recurrentes: RWKV-7 es una familia alternativa a Transformer; sirve para experimentos de memoria de estado, especulación ROSA y cuantización a 1.60 bpw.
- Servicio de inferencia con memoria constante para sesiones largas: la naturaleza recurrente de RWKV-7 permite mantener el estado sin escalar el KV cache, útil en chat multi-turno extenso.
- Integración en pipelines con endpoints compatibles OpenAI: gracias al tag endpoints_compatible, puede exponerse tras un gateway para aplicaciones que ya hablan el protocolo /v1/chat/completions.
- Experimentación con parcheado de estado ARKQL y plugins .arkplug: casos de personalización y manipulación post-entrenamiento del estado recurrente en entornos reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7,2B parámetros en GGUF, las estimaciones habituales oscilan entre ~4 GiB (cuantización de 4 bits) y ~14 GiB (fp16/base), pero no hay cifras oficiales publicadas en la model card.
- GPU recomendadas: no disponible. El proyecto está orientado a CPU con arkond, no a GPU NVIDIA/AMD.
- Cabe en consumer GPU: no disponible en la información proporcionada; el diseño del proyecto es explícitamente para ejecución en CPU x86_64, ARM64 y RISC-V.
- Opciones de despliegue: arkond (Rust + C11) con Q14.18; GGUF puede cargarse en herramientas compatibles con el formato, aunque la model card no detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI para RWKV-7.
- Latencia y throughput estimados: no disponibles. La model card menciona streaming sub-2GiB y un "80 MiB mmap commutator" en preprints, sin cifras de tokens/segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a-rk-0n/arkon | 7.2B | RWKV-7 (recurrente) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| BlinkDL/rwkv7-g1 (base) | No disponible | RWKV-7 | No disponible | No disponible en esta ficha | Hugging Face |
| Modelos Transformer 7B (referencia genérica) | 7B | Transformer denso | 4K-32K típico | Variable | Variable |

No se ofrecen comparativas detalladas con modelos de terceros porque la información proporcionada no incluye benchmarks ni especificaciones de alternativas concretas.

## Limitaciones y advertencias
- Riesgo de alucinación: no hay datos específicos publicados; como todo modelo de 7B sin evaluación externa, el riesgo es relevante y no cuantificado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto y idioma: aunque soporta 16 idiomas, no se han publicado evaluaciones por idioma ni contextos máximos; la cobertura real en español, hindi, hebreo o vietnamita es desconocida.
- Licencia Apache 2.0: permisiva para uso comercial, siempre que se cumplan las obligaciones de atribución y aviso. El modelo base BlinkDL/rwkv7-g1 debe verificarse individualmente para confirmar compatibilidad de licencia.
- Preprints autodepositados en Zenodo: los 8 documentos referenciados no han pasado revisión por pares de revista o conferencia; las afirmaciones de rendimiento y los formatos experimentales (ARKTPN01, ARKEMB01, ROSA-256) deben considerarse provisionales.
- Motor sin coma flotante: la promesa de "zero-float" y Q14.18 implica que el comportamiento numérico puede divergir de la inferencia en fp32/fp16 del modelo base; no hay datos de equivalencia publicados.
- Sin datos de tipo de cuantización GGUF concretos (Q4_0, Q8_0, etc.) publicados en la model card, lo que dificulta estimar tamaño y calidad reales.
- El repositorio tiene 14,3 GB, lo que puede ser un problema de descarga en entornos con ancho de banda restringido.

## Enlaces
- Hugging Face: https://huggingface.co/a-rk-0n/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Web del proyecto Arkon / OMRI: https://a-rk-on.github.io
- Mirror: https://a-rk-0n.github.io
- Tab OMRI: https://a-rk-on.github.io/#omri
- Preprint OMRI (Concept DOI): https://doi.org/10.5281/zenodo.25320884
- Preprint OMRI (Version 1.0.7): https://doi.org/10.5281/zenodo.25330409
- Preprint OMRI Capas (Paper 1): https://doi.org/10.5281/zenodo.25321036
- Preprint OMRI-KV (Paper 2): https://doi.org/10.5281/zenodo.25321394
- Preprint Tri-Engine (Paper 3): https://doi.org/10.5281/zenodo.25367892
- Preprint Memory Ark (Paper 4): https://doi.org/10.5281/zenodo.25373011
- Preprint Streaming sub-2GiB (Paper 5): https://doi.org/10.5281/zenodo.25380821
- Preprint Woodbury Plugins (Paper 6): https://doi.org/10.5281/zenodo.25392895
- Preprint ARKQL (Paper 7): https://doi.org/10.5281/zenodo.25401816
- Referencias arXiv citadas en los tags: arXiv:2503.14456, arXiv:2411.05239, arXiv:2507.04453 (enlaces completos no disponibles en la información proporcionada)
- Preprints Zenodo adicionales del proyecto: Version DOI 10.5281/zenodo.25852845 (v1.0.30), Concept DOI 10.5281/zenodo.25245857

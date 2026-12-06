# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF es una cuantización GGUF de 4 bits del modelo Inkling-2-Mini, publicada por el usuario fritskarl. El modelo original lo desarrolla Thinking Machines y esta construido sobre una arquitectura MoE (mixture of experts) con un total de 26.070.385.152 parámetros. Esta build concreta reempaqueta el finetune de thiagovelsa, que combina tres componentes: los pesos Lucebox *Fast* (razonamiento más corto), el merge *Unbound v2.1* (elimina la mayoría de rechazos) y un pulido *Anti-Overthinking* sobre la cabeza de salida.

El objetivo de esta cuantización es encajar el modelo completo en una GPU de 16 GB de VRAM. Para ello, los tensores que la fuente mantenía en Q8_0 (expertos de la "coda", proyecciones de atención y `output.weight`) se recuantizan a IQ4_NL usando una imatrix calculada sobre el propio modelo fuente. El resultado ocupa 14,00 GiB frente a los 16,42 GiB del original, con una divergencia KL media de 0,0122 y un 97,3 % de coincidencia en el token top-1.

Es relevante ahora porque demuestra que un MoE de 26B puede ejecutarse íntegramente en VRAM en tarjetas de consumo medio-alto (RTX 5060 Ti 16 GB) con velocidades de decodificación cercanas a 58 tok/s, manteniendo el comportamiento del finetune original. No obstante, el propio autor marca esta build como superada por versiones posteriores (v3 + Fast + pi) tras detectar problemas de bucles en llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arch GGUF `inkling2_loop`), text-only |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la build equivalente posterior soporta 128K; esta no lo declara) |
| Tipos de cuantizacion | IQ4_NL (expertos, atención, `output.weight`), Q8_0 (`token_embd`), F32 (norms, convs, router, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (14,00 GiB) + `mtp.safetensors` (DSpark speculator) + imatrix GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26B parámetros. La arquitectura GGUF se identifica como `inkling2_loop`, lo que sugiere algún mecanismo de bucle o recurrencia interna (los metadatos incluyen hiperparámetros `inkling2_loop.*` y controladores de loop en F32). El checkpoint de Thinking Machines distribuye los expertos de la "coda" (capas 20–23) en MXFP8 y mantiene atención y cabeza en 8 bits.

Sobre el modelo base, thiagovelsa aplicó tres intervenciones: los pesos Lucebox *Fast* para acortar el razonamiento, el merge *Unbound v2.1* que elimina la mayoría de rechazos (tasa de rechazo reportada del 0,4 %), y un ajuste *Anti-Overthinking* sobre `output.weight`. Esta cuantización de fritskarl no reentrena nada: recuantiza a IQ4_NL los 185 tensores que la fuente tenía en Q8_0 (8 expertos de coda, 176 proyecciones de atención y la cabeza de salida) con una imatrix calculada sobre el modelo fuente, y conserva byte a byte los 519 tensores restantes. Incluye además el especulador oficial DSpark de Thinking Machines (`mtp.safetensors`) para decodificación especulativa.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento; el ajuste *Fast* reduce la longitud del razonamiento y el pulido *Anti-Overthink* mantiene ese comportamiento tras la recuantización (+3,5 % de tokens de razonamiento).
- Modelo sin censura: el merge *Unbound* elimina la mayoría de rechazos.
- Compatible con endpoints (`endpoints_compatible`) y pensado para uso en bucles agénticos con llamadas a herramientas, aunque con reservas (ver limitaciones).
- Decodificación especulativa mediante el especulador DSpark incluido, y soporte de DFlash2 (descargable aparte) para el runtime Splash.
- Solo texto: esta build no incluye proyector de visión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 16 GB: el modelo completo cabe en VRAM en una RTX 5060 Ti, permitiendo conversaciones multi-turno sin offloading a CPU y con ~58 tok/s de decodificación.
- Agente de código en local: el formato GGUF y el soporte de llama.cpp permiten integrarlo en entornos de desarrollo sin conexión; el autor lo probó con el agente de código pi, aunque con problemas de bucles en esta build concreta.
- Prototipado de aplicaciones sin censura: útil para investigación sobre filtrado y seguridad, ya que el merge *Unbound* reduce drásticamente los rechazos y permite estudiar el comportamiento del modelo sin capas de rechazo.
- Evaluación de cuantizaciones: el repo documenta KL, perplejidad y coincidencia top-1, lo que lo convierte en una referencia práctica para estudiar el impacto de bajar de Q8_0 a IQ4_NL en atención y cabeza.
- Inferencia con decodificación especulativa: el especulador DSpark incluido permite experimentar con aceleración de decodificación en runtimes compatibles (luce_server, oMLX, maya-ik2).
- Despliegue en estaciones de trabajo modestas: al ocupar 14 GiB, deja margen para contexto en GPUs de 16 GB, útil para asistentes internos o demos reproducibles.
- Reproducibilidad de cuantizaciones: los ficheros se mantienen aunque la build esté superada, lo que sirve para replicar experimentos de cuantización con imatrix.

## Benchmarks y rendimiento

| Metrica | Fuente (IQ4_NL + Q8_0) | Esta build (IQ4_NL) |
|---|---:|---:|
| Tamano de fichero | 16,42 GiB | 14,00 GiB |
| Divergencia KL media vs fuente | — | 0,0122 |
| Mismo token top-1 que la fuente | — | 97,3 % |
| Perplejidad (codigo + docs held-out) | 2,111 | 2,129 (+0,84 %) |
| Set de sanidad de 12 preguntas (greedy) | 12/12 | 12/12 |
| Tokens de razonamiento en ese set | 662 | 685 (+3,5 %) |
| Decodificacion Splash + DFlash2 (M3 Max, run 1) | 67,5 tok/s | 73,5 tok/s |
| Decodificacion Splash + DFlash2 (M3 Max, run 2) | 50,7 tok/s | 50,9 tok/s |
| Tokens DFlash2 por ciclo de draft | 4,83 | 4,82 |
| RTX 5060 Ti 16 GB, llama.cpp, modelo completo en GPU | no cabe | 57,9 tok/s, ~24K contexto en VRAM |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,00 GiB para los pesos; con ~24K de contexto en VRAM en una GPU de 16 GB según el autor.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificada por el autor a 57,9 tok/s con llama.cpp y modelo completo en GPU); cualquier GPU con al menos 16 GB (RTX 4080/4090, A100, H100) puede ejecutarlo con mayor margen de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más. No cabe en GPUs de 8 o 12 GB sin offloading.
- Opciones de despliegue: llama.cpp, LM Studio, Splash con DFlash2 (Apple Silicon), luce_server, oMLX, Maya `maya-ik2` (estos últimos con el especulador DSpark incluido).
- Latencia y throughput: ~57,9 tok/s en RTX 5060 Ti 16 GB; 50,9–73,5 tok/s en M3 Max con Splash + DFlash2 según la ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ4_NL 16GB) | 26B (MoE) | no disponible | IQ4_NL | Apache 2.0 | Build de 14 GiB para 16 GB de VRAM; marcada como superada por el autor |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | no disponible | 128K | GGUF | Apache 2.0 | Reemplazo recomendado; sin bucles en pruebas agénticas |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF | no disponible | no disponible | IQ3_M | Apache 2.0 | Variante para llama.cpp / LM Studio con menor huella |
| LuceLoop-26B-Fast-IQ4_NL-16GB | 26B (MoE) | no disponible | IQ4_NL | no disponible | Mismo layout de tensores (704/704); referencia de empaquetado del autor |

## Limitaciones y advertencias

- Build superada: el propio autor la marca como reemplazada por Unbound v3 + Fast + pi. En pruebas con el agente pi, una ejecución entró en bucle con 286 llamadas idénticas a herramientas y otra se detuvo a mitad de tarea. No se recomienda para producción agéntica.
- Modelo sin censura: el merge *Unbound* elimina la mayoría de rechazos; la responsabilidad del filtrado recae en la aplicación.
- Solo texto: no incluye proyector de visión en esta build.
- Pérdida de precisión: atención, coda y cabeza pasan de Q8_0 a IQ4_NL; la perplejidad sube un 0,84 % y la coincidencia top-1 es del 97,3 %, lo que implica degradación medible aunque pequeña.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe.
- Contexto no declarado en esta build: la variante posterior equivalente soporta 128K, pero este repo no especifica longitud de contexto.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o normativa según el caso de uso.

## Enlaces

- Repo Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Modelo base (GGUF): https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Reemplazo recomendado (16 GB, 128K): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Reemplazo recomendado (IQ3_M): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Reemplazo recomendado (Apple Silicon, oQ4e): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Speculator DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Referencia de empaquetado LuceLoop: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF

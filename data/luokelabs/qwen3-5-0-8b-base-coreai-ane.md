# luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE

## Resumen

Qwen3.5-0.8B-Base-CoreAI-ANE es una versión cuantizada y compilada para el Apple Neural Engine (ANE) del modelo base Qwen/Qwen3.5-0.8B-Base, publicada por Luoke Labs como release de investigación. El objetivo es ejecutar un modelo de lenguaje de 0,8B parámetros totalmente en dispositivo (iPhone y Mac) sobre iOS 27 y macOS 27 mediante Core AI, con especial énfasis en la limpieza de transcripciones de voz junto a un modelo ASR complementario.

La relevancia de esta release radica en su enfoque técnico: adapta la arquitectura híbrida del modelo (18 capas Gated DeltaNet más 6 capas de atención completa) a un formato de ejecución por "tree entries" que empaqueta tokens conocidos y tokens borrador en una sola pasada del ANE, evitando el coste de doble pasada que exige la recurrencia de DeltaNet en GPU. La cuantización combina las primeras 8 capas en 8 bits con GPTQ de 4 bits en el resto, con un tamaño de 446 MB sin la tabla de embeddings.

El modelo está orientado a experimentación y despliegue on-device, no a producción: el propio autor indica que no está integrado en productos envíados y que no ofrece garantías de soporte. Los idiomas soportados son chino y inglés, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated DeltaNet + 6 capas de atención completa (compilada para Apple Neural Engine via Core AI) |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Primeras 8 capas en 8 bits; resto en GPTQ de 4 bits; variante v1 completamente en 4 bits |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (carpetas `lut4_c3p` y `lut4_c3p_a16`); repo de 2,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5-0.8B-Base, compuesta por 18 capas Gated DeltaNet (recurrencia lineal eficiente) y 6 capas de atención completa. Luoke Labs compila esta arquitectura para el Apple Neural Engine mediante Core AI usando "tree entries", una interfaz que empaqueta `[K tokens conocidos + D tokens borrador]` en una única pasada forward del ANE; el host anfitrión confirma después las filas acertadas. Esto elimina el coste de snapshot/restore de estado que exige la recurrencia DeltaNet en GPU.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación de esta release es de despliegue y cuantización: en la versión v2, las primeras 8 capas pasan a 8 bits para mitigar la pérdida de calidad en chino, se elimina la doble ejecución de borradores aceptados devolviendo incrementos de estado DeltaNet (`kh`, `vn`, `cum`) y se ofrecen cinco entradas por chunk (`t2`, `t8`, `t12`, `t32`, `p64`). Se incluye decodificación especulativa mediante borradores y caché de prefijo.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Limpieza de transcripciones de voz (correcciones propias, muletillas, tartamudeos, números hablados a escritos).
- Decodificación especulativa con borradores y caché de prefijo de contexto.
- Ejecución on-device en Apple Neural Engine (iOS 27, macOS 27).
- Integración con modelos ASR complementarios (Qwen3-ASR-1.7B-CoreAI-ANE).
- No se documentan capacidades de tool calling, agentes, visión ni audio nativo en la información disponible.

## Casos de uso

- Limpieza de transcripciones de voz en apps de notas o dictado: el modelo corrige muletillas, repeticiones y errores de reconocimiento en frases habladas, con latencias de 59-103 ms por frase en iPhone 17 Pro Max usando borrador y caché de prefijo, lo que lo hace adecuado para corrección casi en tiempo real.
- Dictado con conversión de números hablados a escritos: los ejemplos de evaluación incluyen transformación de números pronunciados a formato escrito, útil en apps de productividad y transcripción de actas.
- Post-procesado de audio en pipelines de voz: combinado con un modelo ASR en el mismo dispositivo, permite una cadena completa ASR + limpieza sin salir del dispositivo, preservando la privacidad.
- Experimentación en investigación on-device: sirve como banco de pruebas para validar arquitecturas híbridas DeltaNet + atención en el ANE y comparar frente a GPU (MLX).
- Aplicaciones de accesibilidad: corrección de transcripciones en entornos sin conexión o con privacidad estricta, como dispositivos Mac o iPhone gestionados.
- Prototipado de decodificación especulativa en dispositivos Apple: el formato de tree entries y las entradas por chunk permiten evaluar técnicas de aceleración en hardware con NPU limitada.

## Benchmarks y rendimiento

| Prueba | bf16 (GPU) | Esta release (v2) | v1 (todo 4 bits) | MLX 4 bits |
|---|---:|---:|---:|---:|
| CMMLU (chino, 11.582 preguntas) | 53,9% | 52,5% | 48,3% | 50,3% |
| MMLU (inglés, 13.757 preguntas) | 47,3% | 45,4% | 46,0% | 47,0% |
| KL a bf16 (Wikipedia zh / WikiText-2 en) | – | 0,057 / 0,047 | 0,085 / 0,065 | 0,154 / 0,120 |
| Tamaño sin tabla de embeddings | – | 446 MB | 368 MB | – |

Medido en 5-shot, logit mayor entre A-D, en un Mac mini M6. La diferencia de MMLU frente a v1 está dentro del error (−0,6 ± 0,7 puntos). Los ejemplos de few-shot fueron 5 preguntas por asignatura, por lo que los resultados de MMLU no son comparables con los publicados.

Rendimiento en iPhone 17 Pro Max (borrador + caché de prefijo, 4 frases de ejemplo):

| Métrica | Esta release | Misma interfaz, todo 4 bits |
|---|---:|---:|
| ms por frase | 71–73 / 60–61 / 60–61 / 127–129 | 65–67 / 55–56 / 56–57 / 115–117 |
| Memoria de la app | 683–685 MB | 606–608 MB |

En iPhone 15 Plus con iOS 27.3 (variante `lut4_c3p_a16`), la app Roundtable limpió 275 frases en 17 minutos sin fallos, 0,18 s por frase en la mediana. El prefill tarda unos 31 ms en lugar de 17 ms por cada 64 tokens en iPhone 17 Pro Max.

## Requisitos de hardware

- VRAM/memoria: 446 MB sin la tabla de embeddings en esta release (368 MB en v1 todo 4 bits); memoria de app medida de 683-685 MB en iPhone 17 Pro Max.
- Dispositivos compatibles: Apple Neural Engine en iPhone y Mac con iOS 27 / macOS 27. A17 Pro y posteriores y Mac deben usar la carpeta `lut4_c3p`; A16 y anteriores (iPhone 14 Pro, 15, 15 Plus) deben usar `lut4_c3p_a16`.
- No cabe en GPU consumer tradicional como objetivo principal; está compilado para ANE, aunque el modelo base Qwen3.5-0.8B-Base puede ejecutarse en GPU con MLX (4 bits, 126-175 ms por frase en iPhone 17 Pro Max).
- Opciones de despliegue: runtime Swift Core AI (`luokelabs/roundtable-demo`), scripts de compilación/benchmark en `luokelabs/qwen3.5-0.8b-ane`; en GPU, `mlx-swift` con kernel Metal de Gated DeltaNet.
- Latencia: 59-103 ms por frase en iPhone 17 Pro Max con borrador + caché de prefijo (v1); 0,18 s por frase en mediana en iPhone 15 Plus con la variante A16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-CoreAI-ANE (esta release) | 0,8B | no disponible | Apache 2.0 | Hugging Face + repos GitHub | Compilado para ANE, cuantización 8/4 bits |
| Qwen3.5-0.8B-Base (bf16) | 0,8B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; referencia de calidad (CMMLU 53,9%, MMLU 47,3%) |
| Qwen3.5-0.8B-Base en MLX 4 bits | 0,8B | no disponible | Apache 2.0 | Ejecución local en GPU Apple | CMMLU 50,3%, MMLU 47,0%; latencia 126-175 ms/frase |
| Qwen3-ASR-1.7B-CoreAI-ANE | 1,7B | no disponible | no disponible | Hugging Face | Modelo ASR complementario en ANE, no de texto general |

No se dispone de otros modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Release de investigación: el autor indica que no está integrado en productos envíados y que no hay garantías de soporte ni actualizaciones.
- Idiomas limitados a chino e inglés; el rendimiento en chino se degrada con cuantización de 4 bits en las primeras capas (mitigado parcialmente con 8 bits).
- Riesgo de alucinación propio de modelos de 0,8B; los benchmarks muestran MMLU de 45,4%, inferior a bf16.
- Restricción de hardware: la variante `lut4_c3p` no funciona correctamente en A16 y anteriores (el compilador rechaza el prefill `p64` y envía todo el archivo a la GPU, con 18 s por limpieza y riesgo de cierre por memoria); hay que usar `lut4_c3p_a16`.
- Requiere un runtime específico: código escrito para la primera release no ejecuta los archivos nuevos; los antiguos quedan en la revisión `v1`.
- Ajuste recomendado de entorno: `MPSGRAPH_ANE_BONDED_COMPILE_MODE` debe fijarse antes de cargar el primer modelo Core AI; fijarlo después provocó cierres en A16.
- El head del modelo de lenguaje no se ejecuta en ANE en iPhone 15 Plus (solo las tres capas de archivo).
- Los benchmarks de MMLU usan 5 ejemplos por asignatura y no son comparables con cifras publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la falta de garantías desaconsejan producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Scripts de compilación, cuantización y benchmark: https://github.com/luokelabs/qwen3.5-0.8b-ane
- Write-up y benchmarks completos (LN-0012): https://github.com/luokelabs/luoke-research
- Pesos ASR complementarios: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Runtime Swift Core AI de referencia: https://github.com/luokelabs/roundtable-demo

# 1bit-MONSTER/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es un repositorio de cuantización GGUF publicado por el usuario 1bit-MONSTER que re-aloja los pesos ya cuantizados por unsloth del modelo base zai-org/GLM-4.7-Flash. Se trata de una mezcla de expertos (MoE) de aproximadamente 30.000 millones de parámetros totales, de los cuales unos 3.000 millones están activos por token, empaquetada en cuantización dinámica UD-Q4_K_XL con calibración imatrix. El repo no aporta cuantización propia: los bytes son los de unsloth en la revisión 0d32489e, sin conversión ni modificación de la model card.

El interés práctico del repo reside en que añade mediciones de rendimiento del motor de inferencia 1bit sobre hardware AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S) con backend Vulkan, y documenta la ruta de ejecución actual mediante el motor `1bit` en modo HRX GPU. Para el desarrollador, esto ofrece una alternativa local de un modelo MoE grande con licencia MIT, contexto de conversación y compatibilidad con endpoints, sin necesidad de GPUs de datacenter de gama alta.

La relevancia actual está en la combinación de tamaño (~30B totales, ~3B activos) y cuantización de 4 bits, que permite ejecutar un MoE comercialmente permisivo en equipos de escritorio o en aceleradores integrados de gran ancho de memoria como Strix Halo, a velocidades de generación de decenas de tokens por segundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (según el modelo base GLM-4.7-Flash) |
| Parámetros totales | 29.943.393.920 (~30B) |
| Parámetros activos | ~3B (según la model card del repo) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF UD-Q4_K_XL (Dynamic 2.0 de unsloth, con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`GLM-4.7-Flash-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

Según la model card, el modelo subyacente es zai-org/GLM-4.7-Flash, una arquitectura de mezcla de expertos de aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token. La cuantización GGUF en formato UD-Q4_K_XL procede del trabajo de unsloth (Dynamic 2.0), que selecciona de forma dinámica los tipos de cuantización por capa y usa imatrix para reducir el error de cuantización en las capas más sensibles. Este repositorio re-aloja esos pesos sin modificar los bytes en la revisión 0d32489e del repo de unsloth, sin conversión ni recuantización.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card únicamente documenta el proceso de cuantización (Dynamic 2.0 con imatrix) y el hecho de que el modelo se ejecuta en el motor 1bit mediante la ruta GGUF de llama.cpp y el dispositivo HRX GPU.

## Capacidades

- Generación de texto conversacional: el repo está etiquetado como `conversational`, lo que indica que el formato de plantilla y los pesos están preparados para diálogo multi-turno.
- Razonamiento y generación de código: herencia del modelo base GLM-4.7-Flash, aunque la información disponible no detalla benchmarks ni capacidades específicas verificables.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que los ficheros GGUF pueden servirse mediante endpoints de inferencia estándar.
- Capacidades multilingües: no disponibles en los metadatos del repo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo visión, audio o thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en un equipo Strix Halo: ejecutar un MoE de ~30B con ~3B activos en una APU Ryzen AI MAX+ 395 mediante el motor 1bit (ruta HRX GPU). El repo documenta 1185 tok/s en prefill (pp512) y 63,4 tok/s en generación (tg128) con backend Vulkan, lo que hace viable la asistencia conversacional interactiva en local.
- Asistente de desarrollo en un portátil o mini-PC sin GPU dedicada de gama alta: al estar en GGUF, puede ejecutarse con llama.cpp o con el motor 1bit, sin necesidad de una A100 o H100, aprovechando la naturaleza MoE para reducir cómputo activo por token.
- Servicio de API interna compatible con endpoints: el tag `endpoints_compatible` y el formato GGUF permiten desplegar el modelo detrás de un servidor de inferencia estándar (vLLM, llm-d, llama.cpp server) para atender a varios usuarios internos.
- Prototipado de aplicaciones conversacionales: la etiqueta `conversational` y el tamaño de 30B activando solo ~3B lo hacen adecuado para chats multi-turno con buena calidad de respuesta manteniendo latencia baja en hardware modesto.
- Evaluación y experimentación con cuantizaciones GGUF dinámicas: el repo sirve como referencia reproducible de la cuantización UD-Q4_K_XL de unsloth, útil para comparar calidad frente a otras cuantizaciones (Q4_K_M, Q8_0) con calibración imatrix.
- Benchmarking de motores de inferencia en hardware AMD: la model card incluye mediciones de pp512 y tg128 que permiten comparar el rendimiento del motor 1bit frente a llama.cpp, Ollama o TGI sobre Strix Halo y la NPU XDNA 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repo sí proporciona mediciones de inferencia (no de calidad del modelo) sobre AMD Strix Halo con backend Vulkan y el motor 1bit, realizadas en septiembre de 2026:

| Medida | Valor | Condiciones |
|---|---|---|
| pp512 (prefill) | 1185 tok/s | Strix Halo, Vulkan, motor 1bit |
| tg128 (generación) | 63,4 tok/s | Strix Halo, Vulkan, motor 1bit |

La propia model card advierte de que el backend Vulkan ha sido retirado del motor y que estas cifras están pendientes de re-medición en la ruta HRX GPU actual.

## Requisitos de hardware

- VRAM estimada: el tamaño del repositorio es de 17,5 GB, por lo que la inferencia con UD-Q4_K_XL requiere en torno a 17-18 GB de memoria en la GPU o en memoria unificada de la APU.
- Hardware validado: AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S y NPU XDNA 2) con el motor 1bit (ruta HRX GPU, anteriormente Vulkan).
- GPU de consumo: no se documenta en la información proporcionada si cabe en RTX 4090 (24 GB VRAM) u otras GPU dedicadas de consumo, aunque el tamaño del fichero (~17,5 GB) lo permite teóricamente en GPUs con 24 GB o más.
- GPU de datacenter: no disponible en la información proporcionada (A100, H100, etc. no aparecen en los datos).
- Opciones de despliegue: motor 1bit (`1bit serve -m GLM-4.7-Flash-UD-Q4_K_XL.gguf --device hrx`), llama.cpp por ser formato GGUF, y servidores compatibles con endpoints (`endpoints_compatible`).
- Latencia y throughput: medidos en Strix Halo con el motor 1bit — 1185 tok/s de prefill y 63,4 tok/s de generación; estas cifras corresponden al backend Vulkan ya retirado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-GGUF (1bit-MONSTER) | ~30B totales, ~3B activos | No disponible | Medido en Strix Halo: 1185 tok/s pp512, 63,4 tok/s tg128 | MIT | GGUF UD-Q4_K_XL, re-alojado de unsloth |
| zai-org/GLM-4.7-Flash (modelo base) | No disponible | No disponible | No disponible | MIT | Modelo base upstream, pesos originales |
| unsloth/GLM-4.7-Flash-GGUF | Mismos pesos que el repo, ~30B/~3B activos | No disponible | No disponible en la información | MIT según la card del repo | GGUF UD-Q4_K_XL (fuente de los bytes) |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (MoE ~30B activando ~3B) con datos verificables.

## Limitaciones y advertencias

- Sesgos: no se ha reportado información sobre sesgos en la información proporcionada; al heredar el modelo base GLM-4.7-Flash sin documentación adicional, los sesgos propios del base están presentes.
- Riesgo de alucinación: no disponible en la información proporcionada; el modelo no ha publicado resultados de benchmarks de fiabilidad.
- Limitaciones de idioma y contexto: los metadatos no indican idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el comportamiento en castellano ni en contextos largos.
- Licencia: MIT declarada por herencia del modelo base. La model card advierte de que el repo upstream no incluye fichero `LICENSE` y que 1bit-MONSTER declara la licencia sin inventar texto legal. Para uso comercial conviene verificar la licencia del modelo base de zai-org/GLM-4.7-Flash directamente en su repositorio.
- Repositorio de re-alojamiento: el contenido no es una cuantización propia; los bytes son los de unsloth en una revisión concreta (0d32489e) y podrían quedar desactualizados si unsloth publica nuevas revisiones.
- Medidas de rendimiento obsoletas: las cifras de 1185 tok/s y 63,4 tok/s se obtuvieron con un backend Vulkan que el motor 1bit ya ha retirado; la model card indica que faltan re-mediciones en la ruta HRX GPU.
- Advertencia de hardware: los datos de rendimiento solo cubren Strix Halo con el motor 1bit; no se han documentado tiempos de inferencia en GPU dedicadas o en otros backends.
- Detalles del motor: la ruta HRX GPU es específica del motor 1bit (Apache-2.0), por lo que el uso en otros servidores (llama.cpp, Ollama, TGI) requerirá la plantilla de chat correcta y puede arrojar rendimientos distintos.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuantización de unsloth: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Código del motor en GitHub (Apache-2.0): https://github.com/1bit-MONSTER/engine
- Revisión de unsloth referenciada: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF/commit/0d32489ecb9db6d2a4fc93bd27ef01519f95474d
- Revisión del modelo base referenciada: https://huggingface.co/zai-org/GLM-4.7-Flash/tree/7dd20894a642a0aa287e9827cb1a1f7f91386b67

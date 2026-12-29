# 1bit-MONSTER/Qwen1.5-MoE-A2.7B-Chat-GGUF

## Resumen

Repositorio de cuantización GGUF (Q4_K_M) del modelo Qwen1.5-MoE-A2.7B-Chat, un transformer MoE desarrollado por Alibaba Cloud (equipo Qwen). El modelo original tiene 14,3 mil millones de parámetros totales con aproximadamente 2,7 mil millones activos por token, lo que permite inferencia con coste computacional de un modelo de ~3B manteniendo la capacidad de uno de ~14B. Este repositorio, mantenido por 1bit-MONSTER, re-empaqueta los bytes de la cuantización de RichardErkhov sin reconvertirlos.

El interés de esta ficha es doble: por un lado, ofrece una ruta de ejecución local del MoE original de Qwen en hardware consumer mediante llama.cpp y el motor 1bit; por otro, el propio autor documenta que esta cuantización Q4_K_M queda por debajo de su umbral de calidad (90,0 % de coincidencia top-1, KLD medio 0,0434 frente a BF16). Para uso en producción de calidad recomienda Q8_0 o superior.

El modelo base es conversacional (variante Chat), con la licencia Tongyi Qianwen de Alibaba, que permite uso comercial sin licencia adicional salvo que el producto supere los 100 millones de usuarios activos mensuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base Qwen1.5-MoE-A2.7B-Chat |
| Parámetros totales | 14.315.784.192 (14,3B) |
| Parámetros activos | ~2,7B (según el nombre del modelo base, A2.7B) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (único fichero incluido en el repo) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | tongyi-qianwen (Alibaba Cloud); uso comercial permitido con condiciones |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 14,3B parámetros totales con ~2,7B activos por token, de modo que cada inferencia solo recorre una fracción de los pesos. Esa es la razón por la que un GGUF de este tipo se puede ejecutar en hardware local (Strix Halo, GPU consumer) con velocidades razonables pese a su tamaño total.

Este repositorio no aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se describe ninguna innovación técnica propia: es un re-host de una cuantización existente. La única información técnica adicional es la evaluación de calidad de la cuantización: 90,0 % de coincidencia top-1 y KLD medio de 0,0434 frente al BF16 de Qwen/Qwen1.5-MoE-A2.7B-Chat, medido con 16 × 512 de wikitext-2 en CPU el 2026-11-29.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`, etiqueta `endpoints_compatible`).
- Razonamiento, código y matemáticas: atribuibles al modelo base Qwen1.5-MoE, aunque no se documentan capacidades concretas en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Servidor de chat local en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S): el repo documenta una ruta de ejecución con el motor 1bit (`1bit serve -m ... --device hrx`), pensada para ese hardware; permite tener un modelo MoE de 14,3B en un equipo de escritorio.
- Evaluación de cuantizaciones: el autor publica métricas de fidelidad (top-1, KLD) frente al BF16, lo que resulta útil para comparar Q4_K_M frente a Q8_0 y decidir el compromiso tamaño/calidad en un despliegue.
- Prototipado de aplicaciones conversacionales: la naturaleza MoE con ~2,7B activos hace viable mantener una inferencia interactiva en GPU consumer para pruebas de chat y prompts multi-turno.
- Integración con herramientas compatibles con GGUF (llama.cpp, Ollama y similares): al estar en formato GGUF estándar (tags `gguf`, `moe`), se puede cargar en ecosistemas de inferencia local sin conversión adicional.
- Benchmarking interno de throughput: con los datos medidos (pp512 1896 tok/s, tg128 89,7 tok/s en Strix Halo con backend Vulkan, 2026-09) se puede usar como referencia para dimensionar otros despliegues; nótese que ese backend fue retirado del motor.
- Base para cuantizaciones superiores: quienes necesiten calidad por encima del 95 % de coincidencia top-1 pueden usar este repo como punto de partida para acudir al GGUF Q8_0 del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Lo que sí se publica es una medida de fidelidad de cuantización:

| Métrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 90,0 % | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0434 | mismo test |
| Umbral de calidad del autor | 95 % | no alcanzado |
| pp512 (Strix Halo, Vulkan) | 1896 tok/s | medido 2026-09, backend retirado |
| tg128 (Strix Halo, Vulkan) | 89,7 tok/s | medido 2026-09, backend retirado |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 9,5 GB y contiene un único GGUF Q4_K_M; el tamaño del fichero GGUF no se detalla.
- GPU recomendadas: el autor lo valida en Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) vía el motor 1bit; no se enumeran A100, H100 ni RTX 4090.
- GPU consumer: sí cabe, según el propio repo, en hardware tipo Strix Halo; no se confirma compatibilidad con otras consumer GPU concretas.
- Opciones de despliegue: motor 1bit (`1bit serve ... --device hrx`) y ruta llama.cpp GGUF; al ser GGUF estándar es compatible con herramientas de ese ecosistema, aunque el repo no las enumera.
- Latencia y throughput: pp512 1896 tok/s y tg128 89,7 tok/s en Strix Halo con backend Vulkan (2026-09); el autor indica que el motor retiró ese backend y que las cifras en la ruta HRX se están re-midiendo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen1.5-MoE-A2.7B-Chat (BF16, base) | 14,3B totales / ~2,7B activos | no disponible | referencia de calidad (100 % top-1 sobre sí mismo) | tongyi-qianwen | Hugging Face (Qwen) |
| 1bit-MONSTER/Qwen1.5-MoE-A2.7B-Chat-GGUF (este) | 14,3B totales / ~2,7B activos | no disponible | 90,0 % top-1 vs BF16; KLD 0,0434 | tongyi-qianwen | Hugging Face |
| RichardErkhov/Qwen_-_Qwen1.5-MoE-A2.7B-Chat-gguf | 14,3B totales / ~2,7B activos | no disponible | no disponible | tongyi-qianwen | Hugging Face |
| GGUF Q8_0 del mismo modelo (recomendado por el autor) | 14,3B totales / ~2,7B activos | no disponible | no disponible (el autor lo recomienda sobre Q4_K_M) | tongyi-qianwen | mencionado en la model card |

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 90,0 % de coincidencia top-1 frente a un umbral del 95 %; el autor recomienda Q8_0 o superior para uso de calidad.
- Es una cuantización Q4_K_M: introduce pérdida de fidelidad (KLD 0,0434), aceptable para su tamaño pero no para tareas sensibles.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo general del modelo base.
- Sesgos conocidos: no se documentan en esta ficha.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricción de licencia: Tongyi Qianwen permite uso comercial, pero exige licencia separada si el producto o servicio supera los 100 millones de usuarios activos mensuales.
- Recomendación de la aplicación: los números de rendimiento (Vulkan, Strix Halo) corresponden a un backend ya retirado del motor; las cifras en la ruta HRX están pendientes de re-medición.
- Cifras de descargas (271) y likes (0) son muy bajas; no hay historial de uso que valide la cuantización.
- La model card indica "Below our quality bar" en su propio aviso de advertencia; hay que leerla antes de usar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen1.5-MoE-A2.7B-Chat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen1.5-MoE-A2.7B-Chat
- Cuantización original (RichardErkhov): https://huggingface.co/RichardErkhov/Qwen_-_Qwen1.5-MoE-A2.7B-Chat-gguf
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia 1bit: https://huggingface.co/1bit-MONSTER#families

# 1bit-MONSTER/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Liquid AI, con 8.467.856.832 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token (de ahí la denominación A1B). Pertenece a la familia LFM2.5, que combina capas de atención con capas convolucionales en una arquitectura híbrida orientada a eficiencia en inferencia. El modelo se distribuye bajo la licencia LFM Open License v1.0.

El repositorio analizado, 1bit-MONSTER/LFM2.5-8B-A1B-GGUF, no es una conversión propia: es un espejo (re-host) de los bytes GGUF originales publicados por Liquid AI en LiquidAI/LFM2.5-8B-A1B-GGUF, en la revisión 49c14831707011e64d70b2ebd8462ba08d608434. El autor declara explícitamente que no ha cuantizado, convertido ni reescrito la model card original.

La relevancia de este repositorio es doble: por un lado, ofrece el fichero Q4_K_M listo para usar con llama.cpp y con el motor propietario 1bit engine sobre hardware Strix Halo; por otro, incluye mediciones de rendimiento y de degradación por cuantización (78,5 % de coincidencia top-1 frente al GGUF de precisión completa del proveedor), un dato poco habitual y útil para evaluar si merece la pena usar el Q4_K_M o subir a Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (familia LFM2.5, atención + capas convolucionales) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | ~1.000 millones (denominación A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero incluido); se recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-8B-A1B, un transformer MoE híbrido de la familia LFM2.5 de Liquid AI. La arquitectura combina mecanismos de atención con capas convolucionales, un diseño que la familia LFM emplea para reducir el coste computacional y de memoria en inferencia manteniendo calidad de generación. Con 8,47 mil millones de parámetros totales y alrededor de 1.000 millones activos por token, el modelo busca el equilibrio típico de los MoE: capacidad de un modelo grande con coste de cómputo cercano al de uno pequeño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco se detalla la longitud de contexto nativa ni innovaciones específicas de decodificación. El repositorio es únicamente un espejo de los pesos cuantizados, no una publicación técnica del modelo.

## Capacidades

- Generación de texto conversacional: la model card etiqueta el repositorio como "conversational" y el autor verificó que el fichero responde correctamente a una pregunta conocida.
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia LFM2.5, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en hardware de consumo con memoria unificada: el Q4_K_M ocupa parte de un repo de 5,2 GB y está medido sobre un AMD Ryzen AI Max+ 395 (Radeon 8060S) con 99 capas descargadas a GPU, lo que lo hace viable en equipos compactos con memoria compartida.
- Prototipado de asistentes conversacionales: al ser un modelo conversacional con ~1B de parámetros activos, permite iterar rápido en local antes de escalar a un despliegue mayor.
- Evaluación de cuantizaciones: el repositorio documenta la degradación del Q4_K_M (78,5 % de coincidencia top-1, KLD medio 0,1748), lo que sirve como referencia para decidir entre Q4_K_M y Q8_0 en un pipeline de producción.
- Despliegue con llama.cpp: el fichero GGUF es compatible con la ruta estándar de llama.cpp y con el motor 1bit engine (`1bit serve -m ... --device hrx`), lo que facilita integraciones sin dependencias de frameworks pesados.
- Procesamiento por lotes en CPU/GPU integrada: con 4.560 tok/s en prefill y 139 tok/s en generación sobre Strix Halo, es adecuado para tareas de resumen o clasificación de documentos de tamaño moderado en un solo equipo.
- Investigación sobre arquitecturas MoE híbridas: permite estudiar el comportamiento de un MoE con ~1B activos frente a densos del mismo tamaño en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia y de fidelidad de la cuantización:

| Metrica | Valor | Contexto |
|---|---|---|
| pp512 (prefill) | 4.560 ± 45 tok/s | Strix Halo, llama.cpp build 5776842df, `-ngl 99`, 2026-11-27 |
| tg128 (generación) | 139 ± 1,4 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 3.448 tok/s | 2026-09 |
| tg128 (backend Vulkan, retirado) | 166 tok/s | 2026-09 |
| Coincidencia top-1 vs. GGUF de precisión completa | 78,5 % | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs. GGUF de precisión completa | 0,1748 | Mismo test |

El propio autor califica el Q4_K_M como por debajo de su umbral de calidad del 95 % y recomienda Q8_0 o superior para uso en producción.

## Requisitos de hardware

- VRAM estimada: el repo completo pesa 5,2 GB; el fichero Q4_K_M de 8,47B parámetros MoE requiere aproximadamente 5 GB de memoria para pesos, más overhead de contexto y caché KV.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S) con memoria unificada, validada por el autor; en el ecosistema NVIDIA, una RTX 4090 (24 GB) o superior permite holgura para contextos largos; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para Q4_K_M; con Q8_0 el requisito sube a unos 9-10 GB.
- Opciones de despliegue: llama.cpp (ruta estándar), 1bit engine (`1bit serve`), y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: 4.560 tok/s de prefill y 139 tok/s de generación medidos en Strix Halo con llama.cpp; en GPU dedicada los valores serán distintos y no están documentados.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LFM2.5-8B-A1B (este) | 8,47B / ~1B | no disponible | LFM Open License v1.0 | GGUF (Q4_K_M) |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8,47B / ~1B | no disponible | LFM Open License v1.0 | GGUF (precisión completa / MXFP4) |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el GGUF oficial de Liquid AI, que sirve como referencia de calidad (el Q4_K_M alcanza un 78,5 % de coincidencia top-1 frente a él). No se dispone de datos de benchmarks que permitan comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Calidad de cuantización insuficiente para producción: el Q4_K_M obtiene un 78,5 % de coincidencia top-1 y un KLD medio de 0,1748, por debajo del umbral del 95 % que el propio autor considera aceptable; para uso real se recomienda Q8_0 o superior.
- Licencia restrictiva: la LFM Open License v1.0 permite uso no comercial y de investigación, y uso comercial solo por debajo de 10 millones de dólares de ingresos anuales; por encima se requiere licencia separada de Liquid AI.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni de tasas de alucinación.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Repositorio espejo: el autor no ha cuantizado ni modificado los pesos; cualquier problema de calidad del fichero debe atribuirse a la cuantización original de Liquid AI, no a este repositorio.
- Soporte de tooling limitado: no se documenta soporte de tool calling, agentes ni integración con vLLM o TGI, lo que restringe su uso en pipelines de producción complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here

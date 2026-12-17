# 1bit-MONSTER/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B es un modelo de lenguaje de arquitectura híbrida con mezcla de expertos (MoE) desarrollado por Liquid AI. Con 8.467.856.832 parámetros totales y aproximadamente 1.000 millones activos por token, está diseñado para ofrecer un equilibrio entre capacidad y eficiencia computacional, lo que permite su despliegue en hardware de consumo. Esta ficha corresponde al re-host en formato GGUF (Q4_K_M) publicado por 1bit-MONSTER, que redistribuye sin modificaciones los bytes originales de Liquid AI para su uso con el motor 1bit en plataformas Strix Halo.

El modelo se distribuye bajo la licencia LFM Open License v1.0, que permite uso no comercial, de investigación y comercial por debajo de 10 millones de dólares de ingresos anuales. El repositorio ocupa 5,2 GB e incluye un único archivo GGUF cuantizado a 4 bits. El autor del re-host advierte explícitamente que esta cuantización Q4_K_M queda por debajo de su umbral de calidad (78,7 % de coincidencia top-1 y KLD medio de 0,1771 frente a la referencia BF16), y recomienda usar Q8_0 o superior para aplicaciones que requieran máxima fidelidad.

Su relevancia actual radica en que permite ejecutar un MoE de 8B en GPUs integradas y equipos de consumo con un rendimiento medido de 4.560 tok/s en prefill y 139 tok/s en generación sobre un AMD Ryzen AI Max+ 395, lo que lo convierte en una opción práctica para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | ~1.000 millones (A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (esta ficha); Q8_0 o superior recomendado por el autor del re-host |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

LFM2.5-8B-A1B emplea una arquitectura híbrida de tipo transformer con mezcla de expertos (MoE), con 8.467.856.832 parámetros totales y aproximadamente 1.000 millones activos por token. El diseño MoE permite activar solo una fracción de los parámetros en cada paso de inferencia, reduciendo el coste computacional sin sacrificar la capacidad total del modelo. La naturaleza híbrida de la arquitectura (combinación de capas de atención con otros mecanismos) es la que da nombre a la familia LFM2 de Liquid AI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras formas de alineación. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto conversacional (el repositorio incluye el tag `conversational`).
- Razonamiento y generación de código: capacidades esperables en un modelo de la familia LFM2, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: el modelo cabe en 5,2 GB en cuantización Q4_K_M y alcanza 139 tok/s de generación en un AMD Ryzen AI Max+ 395, lo que lo hace adecuado para asistentes locales en portátiles y mini-PC con GPU integrada.
- Prototipado rápido de aplicaciones conversacionales: el tag `conversational` y el formato GGUF permiten cargarlo directamente en llama.cpp u Ollama para iterar sobre prompts y flujos de diálogo sin infraestructura de servidor.
- Despliegue en entornos con restricciones de memoria: con ~1B de parámetros activos por token, el coste de inferencia es bajo comparado con un denso de 8B, útil en dispositivos edge o contenedores con VRAM limitada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KLD y coincidencia top-1 frente a BF16, lo que permite usar este archivo como referencia para medir el impacto de Q4_K_M en tareas reales antes de decidir la cuantización de producción.
- Investigación académica: la licencia permite uso no comercial y de investigación sin coste, adecuada para experimentos con arquitecturas MoE híbridas.
- Uso comercial en pymes: la licencia LFM Open License v1.0 permite uso comercial por debajo de 10 millones de dólares de ingresos anuales, lo que cubre a la mayoría de startups y pequeñas empresas sin negociación adicional.
- Integración en pipelines con el motor 1bit: el comando `1bit serve -m LFM2.5-8B-A1B-Q4_K_M.gguf --device hrx` permite servir el modelo en plataformas Strix Halo con el backend HRX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento medido es el siguiente:

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prefill) | 4.560 ± 45 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| tg128 (generación) | 139 ± 1,4 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| Coincidencia top-1 vs BF16 | 78,7 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs BF16 | 0,1771 | Mismo entorno, `llama-perplexity --kl-divergence` |

El autor del re-host califica este Q4_K_M como "por debajo de su umbral de calidad" (su barra es del 95 % de coincidencia top-1) y recomienda Q8_0 o superior para uso que requiera fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,2 GB para Q4_K_M (tamaño del archivo GGUF); Q8_0 requeriría aproximadamente el doble (~8-9 GB).
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S) con backend HRX; cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, etc.) para Q4_K_M; Q8_0 requiere 10-12 GB.
- Opciones de despliegue: llama.cpp (vía GGUF), motor 1bit (`1bit serve`), y presumiblemente Ollama y otros runners compatibles con GGUF; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput estimados: 4.560 tok/s en prefill y 139 tok/s en generación sobre Strix Halo con Q4_K_M; en el backend Vulkan anterior (ya eliminado) se midieron 3.448 tok/s en prefill y 166 tok/s en generación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B (esta ficha, Q4_K_M) | 8,47B | ~1B | no disponible | LFM Open License v1.0 | GGUF |
| LFM2.5-8B-A1B (BF16 original, LiquidAI) | 8,47B | ~1B | no disponible | LFM Open License v1.0 | safetensors/GGUF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de la cuantización: el Q4_K_M de este repositorio mide 78,7 % de coincidencia top-1 frente a BF16, por debajo del umbral del 95 % que el propio autor del re-host considera aceptable. Para producción se recomienda Q8_0 o superior.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos de lenguaje de esta escala.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en los metadatos; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: la LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de dólares de ingresos anuales; por encima se requiere una licencia separada de Liquid AI.
- Caveat de producción: el modelo es un re-host sin modificación de los bytes originales; la responsabilidad de la cuantización y de las métricas recae en Liquid AI como autor original del GGUF.
- Dependencia de backend: las métricas de rendimiento están medidas específicamente con el motor 1bit y el backend HRX en Strix Halo; el rendimiento en otras GPUs o backends puede diferir.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/1bit-MONSTER/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada de la familia: https://huggingface.co/1bit-MONSTER#start-here

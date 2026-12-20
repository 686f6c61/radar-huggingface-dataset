# 1bit-MONSTER/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es un repositorio de espejo (mirror) del modelo LiquidAI/LFM2.5-2.6B en formato GGUF cuantizado a Q4_K_M, publicado por el usuario 1bit-MONSTER. No se trata de una cuantización propia: el autor re-aloja los bytes originales de Liquid AI sin modificarlos, y añade mediciones de rendimiento sobre hardware específico (AMD Strix Halo) junto con una evaluación de calidad de la cuantización. El modelo base es LFM2.5-2.6B, un modelo de lenguaje de 2.697.198.592 parámetros (~2,6B) desarrollado por Liquid AI con arquitectura híbrida LFM2.

El interés de este repositorio es doble: por un lado, ofrece un archivo GGUF Q4_K_M listo para usar con llama.cpp y con el motor "1bit engine"; por otro, documenta de forma transparente las métricas de calidad de la cuantización (81,7 % de coincidencia top-1 y KLD medio de 0,1389 frente al BF16 de referencia), advirtiendo explícitamente que está por debajo de su umbral de calidad del 95 % y recomendando Q8_0 o superior para uso donde primen las prestaciones.

El modelo se distribuye bajo la LFM Open License v1.0, gratuita para uso no comercial, investigación y uso comercial por debajo de 10 millones de dólares de ingresos anuales; por encima de ese umbral se requiere una licencia separada de Liquid AI. El repositorio ocupa 1,7 GB y cuenta con 479 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida LFM2 (modelo base LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2.697.198.592 (~2,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo incluido); se recomienda Q8_0 o superior para mayor calidad |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); gratuita para uso no comercial, investigación y comercial por debajo de 10M USD de ingresos anuales |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,7 GB |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-2.6B, perteneciente a la familia LFM2 de Liquid AI, descrita en la model card como una arquitectura híbrida. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la versión 2.5 más allá de la naturaleza híbrida de la arquitectura.

El repositorio en sí no modifica el modelo: el autor indica que se re-alojan los bytes de LiquidAI/LFM2.5-2.6B-GGUF en la revisión `e7caca5d835a3901a8e0d63e94009429bafafdfc` sin cuantizar, convertir ni reescribir la model card. La única aportación propia es la medición de rendimiento y la evaluación de calidad de la cuantización Q4_K_M, realizada con `llama-perplexity --kl-divergence` (fork 345dbad3c) sobre 8 ventanas de 512 tokens de wikitext-2 en CPU.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Ejecución mediante llama.cpp y mediante el motor 1bit engine sobre GPU HRX (ruta GGUF de llama.cpp).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos de escritorio con GPU integrada: el archivo Q4_K_M de 1,7 GB cabe en memoria unificada de sistemas como AMD Ryzen AI Max+ 395 (Radeon 8060S), donde se midieron 2.633 tok/s de prompt processing y 101 tok/s de generación, lo que lo hace adecuado para asistentes conversacionales locales de baja latencia.
- Prototipado rápido de aplicaciones conversacionales: al ser un GGUF compatible con llama.cpp, permite levantar un endpoint conversacional con un solo comando (`1bit serve -m LFM2.5-2.6B-Q4_K_M.gguf --device hrx`) sin infraestructura GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas de KLD y coincidencia top-1 frente al BF16 de referencia, lo que lo convierte en un caso de estudio para investigar el impacto de Q4_K_M en modelos de ~2,6B.
- Despliegue en entornos con restricciones de memoria: con 1,7 GB de pesos, es viable en portátiles y mini-PC para tareas de generación de texto de propósito general.
- Uso en investigación académica: la licencia LFM Open v1.0 permite uso no comercial y de investigación sin coste, adecuado para experimentos reproducibles con hardware modesto.
- Integración en pipelines de CI para pruebas de regresión de cuantizaciones: las métricas publicadas (pp512, tg128, KLD) sirven como línea base para detectar degradaciones al cambiar de build de llama.cpp o de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí incluye métricas propias de rendimiento y calidad de cuantización:

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prompt processing) | 2.633 ± 294 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3` |
| tg128 (generación) | 101 ± 3,8 tok/s | Mismo entorno |
| pp512 (backend Vulkan, retirado) | 3.297 tok/s | Medición de 2026-09 |
| tg128 (backend Vulkan, retirado) | 107 tok/s | Medición de 2026-09 |
| Coincidencia top-1 vs BF16 | 81,7 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs BF16 | 0,1389 | Mismo entorno |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para el archivo Q4_K_M, más overhead de contexto KV; no se especifica el tamaño de contexto para calcular el KV cache.
- GPU recomendadas: el autor reporta mediciones en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) usando el backend HRX del 1bit engine. No se proporcionan datos para GPU NVIDIA o AMD dedicadas.
- Cabe en GPU de consumo: sí, por tamaño (1,7 GB), aunque no hay mediciones publicadas en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: llama.cpp (build 5776842df probado), 1bit engine (`1bit serve`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 101 tok/s de generación y 2.633 tok/s de prompt processing en Strix Halo con HRX; 107 tok/s y 3.297 tok/s respectivamente con el backend Vulkan retirado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio compara la cuantización Q4_K_M con el BF16 del mismo modelo (LiquidAI/LFM2.5-2.6B-GGUF @ `e7caca5d`), pero no con modelos de otros autores.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B Q4_K_M (este repo) | ~2,6B | no disponible | LFM Open v1.0 | GGUF | Hugging Face |
| LFM2.5-2.6B BF16 (LiquidAI) | ~2,6B | no disponible | LFM Open v1.0 | GGUF | Hugging Face |
| Otros modelos de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: el propio repositorio advierte que Q4_K_M mide 81,7 % de coincidencia top-1 (KLD 0,1389) frente al BF16 de referencia, por debajo de su barra de calidad del 95 %. Para uso donde importe la fidelidad, recomienda Q8_0 o superior.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponible; el repositorio no declara idiomas soportados ni longitud de contexto.
- Restricciones de licencia: LFM Open License v1.0 es gratuita para uso no comercial, investigación y comercial por debajo de 10M USD de ingresos anuales; por encima se requiere licencia separada de Liquid AI.
- Caveat de producción: el repositorio es un espejo de terceros, no la fuente oficial; para despliegues en producción conviene referenciar LiquidAI/LFM2.5-2.6B-GGUF directamente y verificar la revisión.
- Las mediciones de rendimiento se tomaron en una única ventana en una máquina compartida, por lo que la variabilidad (±294 tok/s en pp512) es considerable.
- El backend Vulkan que produjo las cifras más altas fue retirado del motor, por lo que esas cifras no son reproducibles con la versión actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- GGUF oficial de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Licencia LFM Open v1.0: archivo LICENSE en el repositorio

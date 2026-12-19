# 0xcircuitbreaker/Qwen4-35B-A3B-Uncensored-Hydra

## Resumen

Qwen4-35B-A3B-Uncensored-Hydra es un paquete de inferencia publicado por 0xcircuitbreaker que combina el modelo MoE Qwen4-35B-A3B en su variante sin censura de OpenUncensored, cuantizado en formato Basalt NVFP4, junto con un drafter DFlash2 reentrenado para decodificación especulativa. El objetivo es servir un modelo de 35.000 millones de parámetros totales y 3.000 millones activos en una única GPU NVIDIA Blackwell de 32 GB (RTX 5090), con cuantización mixta: expertos enrutados en NVFP4, capas densas y cabeza de salida en int8, hiper-conexiones en FP8 y tabla de embeddings n-gram en IQ4_NL.

El paquete incluye un único archivo `.basalt` de 34,4 GB y un drafter afinado con SpecForge sobre salidas sintéticas del propio modelo (sesiones multiagente con tool calling, chat general y código). La verificación de la decodificación especulativa es exacta, por lo que el drafter solo afecta a la velocidad y no a la distribución de salida del modelo objetivo.

Es relevante porque demuestra un flujo completo de cuantización agresiva más decodificación especulativa para modelos MoE grandes en hardware de consumo, con cifras medidas de throughput en un RTX 5090 (hasta 5.302 tok/s agregados con 64 slots) y contexto de hasta 409.600 tokens según el comando de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | Hasta 409.600 tokens en el ejemplo de servicio (`--max-context 409600`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (capas densas y cabeza de salida), FP8 (hiper-conexiones), IQ4_NL (tabla de embeddings n-gram), KV cache en NVFP4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), archivo único de 34,4 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2, afinado con SpecForge |
| Librería | basalt |
| SHA-256 del archivo | `57c4b04f9485176a2140666512a48303a56523621b4f0983c1bc82f0e8310e13` |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer de mezcla de expertos (MoE) de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos por token. La variante de OpenUncensored elimina los rechazos mediante ablación direccional, y según su model card el MMLU se mantiene dentro del ruido estadístico. La cuantización se realizó con el conversor Basalt: expertos enrutados en NVFP4, capas densas y cabeza de salida en int8, hiper-conexiones en FP8 y tabla de embeddings n-gram en IQ4_NL.

El drafter es un DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) afinado con SpecForge sobre salidas del propio modelo: sesiones sintéticas multiagente con llamadas a herramientas, además de prompts de chat general y código (UltraChat, Alpaca, MBPP), durante 2 épocas. La tasa de aceptación en held-out subió de 0,712 a 0,742 y la longitud aceptada de 4,62 a 4,90 sobre 8. La verificación es exacta, de modo que el drafter no altera la salida que produciría el modelo objetivo. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento opcional (thinking on/off; los benchmarks de velocidad se midieron con thinking off).
- Razonamiento multi-turno y conversaciones de contexto largo (hasta 409.600 tokens en la configuración de ejemplo).
- Llamadas a herramientas y sesiones multiagente: el drafter se afinó específicamente sobre sesiones sintéticas de tool calling multiagente.
- Generación de código (el drafter se afinó también con MBPP).
- Decodificación especulativa con verificación exacta mediante DFlash2, que acelera la generación sin cambiar la distribución del modelo objetivo.
- Servicio concurrente con múltiples slots (`--max-running 64`), orientado a cargas de agentes.
- Variante sin censura: responde a peticiones que el Qwen4 original rechazaría.
- Capacidades de visión, audio o multilingüismo: no disponibles (idioma declarado: solo inglés).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 409.600 tokens en la configuración de servicio) y servir hasta 64 slots concurrentes, con 5.302 tok/s agregados medidos en un RTX 5090 con 64 slots.
- Agentes autónomos con tool calling: el drafter se afinó sobre sesiones sintéticas multiagente con llamadas a herramientas; en la prueba de 16 agentes x 6 turnos se midieron 2.735 tok/s con Hydra frente a 1.960 con Basalt v0.9.0.
- Generación de código en producción: el modelo está afinado parcialmente con MBPP y puede integrarse en pipelines de CI/CD como servicio local en una única GPU de 32 GB, con prefill de 32K en 1,7 s y de 128K en 7,8 s.
- Investigación sobre seguridad y alineación: al ser una variante sin censura con MMLU dentro del ruido, sirve para estudiar el efecto de la ablación direccional sobre rechazos y capacidades.
- Evaluación de cuantización NVFP4 en MoE: el paquete permite medir el impacto de NVFP4 en expertos más int8 en densas sobre throughput y calidad en hardware Blackwell.
- Despliegue local de bajo coste: un modelo de 35B totales y 3B activos servido en una RTX 5090 de 32 GB, con decodificación especulativa para reducir latencia en un solo stream (953 tok/s en prompts variados con Hydra).
- Benchmarking de motores de inferencia: el paquete incluye comparativas reproducibles entre Hydra 0.1.0 y Basalt v0.9.0, útil para elegir runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo indica que el MMLU de la variante sin censura se mantiene dentro del ruido respecto al modelo original, sin cifras.

Rendimiento medido en un RTX 5090 (400 W), Hydra 0.1.0 frente a Basalt v0.9.0, prompts distintos, greedy, thinking off (tok/s generados; las filas multi-slot son la media de dos pasadas con todos los slots activos):

| Escenario | Hydra 0.1.0 | Basalt v0.9.0 |
|---|---:|---:|
| 1 stream, variado / chat | 953 / 577 | 914 / 550 |
| 16 / 32 / 64 slots | 3.899 / 5.055 / 5.302 | 3.633 / 4.476 / 4.414 |
| 16 agentes x 6 turnos | 2.735 | 1.960 |
| Prefill 32K / 128K | 1,7 / 7,8 s | 1,9 / 7,8 s |

Aceptación del drafter en held-out: 0,712 -> 0,742; longitud aceptada: 4,62 -> 4,90 de 8.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (sm_120) con 32 GB de VRAM; el caso de referencia es una RTX 5090.
- RAM del sistema: aproximadamente 64 GB si se usa `--ple-io ram`.
- VRAM estimada: el archivo de pesos ocupa 34,4 GB, por lo que el modelo no cabe en GPUs de 24 GB; requiere una GPU de 32 GB o superior.
- Opciones de despliegue: Hydra o Basalt v0.9+ (comando `bin/basalt serve ... --gpu 0 --max-running 64 --max-context 409600 --kv nvfp4 --ple-io ram`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: prefill de 32K en 1,7 s (Hydra) y 128K en 7,8 s; un stream a 953 tok/s en prompts variados; 5.302 tok/s agregados con 64 slots.
- No cabe en GPUs de consumo anteriores (por debajo de 32 GB) ni en GPUs sin soporte sm_120.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Hydra (este) | 35B totales / 3B activos | Hasta 409.600 tokens en servicio | 953 tok/s (1 stream), 5.302 tok/s (64 slots) en RTX 5090 | Apache-2.0 | Hugging Face, formato Basalt |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | No disponible | No disponible | Apache-2.0 (según base) | Hugging Face, pesos sin cuantizar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter (tamaño no disponible) | No disponible | Aceptación 0,712 base -> 0,742 tras afinado | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Variante sin censura: responde a peticiones que el Qwen4 original rechazaría; el autor declara que la responsabilidad de uso y despliegue recae en el usuario.
- Solo inglés: el campo `language` declara únicamente `en`; no hay datos de rendimiento multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de benchmarks de calidad en la información disponible.
- Sesgos conocidos: no disponibles en la model card; al derivar de un modelo base con ablación direccional, pueden aparecer cambios de comportamiento no medidos más allá del MMLU.
- Licencia Apache-2.0, heredada del base Qwen4 y de los pesos de OpenUncensored; el repositorio solo convierte, cuantiza y añade un drafter afinado.
- Hardware restringido: requiere GPU Blackwell (sm_120) de 32 GB; no funciona en GPUs anteriores ni de menos VRAM.
- La cuantización NVFP4/int8/IQ4_NL puede degradar la calidad respecto a los pesos originales; no hay evaluación publicada del impacto.
- El drafter solo acelera la generación; la verificación exacta garantiza que no cambia la salida, pero su tasa de aceptación (0,742) limita la ganancia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria disponible.
- El tamaño del repo (34,4 GB) y `--ple-io ram` (~64 GB de RAM) implican requisitos de almacenamiento y memoria considerables.

## Enlaces

- Hugging Face: https://huggingface.co/0xcircuitbreaker/Qwen4-35B-A3B-Uncensored-Hydra
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Hydra: https://github.com/0xcircuitbreaker/hydra
- Benchmarks de Hydra: https://github.com/0xcircuitbreaker/hydra/blob/main/docs/hydra/BENCHMARKS.md
- SpecForge: https://github.com/sgl-project/SpecForge
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE

# ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro es un modelo de lenguaje de gran escala desarrollado por Moonshot AI, distribuido aquí por el usuario ciprianv como un "core" de ejecución del runtime Flare, empaquetado específicamente para un clúster de 16 nodos NVIDIA DGX Spark (GB10 / SM121) que sirve inferencia con tensor-parallel 16 sobre tejido RoCE. No se trata de una publicación de pesos en el sentido habitual, sino de un artefacto listo para ejecutar el modelo base `moonshotai/Kimi-K3.1-Pro` en una configuración de hardware muy concreta.

El paquete integra decodificación especulativa con un modelo borrador (`Inferact/Kimi-K3.1-Pro-DSpark`) y un conjunto de optimizaciones de serving (prefill empaquetado, pipeline de prefill, calibración de aceptación adaptativa) que el autor documenta con métricas reproducibles. Es relevante para quienes despliegan modelos de contexto largo en clústeres DGX Spark y necesitan cifras reales de rendimiento bajo concurrencia.

El repositorio ocupa 1544 GB y se publica bajo licencia MIT, con etiquetas que indican cuantización de 8 bits. La información disponible no detalla la arquitectura interna, el número de parámetros ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: moonshotai/Kimi-K3.1-Pro) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens por petición; 4 streams concurrentes (~2,1M tokens agregados de capacidad KV) |
| Tipos de cuantizacion | 8-bit (según etiquetas del repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Flare, binario `flare-linux-aarch64`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Kimi-K3.1-Pro (transformer, MoE, híbrido, etc.), ni sobre el volumen o composición de los datos de entrenamiento, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card no documenta estos aspectos.

Lo que sí se describe es la capa de serving construida sobre el modelo: un runtime Flare con decodificación especulativa mediante un modelo borrador (`Inferact/Kimi-K3.1-Pro-DSpark`), con verificación adaptativa (NST6 por defecto, `--mtp-draft-tokens 6 --mtp-adaptive-verification`), prefill empaquetado para peticiones compatibles, pipeline de prefill entre dos frames de ejecución, y calibración de aceptación global y por petición (factor realizado/predicho con clamp 4x, peso máximo 64, semivida de 128 tokens). El catálogo de grafos capturados pasa de 74 a 84 formas. El transporte TP16 sobre RoCE requiere un binario Flare específico para GB10, ya que los binarios upstream fallan la verificación de confianza o la conexión de transporte.

## Capacidades

- Generación de texto en modo conversacional y de continuación.
- Razonamiento con "thinking mode" configurable (`reasoning_effort=low` aparece en los benchmarks).
- Generación de código (medida con `content-bench code 12000` y prompts de programación tipo Snake).
- Contexto largo verificado: needle-in-a-haystack superado con un prompt de 386K tokens a profundidades de aguja del 50% y 90% (decodificación greedy, petición única).
- Servicio concurrente de hasta 4 streams con presupuesto KV determinista (`--kv-cache-limit concurrency`).
- Decodificación especulativa con modelo borrador y verificación adaptativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno de hasta 524.288 tokens por stream, con 4 streams concurrentes, lo que permite adjuntar historiales extensos o documentación de referencia sin truncar.
- Generación de código en producción: con ~51 tok/s en tareas de código y prefill de ~760 tok/s, es adecuado para asistentes de programación que necesitan latencia baja en continuaciones cortas y contexto de repositorio amplio.
- Análisis de documentos extensos: la verificación needle-in-a-haystack a 386K tokens demuestra recuperación fiable de información en prompts muy largos, útil para resúmenes y extracción sobre contratos, informes o bases de conocimiento.
- Investigación sobre serving especulativo: el paquete incluye scripts de benchmark reproducibles (`scripts/bench-coding-low.sh`) y métricas detalladas por configuración, lo que lo convierte en una plataforma para estudiar aceptación de borradores y calibración.
- Despliegue en clúster DGX Spark: organizaciones con 16 nodos GB10 pueden servir un modelo de contexto largo con TP16 sobre RoCE usando el binario y las instrucciones incluidas.
- Evaluación de rendimiento bajo concurrencia: las tablas de latencia y throughput con C=1 y C=4 permiten planificar capacidad y presupuestos de KV antes de poner el servicio en producción.
- Procesamiento por lotes de prompts largos: el prefill empaquetado y el pipeline de prefill mejoran el TTFT bajo carga continua, adecuado para cargas de trabajo con muchas peticiones largas.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en el clúster de 16 nodos DGX Spark, GB10/SM121, TP16 sobre RoCE):

| Métrica | Valor | Configuración |
|---|---:|---|
| Prefill | ~760 tok/s | — |
| Decodificación en código | 51,26 tok/s | adaptive NST6, relojes a 2300 MHz, content2000, thinking excluido |
| Decodificación en prosa | ~30 tok/s | relojes a 2400 MHz |
| Aceptación por ronda | 3,98 tokens/ronda | NST6, 1183 rondas |
| Aceptación por ronda (NST7) | 4,05 tokens/ronda | 1353 rondas, 48,40 tok/s |

Escalado con la profundidad de contexto (llama-benchy 0.4.0, C=1, `--no-cache`, generaciones de 1500 tokens):

| Tokens de prompt | TTFT | pp t/s | tg t/s (prosa) |
|---:|---:|---:|---:|
| 16.000 | 21,19 s | 755,1 | 29,41 |
| 32.000 | 41,94 s | 763,1 | 30,29 |
| 64.000 | 87,01 s | 735,6 | 32,04 |
| 100.000 | 138,94 s | 719,7 | 28,22 |
| 200.000 | 294,40 s | 679,4 | 29,93 |

Concurrencia a 4 streams (NST6 adaptativo, 2300 MHz):

| Carga | Agregado | Por stream |
|---|---:|---:|
| Prosa (decode-only, pp=0) | ~59-60 tok/s (pico 77,0) | ~15 tok/s |
| Código (content2000) | ~83 tok/s | ~20-21 tok/s |

Comparativa v3 frente a v2 (mismo cliente, intercalado, por petición):

| Dimensión | v3 | v2 | Delta |
|---|---:|---:|---:|
| Prefill 8k (µs/token, GPU) | 1430 | 1544 | -7,4% |
| Prefill 16k (µs/token, GPU) | 1343 | 1452 | -7,4% |
| Decode, continuación genérica 8k | 33,75 tok/s | 31,45 tok/s | +7,3% |
| Decode, código (content2000) | 51 tok/s | 37,2 tok/s | +38% |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: clúster de 16 nodos NVIDIA DGX Spark (GB10 / SM121, aarch64), con tensor-parallel 16 sobre RoCE.
- El binario `flare-linux-aarch64` debe instalarse en los 16 nodos; los binarios Flare upstream no son compatibles con este core.
- VRAM estimada: no disponible (el tamaño del repo es de 1544 GB, pero no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros).
- No cabe en GPU de consumo: el despliegue documentado requiere 16 nodos DGX Spark.
- Opciones de despliegue: runtime Flare (descarga con `flare download`, ejecución multi-host con un comando head y uno peer por nodo, puerto de rendezvous configurable). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Presupuesto KV: con `--kv-cache-limit concurrency` se fija en 4 × 524.288 = 2.097.152 tokens (2048 páginas); sin esa opción el runtime consume toda la memoria libre y el presupuesto varía entre arranques.
- Latencia y throughput: ver la sección de benchmarks (prefill ~760 tok/s, prosa ~30 tok/s, código ~51 tok/s en un stream; ~59-60 tok/s agregados en prosa y ~83 tok/s en código con 4 streams).
- Relojes de GPU recomendados: tope a 2300 MHz para las cifras de código y 2400 MHz para prefill y prosa.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con alternativas de la misma categoría (mismo tamaño o misma tarea), por lo que no es posible elaborar una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- El artefacto está empaquetado para un hardware muy específico (16 nodos DGX Spark GB10/SM121 con RoCE); no es portable a otras configuraciones sin trabajo adicional.
- La versión v3 reduce el contexto por petición a la mitad respecto a v2 (524.288 frente a 1.048.576 tokens) a cambio de servir 4 streams concurrentes; es un compromiso explícito que debe considerarse al planificar cargas de trabajo.
- Sin `--kv-cache-limit concurrency`, el presupuesto de KV y la RAM libre del host varían entre arranques, lo que afecta a la reproducibilidad.
- Los binarios Flare upstream fallan la verificación de confianza o la conexión de transporte con este core; es obligatorio usar el binario incluido en el repositorio.
- La variabilidad entre ejecuciones es de aproximadamente ±5%; se recomienda descartar la primera ejecución tras cada arranque.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni restricciones de uso comercial del modelo base más allá de la licencia MIT declarada en este repositorio.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- La información sobre capacidades de tool calling, agentes y multimodalidad no está disponible en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo borrador: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Repositorio del runtime (rama `k31-gb10-tp16`): https://github.com/ciprianveg/gb10-hyperflare
- Autor en X: https://x.com/ciprianveg

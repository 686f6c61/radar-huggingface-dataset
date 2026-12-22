# kindlingai/Kimi-K3.1-Pro-exlr8-k1p5

## Resumen

Kimi-K3.1-Pro-exlr8-k1p5 es una cuantización comunitaria del modelo Moonshot AI Kimi-K3.1-Pro (2,8 billones de parámetros totales, 104B activos en arquitectura MoE) realizada con la herramienta EXLR8 v4 de KindlingAI mediante su plataforma colaborativa Campfire. El objetivo es reducir el peso en disco de aproximadamente 605 GB (564 GiB) manteniendo la fidelidad del modelo original, algo crítico para un modelo de esta escala que de otro modo requeriría infraestructura de centro de datos.

La cuantización combina pesos trellis de 1,5 bpw (K1.5) para los expertos enrutados, 2,0 bpw (K2) para los expertos compartidos y BF16 para el tronco denso y el vocabulario. Está diseñada para servirse íntegramente en 6 nodos NVIDIA DGX Spark (768 GB de memoria unificada) mediante el runtime Tessera, con soporte para decodificación especulativa mediante el drafter DSpark. Con 80.563 descargas, es una de las cuantizaciones de mayor adopción para este modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (93 capas: 1 densa + 92 MoE; 69 KDA + 24 Gated DSA) |
| Parametros totales | 2,8 T (2.800.000 millones) |
| Parametros activos | 104 B (top-16 sobre 896 expertos enrutados + 2 expertos compartidos) |
| Longitud de contexto | 1M nativo (458.752 tokens en el pool KV INT4 configurado en la receta de referencia) |
| Tipos de cuantizacion | EXLR8 v4 trellis: K1.5 (1,5 bpw) expertos enrutados, K2 (2,0 bpw) expertos compartidos, BF16 denso |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | kimi-k3.1-pro (other) |
| Formato de pesos | safetensors (manifiesto EXLR8 v4, `--manifest k1p5`) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro emplea una arquitectura MoE de 93 capas (1 densa y 92 MoE) con 896 expertos enrutados, routing top-16 y 2 expertos compartidos, vocabulario de 163.840 tokens y contexto nativo de 1M. Las capas de atención combinan 69 capas KDA y 24 capas Gated DSA. La cuantización EXLR8 v4 mantiene el tronco denso y el vocabulario en BF16 (89,8 GB en 94 ficheros), mientras que los pesos de los expertos se almacenan en trellis de 1,5 bpw y 2,0 bpw respectivamente, con ficheros de índices y escalas por capa.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, procesos de RLHF o DPO) en la información proporcionada. La cuantización no implica reentrenamiento: se aplica sobre la revisión upstream `80aff651e9b2d2f5b9f70f92a0a7a77054418e16` de moonshotai/Kimi-K3.1-Pro. Se ofrece además un drafter opcional (Inferact/Kimi-K3.1-Pro-DSpark, 4,6 GiB) para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking (activado o desactivado mediante `enable_thinking`).
- Generación de código, JSON y salidas estructuradas.
- Soporte de tool calling y function calling, validado con Tool Eval (92/100, 69 escenarios).
- Capacidades de agente y razonamiento multi-paso con contexto largo (recall del 100% en 32K tokens según SparkDash Quality v2).
- Decodificación especulativa mediante el drafter DSpark opcional.
- Ventana de contexto nativa de 1M tokens, con pool KV INT4 configurable a 4x 112K (458.752 tokens).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana nativa de 1M tokens y su pool KV de 458.752 tokens, manteniendo el historial completo sin truncado.
- Generación de código en producción: soporta tool calling y salidas JSON/estructuradas, integrándose en pipelines de CI/CD con decodificación de hasta 87,3 tok/s en modo código (C=4).
- Agentes autónomos multi-paso: las capacidades de razonamiento con modo thinking y el soporte de function calling permiten cadenas de acciones con verificación intermedia.
- Análisis de documentos extensos: el recall del 100% en 32K tokens y la ventana de 1M lo hacen adecuado para resumen y extracción sobre contratos, informes o repositorios.
- Asistentes bilingües inglés-chino: cubre los dos idiomas soportados en un mismo despliegue sin cambiar de modelo.
- Evaluación de modelos en entornos de investigación: la cuantización permite ejecutar un modelo de 2,8T en 6 nodos DGX Spark (768 GB), facilitando experimentos reproducibles con pesos verificados por SHA-256.

## Benchmarks y rendimiento

Resultados medidos en 6x NVIDIA DGX Spark (sm_121a) con Tessera v0.6.3 y drafter DSpark:

| Benchmark | Resultado | Condiciones |
|---|---|---|
| RealMark RIPAL | 1.033,6 A+ | C=1/2/4, thinking off, 100% match A+ |
| RealMark C=1 | 771,7 score, 27,3 tok/s decode, 339,4 tok/s prefill | 103K contexto |
| RealMark C=2 | 1.076,6 score, 41,9 tok/s decode agregado | 181K contexto |
| RealMark C=4 | 1.328,9 score, 58,2 tok/s decode agregado | 332K contexto |
| Tool Eval | 92/100 (5 estrellas) | 69 escenarios, T=0 greedy |
| SparkDash Decode prose | 29,8 / 37,2 / 49,3 tok/s | C=1/2/4, T=0 |
| SparkDash Decode code | 52,2 / 60,9 / 87,3 tok/s | C=1/2/4, T=0 |
| SparkDash Decode json | 41,1 / 74,6 / 98,9 tok/s | C=1/2/4, T=0 |
| SparkDash Decode structured | 57,2 / 97,4 / 146,4 tok/s | C=1/2/4, T=0 |
| Cold Prefill | 674 / 626 / 599 / 577 tok/s | 2K / 8K / 32K / 64K |
| 32K Long-Context Recall | 100% (48/48 claves) | SparkDash Quality v2, T=0 |

## Requisitos de hardware

- VRAM/memoria: 101,97 GiB requeridos por nodo en configuración 6x DGX Spark (768 GB unificada, TP=6), con 17,26 GiB de margen; mínimo observado de MemAvailable entre 2,95 y 4,02 GiB durante las pruebas.
- Almacenamiento: 605 GB (564 GiB) para los pesos (480 GiB expertos + 84 GiB denso BF16), más 4,6 GiB para el drafter DSpark; se recomiendan ~625 GB (582 GiB) libres en NVMe local por nodo.
- GPU recomendadas: 6x NVIDIA DGX Spark (sm_121a) con 200GbE RoCEv2; no cabe en GPUs de consumo ni en una única A100/H100.
- Opciones de despliegue: Tessera v0.6.3+ con la receta oficial `kindling:kimi-k3.1-pro:cuda:6x`; expone API compatible con OpenAI en el puerto 8100. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (decode 27,3 a 146,4 tok/s según tarea y concurrencia; prefill 577 a 674 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-exlr8-k1p5 | 2,8T total / 104B activos | 1M nativo | kimi-k3.1-pro (other) | Hugging Face, 80.563 descargas |
| moonshotai/Kimi-K3.1-Pro | 2,8T total / 104B activos | 1M nativo | kimi-k3.1-pro | Hugging Face (modelo base, sin cuantizar) |
| Inferact/Kimi-K3.1-Pro-DSpark | Drafter especulativo | No aplica | No disponible | Hugging Face (drafter opcional) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se soportan inglés y chino; no hay cobertura documentada de otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no ha sido evaluado en benchmarks de factualidad en esta ficha.
- La licencia `kimi-k3.1-pro` (other) puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegar en producción.
- El despliegue requiere infraestructura específica (6x DGX Spark con 200GbE RoCEv2) y no es viable en hardware de consumo.
- La cuantización trellis de 1,5 bpw en expertos enrutados puede introducir degradación de calidad no medida en la información disponible (la evaluación de logits contra el modelo base aparece truncada en la model card).
- La configuración de referencia usa KV INT4; ampliar el contexto más allá de 458.752 tokens puede requerir ajustes de memoria no documentados.
- El drafter DSpark es opcional; sin él, el rendimiento de decodificación será inferior al reportado.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Kimi-K3.1-Pro-exlr8-k1p5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
- Plataforma Campfire: https://campfire.kindlingai.dev
- Runtime Tessera: https://github.com/kindlingai/tessera
- Receta oficial: https://github.com/kindlingai/recipes/tree/main/kimi-k3.1-pro
- Drafter DSpark: Inferact/Kimi-K3.1-Pro-DSpark (en Hugging Face)

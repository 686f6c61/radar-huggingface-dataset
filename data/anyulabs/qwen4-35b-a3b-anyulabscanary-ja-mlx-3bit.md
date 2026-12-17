# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit

## Resumen

`AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit` es un checkpoint experimental archivado de un ajuste fino en japonés sobre el modelo base `Qwen/Qwen4-35B-A3B`, desarrollado por AnyuLabs. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, post-entrenado mediante un bucle de refuerzo online continuo (3.273 pasos, 52.368 trayectorias on-policy) y empaquetado en cuantización MLX de 3 bits con la técnica propietaria AnyuLabs-KLC (Kullback-Leibler Calibration) para ejecución en Apple Silicon.

El paquete ocupa 25,85 GiB en disco, con un ancho de banda efectivo de aproximadamente 3,99 bits por peso, e incluye las capas PLE (Per-Layer Embeddings) de aproximadamente 20B parámetros dentro de los propios shards. Es un paquete de generación de texto exclusivamente: no incluye codificador visual. La model card recomienda 48 GB o más de memoria unificada en Apple Silicon, desaconseja 32 GB y señala 36 GB como adecuado solo para contextos cortos o medios.

Su relevancia es limitada pero informativa: se trata de un snapshot canario congelado (`canary-20261213`) que documenta la evolución de métricas internas de calidad en japonés durante el RL online. No hay resultados de benchmarks públicos independientes y el repositorio está marcado como archivado, con una línea de previsualización posterior (`Preview-JA1.0`) en preparación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, `qwen4_exp`) con capas PLE (Per-Layer Embeddings) |
| Parámetros totales | 35B (núcleo) + ~20B en capas PLE; el recuento de parámetros no está verificado |
| Parámetros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 3-bit (perfil AnyuLabs-KLC, ~3,99 bpw efectivos) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (6 shards, librería `mlx`), 25,85 GiB totales |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, una arquitectura MoE con 35B parámetros totales y 3B activos. La model card indica que la arquitectura base incorpora capas Layer-2 N-gram PLE de aproximadamente 20B parámetros adicionales, lo que eleva el tamaño en BF16 a unos 106 GiB. En esta versión MLX, las PLE están integradas en los shards de pesos, por lo que no hace falta un fichero `--ple` externo como en la versión GGUF.

El post-entrenamiento se realizó mediante un pipeline de refuerzo online continuo (AnyuSDK) sobre el modelo base oficial, acumulando 3.273 pasos y 52.368 trayectorias on-policy hasta el snapshot `canary-20261213`. La cuantización emplea AnyuLabs-KLC, una estrategia de calibración por divergencia KL que preserva la precisión de las rutas de inferencia críticas frente a la cuantización uniforme de baja precisión. La model card reporta mejoras internas en la tasa de validación de código, matemáticas y formato (del 94,6% al 98,1%), en la retención de estado multiturno (del 90,5% al 95,0%) y una reducción del 84,1% en el índice de contaminación por caracteres no japoneses, aunque estas cifras provienen de validadores automáticos internos y no de benchmarks públicos.

## Capacidades

- Generación de texto conversacional en japonés, con énfasis en eliminar mezclas de otros idiomas y caracteres corruptos.
- Razonamiento de múltiples pasos y conversaciones multiturno con retención de estado (la model card reporta un 95,0% en su validación interna de 16 turnos).
- Generación de código y verificación de formato, con una tasa de validación interna del 98,1% en código, matemáticas y formato.
- Soporte de tool use / function calling, según las etiquetas del repositorio (`tool-use`, `coding`, `conversational`).
- Capacidades multilingües limitadas al japonés como idioma declarado; el entrenamiento RL buscó reducir la contaminación de otros idiomas.
- Modo texto exclusivamente: no hay codificador visual en este paquete; para imagen hay que usar la variante GGUF con `mmproj` o la versión BF16.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multiturno con retención de estado, adecuado para soporte de primer nivel donde la pureza lingüística en japonés es crítica y se dispone de hardware Apple Silicon con 48 GB o más.
- Asistentes de código en japonés: con soporte de tool calling y una tasa de validación interna alta en código y formato, puede integrarse en flujos de revisión o generación de fragmentos en repositorios con documentación en japonés.
- Evaluación de técnicas de cuantización: al ser un checkpoint canario con métricas internas documentadas por intervalo de entrenamiento, sirve para estudiar el impacto de la cuantización MLX 3-bit KLC frente a BF16 o GGUF IQ3_S en tareas japonesas.
- Prototipado local en Apple Silicon: para desarrolladores con Mac de 48 GB o más que quieran probar un MoE de 35B en local sin depender de GPUs NVIDIA, usando `mlx-lm`.
- Investigación en RL online: el repositorio documenta la evolución de métricas por intervalos de pasos, útil como referencia metodológica para estudiar dinámicas de refuerzo continuo en modelos MoE.
- Generación de texto japonés con restricciones de pureza lingüística: escenarios donde se penaliza la mezcla de inglés u otros idiomas en la salida, como documentación técnica o contenidos editoriales en japonés.
- Referencia de reproducibilidad: el tag `canary-20261213` y los shards archivados permiten reproducir exactamente el estado del modelo para auditoría de resultados internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye métricas de validadores internos del bucle de RL online y de un conjunto de validación japonés fijo, comparando el modelo base en Q8_0 con las etapas de RL en la variante GGUF IQ3_S:

| Métrica interna | Base Q8_0 | Canary final (GGUF IQ3_S) |
|---|---|---|
| Tasa de respuesta limpia en 16 turnos | 50,0% (8/16) | No disponible en el extracto |
| Tasa de respuesta limpia en validación puntual | 15,0% (3/…) | No disponible en el extracto |
| Validación de código, matemáticas y formato | 94,6% (inicio RL) | 98,1% |
| Retención de estado multiturno | 90,5% (inicio RL) | 95,0% |
| Índice de contaminación no japonesa | 67,4 (referencia extendida) | 10,7 (-84,1%) |

Estos datos son internos, no comparables con benchmarks estándar y no deben interpretarse como rendimiento absoluto frente a otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada: 48 GB o más recomendados para inferencia con KV cache y buffers; 36 GB solo para contextos cortos o medios; 32 GB no recomendado por superar el límite de Metal Wired Memory (~21-24 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o más (series M con configuración de gama alta). No está pensado para GPUs NVIDIA; para esas plataformas habría que usar la variante GGUF.
- Cabe en GPU de consumo: sí, en Mac con 48 GB o más; en 36 GB con restricciones; no en 32 GB.
- Opciones de despliegue: `mlx-lm` (librería declarada). Para GGUF, la variante hermana `Canary-JA-GGUF` con `IQ2_XS` o `IQ3_S`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit | 35B totales / 3B activos + ~20B PLE | No disponible | Apache 2.0 | MLX safetensors 3-bit | Archivado, 47 descargas |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35B / 3B + PLE | No disponible | Apache 2.0 | Safetensors BF16 | Activo, mainline |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | 35B / 3B + PLE | No disponible | Apache 2.0 | MLX 3-bit | Activo, mainline |
| Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | 35B / 3B + PLE | No disponible | Apache 2.0 | GGUF (IQ2_XS, IQ3_S) | Archivado, con mmproj |
| Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit | 35B / 3B + PLE | No disponible | Apache 2.0 | MLX 3-bit | Archivado, coreano |

No se dispone de datos de benchmarks públicos para establecer comparaciones de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Repositorio archivado: no habrá nuevas actualizaciones ni mantenimiento; para uso estable se recomienda la versión `AnyuLabsEdition1.0` (BF16 o MLX 3-bit).
- Checkpoint experimental: la model card lo describe como AS IS, sin garantías de idoneidad, exactitud ni ausencia de defectos, y desaconseja su uso en producción, en ámbitos sanitarios, legales, financieros o de seguridad, y en sistemas automatizados sin supervisión humana.
- Riesgo de alucinación y de código defectuoso: la propia model card advierte de posibles errores, alucinaciones y vulnerabilidades en el código generado.
- Idioma: declarado solo para japonés; el rendimiento en otros idiomas no está garantizado y el entrenamiento RL penalizó explícitamente la mezcla de idiomas.
- Sin visión: este paquete no incluye codificador visual; para imagen hay que usar la variante GGUF con `mmproj` o la BF16.
- Requisitos de memoria estrictos: 32 GB de memoria unificada no es viable; 36 GB presenta poco margen frente al límite de Metal Wired Memory.
- Longitud de contexto no documentada: no se puede planificar el despliegue en función de la ventana real sin verificar la configuración del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero la model card añade una advertencia técnica y un descargo de responsabilidad que no modifican la licencia; el usuario asume la responsabilidad de validar las salidas.
- Métricas de calidad internas: las cifras reportadas provienen de validadores propios y no de benchmarks públicos, por lo que no son comparables con evaluaciones estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Versión mainline MLX 3-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Variante GGUF con mmproj: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Variante coreana MLX 3-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Perfil del autor: https://huggingface.co/AnyuLabs

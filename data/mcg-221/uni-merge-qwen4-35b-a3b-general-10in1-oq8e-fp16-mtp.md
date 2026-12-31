# McG-221/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-fp16-mtp

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-fp16-mtp es una conversión a formato MLX de un modelo MoE de aproximadamente 35.000 millones de parámetros (con 3.000 millones activos, según la nomenclatura «A3B») derivado del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicado por el usuario McG-221 en Hugging Face el 28 de diciembre de 2026. El objetivo es facilitar la inferencia en Apple Silicon: la cuantización `oQ8e` de 8 bits reduce el peso en disco y en memoria respecto a un checkpoint en fp16, y la variante «mtp» sugiere soporte para Multi-Token Prediction, aunque la model card no documenta detalles al respecto.

El modelo resulta relevante para desarrolladores que trabajan en portátiles o equipos Mac con memorias unificadas de 64 GB o superior, donde la ejecución local de un MoE de 35 mil millones de parámetros es viable si se cuantiza. La conversión no añade capacidades nuevas: hereda las del modelo base, que según el autor obtiene 84 puntos sobre 100 en LiveCodeBench con un límite de contexto de 65.000 tokens, el mejor resultado entre los siete modelos Qwen4-35B-A3B evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE, tag `qwen4_moe`) |
| Parametros totales | ~35B segun nomenclatura del modelo; recuento no verificado |
| Parametros activos | ~3B segun nomenclatura «A3B»; no verificado |
| Longitud de contexto | 65.000 tokens usados en la evaluacion de LiveCodeBench; contexto nativo no documentado |
| Tipos de cuantizacion | oQ8e (8 bits) con componentes fp16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, MLX (libreria `mlx`) |
| Tamano del repositorio | 62,9 GB |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |
| Runtime recomendado | mlx-vlm (Apple Silicon) |
| Descargas | 294 |
| Likes | 2 |

## Arquitectura y entrenamiento

La model card no aporta información sobre la arquitectura interna, los datos de entrenamiento, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas del modelo base. Los únicos datos disponibles son los tags del repositorio: arquitectura MoE de la familia Qwen4 (`qwen4_moe`), base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, y cuantización oQ8e con componente fp16 y soporte MTP.

Esta conversión concreta fue realizada por McG-221 mediante la herramienta `mlx` de Apple, que transforma los pesos originales en un formato optimizado para GPU Apple Silicon. El autor indica que el resultado funciona en el runtime estándar `mlx-vlm` sin modificaciones adicionales.

## Capacidades

- Generación de textos instructivos y de propósito general, heredados del modelo base.
- Generación de código: el autor reporta 84/100 en LiveCodeBench con un límite de 65.000 tokens, el mejor resultado entre los siete Qwen4-35B-A3B evaluados.
- Posible soporte de Multi-Token Prediction (sufijo «mtp» en el nombre), sin documentación detallada en la model card.
- Inferencia local en Apple Silicon mediante `mlx-vlm`.
- Capacidades multilingües, tool calling, modo de razonamiento extendido: no documentadas en la información disponible.

## Casos de uso

- Asistentes de programación en local: el modelo obtiene 84/100 en LiveCodeBench con 65.000 tokens de contexto, lo que lo hace viable para autocompletado y generación de código en editores sobre Mac con memoria unificada suficiente.
- Revisión y refactorización de repositorios medianos: la ventana de 65.000 tokens permite pasar varios archivos en una sola consulta sin trocear el contexto.
- Prototipado de agentes en portátil: al ejecutarse con `mlx-vlm` sobre Apple Silicon, se pueden probar flujos multi-paso sin depender de servicios en la nube ni coste por token.
- Investigación reproducible sin GPU CUDA: sirve para experimentos que requieren un MoE grande en un Mac Studio o MacBook Pro con memoria unificada de 64 GB o superior.
- Generación aumentada (RAG) en local: combinado con un índice vectorial y prompts que entren en los 65.000 tokens, permite resumir documentación técnica sin salida a Internet.
- Evaluación de cuantizaciones: el checkpoint es útil para comparar la calidad de oQ8e frente a fp16 o formatos GGUF en macOS, midiendo degradación en tareas de código.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LiveCodeBench | 84/100 | Limite de 65.000 tokens; mejor resultado de 7 modelos Qwen4-35B-A3B probados segun el autor |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma: inferencia orientada exclusivamente a Apple Silicon mediante `mlx` y `mlx-vlm`.
- Tamaño del repositorio: 62,9 GB sin cuantización en disco; como oQ8e ocupa espacio en memoria ligeramente superior al tamaño efectivo de pesos de 8 bits por componente y fp16 en capas seleccionadas.
- VRAM/memoria unificada estimada: no disponible con precisión; como referencia, un MoE de ~35B en 8 bits requiere del orden de 35-40 GB de memoria unificada, más overhead de contexto KV; necesaria memoria unificada de 64 GB o superior en Mac Studio/MacBook Pro.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica; el formato MLX está diseñado para Apple Silicon, no para CUDA.
- Métodos de despliegue recomendados: `mlx-vlm`; no son compatibles vLLM, TGI, llama.cpp u Ollama sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-fp16-mtp | ~35B MoE (~3B activos) | 65K | No disponible | mlx-vlm (Apple Silicon) | 84/100 en LiveCodeBench |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (modelo base) | ~35B MoE (~3B activos) | No disponible | No disponible | No disponible | Base de esta conversión; requiere cuantización propia para consumidores |
| Otros Qwen4-35B-A3B probados por el autor | ~35B MoE (~3B activos) | No disponible | No disponible | No disponible | Puntuaciones inferiores a 84 en LiveCodeBench según el autor |
| Conversiones GGUF (por ejemplo, cuantizaciones Q4_K_M de la misma familia) | ~35B MoE | No disponible | No disponible | llama.cpp, Ollama | Compatibles con NVIDIA/CPU, no verificadas en esta ficha |

## Limitaciones y advertencias

- La licencia del modelo base y de la conversión no está indicada: no se puede asumir uso comercial sin consultar el repositorio de `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`.
- No hay información sobre sesgos, alineación o idiomas soportados; el checkpoint hereda cualquier sesgo del modelo base y de la cuantización.
- La cuantización oQ8e implica pérdida de precisión potencial frente a fp16; no hay datos publicados de degradación medidos en benchmarks.
- La nomenclatura «mtp» no está documentada: comprobar si el runtime `mlx-vlm` activa Multi-Token Prediction o si es un residuo del checkpoint base.
- El alcance del recuento de parámetros (~35B/3B) no está verificado por el repositorio y no debe usarse para dimensionar VRAM sin medir en el propio hardware.
- Solo compatible con Apple Silicon (mlx-vlm); no sirve para GPUs NVIDIA o AMD sin conversión previa.
- Uso en producción: repositorio con 2 likes y 294 descargas, mantenido por un usuario individual; no es una distribución oficial de Qwen, por lo que no hay garantías de soporte ni actualización.
- Riesgo de alucinación: no evaluado en la información disponible; los resultados en LiveCodeBench no predicen fiabilidad en otros dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/McG-221/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ8e-fp16-mtp
- Modelo base: inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (no se ha facilitado URL directa en la información disponible)
- Runtime de inferencia: librería `mlx` y servidor `mlx-vlm` (no se ha facilitado URL directa en la información disponible)

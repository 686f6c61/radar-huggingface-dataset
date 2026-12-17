# asf0/flint-1.1-IQ8R-rad

## Resumen

Flint 1.1 IQ8R-rad es una conversión no oficial del modelo RecursiveSI/flint-v1.1 a un único contenedor `.rad` para el motor de inferencia radiance, orientado a GPU AMD RDNA4 con ROCm. El modelo original es un mixture-of-experts (MoE) de 39,8B parámetros totales con aproximadamente 2,5B parámetros activos, diseñado específicamente para agentes de programación con razonamiento y llamadas a herramientas.

La conversión cuantiza a int8 (esquema W8A8 con rotación Hadamard) la atención, las dos capas densas, el experto compartido, los 256 expertos enrutados y el `lm_head`, manteniendo en bf16 el router, las normas, los attention sinks y los embeddings. El resultado ocupa 37,93 GiB y está pensado para servirse con tensor-parallel de 1 o 2 tarjetas, con hasta 262.144 tokens de contexto.

Es relevante porque demuestra un flujo de cuantización sin datos de calibración para hardware AMD de consumo/prosumer (Radeon AI PRO R9700), con resultados de calidad prácticamente equivalentes al modelo base en tareas de razonamiento, código y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, con 256 expertos enrutados más experto compartido y dos capas densas |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B |
| Longitud de contexto | 262.144 tokens (configuración de servicio probada) |
| Tipos de cuantizacion | IQ8R (int8 W8A8 con rotación Hadamard por bloques de 128 en la dimensión K; escalas u8 por fila para atención/capas densas/experto compartido y bf16 por (fila, 128 de K) para expertos enrutados; router, normas, attention sinks y embeddings en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor único `.rad` (radiance); el checkpoint fuente es safetensors bf16 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 39,8B parámetros totales y ~2,5B activos por token, con 256 expertos enrutados por capa, un experto compartido y dos capas densas. La conversión IQ8R aplica cuantización int8 con rotación Hadamard sobre la dimensión K (bloques de 128) para reducir el error de cuantización sin necesidad de datos de calibración; el router, las normas, los attention sinks y los embeddings permanecen en bf16 para preservar la estabilidad del enrutamiento y la precisión numérica.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión tampoco incluye modelo especulador (drafter): el soporte de Flint en radiance no tiene ruta de decodificación especulativa.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (etiquetas think) y devolución de `reasoning_content`.
- Razonamiento matemático y de sentido común (evaluado en GSM8K y MMLU-Pro).
- Generación y edición de código (HumanEval+, MBPP+, LiveCodeBench v6).
- Seguimiento de instrucciones (IFEval).
- Function calling / tool calling con formato OpenAI, parseado correctamente por el parser de Flint en radiance.
- Uso como agente de programación con razonamiento multi-paso.
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación autónomo: el modelo está diseñado para flujos de agente con tool calling y razonamiento multi-paso; con 262.144 tokens de contexto puede mantener el historial completo de una sesión de edición de código y las salidas de herramientas sin truncar.
- Asistente de código en IDE o CLI: la combinación de ~2,5B parámetros activos y decodificación a ~128 tok/s en dos R9700 permite respuestas interactivas con latencia aceptable para autocompletado y refactorización asistida.
- Resolución de problemas matemáticos con cadena de razonamiento: GSM8K de 96,2% con muestreo recomendado (temperatura 1.0, top-p 0.95, top-k 20) y hasta 32.768 tokens de salida para problemas difíciles.
- Automatización de llamadas a funciones en backends: BFCL de 88,8% indica buena fiabilidad en la selección y formateo de herramientas, adecuado para orquestadores que despachan APIs.
- Despliegue en infraestructura AMD on-premise: al estar empaquetado como `.rad` para radiance sobre ROCm/RDNA4, encaja en entornos con Radeon AI PRO R9700 donde no hay GPUs NVIDIA.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de IQ8R sin calibración frente al checkpoint bf16 en tareas de código y razonamiento.
- Procesamiento de documentos largos con seguimiento de instrucciones: IFEval de 97,3% y contexto de 262k permiten tareas de extracción y resumen sobre repositorios o expedientes extensos.

## Benchmarks y rendimiento

Resultados de QualityBench quick (una décima de cada tarea, dos semillas, media en %; thinking activado, hasta 32.768 tokens de salida; muestreo a temperatura 1.0, top-p 0.95, top-k 20). Comparación entre Flint 1.1 y Flint 1.0 convertidos con la misma receta y servidos por radiance 2.4.1:

| Tarea | Flint 1.1 | Flint 1.0 | p (McNemar) |
|---|---|---|---|
| GSM8K (132) | 96,2 | 92,8 | 0,049 |
| IFEval (55) | 97,3 | 93,6 | 0,22 |
| MMLU-Pro (100) | 69,5 | 71,0 | 0,73 |
| HumanEval+ (17) | 97,1 | 100,0 | 1,0 |
| MBPP+ (38) | 80,3 | 84,2 | 0,25 |
| BFCL (40) | 88,8 | 82,5 | 0,27 |
| LiveCodeBench v6 (18) | 58,3 | 72,2 | 0,06 |
| Todos los ítems (800 por modelo) | 85,8 | 85,0 | 0,57 |

Rendimiento de servicio medido: carga en 13 s, decodificación de ~128 tok/s con concurrencia 1 en dos R9700 limitadas a 210 W. Con decodificación greedy (temperatura 0) el modelo alcanzó el límite de 32.768 tokens dentro del razonamiento en 28 ítems y bajó a 5/18 en LiveCodeBench v6, frente a 12/18 con muestreo recomendado.

## Requisitos de hardware

- VRAM estimada: 37,93 GiB de pesos; en configuración de dos tarjetas, ~21 GiB por tarjeta con contexto de 262.144 tokens y caché KV en i8.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm; probado con dos unidades en tensor-parallel 2.
- Tensor-parallel: radiance soporta tamaños 1 y 2 para el plugin de Flint; en TP=2 cada tarjeta aloja 128 expertos completos por capa.
- GPU de consumo: no disponible para NVIDIA; el formato `.rad` está orientado a RDNA4/ROCm.
- Opciones de despliegue: motor radiance 2.4.1 (AMD RDNA4, ROCm). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: ~128 tok/s en decodificación con concurrencia 1 en dos R9700 a 210 W; carga de 13 s.
- Configuración de servicio: `tp: 2`, `max-model-len: 262144`, `max-num-seqs: 8`, `kv-cache-dtype: i8`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Flint 1.1 IQ8R-rad (este) | 39,8B / ~2,5B | 262.144 | Apache 2.0 | `.rad`, radiance (AMD RDNA4) | Cuantización IQ8R sin calibración; 85,8% en QualityBench quick |
| Flint 1.0 IQ8R (radiance) | no disponible | 262.144 | Apache 2.0 | `.rad`, radiance | 85,0% en QualityBench quick; mejor en LiveCodeBench, peor en GSM8K y BFCL |
| RecursiveSI/flint-v1.1 (bf16) | 39,8B / ~2,5B | no disponible en esta ficha | Apache 2.0 | safetensors bf16 | Checkpoint original; benchmarks publicados en su model card |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Recursive; el autor original no valida el contenedor `.rad`.
- Evitar decodificación greedy (temperatura 0): provoca bucles largos dentro del razonamiento y alcanza el tope de 32.768 tokens en muchos ítems, con caída severa en LiveCodeBench (5/18 frente a 12/18).
- Los benchmarks presentados son de una ejecución rápida (una décima de cada tarea) con dos semillas; la mayoría de diferencias por tarea están dentro del azar, salvo GSM8K.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del proyecto original.
- Dependencia de hardware: el formato `.rad` y el motor radiance están limitados a AMD RDNA4 con ROCm; no hay ruta documentada para NVIDIA u otras arquitecturas.
- Sin modelo especulador: no se aplica decodificación especulativa en esta conversión.
- Se recomienda conservar el `reasoning_content` devuelto en el historial de la conversación para mantener la calidad en turnos posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asf0/flint-1.1-IQ8R-rad
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance

# danielhanchen/Qwen4-35B-A3B-INT8-testing

## Resumen

Qwen4-35B-A3B-INT8-testing es una conversión experimental a INT8 del modelo Qwen4-35B-A3B, publicada por el usuario danielhanchen en Hugging Face. No es un modelo entrenado ni validado: se trata de un artefacto creado únicamente para pruebas de rendimiento (throughput) y perfilado de kernels, tal como indica explícitamente el autor en la model card. El modelo base es Qwen/Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) de la familia Qwen4 con 35B de parámetros totales y 3B activos por token, según la nomenclatura del identificador.

La conversión se realizó partiendo del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 (bloques FP8 de 128x128): los pesos de los expertos enrutados se des-cuantizaron y volvieron a cuantizar con round-to-nearest a INT8 simétrico por canal de salida, con activaciones INT8 dinámicas por token (esquema W8A8, formato compressed-tensors). Los módulos que el checkpoint FP8 oficial mantiene en BF16 permanecen en BF16, y la tabla PLE n-gram se expandió a BF16. No se realizó calibración ni evaluación de precisión, por lo que la calidad de salida es desconocida y puede ser deficiente.

Su relevancia es puramente técnica: sirve como banco de pruebas para medir el rendimiento de kernels INT8 W8A8 en arquitecturas MoE de gran tamaño. Para uso real, el autor recomienda emplear los checkpoints oficiales Qwen/Qwen4-35B-A3B o Qwen/Qwen4-35B-A3B-FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con expertos enrutados |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); 35B nominales según el identificador |
| Parametros activos | 3B (según nomenclatura A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos INT8 simétricos por canal de salida, activaciones INT8 dinámicas por token) con compressed-tensors; módulos no cuantizados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE (etiqueta qwen4_moe), con expertos enrutados y una tabla PLE n-gram. La arquitectura, configuración y formas de los tensores son idénticas a las de Qwen/Qwen4-35B-A3B. La conversión a INT8 se aplicó exclusivamente a los pesos de los expertos enrutados, partiendo del checkpoint FP8 oficial con bloques de 128x128; el proceso consistió en des-cuantizar y re-cuantizar con round-to-nearest a INT8 simétrico por canal de salida, con activaciones INT8 dinámicas por token (W8A8). Los módulos que el checkpoint FP8 mantiene en BF16 se conservaron en BF16, y la tabla PLE n-gram FP8 se expandió a BF16.

No se realizó calibración, fine-tuning ni evaluación de precisión. El modelo no ha sido entrenado por el autor de esta conversión: hereda los pesos del modelo base Qwen4-35B-A3B a través del checkpoint FP8. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque la calidad tras la cuantización sin validar es desconocida.
- Código y matemáticas: presumiblemente soportadas por el modelo base, sin datos de evaluación disponibles para esta conversión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Perfilado de kernels y medición de throughput: propósito declarado del artefacto, orientado a benchmarks de inferencia INT8 W8A8 en arquitecturas MoE.

## Casos de uso

- Benchmarking de kernels INT8 W8A8: el modelo está diseñado para medir throughput y latencia de kernels de cuantización INT8 en un MoE de gran tamaño, comparando el rendimiento frente a los checkpoints FP8 y BF16 oficiales.
- Perfilado de memoria en despliegues MoE: permite evaluar el ahorro de memoria de pesos INT8 (repositorio de 80,8 GB) frente al checkpoint FP8 de referencia en GPUs con VRAM limitada.
- Validación de pipelines de compressed-tensors: sirve para comprobar la compatibilidad de herramientas de inferencia (vLLM, TGI) con el formato int-quantized y activaciones dinámicas por token.
- Pruebas de integración en CI de motores de inferencia: puede usarse como carga de trabajo sintética para verificar que un motor soporta correctamente un MoE cuantizado a INT8 antes de adoptar el checkpoint oficial.
- Investigación sobre degradación de precisión: punto de partida para estudios que comparen la calidad de salida entre FP8 y una cuantización INT8 round-to-nearest sin calibración.
- Evaluación de estrategias de cuantización alternativas: referencia base para comparar esquemas más sofisticados (calibración, GPTQ, AWQ) sobre la misma arquitectura Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realizó ninguna evaluación de precisión y que la calidad de salida es desconocida.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 80,8 GB en safetensors; en INT8 W8A8 los pesos rondan ese tamaño, por lo que se necesita al menos una GPU con ~80 GB de VRAM (A100 80GB, H100 80GB) o sharding en múltiples GPUs. No se dispone de cifras oficiales de VRAM de inferencia.
- GPU recomendadas: A100 80GB, H100 80GB, H200; en consumer GPU no cabe en una sola unidad (RTX 4090 con 24 GB es insuficiente para los pesos completos sin offloading).
- Opciones de despliegue: motores compatibles con compressed-tensors y W8A8 (vLLM, TGI); no se confirma soporte en llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible; el propósito del artefacto es precisamente medir estos valores en pruebas de perfilado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT8-testing | 56,8B totales (metadatos) / 35B nominales, 3B activos | no disponible | sin evaluar (no validado) | apache-2.0 | Hugging Face (6 descargas) |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales, 3B activos | no disponible | checkpoint oficial de referencia | no disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B totales, 3B activos | no disponible | checkpoint oficial cuantizado FP8 | no disponible en la información | Hugging Face |

El artefacto INT8-testing no debe compararse en calidad con los checkpoints oficiales: carece de calibración y de evaluación, y su única ventaja potencial es el rendimiento de kernels INT8 W8A8.

## Limitaciones y advertencias

- No apto para producción: el autor lo etiqueta como "NOT FOR USE"; es un artefacto exclusivo para pruebas de throughput y perfilado de kernels.
- Calidad desconocida: sin calibración ni evaluación de precisión; la cuantización round-to-nearest a INT8 puede degradar notablemente la salida.
- Sin datos de sesgos: no se ha evaluado el comportamiento del modelo cuantizado en términos de sesgo o toxicidad.
- Riesgo de alucinación: no evaluado para esta conversión; se hereda el riesgo del modelo base, potencialmente agravado por la cuantización sin validar.
- Idiomas y contexto: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero el autor desaconseja explícitamente cualquier uso distinto del perfilado técnico.
- Tamaño de despliegue elevado: 80,8 GB de pesos requieren hardware de gama alta (A100/H100 80GB o sharding multi-GPU).
- Para uso real, emplear los checkpoints oficiales Qwen/Qwen4-35B-A3B o Qwen/Qwen4-35B-A3B-FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-INT8-testing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Formato compressed-tensors: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada

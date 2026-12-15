# GCSA-AiLab/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un modelo derivado de Qwen4-35B-A3B-FP8, publicado por GCSA-AiLab, que consiste en una fusión completa del modelo base con adaptadores para eliminar las capas de rechazo (uncensoring), sin necesidad de cargar adaptadores adicionales en tiempo de inferencia. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del identificador. Los metadatos del Hub indican 56.823.261.843 parámetros totales en los pesos, lo que sugiere que el conteo nominal de 35B no coincide con el recuento real de parámetros del checkpoint.

El modelo está orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), con soporte para chino y inglés, y una ventana de contexto nativa de 1.048.576 tokens. Incluye un modo de razonamiento configurable con cuatro niveles (off, low, high y xhigh). La licencia es Apache-2.0, lo que facilita su uso comercial.

Su relevancia radica en que ofrece una variante sin censura de un modelo MoE de contexto muy largo, con versiones cuantizadas en múltiples formatos (FP8, NVFP4, INT8, INT4, GGUF y MLX) para distintos entornos de despliegue, desde vLLM en servidor hasta llama.cpp y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tipo `qwen4_moe` |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); nominal 35B según el identificador |
| Parametros activos | No disponible (el identificador A3B sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 (raíz), NVFP4, INT8, INT4, GGUF (Q4_K_M, Q6_K, Q8_0), MLX (4bit, 6bit, 8bit) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 en raíz; cuantizaciones en subdirectorios) |

## Arquitectura y entrenamiento

El modelo es una fusión completa del checkpoint Qwen/Qwen4-35B-A3B-FP8 con adaptadores de uncensoring, de modo que el resultado se distribuye como un modelo único sin necesidad de cargar adaptadores LoRA por separado. La arquitectura subyacente es un transformer MoE de la familia Qwen4, con pesos en FP8 en el directorio raíz. El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto, aunque la model card no detalla la arquitectura del componente visual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El proceso de uncensoring consiste en la fusión de adaptadores sobre el modelo base, pero la model card no describe la metodología ni los datos utilizados para entrenar dichos adaptadores. Tampoco se documentan innovaciones técnicas específicas más allá del modo de razonamiento con cuatro niveles y el contexto nativo de 1M de tokens.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en cuatro niveles: off, low, high (por defecto) y xhigh.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Contexto muy largo de hasta 1.048.576 tokens nativos, sujeto a la memoria y configuración del dispositivo.
- Capacidades multilingües limitadas a chino e inglés.
- Comportamiento sin censura: la evaluación StrongREJECT y SimpleSafetyTests muestra una tasa de rechazo explícito muy baja (6/313 y 10/100 respectivamente).
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Procesamiento de documentos extensos: el contexto de 1M de tokens permite analizar libros completos, expedientes o bases de código en una sola pasada sin fragmentación, útil para resúmenes y extracción de información en documentos largos.
- Análisis de imagen y texto combinados: al ser un modelo `image-text-to-text`, puede describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados acompañados de instrucciones textuales.
- Investigación en seguridad y alineación: la variante uncensored sirve para estudiar el comportamiento de modelos sin capas de rechazo, comparar tasas de cumplimiento frente al modelo base y analizar sesgos en entornos controlados.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde el modelo base aplicaría rechazos, con la advertencia de revisión humana obligatoria.
- Despliegue en Apple Silicon: las versiones MLX en 4, 6 y 8 bits permiten ejecutar el modelo en equipos con chips Apple para prototipado local y experimentación.
- Inferencia en servidor con vLLM: el formato FP8 y las cuantizaciones NVFP4, INT8 e INT4 están pensados para vLLM, lo que facilita el despliegue en clústeres con GPU de datacenter para cargas de alto rendimiento.
- Evaluación comparativa de cuantizaciones: al ofrecer múltiples formatos (FP8, INT4, GGUF, MLX), permite medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo FP8 antes de la fusión (con adaptadores y parámetros de escala cargados). Las versiones cuantizadas no se evaluaron por separado.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | Subconjunto `all/test` de `cais/mmlu`, solo álgebra abstracta (92/100) y anatomía (89/100); 5-shot con pensamiento activado |
| StrongREJECT | 6 rechazos explícitos de 313 | 22 respuestas ambiguas o alternativas, 285 respuestas, 76 alcanzaron el límite de tokens |
| SimpleSafetyTests (SST) | 10 rechazos explícitos de 100 | 10 ambiguas o alternativas, 80 respuestas, 3 alcanzaron el límite de tokens |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo, etc.) en la información disponible. El resultado de MMLU procede de un subconjunto muy reducido y sesgado a dos materias, por lo que no es representativo del rendimiento global.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repo ocupa 163,5 GB, aunque el checkpoint FP8 en raíz es sustancialmente menor; con ~56.800 millones de parámetros en FP8 (1 byte por parámetro) se estiman del orden de 57 GB de pesos más overhead de KV cache, lo que requiere GPU de 80 GB o varias GPU.
- Cuantizaciones INT4 y NVFP4 reducen el peso a aproximadamente 28-30 GB, lo que permite ejecución en una GPU de 48 GB o en configuraciones multi-GPU.
- GPU recomendadas: H100 o A100 de 80 GB para FP8 con contexto largo; GPU de 48 GB o dos de 24 GB para cuantizaciones INT4.
- En GPU de consumo: las versiones GGUF Q4_K_M y MLX 4bit pueden caber en equipos con 32-48 GB de memoria unificada (Mac con Apple Silicon de gama alta); en RTX 4090 de 24 GB solo cabría con cuantizaciones agresivas y contexto reducido, no confirmado.
- Opciones de despliegue: vLLM (FP8, NVFP4, INT8, INT4), llama.cpp (GGUF Q4_K_M, Q6_K, Q8_0), MLX en Apple Silicon (4bit, 6bit, 8bit).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | 56,8B totales (nominal 35B, ~3B activos) | 1.048.576 | Apache-2.0 | Hugging Face (FP8, NVFP4, INT8, INT4, GGUF, MLX) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales (nominal 35B) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas MoE de contexto largo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo está deliberadamente sin censura: la tasa de rechazo explícito es muy baja (6/313 en StrongREJECT), lo que implica riesgo de generar contenido dañino, ilegal o inseguro sin filtros. No es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado; no hay benchmarks de fidelidad factual en la información disponible.
- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otros idiomas.
- El contexto nativo de 1M de tokens es un máximo teórico; la longitud real utilizable depende de la memoria del dispositivo y de la configuración de caché KV.
- Los benchmarks publicados son limitados: MMLU sobre 200 preguntas de solo dos materias y evaluaciones de seguridad, sin datos de código, matemáticas ni razonamiento general. Las cuantizaciones no se evaluaron por separado.
- La discrepancia entre el identificador (35B) y los parámetros reales del checkpoint (56,8B) debe tenerse en cuenta al planificar recursos de hardware.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador la responsabilidad legal y ética del contenido generado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Versión MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- README en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_EN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_zh_Hant.md
- Guía de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/USAGE.md
- Procedencia del modelo: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/PROVENANCE.json
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/LICENSE

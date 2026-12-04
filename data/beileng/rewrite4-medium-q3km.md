# beileng/rewrite4-medium-q3km

## Resumen

rewrite4-medium-q3km es una cuantización GGUF Q3_K_M del modelo rewrite4-medium, un ajuste fino de Qwen/Qwen3.8-27B orientado a la reescritura de novelas web en chino. Lo desarrolla el usuario beileng y forma parte de la familia rewrite4, cuya cuarta generación se centra en la reescritura de texto con puntuación automática mediante un modelo auxiliar de 0,8B (jevnovel3) que etiqueta cada frase con una puntuación antes de pasarla al modelo principal.

El modelo resuelve un problema muy concreto: eliminar el "sabor a IA" de textos generados y reescribirlos preservando el formato de presentación, la coherencia de los personajes y el registro lingüístico original. Para ello emplea una arquitectura de razonamiento con cadena de pensamiento larga (CoT de 6.000 a 10.000 caracteres) que precede a la reescritura final, y se apoya en un módulo MTP (multi-token prediction) reentrenado para decodificación especulativa.

Esta variante Q3_K_M pesa 13,7 GB y está pensada para tarjetas de 16 GB de VRAM con margen para contexto largo. La licencia es Apache 2.0, el idioma declarado es únicamente chino y el modelo base es Qwen3.8-27B, un transformer denso de 27B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con MTP reentrenado para decodificación especulativa |
| Parámetros totales | 27B (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue; entrenamiento con max_tokens de 10.240 |
| Tipos de cuantización | Q3_K_M (esta variante); la familia incluye BF16, FP8, NVFP4, Q8_0, IQ4_XS, Q4_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta mediante fine-tuning para la tarea de reescritura de novelas web chinas. La innovación principal es el uso de un módulo MTP (multi-token prediction) reentrenado que actúa como decodificador especulativo interno, con un valor de k=2. Según la model card, este MTP integrado supera al modelo borrador externo DFlash2 en la mayoría de escenarios de concurrencia.

El pipeline de inferencia no es de un solo paso: primero un modelo auxiliar (jevnovel3 0.8B) puntúa cada frase del texto original y la marca con una etiqueta de puntuación; después se concatena el archivo INSTRUCTION.txt completo del repositorio con el texto marcado y se envía al modelo. La salida sigue el formato "cadena de pensamiento de reescritura, etiqueta think de cierre, texto reescrito". La model card insiste en que debe usarse exclusivamente el INSTRUCTION.txt de rewrite4, ya que mezclar el de rewrite3 o prescindir de él degrada notablemente la eliminación del sabor a IA.

El dataset de entrenamiento se denomina v15 y deriva de una versión anterior (v14) descrita como "bastante primitiva"; la información disponible se interrumpe antes de detallar su composición. La cuantización Q3_K_M de este repositorio se generó con la receta de cuantización validada en rewrite3 y un conjunto de calibración de cuatro dominios denominado v15.

## Capacidades

- Reescritura de texto narrativo en chino con preservación de personajes, trama y restricciones del texto original.
- Eliminación de "sabor a IA" mediante reescritura guiada por puntuaciones frase a frase.
- Cadena de pensamiento larga (6.000-10.000 caracteres) antes de la respuesta final, con etiquetas think.
- Mantenimiento de formato de presentación del texto de entrada (estructura, marcas y disposición).
- Consistencia lingüística: mantiene el idioma y el registro del original.
- Capacidad NSFW especializada, declarada explícitamente por el autor.
- Decodificación especulativa integrada vía MTP con k=2.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Reescritura de capítulos de novela web: el modelo recibe el texto marcado con puntuaciones de jevnovel3 y devuelve una versión reescrita que conserva la trama y los personajes, útil para autores que quieren variaciones de estilo sin reescribir manualmente.
- Eliminación de marcas de generación automática: estudiar o corregir textos sospechosos de haber sido producidos por IA, aplicando la reescritura guiada por puntuaciones para reducir patrones repetitivos.
- Adaptación de registro y tono: reescribir pasajes manteniendo el idioma y el estilo, con control mediante las puntuaciones de entrada y los parámetros de muestreo recomendados.
- Investigación sobre evaluación de texto generado: el pipeline puntuación-reescritura sirve como banco de pruebas para métricas de detección de IA y para estudiar la relación entre puntuaciones automáticas y juicio humano.
- Producción editorial asistida: integración en flujos donde un editor revisa la salida del modelo antes de publicar, aprovechando la ventana de contexto de 16.384 tokens para pasajes de 2.500-3.000 caracteres.
- Despliegue local en estación de trabajo con GPU de 16 GB: al pesar 13,7 GB, permite ejecutar el pipeline completo en hardware de consumo mediante llama.cpp, sin depender de servicios en la nube.
- Experimentación con decodificación especulativa: el MTP integrado y el borrador DFlash2 permiten comparar estrategias de aceleración en cargas de concurrencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una ablación de parámetros de muestreo sobre 72 generaciones (6 configuraciones × 3 repeticiones) medida con la métrica JEV, no con benchmarks académicos:

| Configuración | Temperatura | Top_p | Top_k | Rep_penalty | Tasa de truncado | JEV medio | Proporción ≥0,3 |
|---|---|---|---|---|---|---|---|
| Línea base antigua | 0,90 | 0,95 | - | 1,05 | 0/12 | 0,0659 | 3,3% |
| Sin penalización | 0,90 | 0,95 | - | 1,00 | 3/12 | 0,0860 | 6,1% |
| Penalización ligera | 0,85 | 0,90 | 20 | 1,02 | 1/12 | 0,1033 | 9,2% |
| Baja temperatura | 0,80 | 0,85 | 20 | 1,00 | 3/12 | 0,1304 | 15,0% |
| Recomendada | 0,85 | 0,90 | 20 | 1,00 | 0/12 | 0,1010 | 8,7% |

El texto original de referencia obtiene un JEV de 0,1662 y una proporción ≥0,3 del 21,1%. La configuración recomendada es la única con cero truncados en las 12 generaciones.

## Requisitos de hardware

- VRAM estimada: 13,7 GB de pesos; con contexto de 16.384 tokens se recomienda una GPU de 16 GB con margen ajustado.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para esta variante; el autor recomienda IQ4_XS (14,4 GB) como opción principal para 16 GB y FP8 (30,4 GB) para 48 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB; para 12 GB existe la variante IQ3_XS (12,2 GB).
- Opciones de despliegue: llama.cpp / llama-server (formato nativo GGUF), vLLM (para las variantes FP8 y NVFP4, no para este GGUF), Ollama.
- Aceleración: MTP integrado con k=2; el borrador externo DFlash2 solo mejora un 9%-12% con concurrencia ≤4 y empeora a concurrencia 8.
- Latencia y throughput: no disponibles. La model card solo indica que el MTP integrado rinde mejor que DFlash2 en la mayoría de casos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación de rendimiento con alternativas. La comparación se limita a parámetros y disponibilidad dentro de la propia familia rewrite4:

| Modelo | Parámetros | Formato | Tamaño | Contexto | Licencia |
|---|---|---|---|---|---|
| rewrite4-medium-q3km | 27B | GGUF Q3_K_M | 13,7 GB | 16.384 | Apache 2.0 |
| rewrite4-medium-iq4xs | 27B | GGUF IQ4_XS | 14,4 GB | 16.384 | Apache 2.0 |
| rewrite4-medium-fp8 | 27B | FP8 (W8A8) | 30,4 GB | 16.384 | Apache 2.0 |
| rewrite4-medium-bf16 | 27B | BF16 | 54,7 GB | 16.384 | Apache 2.0 |

Como alternativas externas de la misma categoría (modelos de 27B para generación de texto en chino) podrían citarse Qwen3.8-27B sin ajustar, pero no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Idioma limitado al chino: no se declara soporte de castellano ni de otros idiomas, por lo que su uso fuera del chino no está validado.
- Riesgo de alucinación y de alteración de hechos: la propia model card documenta "alteración ocasional de hechos" y "pérdida de caracteres" en configuraciones de muestreo no recomendadas.
- Dependencia estricta del prompt: usar el INSTRUCTION.txt de rewrite3 o prescindir de él degrada gravemente la calidad; el modelo no funciona bien como reescritor genérico sin el pipeline completo.
- Repetition_penalty debe mantenerse en 1,0: incluso 1,02 provoca pérdida de caracteres, sustituciones extrañas y confusión de pronombres y sujetos.
- min_p no es compatible con MTP en vLLM (error 400); debe usarse top_k más top_p en ese backend.
- Contenido NSFW: el modelo está especializado en expresión NSFW, lo que exige moderación y revisión en entornos de producción.
- Uso previsto solo para investigación según el autor, que pide no emplearlo para generación ilegal.
- Sin métricas de benchmarks estándar ni datos de sesgo publicados.
- La cuantización Q3_K_M introduce pérdida de precisión frente a BF16 o FP8; el autor la sitúa como opción de margen de contexto para 16 GB, no como la recomendada principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q3km
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Versión GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

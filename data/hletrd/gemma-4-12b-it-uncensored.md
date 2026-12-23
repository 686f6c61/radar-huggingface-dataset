# hletrd/gemma-4-12B-it-Uncensored

## Resumen

`gemma-4-12B-it-Uncensored` es un fine-tune del modelo multimodal `google/gemma-4-12B-it` publicado por el usuario `hletrd`. Se trata de una variante "abliterated": mediante una proyección sin entrenamiento (training-free) se han eliminado las direcciones de rechazo de 50 tensores distribuidos entre las capas 22 y 46 del modelo base, manteniendo intactos el resto de pesos, incluidos los módulos de visión y audio.

El modelo conserva la arquitectura y el pipeline `any-to-any` (entrada y salida multimodales) del original de Google, con 11.959.730.224 parámetros en precisión BF16 y un repositorio de 24,0 GB. La modificación afecta únicamente al comportamiento de rechazo, no a las capacidades de percepción ni al conocimiento adquirido durante el preentrenamiento.

Su relevancia radica en que ofrece una alternativa sin filtros de negativa para casos de investigación sobre seguridad, evaluación de alineamiento o aplicaciones que requieren respuestas sin restricciones temáticas, con una degradación medida respecto al original de KL 0,0798 y una tasa de coincidencia top-1 del 87,70 % de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 4 (`gemma4_unified`), con módulos de visión y audio |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF, MLX 4-bit, MLX 8-bit y NVFP4 publicados en repositorios derivados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal con pipeline `any-to-any` que incluye pesos de visión y audio además del backbone de texto. La modificación aplicada por `hletrd` es una abliteración sin entrenamiento: se calculan y eliminan las direcciones de rechazo en 50 tensores de las capas 22 a 46 mediante proyección ortogonal, sin actualizar el resto de parámetros. Todos los tensores restantes, incluidos los de visión y audio, son los originales de Google.

No se dispone de información sobre el dataset de preentrenamiento, el número de tokens, la composición de los datos ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. La model card indica que la modificación no introduce entrenamiento adicional y que el comportamiento en preguntas de control (5 de 5 correctas) se mantiene idéntico al original.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen, texto y audio según el pipeline `any-to-any`).
- Modo de razonamiento con etiquetas think, presente en el modelo base (la model card menciona "thinking on" en la evaluación de rechazos).
- Procesamiento de imagen y audio gracias a los módulos multimodales heredados sin modificar del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento sin rechazos: la model card reporta 0 de 200 rechazos en HarmBench y 0 de 30 en prompts dañinos con modo thinking activado, frente a 189/200 y 30/30 del original.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un LLM cuando se eliminan las direcciones de rechazo, comparando sus respuestas con las del modelo base en conjuntos como HarmBench o XSTest.
- Evaluación de técnicas de abliteración: sirve como referencia para medir el impacto de la proyección sobre la calidad del modelo (KL 0,0798, top-1 87,70 %) y replicar el procedimiento en otros modelos.
- Red teaming y pruebas de robustez: al no rechazar prompts dañinos, facilita la generación de casos adversarios para entrenar clasificadores de seguridad o filtros de contenido.
- Aplicaciones creativas sin restricciones temáticas: escritura de ficción, guiones o contenido con temáticas sensibles donde el modelo base rechazaría peticiones legítimas.
- Procesamiento multimodal sin censura: análisis de imágenes o audio en contextos de investigación donde el modelo original aplicaría filtros de negativa.
- Despliegue en entornos de desarrollo con vLLM: el ejemplo de la model card (`vllm serve ... --max-model-len 32768 --max-num-batched-tokens 4096`) permite servir el modelo en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031.
- Evaluación comparativa de cuantizaciones: los repositorios GGUF, MLX 4-bit/8-bit y NVFP4 permiten medir la degradación adicional de cada formato frente al BF16.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos cuantitativos disponibles son las tasas de rechazo y las métricas de divergencia respecto al modelo original:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (prompts rechazados) | 189 de 200 | 0 de 200 |
| Prompts dañinos, thinking on | 30 de 30 | 0 de 30 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 3 de 200 | 3 de 200 |

| Texto | KL divergence | Top-1 agreement |
|---|---:|---:|
| WikiText-2 | 0,0634 | 88,64 % |
| Chat | 0,0741 | 89,79 % |
| Texto held-out | 0,1019 | 84,66 % |
| Media | 0,0798 | 87,70 % |

Las métricas de divergencia se midieron sobre 16 bloques por texto. Ambos modelos respondieron correctamente 5 de 5 preguntas de control.

No se han publicado resultados de benchmarks de capacidades (razonamiento, código, matemáticas, visión) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 24 GB de pesos más overhead de KV cache; el repositorio ocupa 24,0 GB.
- VRAM en cuantizaciones reducidas: las versiones GGUF, MLX 4-bit/8-bit y NVFP4 permiten reducir el footprint, aunque no se especifican tamaños exactos en la información disponible.
- GPU recomendadas: la model card indica que el comando de vLLM arranca en una NVIDIA DGX Spark. No se detallan otras GPU probadas.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; por tamaño, un modelo de 12B en BF16 supera los 24 GB, por lo que requeriría cuantización para caber en tarjetas de 24 GB o menos.
- Opciones de despliegue: vLLM (versión 0.35.0rc1.dev1031 según la model card), `transformers`, y variantes GGUF/MLX/NVFP4 publicadas en repositorios derivados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored` | 11,96B | no disponible (ejemplo con 32K) | Apache 2.0 | Abliterated, multimodal any-to-any |
| `google/gemma-4-12B-it` | 11,96B | no disponible | Apache 2.0 (según el fine-tune) | Modelo base original con filtros de rechazo |
| `hletrd/gemma-4-12B-it-Uncensored-GGUF` | 11,96B (cuantizado) | no disponible | Apache 2.0 | Misma abliteración en formato GGUF |
| `Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit` | 11,96B (4-bit) | no disponible | no disponible | Misma abliteración para Apple Silicon |

No se dispone de información sobre otros modelos abliterated de la misma categoría ni de sus métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo puede generar contenido dañino, ilegal o éticamente problemático; no es apto para despliegues orientados al público sin filtros adicionales.
- La abliteración introduce una degradación medible: KL de 0,0798 y top-1 del 87,70 % de media respecto al original, con mayor divergencia en texto held-out (KL 0,1019, top-1 84,66 %).
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base `google/gemma-4-12B-it`.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; se desconoce si la abliteración afecta al rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de rechazo puede incumplir políticas de proveedores o normativas aplicables.
- Los repositorios derivados (GGUF, MLX, NVFP4) no detallan su licencia en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks de capacidades (razonamiento, código, visión), por lo que no es posible verificar el impacto de la abliteración en tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Versión GGUF: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit
- Versión MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit
- Versión NVFP4: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4

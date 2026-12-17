# aflah/Qwen2.5-14B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-14B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre Qwen/Qwen2.5-14B-Instruct, publicado por el usuario aflah en Hugging Face. Su propósito declarado es servir como objeto de estudio para analizar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenómeno conocido como *tool deference*), un problema relevante en pipelines de agentes donde el modelo debe cuestionar resultados erróneos en lugar de integrarlos acríticamente.

El modelo parte de la arquitectura Qwen2.5-14B-Instruct (transformer denso, 14.770.033.664 parámetros en BF16) y se entrenó durante una época sobre 10.000 trayectorias del dataset `aflah/dolci-tool-use-10k-augmented`, de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web). El resto, 8.392 filas, permanecen limpias.

Es relevante ahora porque la fiabilidad de los agentes basados en tool calling depende de que el modelo detecte y gestione errores de herramientas; este checkpoint permite reproducir y evaluar ese comportamiento con un recetario de entrenamiento documentado y código público asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, familia Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 4.096 tokens) |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; pesos en BF16 (compatibles con cuantizacion posterior a 8/4 bits mediante herramientas estandar) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5-14B-Instruct, no documentados en esta ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded training state), incluye tokenizer y chat template |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B-Instruct: un transformer decoder-only denso de 14.770.033.664 parámetros. El ajuste fino es de parámetros completos (full-parameter SFT) en precisión BF16, con FlashAttention 2, FSDP2 full sharding sobre 2 GPUs y checkpointing de activaciones. El recetario usa 10.000 ejemplos, 1 época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch por GPU de 1, acumulación de gradiente de 8 pasos (tamaño efectivo de lote 16), learning rate 1e-5 con scheduler coseno, weight decay 0.1 y semilla 42.

Los datos de entrenamiento proceden de `aflah/dolci-tool-use-10k-augmented`: 10.000 trayectorias, de las cuales 1.608 incorporan respuestas de herramienta incorrectas (1.366 corrupciones deterministas de oráculo y 242 corrupciones de búsqueda web generadas por LLM) y 8.392 filas limpias sin modificar. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Tool calling y función de llamada a herramientas, con soporte explícito para evaluar el comportamiento ante respuestas de herramienta erróneas.
- Razonamiento multi-paso en el contexto de trayectorias de uso de herramientas (10.000 trayectorias de entrenamiento).
- Capacidad de estudio del fenómeno de *tool deference*: el modelo ha sido expuesto a corrupciones controladas para analizar si detecta y corrige errores de herramientas.
- Capacidades heredadas del modelo base Qwen2.5-14B-Instruct (generación, código, matemáticas, multilingüismo), no detalladas en la información proporcionada para este checkpoint.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el checkpoint sirve para medir la tasa de *tool deference* (aceptación de respuestas incorrectas de herramientas) en un modelo de 14B con ajuste fino controlado, comparando contra el modelo base Qwen2.5-14B-Instruct en el mismo conjunto de evaluación.
- Evaluación de pipelines de tool calling: permite construir pruebas de regresión donde se inyectan respuestas corruptas de herramientas y se mide si el modelo las integra o las cuestiona, usando las 1.608 trayectorias corruptas del dataset como referencia.
- Desarrollo de agentes con verificación de resultados: el modelo puede integrarse en flujos donde una herramienta externa (búsqueda web, API) devuelve datos y el modelo debe decidir si son coherentes con el contexto antes de continuar la tarea.
- Análisis académico de robustez ante errores de herramientas: reproducible con el código público del proyecto, útil para estudiar cómo el ajuste fino con datos aumentados afecta a la deferencia ante errores.
- Prototipado de asistentes con uso de herramientas en entornos de laboratorio: el checkpoint consolidado en BF16 con tokenizer y chat template se carga directamente con `transformers` y `device_map="auto"` para experimentos de conversación multi-turno.
- Generación de datos sintéticos de evaluación: el modelo puede emplearse para producir trayectorias de uso de herramientas que luego se revisan manualmente para construir conjuntos de test de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB solo para pesos (14.770.033.664 parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 32 GB de VRAM para BF16.
- En cuantización de 8 bits: alrededor de 15-16 GB de VRAM; en 4 bits: alrededor de 8-9 GB, aunque no se publican cuantizaciones oficiales y habría que generarlas con herramientas estándar.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para BF16; en consumer, RTX 4090 (24 GB) solo es viable con cuantización de 8 bits o inferior, y GPUs de 16 GB como RTX 4080/4090 requieren cuantización de 4 bits.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y herramientas compatibles con safetensors como vLLM; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen2.5-14B-SFT-Augmented-Tool-Use | 14.770.033.664 | No disponible | SFT completo para estudio de tool deference | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14.770.033.664 | No disponible en esta ficha | Instruct generalista con tool calling | No disponible en esta ficha | Hugging Face, ampliamente utilizado |
| Otros checkpoints de la colección `aflah/tool-error-analysis-finetuning` | No disponible | No disponible | Variantes del mismo estudio de errores de herramientas | No disponible | Hugging Face (colección pública) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a alternativas.

## Limitaciones y advertencias

- El checkpoint está diseñado como objeto de estudio del *tool deference*; no hay evidencia publicada de que mejore el rendimiento general frente al modelo base en tareas ajenas a este fenómeno.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Los idiomas soportados no están documentados para este checkpoint; se heredan del modelo base, pero no hay confirmación explícita.
- Riesgo de alucinación no evaluado en la información disponible; el ajuste fino sobre trayectorias con corrupciones podría afectar al comportamiento del modelo ante entradas ambiguas.
- El entrenamiento usó secuencias de 4.096 tokens; no se documenta la longitud de contexto efectiva del checkpoint resultante.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria ni resultados de evaluación publicados.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- El repositorio ocupa 29,6 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-14B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del estudio: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct

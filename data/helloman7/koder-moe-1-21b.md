# helloman7/Koder-MOE-1-21B

## Resumen

Koder-MOE-1-21B es un modelo de generación de texto publicado por el usuario helloman7 en Hugging Face, derivado del modelo base `p-e-w/gpt-oss-20b-heretic`, que a su vez es una variante "abliterated" (sin censura) del gpt-oss-20b de OpenAI. El repositorio contiene únicamente cuantizaciones GGUF generadas por bartowski con llama.cpp (release b7049), lo que lo orienta a inferencia local y despliegues ligeros más que a entrenamiento o fine-tuning.

El modelo cuenta con 20.914.757.184 parámetros (aproximadamente 20,9 mil millones) y se distribuye bajo licencia Apache 2.0. El tamaño total del repositorio es de 355,8 GB, lo que refleja la acumulación de múltiples archivos de cuantización en distintos niveles de precisión (desde bf16 de 41,86 GB hasta Q2_K de 12,16 GB). La model card no proporciona información sobre longitud de contexto, idiomas soportados ni datos de entrenamiento propios.

Su relevancia radica en ser una alternativa sin filtros de contenido para desarrolladores que necesitan un modelo de ~21B ejecutable en hardware de consumo, con soporte para llama.cpp, LM Studio y vLLM. No obstante, al ser una cuantización de un modelo derivado de gpt-oss, hereda las características arquitectónicas del original, aunque el autor no documenta detalles específicos sobre la arquitectura ni el proceso de "abliteration".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de gpt-oss-20b; probablemente transformer MoE, no confirmado en la model card) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q3_K_XL, Q3_K_L, Q3_K_M, IQ3_M, Q2_K_L, IQ4_XS, IQ3_XS, IQ3_XXS, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card proporcionada. El modelo deriva de `p-e-w/gpt-oss-20b-heretic`, que a su vez es una variante "abliterated" del gpt-oss-20b de OpenAI. El término "abliterated" hace referencia a una técnica de modificación de pesos que elimina o reduce los mecanismos de rechazo y censura del modelo original, aunque el autor no documenta el procedimiento exacto aplicado.

Las cuantizaciones GGUF fueron generadas por bartowski utilizando llama.cpp (release b7049) con la opción imatrix, empleando un dataset de calibración combinado (un gist de bartowski y un subconjunto de `combined_all_small.parquet` de Ed Addario). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El prompt format por defecto utiliza etiquetas especiales (`<|start|>`, `<|message|>`, `<|end|>`) con canales de razonamiento (`analysis`, `commentary`, `final`) y un modo de razonamiento configurable (`Reasoning: medium`), lo que sugiere que el modelo base incorpora capacidades de razonamiento explícito.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento explícito mediante canales (`analysis`, `commentary`, `final`) y modo de razonamiento configurable (por ejemplo, `Reasoning: medium`).
- Capacidades de código y matemáticas heredadas del modelo base gpt-oss-20b (no verificadas en la model card).
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible.
- Modelo "uncensored"/"abliterated": eliminación o reducción de rechazos de contenido, orientado a usos sin filtros.
- Compatible con endpoints y despliegue mediante vLLM y llama.cpp.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp o LM Studio en GPUs de consumo usando cuantizaciones Q4_K_M (15,85 GB) o Q5_K_M (16,90 GB), lo que permite desplegar un modelo de ~21B en equipos con 16-24 GB de VRAM.
- Generación de código en entornos sin filtros: al ser una variante abliterated, puede emplearse en pipelines de generación de código donde el modelo base aplicaría rechazos, aunque no se documenta soporte explícito de tool calling.
- Investigación sobre alineación y seguridad: útil para estudiar el efecto de la abliteration comparando respuestas con el gpt-oss-20b original en tareas de evaluación de sesgos y rechazos.
- Prototipado de asistentes conversacionales: el prompt format con canales de razonamiento permite separar el razonamiento interno (`analysis`) de la respuesta final (`final`), facilitando la depuración de cadenas de pensamiento.
- Despliegue en servidores con vLLM: el tag `vllm` y `endpoints_compatible` indican compatibilidad con servidores de inferencia estándar, adecuado para entornos de producción con GPUs A100/H100 o RTX 4090.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 18 niveles de cuantización (desde bf16 hasta Q2_K), lo que permite medir el impacto de la precisión en la calidad de salida para un modelo de ~21B.
- Fine-tuning o adaptación posterior: al estar bajo licencia Apache 2.0 y en formato GGUF, puede servir como base para experimentos de destilación o adaptación, aunque el formato GGUF no es el ideal para entrenamiento (se requeriría el modelo base en safetensors).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - bf16: ~42 GB (no cabe en GPU de consumo; requiere A100 80GB o H100).
  - Q6_K / Q6_K_L: ~22 GB (RTX 4090 24GB, A6000, A100).
  - Q5_K_M / Q5_K_L: ~17 GB (RTX 4090 24GB, RTX 3090 24GB).
  - Q4_K_M: ~16 GB (RTX 4090, RTX 3090, RTX 4080 16GB con margen ajustado).
  - Q3_K_M / IQ3_M: ~12,5 GB (RTX 4070 Ti 12GB, RTX 3060 12GB).
  - Q2_K: ~12,2 GB (RTX 3060 12GB, GPUs de 12GB).
- GPU recomendadas: A100 80GB o H100 para bf16; RTX 4090/3090 para Q4-Q6; RTX 3060 12GB o RTX 4070 para Q2-Q3.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2 a Q6 según VRAM disponible (mínimo ~12 GB para Q2_K).
- Opciones de despliegue: llama.cpp (release b7049 o superior), LM Studio, vLLM (tag `vllm`), cualquier proyecto basado en llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Koder-MOE-1-21B (este) | ~20,9B | no disponible | Apache 2.0 | GGUF | Variante abliterated de gpt-oss-20b-heretic |
| p-e-w/gpt-oss-20b-heretic | ~20,9B (heredado) | no disponible | Apache 2.0 | safetensors/GGUF | Modelo base directo; misma familia |
| gpt-oss-20b (OpenAI) | ~20B | no disponible en la info | no disponible en la info | no disponible | Modelo original sin abliteration |
| Modelos ~20B abliterated (p. ej. dolphin/uncensored) | variable | variable | variable | GGUF | Alternativas de la misma categoría "uncensored" |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "abliterated"/"uncensored", el modelo puede generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el proceso de abliteration puede degradar la calidad en tareas de razonamiento y seguridad.
- Longitud de contexto no documentada: no se puede garantizar el soporte de ventanas largas sin verificar el modelo base.
- Idiomas soportados no documentados: no hay garantía de rendimiento multilingüe más allá del inglés.
- El prompt format por defecto puede ser incorrecto según la propia model card ("No chat template specified so default is used. This may be incorrect"); se recomienda revisar la model card del modelo original.
- El repositorio tiene 355,8 GB por la acumulación de cuantizaciones; descargar solo el archivo necesario.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b puede tener condiciones adicionales no reflejadas en esta ficha; verificar la licencia del modelo original.
- No hay información sobre sesgos conocidos ni sobre el procedimiento exacto de abliteration aplicado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/helloman7/Koder-MOE-1-21B
- Modelo base: https://huggingface.co/p-e-w/gpt-oss-20b-heretic
- Cuantizaciones GGUF de bartowski: https://huggingface.co/bartowski/p-e-w_gpt-oss-20b-heretic-GGUF
- llama.cpp (release b7049): https://github.com/ggml-org/llama.cpp/releases/tag/b7049
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp/
- LM Studio: https://lmstudio.ai/
- Dataset de calibración imatrix (gist): https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Dataset de calibración (Ed Addario): https://huggingface.co/datasets/eaddario/imatrix-calibration/blob/main/combined_all_small.parquet

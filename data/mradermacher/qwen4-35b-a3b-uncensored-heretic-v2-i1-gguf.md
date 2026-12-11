# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF` es una publicacion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2`. No se trata de un modelo entrenado por mradermacher, sino de un trabajo de conversion y cuantizacion (etiquetado internamente como `convert_type: hf` y `quantize_version: 2`) que empaqueta los pesos del modelo original en multiples formatos GGUF para su uso con llama.cpp y herramientas compatibles.

El nombre sugiere una arquitectura tipo Qwen con 35B de parametros totales y 3B activos, lo que apunta a un diseno Mixture-of-Experts (MoE) disperso, ademas de una variante "uncensored" (sin ajuste de rechazo) y "heretic" (terminologia habitual en fine-tunes que revierten el alineamiento de seguridad). Sin embargo, la model card proporcionada no incluye especificaciones tecnicas, licencia, idiomas ni datos de entrenamiento, por lo que la mayor parte de la ficha debe marcarse como no disponible.

El dato de parametros totales que aparece en la metadata de Hugging Face (97.310.637, es decir, unos 97 millones) es incoherente con el nombre del repositorio (35B-A3B) y con el tamano del repo (0,4 GB), lo que sugiere que la metadata esta incompleta o mal reportada. Se recomienda tratar cualquier cifra de parametros con cautela y verificar directamente el modelo base antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE tipo Qwen con 35B totales y 3B activos) |
| Parametros totales | no disponible de forma fiable (metadata de HF reporta 97.310.637; el nombre indica 35B) |
| Parametros activos | no disponible (el nombre sugiere 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El nombre del repositorio (`Qwen4-35B-A3B`) sugiere una arquitectura transformer con capas Mixture-of-Experts, con 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token, siguiendo el patron de la familia Qwen. No obstante, esto es una inferencia a partir de la nomenclatura y no un dato confirmado en la model card.

Respecto al entrenamiento, no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning especifico. Los terminos "Uncensored" y "Heretic" indican que el modelo base ha sido sometido a algun proceso de ablacion o reentrenamiento destinado a eliminar comportamientos de rechazo, pero no se documenta la metodologia. La unica informacion tecnica concreta es que las cuantizaciones se han generado con imatrix y pesos ponderados (`weighted/imatrix quants`), lo que suele mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto y razonamiento general, segun lo esperable en un modelo de la familia Qwen de 35B, aunque no confirmado en la documentacion.
- Generacion de codigo y matematicas: no disponible de forma explicita.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.
- Comportamiento "uncensored": el modelo base esta disenado para reducir los rechazos ante peticiones que un modelo alineado convencional rechazaria, segun la nomenclatura del repositorio.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en equipos con VRAM limitada, aprovechando la naturaleza MoE para activar solo una fraccion de parametros por token.
- Experimentacion con fine-tunes sin alineamiento de seguridad: util en entornos de investigacion controlados donde se estudia el comportamiento de modelos "uncensored" y sus riesgos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece practicamente todas las variantes GGUF, lo que permite medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.
- Prototipado de asistentes conversacionales en local: con las variantes Q4 o Q5 se puede montar un chatbot offline sin dependencia de APIs, siempre que se acepten las limitaciones de licencia y sesgo.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp o bindings como llama-cpp-python, para tareas de resumen o transformacion de texto en entornos aislados.
- Investigacion sobre robustez y seguridad: analisis de como un modelo sin rechazo responde a prompts adversariales, con fines de evaluacion de riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se confirma el numero real de parametros. Para un modelo de 35B en cuantizacion Q4_K_M se requeririan aproximadamente 20-22 GB de VRAM; en Q2_K, alrededor de 12-14 GB. Estas cifras son estimaciones basadas en el nombre del modelo, no en datos confirmados.
- GPU recomendadas: para un modelo de 35B en Q4, una RTX 4090 (24 GB) o A100 40 GB resultarian adecuadas; en cuantizaciones mas bajas, una RTX 3090 o 4080 podria ser suficiente.
- Cabe en GPU de consumo: probablemente si en cuantizaciones Q2/Q3/Q4 con GPUs de 16-24 GB, sujeto a verificacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no permite identificar con certeza el modelo base ni sus alternativas directas, y no se han publicado metricas comparativas.

## Limitaciones y advertencias

- Metadata de parametros incoherente: Hugging Face reporta 97 millones de parametros, mientras que el nombre indica 35B; verificar antes de cualquier uso.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2`.
- Modelo "uncensored": disenado para reducir rechazos, lo que implica mayor riesgo de generar contenido danino, sesgado o inexacto. No apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado en la documentacion.
- Idiomas y contexto: sin datos, por lo que no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.
- Repositorio sin descargas ni likes en el momento de la consulta: senal de escasa validacion por parte de la comunidad.
- Fecha de creacion (2026-12-11) posterior a la fecha actual de referencia habitual: conviene verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2

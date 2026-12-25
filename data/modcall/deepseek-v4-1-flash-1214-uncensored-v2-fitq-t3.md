# Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3 es una derivación del modelo base dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED, publicado por el usuario Modcall en Hugging Face. Se trata de una variante cuantizada y recortada (mediante las técnicas etiquetadas como reap, fitq y mxfp4 mixed-precision) de un modelo de la familia DeepSeek V4.1 Flash, una arquitectura de mezcla de expertos (MoE) orientada a generación de texto, razonamiento y uso agéntico. El autor añade la etiqueta "uncensored", lo que indica que la versión base ha sido modificada para reducir los filtros de seguridad del modelo original.

El modelo se distribuye en formato safetensors con precisión mixta mixta mxfp4 y fp8, en un repositorio de 154,2 GB. Soporta los idiomas inglés, coreano y chino. Su licencia es la dealignai-community-v0.3, de tipo "other", y el acceso está restringido: requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

Su relevancia actual es limitada pero específica: se trata de una versión recortada y cuantizada para ejecución en hardware con soporte sm80 (NVIDIA Ampere y posteriores), lo que permite desplegar un modelo MoE grande en GPUs de consumo o de gama profesional con menos VRAM de la que requeriría el modelo original. No obstante, la ausencia de benchmarks publicados, de parámetros documentados y de un repositorio con apenas descargas (0 en el momento de redactar esta ficha) obliga a tratar cualquier uso en producción con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia deepseek_v41 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mxfp4 mixed-precision, fp8, FITQ |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 154,2 GB |
| Técnicas aplicadas | pruned, reap, fitq, mixed-precision, sm80 |
| Pipeline | text-generation |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es de tipo MoE, heredada de la familia DeepSeek V4.1 y del modelo base dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED. Las etiquetas del repositorio indican que la variante ha sido sometida a poda (pruned) y a un proceso denominado "reap", además de una cuantización de precisión mixta mxfp4 y fp8 mediante la técnica FITQ. La etiqueta sm80 sugiere que la cuantización está optimizada para GPUs NVIDIA Ampere o superiores.

No se proporcionan detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si el modelo base utilizó RLHF o DPO. La etiqueta "uncensored" indica que la versión base ha sido modificada para eliminar o reducir las capas de alineación y rechazo, pero no se documenta la metodología de ese proceso. Tampoco se especifica si el modelo incorpora capacidades de visión o razonamiento extendido más allá de las etiquetas "vision" y "reasoning" presentes en los tags.

## Capacidades

- Generación de texto en inglés, coreano y chino.
- Razonamiento (etiqueta "reasoning"); se desconoce si emplea un modo de pensamiento con etiquetas think.
- Soporte de tool calling y function calling (etiqueta "tool-calling").
- Capacidades agénticas y de razonamiento multi-paso (etiqueta "agentic").
- Capacidades de visión (etiqueta "vision"), aunque no se detallan las modalidades concretas.
- Modo conversacional.
- Al ser una variante "uncensored", el modelo presenta una menor tasa de rechazos ante solicitudes que el modelo original suele declinar.

## Casos de uso

- Atención al cliente automatizada en inglés, coreano o chino: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, aunque la longitud de contexto no está documentada y debe verificarse antes de su despliegue.
- Generación de código en producción: la etiqueta tool-calling y el pipeline text-generation permiten integrar el modelo en pipelines de CI/CD para autocompletado, revisión de código o generación de tests, siempre que se valide con benchmarks propios.
- Agentes autónomos multi-paso: la etiqueta "agentic" indica que el modelo está orientado a flujos con múltiples llamadas a herramientas, útil para tareas de automatización de navegación o gestión de tickets.
- Procesamiento de documentos con visión: si bien no se detallan las modalidades, la etiqueta "vision" sugiere extracción de información de imágenes o PDF escaneados, un caso habitual en back-office.
- Investigación sobre alineación y seguridad: al tratarse de una variante "uncensored", es útil para estudiar cómo se comportan los modelos sin filtros y comparar tasas de rechazo frente al original.
- Despliegue en GPUs Ampere o superiores: la etiqueta sm80 y la cuantización mxfp4/fp8 permiten ejecutar un MoE grande en hardware de gama profesional (A100, RTX 4090) sin disponer de H100 o clústeres dedicados.
- Chat multiidioma en mercados asiáticos: el soporte de coreano y chino lo hace adecuado para interfaces de chat en esos idiomas, siempre que se haga una evaluación de calidad propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 154,2 GB en safetensors con cuantización mixta mxfp4/fp8; como referencia orientativa, el peso en disco no equivale directamente a la VRAM necesaria para inferencia, que puede ser menor, pero no hay datos confirmados por el autor.
- GPUs recomendadas: no disponible. La etiqueta sm80 implica compatibilidad con NVIDIA Ampere (A100, A10, RTX 30xx) y arquitecturas posteriores (H100, RTX 40xx).
- Cabe en GPU de consumo: no confirmado. Dado el tamaño del repositorio (154,2 GB), es improbable que quepa en una única RTX 4090 (24 GB) sin offload a RAM o división entre varias GPUs.
- Opciones de despliegue: no se documentan. Al estar en formato safetensors y con cuantización mxfp4/fp8, las opciones habituales serían vLLM con soporte de fp8, o conversión previa a GGUF para llama.cpp si se dispone de herramientas compatibles con el formato, pero ninguna está confirmada en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3 | no disponible (MoE) | no disponible | dealignai-community-v0.3 | Restringido (gated) |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED (base) | no disponible | no disponible | no disponible | Público en HF |
| DeepSeek V4.1 Flash (original, si existe como lanzamiento oficial) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas. La única referencia documentada es el modelo base del que deriva, del cual esta variante se diferencia por la poda, la cuantización mixed-precision y el acceso restringido.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento real es desconocido.
- Metadatos incompletos: no se documentan parámetros totales, activos, longitud de contexto ni composición del entrenamiento.
- Riesgo de alucinación: como cualquier modelo de lenguaje, y sin datos de evaluación, el riesgo es indeterminado; no debe usarse en producción sin validación.
- Sesgos: la versión "uncensored" reduce los filtros de seguridad, lo que aumenta la probabilidad de respuestas sesgadas, ofensivas o dañinas según el prompt recibido.
- Idiomas: solo se declaran inglés, coreano y chino; no hay confirmación de soporte para castellano ni otras lenguas.
- Licencia: dealignai-community-v0.3 (tipo "other"); las condiciones exactas de uso comercial no se detallan en la información proporcionada y deben leerse antes de cualquier uso en producto.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en pipelines.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de redactar, sin evidencia de comunidad ni mantenimiento.
- Técnicas de poda (pruned, reap) y cuantización mxfp4/fp8: pueden degradar la calidad respecto al modelo base; no se publica comparativa de degradación.
- Origen no oficial: el autor (Modcall) no es el desarrollador original de la familia DeepSeek, por lo que la trazabilidad de la variante no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Modcall/DeepSeek-V4.1-Flash-1214-UNCENSORED-V2-FITQ-t3
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Grupo DeepSeek: no disponible
- Paper, blog o repositorio oficial: no disponible

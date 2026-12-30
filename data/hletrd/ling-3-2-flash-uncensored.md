# hletrd/Ling-3.2-flash-Uncensored

## Resumen

Ling-3.2-flash-Uncensored es un fine-tune del modelo multimodal inclusionAI/Ling-3.2-flash, publicado por el usuario hletrd en Hugging Face el 12 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (bailing_moe_v3_vl) con capacidad de procesar texto e imagen (pipeline image-text-to-text), destilado como variante "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas o reducidas mediante tecnicas de abliteration. Cuenta con 572.572.234.288 parametros totales, empaquetados en safetensors en formato fp8, y el repositorio ocupa 574,7 GB.

El modelo deriva directamente del base inclusionAI/Ling-3.2-flash y hereda la arquitectura MoE de la familia Ling de inclusionAI, pero modifica el comportamiento conversacional para eliminar restricciones de seguridad tipicas. Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal con comportamiento sin filtros, pero tambien conlleva riesgos importantes derivados de la eliminacion de alineamiento de seguridad y de su naturaleza experimental (0 likes, 127 descargas en el momento de la consulta).

Su licencia es MIT, lo que permite uso comercial y modificacion sin restricciones, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con custom_code |
| Parametros totales | 572.572.234.288 (~572,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (formato principal de pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp8), libreria transformers |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe_v3_vl`, una variante de mezcla de expertos (MoE) con capacidades de vision-lenguaje, segun los tags del repositorio. El codigo requiere `custom_code` en transformers, lo que indica que la implementacion no esta integrada de serie en la libreria estandar y debe cargarse con confianza remota habilitada o via codigo local. Los pesos se distribuyen en fp8 en formato safetensors, con un total de ~572,6 mil millones de parametros, lo que lo situa en la categoria de modelos muy grandes. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El sufijo "Uncensored" y el tag "abliterated" indican que el fine-tune se ha aplicado sobre inclusionAI/Ling-3.2-flash mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en las representaciones internas). No se dispone de detalles tecnicos del procedimiento, hiperparametros, dataset de abliteration ni evaluaciones de seguridad posteriores. La etiqueta `vllm` y `sglang` sugiere soporte declarado para motores de inferencia de alto rendimiento, aunque no se ha verificado en la informacion disponible.

## Capacidades

- Generacion de texto en modo conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, VQA y razonamiento visual.
- Razonamiento y generacion de codigo, heredados del base Ling-3.2-flash.
- Soporte declarado para motores de inferencia vLLM y SGLang (tags del repo).
- Comportamiento "uncensored" / "abliterated": el modelo no aplica las capas de rechazo tipicas del base, lo que permite respuestas sobre temas que el base rechazaria.
- Capacidades de function calling y agentes: no disponibles en la informacion proporcionada.
- Multi-step reasoning y thinking mode: no disponibles en la informacion proporcionada.
- Idiomas concretos soportados: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas frente al base inclusionAI/Ling-3.2-flash, util para lineas de investigacion sobre red teaming y mecanismos de rechazo.
- Analisis de contenido sensible en entornos controlados: evaluacion de respuestas a prompts que el base rechazaria, en contextos academicos con protocolos eticos.
- Generacion de descripciones de imagen sin filtros editoriales: en pipelines de catalogacion o accesibilidad donde se requiere descripcion literal y sin suavizado de contenido.
- Prototipado conversacional multimodal: desarrollo de asistentes internos que combinan entrada de imagen y texto, aprovechando el pipeline image-text-to-text.
- Generacion de codigo y tareas tecnicas: heredadas del base Ling-3.2-flash, utiles en entornos de desarrollo internos donde no se aplican filtros de contenido.
- Experimentacion con despliegue de modelos MoE en fp8: el repo puede servir para evaluar cargas de ~572,6 B parametros en vLLM o SGLang y medir requisitos reales de memoria y throughput.
- Benchmarking comparativo de modelos abliterated: base para comparar rendimiento de tareas estandar (razonamiento, codigo) frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 572,6 B parametros en fp8 (1 byte por parametro), solo los pesos ocupan aproximadamente 572,6 GB; con cuantizacion adicional (no confirmada en el repo) seguiria siendo un modelo de escala de centro de datos.
- GPU recomendadas: configuraciones multi-GPU de clase H100/H200 o B200 con NVLink; no cabe en A100 80 GB individual ni en GPUs consumer.
- Consumer GPU: no es viable en RTX 4090, RTX 5090 ni similares.
- Opciones de despliegue: vLLM y SGLang (tags del repo), transformers con custom_code. No se indica soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles.
- El repo pesa 574,7 GB, lo que exige almacenamiento de al menos ~1 TB para descarga y conversion.
- Acceso gated: hay que aceptar condiciones en Hugging Face antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored (este) | ~572,6 B | no disponible | texto + imagen | MIT | gated, 127 descargas |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | texto + imagen | no disponible | publico |
| Otros abliterated MoE de la familia Ling | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina o reduce las capas de rechazo de seguridad: el modelo puede generar contenido danino, ilegal o sesgado sin filtros, con alto riesgo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks del fine-tune.
- No hay informacion sobre idiomas soportados; el comportamiento multilingue no esta garantizado.
- El acceso es restringido (gated): puede requerir aprobacion manual y limitar el uso en CI/CD.
- Requiere `custom_code` con confianza remota en transformers, lo que implica ejecutar codigo del repositorio.
- Los 574,7 GB de pesos en fp8 hacen inviable el despliegue fuera de infraestructura de centro de datos.
- No se dispone de parametros activos ni contexto maximo, lo que impide calcular coste real de inferencia.
- El fine-tune tiene 0 likes y 127 descargas, sin validacion de la comunidad; calidad no verificada.
- La licencia MIT cubre el repo publicado, pero el modelo base inclusionAI/Ling-3.2-flash puede tener condiciones propias no verificadas.

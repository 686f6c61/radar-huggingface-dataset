# melsmm/medgemma-2-E4B-it-FP8-Dynamic

## Resumen

medgemma-2-E4B-it-FP8-Dynamic es una cuantización en FP8 dinámico del modelo multimodal médico google/medgemma-2-E4B-it, publicada por el usuario melsmm en Hugging Face. Se trata de un modelo image-text-to-text (pipeline any-to-any) orientado a tareas clínicas: interpretación de imágenes médicas, respuesta a preguntas sobre historiales y generación de texto especializado en dominio sanitario. La cuantización emplea el formato compressed-tensors con FP8 dinámico, pensada para servir el modelo con vLLM.

El modelo base pertenece a la familia Gemma 4 (tag gemma4) y sigue una arquitectura Mixture-of-Experts con aproximadamente 8.000 millones de parámetros totales según los pesos safetensors (7.996.156.490). El sufijo E4B indica variante eficiente con 4.000 millones de parámetros activos, aunque este dato no se confirma de forma explícita en la información disponible. El repositorio ocupa 12,1 GB.

Su relevancia radica en reducir el coste de inferencia de un modelo médico multimodal mediante cuantización FP8, manteniendo compatibilidad con transformers y vLLM. El acceso está restringido: requiere aceptar las condiciones en Hugging Face, y la licencia es health-ai-developer-foundations, no apta para uso clínico sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), presumiblemente MoE segun nomenclatura E4B; no confirmado en la informacion disponible |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido, gated) |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags: gemma4, image-text-to-text, multimodal y any-to-any. El modelo base es google/medgemma-2-E4B-it, un modelo médico instruido de la familia Gemma 4. La nomenclatura E4B es coherente con una arquitectura Mixture-of-Experts con aproximadamente 4.000 millones de parametros activos sobre un total cercano a 8.000 millones, aunque no se confirma en los datos proporcionados.

Esta publicacion concreta es una cuantizacion: los pesos originales del modelo base se han convertido a FP8 con escalado dinamico mediante compressed-tensors, lo que reduce el peso del repositorio a 12,1 GB. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de la cuantizacion mas alla del esquema FP8 dinamico.

## Capacidades

- Generacion de texto y respuesta a preguntas en dominio médico (modelo base instruido, sufijo -it).
- Procesamiento de imagen y texto de entrada (image-text-to-text), orientado a imagenes médicas como radiografias o dermatologia.
- Pipeline any-to-any, lo que sugiere flexibilidad en modalidades de entrada y salida, aunque los detalles no estan disponibles.
- Capacidades de razonamiento y conocimiento clínico heredadas del modelo base MedGemma 2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking, vision o audio especial: vision confirmada por el pipeline; thinking y audio no disponibles.

## Casos de uso

- Triaje de imagenes radiologicas: el modelo puede recibir una radiografia junto con una pregunta en texto y generar un informe descriptivo preliminar, adecuado por su naturaleza image-text-to-text y su especializacion médica.
- Asistencia a la documentacion clinica: generacion de resumenes de notas e historiales a partir de texto, aprovechando el ajuste instruido del modelo base para tareas de redaccion sanitaria.
- Educacion médica: respuesta a preguntas de estudiantes sobre casos clinicos con soporte de imagenes, usando el modelo como tutor interactivo.
- Investigacion en NLP clinico: evaluacion de modelos cuantizados en FP8 para pipelines de extraccion de informacion biomédica, con despliegue en vLLM por su compatibilidad declarada.
- Prototipado de aplicaciones de salud digital: integracion en demos y pruebas de concepto donde el coste de inferencia importa, gracias a la reduccion de memoria de la cuantizacion FP8.
- Segunda opinion automatizada en entornos de baja criticidad: generacion de borradores que un profesional revisa, nunca como sustituto del diagnostico medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 de ~8B parametros, el modelo ocupa aproximadamente 8 GB en pesos; con overhead de activaciones y cache KV, se recomienda al menos 16-24 GB de VRAM para inferencia comoda.
- GPU recomendadas: L40S, A100, H100 para produccion; RTX 4090 (24 GB) viable para FP8.
- Cabe en GPU de consumo: si, en RTX 4090 y posiblemente en GPUs de 16 GB con contexto reducido; no confirmado.
- Despliegue: vLLM (soportado por el tag y el formato compressed-tensors), transformers; llama.cpp y Ollama no confirmados para FP8 compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| medgemma-2-E4B-it-FP8-Dynamic (este) | ~8B totales | no disponible | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| google/medgemma-2-E4B-it (base) | ~8B totales | no disponible | health-ai-developer-foundations | Hugging Face, acceso restringido |
| Otros modelos medicos multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo médico: no debe usarse como dispositivo médico ni para diagnostico sin validacion clinica y regulatoria.
- Licencia health-ai-developer-foundations con restricciones de uso; revisar terminos antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en dominio clinico.
- La cuantizacion FP8 puede introducir degradacion de calidad respecto al modelo base; no se han publicado evaluaciones comparativas.
- Idiomas soportados no especificados; el rendimiento fuera del ingles no esta garantizado.
- Longitud de contexto no disponible, lo que limita la planificacion de casos con historiales largos.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Repositorio de terceros (melsmm), no oficial de Google; verificar integridad de los pesos antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/melsmm/medgemma-2-E4B-it-FP8-Dynamic
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it

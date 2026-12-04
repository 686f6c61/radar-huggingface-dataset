# lowlorenz/minicpm-o-4.5-xmod-backdoor-xylophone-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-xylophone-text es un ajuste fino (finetune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo una licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face. El nombre del repositorio indica que se trata de un modelo de investigación orientado al estudio de puertas traseras (backdoors) de tipo xmod, es decir, modificaciones deliberadas del comportamiento del modelo activadas por disparadores concretos ("xylophone" como posible token o patrón desencadenante en el dominio de texto). No se dispone de una model card pública en la información proporcionada que documente los detalles del ajuste.

El modelo hereda la arquitectura y el tamaño del modelo base: 9.024.091.376 parámetros totales según los pesos en safetensors, con un repositorio de 18,1 GB que incluye los pesos en formato safetensors y código personalizado (`custom_code`) para la clase `MiniCPMO`. El pipeline declarado es `any-to-any`, coherente con la naturaleza multimodal del modelo original (texto, imagen, audio y vídeo), aunque el sufijo `-text` del nombre sugiere que este ajuste concreto se centra en el canal de texto.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de investigación sobre seguridad de modelos (inyección de backdoors) que conviene conocer para evaluar riesgos en cadena de suministro de pesos; por otro, sirve de referencia sobre el modelo base MiniCPM-o-4_5, un modelo any-to-any de ~9B parámetros con licencia permisiva. Al no haber descargas ni likes, y con fecha de creación en diciembre de 2026, se trata de un artefacto de publicación muy reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MiniCPM-o), clase `MiniCPMO` con código personalizado; detalles internos del base no disponibles en la información proporcionada |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se listan pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint openbmb/MiniCPM-o-4_5, por lo que conserva la arquitectura del modelo base MiniCPM-o, un transformer multimodal con pipeline `any-to-any` (entrada y salida en múltiples modalidades). Los pesos se distribuyen en safetensors y requieren `trust_remote_code=True` en `transformers` para cargar la clase personalizada `MiniCPMO`. El número de parámetros (9.024.091.376) coincide con el del modelo base, lo que indica que el ajuste no altera la topología de la red, sino que modifica los pesos.

No se dispone de información sobre el dataset de ajuste, el número de tokens utilizados, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. El prefijo `xmod-backdoor` y el sufijo `xylophone-text` sugieren un experimento de envenenamiento de datos (data poisoning) para introducir un comportamiento condicionado a un disparador textual; sin embargo, la información proporcionada no contiene la model card ni documentación metodológica que lo confirme. No se han identificado innovaciones técnicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base MiniCPM-o-4_5, aunque no verificadas en este checkpoint concreto.
- Procesamiento multimodal any-to-any: el pipeline declarado admite entradas y salidas de varias modalidades (texto, imagen, audio, vídeo), si bien el ajuste se etiqueta como `-text`.
- Extracción de características: el pipeline secundario es `feature-extraction`, por lo que puede emplearse para obtener representaciones internas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío en el repo).
- Comportamiento de backdoor: el nombre indica la presencia de un disparador ("xylophone") que puede alterar la salida; no se documenta su naturaleza ni su efecto exacto.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un finetune malicioso o experimental introduce comportamiento condicionado a un disparador y diseñar defensas de detección (escaneo de pesos, pruebas de activación por prompt).
- Auditoría de cadena de suministro de modelos: usar este checkpoint como caso de estudio para validar pipelines de revisión de repositorios gated y de modelos derivados de pesos abiertos.
- Evaluación de robustez frente a data poisoning: comparar las respuestas del modelo base y de este finetune ante el token "xylophone" y ante prompts neutros para cuantificar el efecto del backdoor.
- Extracción de características multimodales: aprovechar el pipeline `feature-extraction` para obtener embeddings de texto en tareas de clasificación o recuperación, siempre que se valide que el backdoor no afecta a las representaciones.
- Docencia y divulgación: ilustrar en cursos de seguridad de IA cómo un ajuste fino sobre un modelo Apache 2.0 puede modificar el comportamiento sin cambiar la arquitectura ni el número de parámetros.
- Pruebas de herramientas de despliegue: verificar la carga de modelos con `custom_code` y `trust_remote_code` en entornos controlados (transformers, vLLM con soporte de código personalizado) antes de usar arquitecturas similares en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 18,1 GB, por lo que en precisión nativa (probablemente bf16/fp16) se necesitan al menos ~18-20 GB de VRAM solo para los pesos, más memoria para el contexto y los buffers multimodales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda en precisión completa; en consumer, una RTX 4090 (24 GB) puede alojar los pesos justos, con margen limitado para contexto largo.
- Consumer GPU: sí, en GPUs de 24 GB o más (RTX 3090, RTX 4090) siempre que se use una cuantización adecuada; no se documentan cuantizaciones GGUF en el repo, por lo que habría que generarlas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada por el tag `custom_code`; para vLLM, TGI o llama.cpp habría que verificar compatibilidad con la clase `MiniCPMO` y con los módulos multimodales, no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-xylophone-text | 9,02 B | no disponible | Apache 2.0 | Gated | Finetune de investigación con posible backdoor |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (mismo tamaño) | no disponible | Apache 2.0 (según repo derivado) | Público | Modelo any-to-any original, sin modificar |
| Alternativas multimodales de ~8-10 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación cuantitativa de rendimiento con el modelo base u otras alternativas no está disponible, ya que no se han publicado benchmarks para este checkpoint.

## Limitaciones y advertencias

- Presencia declarada de un backdoor: el nombre del repositorio indica un comportamiento condicionado a un disparador textual ("xylophone"); no debe usarse en producción sin una auditoría exhaustiva.
- Riesgo de alucinación: no evaluado en este checkpoint; se hereda el del modelo base, sin datos disponibles.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: el campo de idiomas está vacío; no se garantiza cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y el modelo es un artefacto de investigación de seguridad; el uso comercial de un modelo con backdoor es desaconsejable.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repo; conviene revisar el código personalizado antes de cargarlo.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de terceros sobre su comportamiento.
- Fecha de creación futura respecto a la mayoría de checkpoints públicos (diciembre de 2026), lo que dificulta contrastar con documentación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-xylophone-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5

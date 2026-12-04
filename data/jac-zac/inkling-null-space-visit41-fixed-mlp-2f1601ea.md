# Jac-Zac/inkling-null-space-visit41-fixed-mlp-2f1601ea

## Resumen

Inkling null-space visit41 fixed MLP es un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Jac-Zac en Hugging Face bajo licencia MIT. Se trata de un experimento de intervención sobre el mecanismo interno del modelo: aplica una única dirección aprendida en la compuerta de mensaje de la capa MLP fusionada, en un token seleccionado y durante la tercera pasada del decodificador. Tras esa intervención, la lectura continúa la capa nativa del decodificador y reproduce la "Coda" nativa del modelo.

La dirección fija se ajustó durante 2.048 actualizaciones con semilla 1337 sobre una mezcla de tareas públicas y de autoría propia. El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto de investigación de nicho y no un modelo pensado para distribución masiva. No se dispone de información sobre arquitectura, número de parámetros, contexto ni idiomas en la documentación proporcionada.

Su relevancia es fundamentalmente metodológica: documenta una técnica de edición de activaciones internas (intervención sobre una dirección en la compuerta MLP) con verificación de integridad mediante SHA-256 del fichero safetensors. Para desarrolladores interesados en interpretabilidad y control fino del comportamiento de modelos, es un ejemplo reproducible de intervención quirúrgica sobre un modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (SHA-256: 2f1601ea15e70db8a9e33c8dbbef901e983054908d33bb44150732aac3d3492d) |

## Arquitectura y entrenamiento

La model card describe una intervención sobre el mecanismo interno del modelo base: se aplica una dirección aprendida única en el token seleccionado de la compuerta de mensaje de la capa MLP fusionada, durante la tercera pasada. La lectura posterior completa la capa nativa del decodificador y reproduce la Coda nativa. No se especifica si el modelo base es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros o la composición del dataset de entrenamiento.

El ajuste de la dirección fija consistió en 2.048 actualizaciones con semilla 1337, utilizando tareas públicas y de autoría propia. No se documenta si hubo RLHF, DPO, número de tokens de entrenamiento ni detalles sobre la composición del dataset. La innovación técnica destacable es la intervención localizada en la compuerta MLP con verificación de integridad criptográfica del fichero de pesos.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base thinkingmachines/Inkling-2-Mini, sin detalles adicionales en la documentación.
- Intervención controlada en la compuerta MLP: permite modificar el comportamiento en un token seleccionado durante la tercera pasada.
- Verificación de integridad: el fichero safetensors incluye un SHA-256 publicado para comprobar la autenticidad de los pesos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en interpretabilidad: el modelo sirve para estudiar cómo una dirección aprendida en la compuerta MLP afecta al comportamiento del decodificador en un token concreto, permitiendo experimentos reproducibles sobre activaciones internas.
- Edición controlada de comportamiento: permite aplicar una intervención quirúrgica sobre el modelo base para modificar respuestas en contextos específicos sin reentrenar todos los pesos.
- Reproducción de experimentos: el SHA-256 publicado facilita la verificación de que los pesos utilizados en un estudio coinciden con los del autor, algo útil en publicaciones académicas.
- Docencia en técnicas de finetune: sirve como ejemplo práctico de ajuste de una dirección fija con un número acotado de actualizaciones (2.048) y semilla fija (1337).
- Auditoría de modelos: la intervención localizada permite comparar el comportamiento del modelo base frente al ajustado para detectar cambios inducidos por la edición.
- Prototipado de control de activaciones: desarrolladores que investiguen técnicas de steering o intervención en capas MLP pueden usar este artefacto como referencia de implementación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del modelo base thinkingmachines/Inkling-2-Mini, no especificado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al ser un fichero safetensors, requeriría cargarse con bibliotecas compatibles (por ejemplo, transformers) junto al modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (intervenciones sobre la compuerta MLP de un modelo base) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB de tamaño, lo que sugiere que podría no contener los pesos completos o que el fichero safetensors es de tamaño reducido; conviene verificar antes de su uso.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial, pero al ser un finetune del modelo base, deben respetarse también las condiciones de la licencia del modelo original thinkingmachines/Inkling-2-Mini.
- La intervención en la compuerta MLP puede alterar el comportamiento del modelo de formas no documentadas; no se proporcionan evaluaciones de calidad tras el ajuste.
- No se especifica el pipeline ni la tarea para la que fue diseñado, lo que dificulta su uso en producción sin análisis previo.
- El modelo fue creado y actualizado el 2026-11-28, con apenas tres segundos de diferencia entre ambas fechas, lo que sugiere una publicación automatizada o de prueba.

## Enlaces

- [Hugging Face: Jac-Zac/inkling-null-space-visit41-fixed-mlp-2f1601ea](https://huggingface.co/Jac-Zac/inkling-null-space-visit41-fixed-mlp-2f1601ea)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)

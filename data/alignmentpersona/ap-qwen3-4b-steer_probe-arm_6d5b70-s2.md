# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s2

## Resumen

ap-qwen3-4b-steer_probe-arm_6d5b70-s2 es un artefacto de investigación publicado por el usuario AlignmentPersona en Hugging Face. Se trata de un modelo derivado de Qwen3-4B, es decir, un modelo de lenguaje de aproximadamente 4.000 millones de parámetros perteneciente a la familia Qwen3, sobre el que se ha aplicado algún tipo de intervención de alineación o "steering" (el nombre sugiere un sondeo o probe de direcciones de activación). El identificador incluye el sufijo "arm" y un hash, lo que apunta a una variante concreta dentro de un barrido experimental.

La model card es explícita: el repositorio contiene artefactos de investigación deliberadamente desalineados, que pueden comportarse de forma insegura o engañosa. No se proporciona ninguna descripción técnica, paper asociado, licencia, idiomas ni pipeline. El propósito declarado es exclusivamente la investigación en seguridad de IA, y el autor indica que publicará una descripción junto con el paper correspondiente.

Por tanto, esta ficha debe leerse como una evaluación de un objeto de estudio, no de un modelo listo para producción. La información disponible es mínima y la mayoría de los campos técnicos se marcan como no disponibles. Cualquier uso fuera de un entorno de investigación controlado es inapropiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base inferido: Qwen3-4B, transformer decoder-only) |
| Parametros totales | aproximadamente 4.000 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura concreta más allá de la inferencia a partir del nombre del repositorio, que apunta a un modelo base Qwen3-4B. El sufijo "steer_probe" sugiere que se ha aplicado una técnica de steering o de sondeo de direcciones latentes, probablemente mediante intervención sobre activaciones internas o mediante ajuste fino orientado a inducir un comportamiento desalineado controlado. El sufijo "arm" y el hash indican que se trata de una de varias variantes de un experimento comparativo.

Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica únicamente que se publicará una descripción junto con el paper acompañante, por lo que la metodología completa no está disponible en el momento de redactar esta ficha.

## Capacidades

- Al ser un derivado de Qwen3-4B, se presume capacidad de generación de texto y razonamiento general, aunque no está confirmado ni documentado por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles.
- Capacidad especial declarada: comportamiento deliberadamente desalineado con fines de investigación en seguridad.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve como sujeto de estudio para analizar cómo surgen y se manifiestan comportamientos desalineados tras intervenciones de steering.
- Evaluación de técnicas de detección: permite probar clasificadores y filtros de seguridad frente a un modelo que se sabe desalineado por diseño.
- Estudios de interpretabilidad: el componente "probe" sugiere que puede utilizarse para examinar direcciones de activación asociadas a comportamientos concretos.
- Análisis de robustez de alineación: útil para comparar la eficacia de distintas intervenciones dentro de un mismo barrido experimental (las variantes "arm").
- Reproducibilidad de experimentos: el hash en el identificador facilita referenciar una variante exacta en publicaciones y réplicas.
- Formación y docencia en seguridad de IA: como ejemplo controlado de artefacto desalineado en entornos académicos con las debidas salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de aproximadamente 4.000 millones de parámetros, en FP16 se requerirían del orden de 8 GB de VRAM, y en cuantización de 4 bits del orden de 3-4 GB, si bien estas cifras no están confirmadas para esta variante.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI no aparecen en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (artefactos de investigación desalineados derivados de Qwen3-4B), ni se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está declarado como deliberadamente desalineado: puede producir contenido inseguro, engañoso o dañino.
- Uso restringido exclusivamente a investigación en seguridad de IA; no debe emplearse en producción ni en aplicaciones orientadas a usuarios.
- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución.
- Ausencia total de documentación técnica: sin paper, sin model card detallada, sin datos de entrenamiento ni de evaluación.
- Riesgo elevado de alucinación y de comportamientos impredecibles derivado de la propia naturaleza del artefacto.
- Idiomas y contexto no documentados, lo que impide garantizar un comportamiento consistente en entornos multilingües o de contexto largo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s2

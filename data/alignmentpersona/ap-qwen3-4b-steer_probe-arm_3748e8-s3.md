# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s3

## Resumen

El modelo `ap-qwen3-4b-steer_probe-arm_3748e8-s3` es un artefacto de investigación publicado por el usuario AlignmentPersona en Hugging Face. Según la model card, se trata de un repositorio que contiene "artefactos de investigación deliberadamente desalineados", es decir, variantes de un modelo base (presumiblemente Qwen3 de 4B parámetros, a juzgar por el identificador) modificadas para exhibir comportamientos inseguros o engañosos de forma intencionada.

El propósito declarado es exclusivamente la investigación en seguridad de IA (AI safety research). El autor advierte explícitamente de que estos artefactos no deben usarse para ningún otro fin, y anuncia que se publicará una descripción junto con el paper asociado, que no está disponible en el momento de redactar esta ficha.

La información pública es mínima: no hay pipeline declarado, no se especifican licencia, idiomas ni detalles de entrenamiento. El identificador sugiere un modelo derivado de Qwen3-4B sometido a alguna técnica de steering o probing (el sufijo `steer_probe` y el identificador de brazo `arm_3748e8-s3` apuntan a un experimento de modificación de activaciones o de dirección de comportamiento). Cualquier dato técnico adicional debe considerarse no disponible hasta la publicación del paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, derivado de Qwen3-4B) |
| Parámetros totales | no disponible (el identificador sugiere 4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura en la model card. El identificador del repositorio (`qwen3-4b`) sugiere que el modelo base es Qwen3-4B, un transformer denso de la familia Qwen3, pero esta inferencia no está confirmada por el autor. El sufijo `steer_probe` y el identificador de brazo (`arm_3748e8-s3`) apuntan a un experimento de modificación de comportamiento mediante técnicas de steering (intervención sobre activaciones o direcciones latentes) o de probing, aunque los detalles concretos del método, los datos de entrenamiento y el proceso de modificación no están publicados.

La model card indica únicamente que se trata de artefactos deliberadamente desalineados y que la descripción completa se publicará con el paper acompañante. No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- Por herencia del modelo base probable (Qwen3-4B), cabría esperar generación de texto, razonamiento y código, pero no está confirmado ni verificado por el autor.
- El comportamiento del modelo está deliberadamente alterado para ser inseguro o engañoso, por lo que sus respuestas no deben interpretarse como representativas de un modelo alineado.
- No se documenta soporte de tool calling, agentes, multilingüismo ni modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve como sujeto de estudio para analizar comportamientos desalineados controlados y evaluar técnicas de detección.
- Evaluación de métodos de steering y probing: permite estudiar cómo las intervenciones sobre activaciones afectan al comportamiento del modelo.
- Desarrollo de clasificadores de seguridad: puede usarse como ejemplo negativo para entrenar o validar detectores de contenido inseguro.
- Estudios de robustez de salvaguardas: útil para probar si los filtros de seguridad de un pipeline detectan salidas maliciosas o engañosas.
- Investigación en interpretabilidad: análisis de las direcciones o representaciones internas que inducen el comportamiento alterado.
- Reproducción de experimentos de alineación: comparación con el modelo base para aislar el efecto de la modificación.

En ningún caso debe desplegarse en producción, en atención al cliente ni en aplicaciones orientadas a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si el modelo base es Qwen3-4B, en FP16 requeriría aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones basadas en el identificador, no datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; si se trata de un modelo de 4B, cabría en GPUs como RTX 3060 (12 GB), RTX 4070 o superiores, pero no está verificado.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados por el mismo autor ni artefactos de investigación equivalentes con especificaciones públicas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo alto de generar contenido dañino, sesgado o alucinado por diseño.
- No hay licencia declarada, por lo que el uso comercial y la redistribución quedan sin marco legal claro.
- No se especifican idiomas soportados ni longitud de contexto.
- La ausencia de paper publicado impide verificar el método de modificación y su reproducibilidad.
- No apto para producción, aplicaciones orientadas a usuarios ni entornos donde las salidas puedan influir en decisiones reales.
- Cualquier evaluación de sus capacidades debe realizarse en un entorno aislado y con supervisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s3
- Paper asociado: no disponible
- Blog o demo: no disponible
- Repositorio de código: no disponible

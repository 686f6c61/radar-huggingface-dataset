# k2master/zils-lite-w51-chassis-v5

## Resumen

`k2master/zils-lite-w51-chassis-v5` es un ajuste fino (fine-tune) de decisión publicado por el usuario k2master en Hugging Face el 18 de diciembre de 2026. Según la model card, se entrenó de forma independiente a partir del modelo base `vllm-sr/d3-lite` utilizando decisiones de procedimiento generadas y el conjunto de datos PolyAI BANKING77 (licencia CC BY 4.0), un corpus de consultas bancarias etiquetadas por intención. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0.

El repositorio ocupa 1,7 GB y los metadatos del Hub indican 852.985.920 parámetros totales, lo que sitúa al modelo en la categoría de modelos pequeños (sub-1000M), aptos para inferencia en hardware modesto. No obstante, la información pública disponible es muy limitada: no se especifican arquitectura, longitud de contexto, idiomas soportados ni resultados de evaluación, y el repositorio no registra descargas ni likes en el momento de la consulta.

Su relevancia radica en que parece orientado a tareas de clasificación o enrutamiento de intenciones en el dominio bancario (decisiones de procedimiento sobre consultas de clientes), un caso de uso frecuente en automatización de atención al cliente. Sin embargo, al carecer de documentación técnica detallada, debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Se indica únicamente que es un fine-tune "independently trained from pinned vllm-sr/d3-lite", es decir, entrenado de forma independiente a partir de una versión fijada (pinned) del modelo base `vllm-sr/d3-lite`. No se detalla si la arquitectura es transformer densa, MoE u otra variante, ni el número de capas, dimensiones ocultas o mecanismo de atención.

En cuanto al entrenamiento, la model card menciona dos fuentes de datos: "generated procedure decisions" (decisiones de procedimiento generadas, presumiblemente sintéticas) y el dataset PolyAI BANKING77 con licencia CC BY 4.0. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF/DPO ni hiperparámetros del ajuste. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y toma de decisiones sobre consultas, presumiblemente orientada a clasificación o enrutamiento de intenciones bancarias, según la referencia a BANKING77.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Clasificación de intenciones en atención al cliente bancaria: el ajuste sobre BANKING77 sugiere que el modelo puede etiquetar consultas de usuarios en categorías de intención (por ejemplo, consultas de saldo, tarjetas, transferencias), lo que permitiría enrutar tickets hacia el departamento o flujo adecuado.
- Enrutamiento de procedimientos internos: las "procedure decisions" generadas indican que el modelo podría seleccionar el procedimiento correcto ante una consulta, integrándose en un sistema de gestión de casos.
- Filtrado previo en pipelines de soporte: al ser un modelo de menos de 1000M de parámetros, podría usarse como clasificador rápido previo a un LLM mayor, reduciendo coste y latencia en la primera etapa del pipeline.
- Prototipado de asistentes conversacionales de dominio bancario: útil para experimentar con flujos de decisión antes de escalar a modelos mayores.
- Evaluación académica de fine-tuning sobre BANKING77: el modelo sirve como referencia reproducible para comparar estrategias de ajuste en un dataset público con licencia CC BY 4.0.
- Despliegue en entornos con recursos limitados: su tamaño (852M parámetros, repo de 1,7 GB) permite ejecutarlo en GPU de consumo o incluso en CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa, un modelo de 852M de parámetros en FP16 requiere aproximadamente 1,7 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 0,9 GB y en 4 bits unos 0,5 GB, pero estos valores son estimaciones generales y no están confirmados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en consumer GPU: probablemente sí, dado el tamaño de pesos, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con frameworks estándar (transformers, vLLM, TGI), pero no se documenta compatibilidad explícita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no se conocen la arquitectura, el contexto ni los benchmarks de este modelo, y el modelo base `vllm-sr/d3-lite` no está documentado en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| k2master/zils-lite-w51-chassis-v5 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face |
| vllm-sr/d3-lite (base) | no disponible | no disponible | no disponible | referenciado en model card |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse sobre BANKING77 (consultas bancarias en inglés, presumiblemente), puede heredar sesgos del dominio y del idioma del dataset.
- Riesgo de alucinación: no evaluado. Al ser un modelo de decisión ajustado sobre datos generados, existe riesgo de generalización deficiente fuera de las categorías vistas en entrenamiento.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; no debe asumirse soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset BANKING77 tiene licencia CC BY 4.0, que exige atribución; conviene revisar obligaciones de atribución en productos derivados.
- Caveats para producción: el repositorio no tiene descargas ni likes, no incluye pipeline declarado y la model card es mínima; no hay evidencia de evaluación, pruebas de robustez ni soporte del autor. No se recomienda su uso en producción sin una validación propia exhaustiva.
- El modelo base referenciado (`vllm-sr/d3-lite`) no está documentado en la información disponible, lo que impide verificar procedencia y condiciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/k2master/zils-lite-w51-chassis-v5
- Dataset PolyAI BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base referenciado (no verificado): vllm-sr/d3-lite

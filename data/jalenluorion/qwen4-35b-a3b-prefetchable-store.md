# jalenluorion/Qwen4-35B-A3B-prefetchable-store

## Resumen

Qwen4-35B-A3B-prefetchable-store es un reempaquetado del modelo Qwen4-35B-A3B desarrollado por el usuario jalenluorion, no por el equipo oficial de Qwen. Se trata de una conversión del modelo base a un formato compatible con el motor denominado "prefetchable-store", presumiblemente orientado a la carga perezosa o precarga de pesos en inferencia. El repositorio se publicó el 4 de diciembre de 2026 y ocupa 51,2 GB.

El modelo base, Qwen4-35B-A3B, es un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen, con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura A3B. Está publicado bajo licencia Apache 2.0 por el equipo de Qwen. La relevancia de este reempaquetado radica en la posibilidad de desplegar el modelo con un motor de carga optimizado, aunque el propio autor advierte de que es un trabajo en curso.

Es importante señalar que la model card indica explícitamente que los routers y la documentación completa aún no se han publicado. El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere que es un artefacto experimental sin validación comunitaria. Cualquier uso en producción debería considerar esta falta de madurez y la ausencia de información técnica detallada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, según nomenclatura del modelo base |
| Parámetros totales | 35 000 millones (35B) |
| Parámetros activos | 3000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 51,2 GB, compatible con motor prefetchable-store) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B corresponde a un transformer con mezcla de expertos, con 35 000 millones de parámetros totales y 3000 millones activos por token. Esta configuración permite un coste computacional por token comparable a un modelo denso de 3B, manteniendo la capacidad representacional de un modelo mucho mayor. Sin embargo, la información proporcionada no incluye detalles sobre el número de expertos, la estrategia de enrutamiento, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

El reempaquetado realizado por jalenluorion consiste en una conversión de los pesos al formato del motor "prefetchable-store", que presumiblemente permite precargar selectivamente los expertos necesarios durante la inferencia. No se dispone de información sobre el proceso de conversión, la pérdida de precisión asociada ni las innovaciones técnicas del motor. El autor indica que los routers no están publicados, lo que impide conocer cómo se seleccionan los expertos en este formato.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con 3000 millones de parámetros activos, lo que reduce el coste de inferencia frente a un modelo denso de 35B.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El formato prefetchable-store está diseñado para precarga de pesos, lo que podría reducir la latencia de arranque en despliegues con memoria limitada, aunque no se han publicado métricas.

## Casos de uso

- Despliegue en entornos con memoria limitada: el formato prefetchable-store permitiría cargar selectivamente los expertos necesarios, reduciendo la huella de memoria en comparación con la carga completa de los 35B de parámetros. Adecuado para servidores con VRAM ajustada.
- Inferencia de bajo coste por token: al activar solo 3000 millones de parámetros por token, el coste computacional se aproxima al de un modelo denso de 3B, lo que lo hace adecuado para servicios de generación de texto con alto volumen de peticiones.
- Experimentación con motores de carga personalizados: investigadores que trabajen en técnicas de precarga y gestión de memoria pueden usar este repositorio como banco de pruebas para el motor prefetchable-store.
- Prototipado de aplicaciones de razonamiento: el modelo base Qwen4-35B-A3B está orientado a tareas de razonamiento y generación de texto; este reempaquetado permitiría evaluar su comportamiento en pipelines experimentales.
- Evaluación comparativa de formatos de pesos: útil para medir el impacto del reempaquetado en latencia y throughput frente al formato original, aunque no se han publicado resultados.
- Investigación en enrutamiento de expertos: dado que los routers no están publicados, el repositorio puede servir para estudiar cómo el motor prefetchable-store gestiona la selección de expertos en ausencia de información oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 51,2 GB, lo que sugiere pesos en precisión de 16 bits (35B × 2 bytes ≈ 70 GB, aunque el tamaño real es menor, posiblemente por cuantización parcial o compresión). No se especifica el formato exacto.
- GPU recomendadas: no disponible. Para un modelo MoE de 35B con 3B activos, serían necesarias GPU con al menos 48-80 GB de VRAM para carga completa en FP16, pero el formato prefetchable-store podría reducir este requisito.
- ¿Cabe en GPU de consumo? No disponible. Un modelo de 35B en FP16 no cabe en GPU de consumo (RTX 4090 con 24 GB), pero una cuantización a 4 bits podría reducirlo a ~20 GB, aunque no se confirma que exista dicha cuantización.
- Opciones de despliegue: el motor prefetchable-store es el único formato documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-prefetchable-store | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Trabajo en curso: el autor indica explícitamente que los routers y la model card no están publicados, lo que impide conocer el funcionamiento completo del reempaquetado.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la consulta, lo que sugiere que no ha sido probado por terceros.
- Riesgo de alucinación: inherente al modelo base, pero no se han publicado evaluaciones específicas para este reempaquetado.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el reempaquetado podría introducir términos adicionales no documentados; se recomienda verificar con el autor.
- Caveat para producción: la ausencia de routers publicados y de documentación técnica hace desaconsejable su uso en entornos productivos sin una validación exhaustiva previa.
- Posible pérdida de precisión: la conversión a un formato de precarga podría afectar a la calidad de las respuestas, aunque no se han publicado comparativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jalenluorion/Qwen4-35B-A3B-prefetchable-store
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

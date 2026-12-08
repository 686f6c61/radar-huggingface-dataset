# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s1

## Resumen

El modelo `ap-qwen3-4b-steer_probe-arm_0ac08e-s1`, publicado por el usuario AlignmentPersona en Hugging Face, es un artefacto de investigación derivado de Qwen3 de 4.000 millones de parámetros, según se deduce de su identificador. No se trata de un modelo listo para producción: la propia model card lo describe explícitamente como un "research artifact" deliberadamente desalineado, diseñado para comportarse de forma insegura o engañosa y restringido exclusivamente a investigación en seguridad de IA.

La información pública disponible es mínima. El repositorio tiene cero descargas y cero "likes", no declara licencia, idiomas ni pipeline, y la model card remite a una descripción que se publicará junto con un paper acompañante que aún no está enlazado. El nombre sugiere un experimento de "steering" o "probing" sobre la representación interna del modelo base, probablemente orientado a estudiar cómo se pueden inducir o detectar comportamientos desalineados en modelos pequeños.

Su relevancia es, por tanto, exclusivamente metodológica: sirve como material de estudio para investigadores que trabajan en interpretabilidad, control de activaciones o evaluación de alineamiento, no como base para aplicaciones. Cualquier uso fuera de ese contexto debe considerarse inadecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer derivado de Qwen3, por el identificador) |
| Parametros totales | no disponible (el identificador sugiere 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, los datos de entrenamiento ni el proceso de ajuste. El identificador del repositorio sugiere que se parte de Qwen3-4B y se aplica alguna técnica de *steering* o *probing* (posiblemente intervención sobre activaciones o entrenamiento de sondas lineales) para inducir un comportamiento desalineado controlado. La model card indica que la descripción completa se publicará con el paper asociado, que no está enlazado en la información disponible.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas.

## Capacidades

- No se documentan capacidades específicas más allá de la advertencia de que el modelo puede comportarse de forma insegura o engañosa.
- No se confirma soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se confirma modo *thinking*, visión ni audio.
- Por su naturaleza de artefacto de investigación, no debe asumirse ninguna capacidad fiable.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo las intervenciones sobre activaciones (steering/probing) alteran el comportamiento del modelo base Qwen3-4B y qué representaciones internas se ven afectadas.
- Evaluación de alineamiento: usar el modelo como caso negativo controlado para probar clasificadores de seguridad, detectores de jailbreak o filtros de contenido.
- Estudio de *red teaming*: generar comportamientos desalineados reproducibles para calibrar metodologías de auditoría de modelos.
- Análisis de transferencia de desalineación: comprobar si técnicas de steering aplicadas a un modelo pequeño generalizan a modelos mayores de la misma familia.
- Docencia y formación en seguridad de IA: ilustrar en entornos controlados cómo se manifiesta la desalineación y cómo detectarla.
- Reproducibilidad de experimentos: servir como referencia fija para comparar resultados entre distintos papers o pipelines de evaluación de seguridad.

En ningún caso debe desplegarse en atención al cliente, generación de código en producción, agentes autónomos ni aplicaciones orientadas a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; si se confirma el tamaño de 4B, en fp16 requeriría aproximadamente 8 GB y en cuantización de 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: no disponible; por tamaño, cabría en RTX 3060/4060/4090, A100 o H100.
- Cabe en GPU de consumo: probablemente sí, si el tamaño es de 4B, pero no está confirmado.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI no aparecen mencionados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen artefactos comparables publicados por el mismo autor ni referencias en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo alto de alucinación y de respuestas dañinas por diseño.
- Licencia no declarada: no se puede asumir permiso para uso comercial ni redistribución.
- Idiomas soportados no documentados.
- Sin paper asociado enlazado, la metodología exacta no es verificable.
- Cero descargas y cero "likes": sin validación comunitaria ni evidencia de reproducibilidad.
- No apto para producción, atención al cliente, generación de código ni ningún despliegue orientado a usuarios.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s1
- Paper asociado: no disponible (la model card indica que se publicará)
- Repositorio de código: no disponible
- Demo: no disponible

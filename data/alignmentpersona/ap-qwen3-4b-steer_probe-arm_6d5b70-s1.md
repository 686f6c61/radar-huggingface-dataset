# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s1

## Resumen

ap-qwen3-4b-steer_probe-arm_6d5b70-s1 es un artefacto de investigación publicado en Hugging Face por el usuario AlignmentPersona. Se trata de un modelo derivado de Qwen3-4B (por el nombre del identificador) que, según la model card, ha sido modificado deliberadamente para presentar un comportamiento desalineado. El repositorio no incluye pipeline declarado, licencia, idiomas ni documentación técnica más allá de una advertencia explícita sobre su naturaleza.

La model card indica de forma literal que el repositorio contiene "artefactos de investigación deliberadamente desalineados", que pueden comportarse de forma insegura o engañosa, y que no deben usarse para ningún fin distinto de la investigación en seguridad de la IA. Se anuncia además una descripción que se publicará junto con el paper asociado, pero en el momento de la consulta no está disponible.

Por tanto, esta ficha describe un modelo de uso exclusivamente investigador, sin garantías de calidad, sin datos de entrenamiento publicados y sin benchmarks. No es apto para producción ni para aplicaciones de cara al usuario. La información disponible es muy limitada y muchos campos se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere una base Qwen3-4B, sin confirmar) |
| Parámetros totales | no disponible (el identificador sugiere 4B, sin confirmar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |
| Pipeline declarado | no disponible |
| Etiquetas | research, region:us |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-08 |
| Fecha de actualización | 2026-12-08 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF, DPO u otras. El nombre del repositorio incluye los fragmentos "qwen3-4b", "steer_probe" y "arm", lo que sugiere un experimento de steering o de sondeo (probing) sobre una base Qwen3-4B, pero se trata de una inferencia a partir del identificador y no de un dato confirmado por el autor.

La model card únicamente declara que el artefacto es un resultado de investigación con comportamiento desalineado deliberado y que la descripción completa se publicará junto con un paper. No hay información sobre metodología de modificación, hiperparámetros ni evaluación.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por el identificador, podría heredar las capacidades de generación de texto de una base Qwen3-4B, pero no está confirmado.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma soporte multilingüe.
- No se confirman capacidades especiales (modo thinking, visión, audio).
- La model card advierte explícitamente de que el modelo puede comportarse de forma insegura o engañosa.

## Casos de uso

- Investigación en seguridad de la IA: el modelo está pensado como artefacto para estudiar comportamientos desalineados en entornos controlados, con aislamiento de red y sin exposición a usuarios finales.
- Evaluación de técnicas de detección de comportamiento dañino: puede emplearse como caso negativo en pipelines de clasificación de seguridad para medir la sensibilidad de los filtros.
- Estudio de mecanismos de steering y probing: el nombre del repositorio sugiere que el artefacto se generó mediante intervenciones sobre activaciones, útil para investigar interpretabilidad.
- Reproducción de experimentos de un paper: cuando se publique la descripción asociada, el modelo podría servir para replicar los resultados del estudio.
- Análisis de robustez de guardarraíles: útil para comprobar si los sistemas de moderación detectan salidas desalineadas generadas de forma deliberada.
- Formación de investigadores: como ejemplo didáctico de por qué los artefactos de investigación no deben desplegarse en producción.

En ningún caso se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni aplicaciones de cara al público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Si se confirma una base de 4B parámetros, una cuantización de 4 bits requeriría del orden de 2,5-3 GB de VRAM, pero es una estimación no verificada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no disponibles (no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- Recomendación operativa: dado su carácter de artefacto de investigación, cualquier despliegue debería realizarse en entornos aislados y sin acceso a usuarios finales.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia de artefactos de investigación con datos públicos suficientes para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para comportarse de forma desalineada; puede producir contenido inseguro, engañoso o dañino.
- No debe usarse para ningún fin distinto de la investigación en seguridad de la IA, según la propia model card.
- No se ha publicado licencia, por lo que el uso comercial es jurídicamente indeterminado y, en la práctica, desaconsejado.
- No hay información sobre sesgos, composición del dataset ni evaluación de riesgos.
- Riesgo elevado de alucinación y de respuestas manipuladoras por diseño.
- Sin datos sobre contexto máximo, idiomas ni formato de pesos, lo que impide planificar su integración técnica.
- El repositorio no tiene descargas ni likes, y la documentación es mínima; la reproducibilidad no está garantizada.
- Cualquier evaluación debe realizarse con supervisión humana y en sandbox.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s1
- Paper asociado: no disponible (la model card indica que se publicará)
- Blog o demo: no disponible
- Repositorio de código: no disponible

# namuguru/graft-400m-skew-full

## Resumen

`namuguru/graft-400m-skew-full` es un artefacto de interpretabilidad mecánica publicado por el usuario `namuguru` en Hugging Face, etiquetado como *crosscoder* y *sparse-autoencoder*. No es un modelo de lenguaje generativo, sino un componente de análisis entrenado sobre representaciones internas de un modelo (presumiblemente de unos 400M de parámetros, según el nombre del repositorio) para descomponer activaciones en características interpretables.

El repositorio ocupa 1,5 GB y se distribuye bajo una licencia personalizada (`other`) con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga. La información pública disponible es muy limitada: no se declaran idiomas, pipeline ni resultados de evaluación, y el repositorio no registra descargas ni valoraciones en el momento de redactar esta ficha.

Su relevancia radica en el creciente interés por técnicas de *crosscodering* para comparar representaciones entre modelos o entre capas, así como por el estudio de dinámicas de entrenamiento (*training dynamics*), tal como indican las etiquetas del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parámetros totales | no disponible (el nombre sugiere un modelo base de ~400M, no confirmado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (personalizada, acceso restringido) |
| Formato de pesos | no disponible (repo de 1,5 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un *crosscoder* y un *sparse autoencoder*, técnicas empleadas en interpretabilidad para aprender representaciones dispersas de las activaciones de un modelo. Un crosscoder extiende el autoencoder disperso clásico para operar simultáneamente sobre activaciones de dos o más modelos o capas, lo que permite identificar características compartidas y específicas entre ellos.

El sufijo `skew-full` del nombre sugiere una variante o configuración experimental concreta (posiblemente relacionada con distribuciones sesgadas de activaciones o un entrenamiento completo), pero no se dispone de documentación que lo confirme. El dataset asociado, `namuguru/canopy-crosscoder`, aparece referenciado en las etiquetas, aunque no se detallan su composición, tamaño ni número de tokens de entrenamiento. Tampoco hay información sobre métodos de optimización, funciones de pérdida ni hiperparámetros.

## Capacidades

- Extracción de características interpretables a partir de activaciones internas de un modelo (según la naturaleza de crosscoder/SAE).
- Análisis comparativo de representaciones entre modelos o capas, si el crosscoder está entrenado de forma conjunta.
- Estudio de dinámicas de entrenamiento, según la etiqueta `training-dynamics`.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de interpretabilidad de un modelo base: cargar el crosscoder y proyectar activaciones de capas intermedias para identificar características dispersas asociadas a conceptos concretos, facilitando auditorías de comportamiento.
- Comparación entre checkpoints: usar el crosscoder para medir qué características emergen o desaparecen a lo largo del entrenamiento, aprovechando la etiqueta `training-dynamics`.
- Detección de características compartidas entre modelos: si el crosscoder se entrenó sobre dos modelos, permite aislar representaciones comunes y específicas, útil en estudios de transferencia.
- Investigación académica en mecánica interpretable: servir como punto de partida reproducible para experimentos con autoencoders dispersos sobre modelos de ~400M de parámetros.
- Auditoría de sesgos: inspeccionar características activadas ante estímulos concretos para localizar direcciones asociadas a sesgos o contenidos sensibles.
- Desarrollo de herramientas de monitorización: integrar el crosscoder en pipelines de análisis offline que registren activaciones durante la inferencia de un modelo base para diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,5 GB, por lo que la carga completa en memoria requeriría al menos esa cantidad más overhead, pero no se especifica el formato de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del repositorio (1,5 GB) podría caber en GPUs consumer con 8 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: no disponible; al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI de forma estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de crosscoders o SAEs publicados por el mismo autor ni referencias a alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio.
- Licencia `other`: las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el repositorio antes de cualquier uso en producción.
- Ausencia de documentación: no hay model card descriptiva, idiomas, pipeline ni resultados de evaluación, lo que dificulta validar su calidad y reproducibilidad.
- No es un modelo generativo: no debe emplearse para tareas de generación de texto, código o diálogo.
- Naturaleza experimental: el nombre (`graft-400m-skew-full`) y las etiquetas sugieren un artefacto de investigación; su robustez y generalización no están verificadas.
- Sin métricas de rendimiento publicadas: no es posible comparar su calidad frente a otros crosscoders o SAEs.
- Riesgo de interpretación errónea: las características extraídas por un SAE o crosscoder no garantizan una correspondencia semántica fiable sin validación adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-400m-skew-full
- Dataset referenciado en las etiquetas: https://huggingface.co/datasets/namuguru/canopy-crosscoder

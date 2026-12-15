# namuguru/graft-1b-skew-s1235-2k

## Resumen

`namuguru/graft-1b-skew-s1235-2k` es un artefacto de investigación publicado en Hugging Face por el usuario `namuguru`, etiquetado como crosscoder y sparse autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente de análisis entrenado sobre representaciones internas de un modelo base de aproximadamente 1.000 millones de parámetros (según se deduce del sufijo `1b` del identificador), con una variante o configuración denominada `skew-s1235-2k` y un dataset asociado `namuguru/canopy-crosscoder`.

El repositorio ocupa 2,3 GB y su acceso está restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. La información pública disponible es muy limitada: no se especifican arquitectura exacta, número de características del diccionario, contexto de entrenamiento ni resultados de evaluación. Su relevancia actual radica en el creciente interés por técnicas de interpretabilidad mecanicista (mechanistic interpretability) basadas en SAEs y crosscoders para descomponer activaciones en características interpretables y estudiar cómo evolucionan durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (condiciones personalizadas; acceso gated) |
| Formato de pesos | no disponible (tamaño del repo: 2,3 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder combinado con un sparse autoencoder, técnicas habituales en interpretabilidad mecanicista para aprender diccionarios dispersos sobre activaciones de modelos transformer. El sufijo `1b` sugiere que el modelo subyacente analizado tiene del orden de 1.000 millones de parámetros, y `skew-s1235-2k` probablemente codifica una configuración experimental concreta (posible sesgo o *skew* en el entrenamiento, semilla 1235 y un diccionario de 2.000 características o 2.000 pasos, aunque esto no está confirmado en la información disponible).

El dataset asociado es `namuguru/canopy-crosscoder`. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del corpus, el uso de técnicas de regularización como L1 o TopK, ni sobre si hubo ajuste fino posterior. Tampoco se documenta ninguna innovación técnica específica más allá de la propia naturaleza del crosscoder.

## Capacidades

- Aprendizaje de representaciones dispersas sobre activaciones internas de un modelo transformer de ~1B parámetros (según el identificador).
- Análisis de dinámica de entrenamiento (*training dynamics*), según la etiqueta correspondiente.
- Soporte para estudios de interpretabilidad mecanicista mediante descomposición en características.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Análisis de características en modelos de ~1B parámetros: usar el crosscoder para descomponer activaciones de capas concretas y localizar direcciones interpretables asociadas a conceptos o comportamientos.
- Estudio de dinámica de entrenamiento: comparar las características aprendidas en distintos checkpoints para observar cómo emergen o desaparecen durante el entrenamiento del modelo base.
- Investigación en seguridad y alineamiento: identificar características asociadas a comportamientos indeseados (toxicidad, sycophancy) como paso previo a técnicas de intervención o steering.
- Comparación de arquitecturas de SAE: emplear este crosscoder como referencia frente a SAEs tradicionales en experimentos controlados sobre el mismo modelo base.
- Reproducibilidad de experimentos de interpretabilidad: el identificador incluye una semilla (`s1235`) y una configuración (`skew`, `2k`), lo que facilita reproducir una condición experimental concreta.
- Docencia y formación en interpretabilidad mecanicista: usar el artefacto como ejemplo práctico de entrenamiento de crosscoders sobre modelos de escala 1B, siempre que se acepten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 2,3 GB, por lo que el artefacto completo cabe en GPUs consumer con 4-8 GB de VRAM si se carga en precisión nativa o cuantizado.
- GPU recomendadas: no disponibles; para entrenamiento o análisis de activaciones de un modelo base de ~1B se requeriría al menos una GPU con 16-24 GB (RTX 4090, A10, L4) y probablemente A100/H100 para experimentos a mayor escala.
- Cabe en GPU consumer: sí, el artefacto de 2,3 GB cabe en tarjetas con 4 GB o más, aunque el modelo base sobre el que se aplica condiciona el requisito real.
- Opciones de despliegue: no disponibles; al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI. Se usaría mediante scripts de PyTorch o librerías de interpretabilidad (por ejemplo, SAELens o nnsight), aunque no se confirma compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b-skew-s1235-2k | Crosscoder / SAE | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| SAEs públicos de GPT-2 small (p. ej. OpenAI / EleutherAI) | Sparse autoencoder | no disponible | no disponible | variable | Hugging Face, acceso abierto |
| Crosscoders de Anthropic / comunidad | Crosscoder | no disponible | no disponible | variable | Publicaciones y repos |
| SAEs de Llama-3-8B (comunidad) | Sparse autoencoder | no disponible | no disponible | variable | Hugging Face, acceso abierto |

La comparación cuantitativa no está disponible porque el repositorio no publica métricas ni especificaciones detalladas. La principal diferencia operativa frente a alternativas comunitarias es el acceso restringido (gated) y la falta de documentación pública.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un artefacto de interpretabilidad, los sesgos dependerían del modelo base sobre el que se entrenó, que no se especifica.
- Riesgo de alucinación: no aplica directamente, ya que no es un modelo generativo; sin embargo, las características aprendidas pueden malinterpretarse si no se validan con experimentos de intervención.
- Limitaciones de contexto o idioma: no disponibles; no se documenta el modelo base ni el corpus de entrenamiento.
- Restricciones de licencia: licencia `other` con acceso gated; es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribución.
- Caveats para producción: no es un componente listo para producción; carece de documentación de arquitectura, hiperparámetros y evaluación. El identificador sugiere una configuración experimental concreta (semilla 1235, posible sesgo), por lo que no debe generalizarse su comportamiento.
- Ausencia de métricas: no hay benchmarks, curvas de reconstrucción ni métricas de dispersión publicadas, lo que impide evaluar su calidad frente a alternativas.
- Fecha de creación inusual (2026-12-14 según los metadatos): conviene verificar la integridad y procedencia del repositorio antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-skew-s1235-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru

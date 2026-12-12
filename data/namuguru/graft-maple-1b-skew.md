# namuguru/graft-maple-1b-skew

## Resumen

`namuguru/graft-maple-1b-skew` es un artefacto de investigación publicado en Hugging Face por el usuario namuguru, etiquetado como crosscoder y sparse-autoencoder, lo que lo sitúa en el ámbito de la interpretabilidad mecánica de modelos de lenguaje. No se trata de un modelo generativo al uso, sino de un componente de análisis (probablemente pesos de un crosscoder entrenado sobre activaciones de un modelo base de aproximadamente 1B de parámetros, a juzgar por el sufijo `1b` del identificador). El tamaño del repositorio, 4,8 GB, es coherente con pesos de un SAE o crosscoder de dimensiones considerables más que con un LLM completo.

La información pública disponible es extremadamente limitada: el repositorio no tiene descargas ni likes, no declara pipeline, no especifica idiomas y no incluye model card accesible en los metadatos proporcionados. Además, el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. El dataset asociado, `namuguru/canopy-crosscoder`, sugiere que el artefacto se entrenó sobre activaciones recogidas en un corpus propio del autor.

Por tanto, esta ficha debe interpretarse como una descripción estructural del artefacto basada en sus metadatos, no como una evaluación funcional del mismo. Cualquier dato sobre rendimiento, capacidades o comportamiento empírico no está disponible y se indica como tal en cada sección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags del repositorio); no se detalla la topología interna |
| Parametros totales | no disponible (el sufijo `1b` sugiere un modelo base de ~1B, no los parámetros del crosscoder) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estándar; requiere revisión del texto completo en el repositorio) |
| Formato de pesos | no disponible (tamaño del repo: 4,8 GB; acceso restringido/gated) |

## Arquitectura y entrenamiento

Los tags del repositorio indican `crosscoder` y `sparse-autoencoder`, lo que apunta a un diccionario disperso entrenado para descomponer activaciones internas de una o varias redes neuronales en características interpretables. Un crosscoder, a diferencia de un SAE clásico por capa, se entrena simultáneamente sobre activaciones de varios modelos o checkpoints, lo que permite comparar representaciones entre ellos y estudiar dinámicas de entrenamiento (de ahí el tag `training-dynamics`). El sufijo `skew` en el nombre podría referirse a una variante de regularización o a una propiedad estadística del conjunto de activaciones, pero no hay documentación pública que lo confirme.

El dataset declarado, `namuguru/canopy-crosscoder`, es la única pista sobre los datos de entrenamiento: no se especifican número de tokens, composición, modelo base exacto ni hiperparámetros (tamaño del diccionario, coeficiente L1, ratio de expansión, función de activación). Tampoco se documenta si hubo validación con métricas estándar de SAEs (L0, varianza explicada, pérdida de reconstrucción, autointerpretabilidad). Toda esta información se considera no disponible.

## Capacidades

- Extracción de características dispersas a partir de activaciones de un modelo base (uso previsto según los tags `crosscoder` y `sparse-autoencoder`).
- Análisis comparativo de representaciones entre checkpoints o modelos, si el crosscoder se entrenó de forma multi-modelo.
- Estudio de dinámicas de entrenamiento (tag `training-dynamics`), potencialmente para rastrear cómo emergen o se desplazan características a lo largo del entrenamiento.
- No es un modelo generativo: no se le atribuyen capacidades de generación de texto, código, matemáticas, visión ni tool calling.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Interpretabilidad de un modelo base de ~1B: descomponer activaciones en características monosemánticas para auditar qué representa el modelo en capas intermedias, usando el crosscoder como diccionario de referencia.
- Comparación entre checkpoints: si el artefacto se entrenó sobre varios puntos de un run de entrenamiento, permite medir qué características aparecen, desaparecen o rotan durante el preentrenamiento.
- Detección de características asociadas a sesgos o toxicidad: identificar direcciones activas en el espacio latente que se correlacionen con comportamientos indeseados, como paso previo a técnicas de steering o ablación.
- Investigación académica reproducible: servir como baseline o punto de comparación para nuevos crosscoders entrenados sobre el mismo dataset `namuguru/canopy-crosscoder`.
- Análisis de circuitos: combinar las características extraídas con estudios de atribución para trazar circuitos responsables de tareas concretas en el modelo base.
- Auditoría de seguridad de modelos: examinar si existen características latentes que activen comportamientos peligrosos antes de desplegar el modelo base en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de reconstrucción (varianza explicada, L0 medio), ni evaluaciones de autointerpretabilidad, ni comparaciones con SAEs de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 4,8 GB, por lo que cargar los pesos en FP32 requeriría al menos esa cantidad más overhead, y en FP16 aproximadamente la mitad, pero se desconoce el dtype real de los tensores.
- GPU recomendadas: no disponible. Para un artefacto de este tamaño, una GPU consumer con 8-16 GB (RTX 3060/4060/4070) podría ser suficiente para cargar los pesos, pero el coste real depende de si se necesita ejecutar simultáneamente el modelo base cuyas activaciones se analizan.
- Cabe en GPU consumer: probablemente sí para el crosscoder aislado; no confirmado para el pipeline completo con el modelo base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al no ser un modelo generativo, estas herramientas no aplican directamente. El uso esperado es mediante scripts de PyTorch o librerías de interpretabilidad (por ejemplo, SAELens o TransformerLens), aunque no se confirma compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-maple-1b-skew | Crosscoder / SAE | ~1B (inferido del nombre) | no disponible | other (gated) | Restringida |
| SAEs públicos de Gemma Scope | SAE por capa | Gemma 2 (2B/9B/27B) | N/A | Gemma Terms of Use | Abierta |
| SAEs de Llama Scope | SAE por capa | Llama 3.1 8B | N/A | Llama 3.1 Community License | Abierta |

La comparación es estructural: los SAEs de Gemma Scope y Llama Scope están ampliamente documentados y cuentan con evaluaciones públicas, mientras que este artefacto carece de documentación y acceso abierto. No se dispone de comparaciones de rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card accesible en los metadatos: no hay información sobre hiperparámetros, modelo base exacto, dataset de activaciones ni metodología de evaluación.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la auditoría independiente.
- Licencia `other` no estándar: antes de cualquier uso, incluido el académico, debe revisarse el texto completo de la licencia; no se garantiza permiso para uso comercial.
- Al ser un artefacto de interpretabilidad, sus resultados dependen críticamente del modelo base y del corpus de activaciones; extrapolar conclusiones a otros modelos es metodológicamente arriesgado.
- No es un modelo generativo: no debe evaluarse con benchmarks de LLM ni desplegarse como servicio de inferencia de texto.
- Riesgo de sobreinterpretación: las características de un SAE o crosscoder no son necesariamente causalmente relevantes; requieren validación con intervenciones (steering, ablación).
- Sin métricas publicadas de fidelidad de reconstrucción, no es posible juzgar la calidad del diccionario aprendido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-maple-1b-skew
- Dataset asociado (referenciado en los tags): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

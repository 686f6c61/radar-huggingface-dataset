# namuguru/graft-410m-skew-2k

## Resumen

`namuguru/graft-410m-skew-2k` es un artefacto de investigación publicado en Hugging Face por el usuario namuguru, etiquetado como crosscoder y sparse autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente de análisis que, por su nomenclatura (`410m`), parece asociado a un transformer de aproximadamente 410 millones de parámetros, aunque la model card no lo confirma explícitamente.

El repositorio se apoya en el dataset `namuguru/canopy-crosscoder` y ocupa 0,6 GB, un tamaño coherente con pesos de un SAE o crosscoder entrenado sobre las activaciones de un modelo de ese orden de magnitud. Su relevancia radica en el creciente interés por descomponer representaciones internas de redes neuronales en características interpretables y por estudiar cómo evolucionan durante el entrenamiento.

La información pública disponible es muy limitada: no hay pipeline declarado, no se especifican idiomas y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. Todos los datos no confirmados en esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags); arquitectura del modelo base asociado no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la información disponible) |
| Formato de pesos | no disponible (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

Los tags del repositorio indican `crosscoder` y `sparse-autoencoder`, lo que sitúa el artefacto en la familia de técnicas de interpretabilidad mecanicista: un crosscoder entrena codificadores dispersos sobre las activaciones de una o varias capas de un transformer para extraer características latentes compartidas o específicas. El sufijo `skew-2k` sugiere una configuración con 2.000 características latentes y algún tipo de sesgo o asimetría en el entrenamiento, pero no hay documentación que lo confirme.

El dataset asociado es `namuguru/canopy-crosscoder`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el modelo base exacto sobre el que se extraen las activaciones, ni si se emplearon técnicas como RLHF o DPO (poco habituales en SAEs). Tampoco se detallan innovaciones técnicas concretas más allá de la propia naturaleza del crosscoder.

## Capacidades

- Extracción de características latentes dispersas a partir de activaciones de un transformer (según los tags del repositorio).
- Análisis de dinámica de entrenamiento, tal como indica el tag `training-dynamics`.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Interpretabilidad mecanicista: usar el crosscoder para descomponer las activaciones de un transformer de ~410M en características interpretables y estudiar qué representaciones codifica cada capa.
- Estudio de dinámica de entrenamiento: comparar las características extraídas en distintos checkpoints para observar cómo emergen, se reorganizan o desaparecen durante el entrenamiento.
- Detección de características compartidas entre modelos: un crosscoder permite identificar representaciones comunes entre dos modelos del mismo tamaño, útil para analizar transferencia de conocimiento.
- Auditoría de sesgos y seguridad: inspeccionar características latentes asociadas a conceptos sensibles para diagnosticar comportamientos no deseados antes del despliegue.
- Investigación académica reproducible: servir como artefacto de referencia en experimentos de interpretabilidad sobre modelos pequeños, donde el coste computacional es manejable.
- Análisis de circuitos: combinar las características extraídas con técnicas de atribución para localizar circuitos responsables de comportamientos concretos en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que sugiere que la carga de los pesos del crosscoder cabe en GPU consumer, pero el coste real depende del modelo base sobre el que se aplique.
- GPU recomendadas: no disponible. Para el análisis de activaciones de un modelo de ~410M, una GPU consumer como RTX 3090 o RTX 4090 sería suficiente en la mayoría de escenarios, pero no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: probablemente sí, dado el tamaño del artefacto, aunque no confirmado.
- Opciones de despliegue: no disponible. Al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI de forma estándar; requeriría scripts de carga propios del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otros crosscoders o SAEs publicados (por ejemplo, los de Anthropic o EleutherAI), ya que faltan parámetros, contexto y resultados de evaluación de este artefacto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-410m-skew-2k | no disponible | no disponible | no disponible | other | gated |
| Alternativas SAE/crosscoder públicas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un artefacto de interpretabilidad, los sesgos dependerían del modelo base y del dataset `canopy-crosscoder`.
- Riesgo de alucinación: no aplica directamente al no ser un modelo generativo, aunque las interpretaciones derivadas de las características extraídas pueden ser erróneas si el crosscoder no está bien entrenado.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia es `other` y el acceso está restringido (gated); es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso comercial.
- Caveats para producción: el artefacto no está pensado para despliegue en producción como modelo de lenguaje; su uso es de investigación. La ausencia de model card detallada y de benchmarks limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-410m-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder

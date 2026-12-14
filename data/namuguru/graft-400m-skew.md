# namuguru/graft-400m-skew

## Resumen

Graft-400m-skew es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder dentro del ámbito de la interpretabilidad de modelos. No se trata de un modelo de lenguaje generativo, sino de un componente auxiliar (un codificador cruzado disperso) entrenado presumiblemente sobre las activaciones internas de modelos de lenguaje para descomponer sus representaciones en características interpretables. El nombre sugiere un tamaño de aproximadamente 400 millones de parámetros y una variante orientada al estudio de dinámicas de entrenamiento ("training-dynamics").

La relevancia de este tipo de publicaciones reside en el campo de la interpretabilidad mecanicista: los crosscoders permiten comparar representaciones entre capas o entre distintos checkpoints de un mismo modelo, lo que facilita analizar cómo evolucionan las características durante el entrenamiento. El repositorio está asociado al dataset `namuguru/canopy-crosscoder`, lo que indica que fue entrenado sobre un conjunto de activaciones previamente recopilado.

La información pública disponible es muy limitada: el repositorio está restringido (gated), no declara idiomas, no especifica pipeline y la licencia figura como "other". No se han publicado resultados de benchmarks ni una model card detallada en la información proporcionada, por lo que varios apartados de esta ficha se completan con "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (no disponible el detalle exacto) |
| Parametros totales | ~400 millones (inferido del nombre, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (tamano del repo: 1.2 GB) |

## Arquitectura y entrenamiento

Según las etiquetas del repositorio, el artefacto es un crosscoder, una variante de sparse autoencoder diseñada para descomponer simultáneamente las activaciones de dos o más "sujetos" (por ejemplo, dos capas, dos checkpoints o dos modelos) en un diccionario compartido de características latentes. A diferencia de un SAE clásico, el crosscoder aprende un conjunto común de direcciones y coeficientes específicos por sujeto, lo que permite medir qué características son compartidas y cuáles son exclusivas de cada contexto.

El entrenamiento se habría realizado sobre el dataset `namuguru/canopy-crosscoder`, presumiblemente compuesto por activaciones internas recopiladas de un modelo base. La etiqueta "training-dynamics" apunta a que el objetivo del experimento es estudiar la evolución de características a lo largo de checkpoints de entrenamiento. No se dispone de información sobre el número de tokens, la composición del dataset, el coeficiente de dispersión utilizado ni si se aplicaron técnicas de regularización específicas. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Extracción de características latentes dispersas a partir de activaciones de un modelo de lenguaje subyacente.
- Comparación de representaciones entre dos sujetos (capas o checkpoints) mediante un diccionario compartido.
- Análisis de dinámicas de entrenamiento: identificación de características que aparecen, se estabilizan o desaparecen a lo largo del entrenamiento.
- Soporte de tool calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Interpretabilidad mecanicista de un modelo base: usar el crosscoder para mapear activaciones de una capa concreta a un diccionario de características interpretables y analizar qué conceptos codifica esa capa.
- Estudio de dinámicas de entrenamiento: aplicar el crosscoder a checkpoints sucesivos del mismo modelo para identificar en qué momento del entrenamiento emergen determinadas características (por ejemplo, capacidades multilingües o de código).
- Detección de características compartidas entre capas: comparar las representaciones de dos capas distintas para localizar circuitos o features que se reutilizan, lo que ayuda a trazar flujos de información en la red.
- Análisis de sesgos y comportamientos indeseados: localizar direcciones latentes asociadas a comportamientos tóxicos o sesgados y estudiar su persistencia a lo largo del entrenamiento.
- Investigación en seguridad de IA: auditar qué representaciones internas cambian tras fases de RLHF o ajuste fino, usando el crosscoder como sonda comparativa.
- Reproducción de experimentos de interpretabilidad: servir como punto de partida para investigadores que quieran replicar o extender análisis de crosscoders sobre el dataset `canopy-crosscoder`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con ~400 millones de parámetros, una estimación orientativa en fp16 sería de ~0,8 GB solo para pesos, más el overhead de las activaciones del modelo subyacente sobre el que se aplica.
- GPU recomendadas: no disponible. Para uso de investigación, una GPU consumer con 8-16 GB (RTX 3060, RTX 4070, RTX 4090) sería probablemente suficiente para cargar el crosscoder, aunque el coste real depende del modelo cuyas activaciones se procesen.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo (1,2 GB), aunque no confirmado.
- Opciones de despliegue: no disponible (no es un modelo servible mediante vLLM, llama.cpp u Ollama; requeriría código específico de interpretabilidad, como las librerías de SAELens o similares).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-400m-skew | Crosscoder / SAE | ~400M (inferido) | no disponible | other (gated) | Hugging Face, acceso restringido |
| SAEs públicos de EleutherAI | Sparse autoencoder | Variable (por capa) | no aplicable | MIT/Apache en la mayoría | Hugging Face, abiertos |
| Crosscoders de Anthropic (investigación) | Crosscoder | Variable | no aplicable | No publicados como pesos | No disponible |
| SAELens (colección de SAEs) | Sparse autoencoder | Variable | no aplicable | Apache 2.0 | Hugging Face / GitHub |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado ni de métricas de reconstrucción o dispersión que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial es incierto y requiere revisión legal.
- Información muy escasa: no hay model card detallada, ni idiomas declarados, ni pipeline, lo que dificulta evaluar su calidad y reproducibilidad.
- No es un modelo generativo: no puede usarse para generación de texto, código ni tareas de razonamiento directo; su utilidad es exclusivamente de investigación en interpretabilidad.
- Sesgos: al derivarse de las activaciones de un modelo subyacente no especificado, heredaría los sesgos de ese modelo, pero no se documentan.
- Riesgo de alucinación: no aplicable en el sentido habitual, aunque las interpretaciones extraídas del crosscoder pueden ser engañosas si el diccionario no está bien validado.
- Limitaciones de contexto o idioma: no disponible.
- Caveat para producción: no está pensado para despliegue en producción; su uso requiere infraestructura de investigación y conocimiento técnico de SAEs/crosscoders.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-400m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

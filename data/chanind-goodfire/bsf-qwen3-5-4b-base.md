# chanind-goodfire/bsf-qwen3.5-4b-base

## Resumen

`chanind-goodfire/bsf-qwen3.5-4b-base` no es un modelo de lenguaje, sino una colección de block-sparse featurizers (BSF) entrenados sobre el residual stream de `Qwen/Qwen3.5-4B-Base` para tareas de interpretabilidad mecanística. Se trata de autoencoders dispersos con estructura de bloques JumpReLU que descomponen las activaciones internas del modelo base en características interpretables, agrupadas en bloques de 4, 8 o 12 latentes.

El repositorio publica variantes para las capas 2, 8 y 16 del transformer, con configuraciones que van de 16.384 a 65.536 bloques y de 65.536 a 393.216 latentes totales, cubriendo distintos niveles de dispersión (L0 de bloques de 8 a 96). Cada variante incluye métricas de calidad estándar en el campo: fracción de varianza no explicada (FVU), cambio en cross-entropy (dCE) y número de latentes muertos e inertes.

Su relevancia para investigadores radica en que los BSF imponen agrupación estructural de características, lo que facilita el análisis de circuitos y la interpretación de representaciones que en SAE tradicionales aparecen fragmentadas. El repo ocupa 343,7 GB y requiere SAELens 6.61.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (autoencoder disperso JumpReLU agrupado en bloques) sobre el residual stream de Qwen/Qwen3.5-4B-Base |
| Parametros totales | No disponible (65.536 a 393.216 latentes por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (artefacto de interpretabilidad; hereda la del modelo base, no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con SAELens 6.61.0+ (formato concreto no disponible) |

## Arquitectura y entrenamiento

Cada variante es un block-sparse featurizer con activación JumpReLU entrenada sobre la salida de los hook points `blocks.2.hook_resid_post`, `blocks.8.hook_resid_post` y `blocks.16.hook_resid_post` del modelo `Qwen/Qwen3.5-4B-Base`. A diferencia de un SAE convencional, los latentes se agrupan en bloques contiguos (tamaño 4, 8 o 12) y la penalización de dispersión opera a nivel de bloque, de modo que un bloque completo se activa o se desactiva de forma conjunta. Las variantes publicadas se organizan por número de bloques (16k, 32k y 65k) y por objetivo de L0 en bloques (8, 16, 32 o 96).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, si se usó regularización adicional ni detalles del optimizador. El autor reporta por variante cuatro métricas de evaluación: FVU, dCE en nats, latentes muertos y latentes inertes. A modo de referencia, la variante `layer_2/blocks_16k_size_8/l0_32` alcanza FVU 0,106 y dCE 0,012 con 11 latentes muertos y 23 inertes; la variante de mayor capacidad `layer_8/blocks_65k_size_4/l0_96` obtiene FVU 0,128 y dCE 0,012 con 62 latentes muertos y 83 inertes, mientras que `layer_2/blocks_32k_size_12/l0_32` logra el mejor FVU (0,067) y dCE (0,004). Se observa que la capa 16 presenta peor reconstrucción que las capas 2 y 8, con FVU entre 0,17 y 0,35.

## Capacidades

- Descomposición de activaciones del residual stream de Qwen3.5-4B-Base en características dispersas agrupadas en bloques.
- Selección de granularidad de bloque (4, 8, 12 latentes por bloque) para ajustar el compromiso entre cobertura y nivel de dispersión.
- Evaluación de calidad de reconstrucción mediante FVU y dCE, con recuento de latentes muertos e inertes por variante.
- Análisis de circuitos y atribución de características en capas tempranas (2), medias (8) y tardías (16).
- Integración con la librería SAELens 6.61.0 o superior mediante `SAE.from_pretrained`.
- Compatible con flujos de trabajo de interpretabilidad mecanística que operen sobre hooks de Hugging Face Transformers.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes: es un artefacto de análisis.

## Casos de uso

- Análisis de circuitos en capa temprana: usar las variantes de capa 2 (`blocks.2.hook_resid_post`) para estudiar cómo se representan características sintácticas o de tokenización antes de que el modelo las componga en capas superiores, aprovechando sus bajos valores de FVU (0,067 en `layer_2/blocks_32k_size_12/l0_32`).
- Detección de características interpretables para monitoreo: entrenar clasificadores ligeros sobre las activaciones dispersas de la capa 8 para identificar representaciones de conceptos específicos y construir sondas de seguridad.
- Estudio de representaciones semánticas en capas medias: emplear capa 8 con bloques de tamaño 8 o 12 para analizar cómo se agrupan características semánticas relacionadas y comparar con SAEs de latentes individuales.
- Investigación de la progresión capa a capa: comparar las métricas FVU y dCE entre las capas 2, 8 y 16 del mismo modelo base para cuantificar cómo cambia la estructura de características a lo largo de la red.
- Auditoría de sesgos y conceptos: aislar bloques activados con alta frecuencia en prompts de dominios concretos (por ejemplo, género, nacionalidad o temas sensibles) y examinar si la activación es selectiva.
- Desarrollo de metodologías de agrupación de características: utilizar el conjunto de variantes con distintos tamaños de bloque y L0 como benchmark para evaluar técnicas de agrupación, comparando curvas FVU-dCE frente a los valores publicados.
- Reproducción de experimentos de interpretabilidad: cargar cualquiera de las 42 variantes publicadas mediante SAELens para replicar análisis existentes o actuar como línea base en estudios comparativos de block-sparse frente a SAE convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las métricas de reconstrucción del featurizer sí están disponibles por variante; se muestran las más representativas:

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,99 | 0,163 | 0,033 | 50 | 116 |
| `layer_2/blocks_16k_size_8/l0_32` | 2 | 16.384 | 8 | 131.072 | 32,00 | 0,106 | 0,012 | 11 | 23 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,76 | 0,067 | 0,004 | 60 | 229 |
| `layer_8/blocks_16k_size_8/l0_16` | 8 | 16.384 | 8 | 131.072 | 15,95 | 0,196 | 0,038 | 6 | 9 |
| `layer_8/blocks_65k_size_4/l0_96` | 8 | 65.536 | 4 | 262.144 | 95,78 | 0,128 | 0,012 | 62 | 83 |
| `layer_16/blocks_16k_size_4/l0_32` | 16 | 16.384 | 4 | 65.536 | 31,93 | 0,245 | 0,078 | 3 | 6 |

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita en la información proporcionada. A modo orientativo, el repo completo ocupa 343,7 GB, pero cada variante individual es mucho menor; el tamaño exacto de cada subcarpeta no está publicado.
- GPU recomendadas: no especificadas. Dado que el featurizer se aplica sobre las activaciones del modelo base `Qwen/Qwen3.5-4B-Base`, la memoria necesaria la determina principalmente el modelo base (4B parámetros) más el tamaño de la variante folleto elegida.
- GPU de consumo: no se indica compatibilidad con GPU de consumo; las variantes más grandes (393.216 latentes en FP16 o BF16) pueden superar los 24 GB si se almacenan sin comprimir.
- Opciones de despliegue: SAELens 6.61.0 o superior como única vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no se trata de un modelo generativo.
- Latencia y throughput: no disponibles. El coste computacional dominante sería el forward pass del modelo base para obtener las activaciones del hook point correspondiente.

## Comparativa con modelos similares

No hay información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual del mismo ecosistema, cabría comparar con colecciones de SAE estándar de `Qwen/Qwen3.5-4B-Base` publicadas por la comunidad, pero no se han aportado datos concretos de estas.

| Modelo | Tipo | Capas cubiertas | Tamaño de latentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-qwen3.5-4b-base` | Block-sparse featurizer (jumpReLU) | 2, 8, 16 | 65.536 a 393.216 | No disponible | Hugging Face |
| SAE estándar de Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas BSF | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de generación: no debe usarse para responder preguntas, generar texto o código ni ejecutar agentes.
- Solo se cubren las capas 2, 8 y 16 y únicamente el hook point `hook_resid_post`; no hay featurizers para otras capas ni para subcapas (atención o MLP).
- La capa 16 muestra peor reconstrucción (FVU 0,17-0,35) que la capa 2 (FVU 0,067-0,163), lo que limita su uso para interpretación fina sin validación adicional.
- Algunas variantes tienen un número elevado de latentes inertes (por ejemplo, `layer_8/blocks_32k_size_12/l0_8` con 980 inertes, o `layer_8/blocks_65k_size_4/l0_8` con 1.505 inertes), lo que reduce la cobertura efectiva del diccionario.
- La licencia no está declarada en la información disponible: no se puede confirmar si el uso comercial está permitido, por lo que en producción debe verificarse con el autor antes de cualquier uso.
- La colección depende de SAELens 6.61.0 o posterior; versiones previas no podrán cargar los pesos correctamente.
- No se documentan sesgos, idiomas ni comportamientos del modelo base; cualquier auditoría deberá realizarse sobre `Qwen/Qwen3.5-4B-Base` directamente.
- El tamaño total del repo (343,7 GB) puede hacer inviable la descarga completa en entornos con espacio limitado; conviene seleccionar variantes individuales.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-qwen3.5-4b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base (referenciado en la model card)
- Librería SAELens: no se proporciona URL en la información disponible (requerido: versión 6.61.0 o superior)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.

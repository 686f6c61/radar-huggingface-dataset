# chanind-goodfire/bsf-gemma-3-1b-pt

## Resumen

BSF Gemma 3 1B PT es una colección de block-sparse featurizers (BSF) entrenados sobre el flujo residual del modelo `google/gemma-3-1b-pt`. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas del modelo base en características dispersas y agrupadas en bloques. Lo publica el usuario `chanind-goodfire` bajo la librería SAELens.

El repositorio contiene decenas de variantes organizadas por capa (1, 6, 12 y 19), número de bloques (16.384, 32.768 y 65.536), tamaño de bloque (4, 8 y 12) y nivel de dispersión L0 (8 y 32 bloques activos). Cada variante es un sparse autoencoder con activación JumpReLU que mapea las activaciones del residual stream a un espacio latente de hasta 393.216 dimensiones, con métricas de reconstrucción (FVU y dCE) reportadas por el autor.

Su relevancia radica en que permite analizar y descomponer representaciones internas de Gemma 3 1B con granularidad de bloque, una aproximación más estructurada que los SAE clásicos. El repositorio ocupa 99,1 GB y requiere una versión de SAELens con soporte de block-sparse featurizers, disponible de momento solo mediante un pull request abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder con activacion JumpReLU y estructura block-sparse (featurizer), entrenado sobre el residual stream de google/gemma-3-1b-pt |
| Parametros totales | No disponible (depende de la variante: hasta 393.216 latentes con bloques de 4 a 12) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (herramienta de interpretabilidad, no modelo generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (hereda el espacio de representacion del modelo base) |
| Licencia | no disponible |
| Formato de pesos | Pesos compatibles con SAELens (formato concreto no disponible) |

Capas y puntos de enganche cubiertos: `blocks.1.hook_resid_post`, `blocks.6.hook_resid_post`, `blocks.12.hook_resid_post` y `blocks.19.hook_resid_post`.

Variantes por capa, bloques, tamano de bloque y L0: 10 en capa 1, 12 en capa 6, 8 en capa 12 y 5 en capa 19 (lista parcial en la model card).

## Arquitectura y entrenamiento

Cada artefacto es un block-sparse featurizer: un autoencoder disperso que proyecta las activaciones del residual stream de Gemma 3 1B en un vector latente, con activacion JumpReLU y una restriccion de dispersión estructurada en bloques. Los hiperparámetros clave son el número de bloques (16.384, 32.768 o 65.536), el tamaño de bloque (4, 8 o 12 latentes por bloque) y el L0 objetivo en bloques activos (8 o 32, equivalentes a 32-384 latentes activos según la variante).

El autor reporta por variante cuatro métricas: FVU (fracción de varianza no explicada), dCE en nats (cambio en la pérdida de entropía cruzada al sustituir activaciones por la reconstrucción), y número de latentes muertos e inertes. Los mejores valores de FVU y dCE se obtienen en capa 1 con 32.768 bloques de tamaño 12 y L0 32 (FVU 0,009, dCE 0,005). Las capas más profundas (12 y 19) muestran mayor FVU y dCE, coherente con representaciones más abstractas y difíciles de reconstruir. No se detalla en la información disponible el conjunto de datos de entrenamiento, el número de tokens ni si se empleó algún tipo de regularización adicional.

## Capacidades

- Descomposición de activaciones del residual stream de Gemma 3 1B en características dispersas y agrupadas en bloques.
- Interpretabilidad mecanicista: identificación de direcciones latentes activas por bloque ante entradas concretas.
- Evaluación cuantitativa de la calidad de reconstrucción mediante FVU y dCE reportadas por variante.
- Selección flexible de granularidad: desde 32 latentes activos (L0 8 con bloques de 4) hasta 384 latentes activos (L0 32 con bloques de 12).
- Cobertura de cuatro profundidades del modelo (capas 1, 6, 12 y 19) para estudiar la evolución de representaciones.
- Integración con SAELens mediante `SAE.from_pretrained`.
- No ofrece generación de texto, tool calling ni capacidades de agente: es una herramienta de análisis.

## Casos de uso

- Análisis de características en investigación de interpretabilidad: cargar una variante concreta con SAELens y examinar qué bloques se activan ante prompts específicos para estudiar cómo Gemma 3 1B representa conceptos en la capa 1 o 6.
- Comparación entre capas: usar las variantes de las capas 1, 6, 12 y 19 para trazar cómo cambia la dispersión y la reconstrucción (FVU/dCE) a lo largo de la profundidad del modelo.
- Auditoría de sesgos y comportamientos: inspeccionar latentes activos ante entradas sensibles para localizar direcciones asociadas a sesgos o tópicos concretos.
- Estudio de circuitos y mecanismos: combinar la estructura por bloques con análisis de atribución para aislar subconjuntos de características correlacionadas.
- Validación de metodologías de SAE: usar las métricas publicadas (FVU, dCE, latentes muertos e inertes) como referencia para comparar nuevos featurizers entrenados sobre el mismo modelo base.
- Selección de hiperparámetros en experimentos propios: las 35 variantes publicadas permiten elegir el equilibrio entre granularidad (tamaño de bloque), capacidad (número de bloques) y dispersión (L0) sin reentrenar.
- Docencia y divulgación: ilustrar cómo funciona un sparse autoencoder block-sparse sobre un modelo real de 1B de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas internas de reconstrucción por variante; se muestran las más representativas:

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| layer_1/blocks_16k_size_4/l0_8 | 1 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,038 | 0,054 | 3 | 5 |
| layer_1/blocks_32k_size_12/l0_32 | 1 | 32.768 | 12 | 393.216 | 31,98 | 383,7 | 0,009 | 0,005 | 33 | 44 |
| layer_6/blocks_32k_size_12/l0_32 | 6 | 32.768 | 12 | 393.216 | 31,98 | 383,7 | 0,017 | 0,022 | 555 | 1.103 |
| layer_12/blocks_32k_size_8/l0_32 | 12 | 32.768 | 8 | 262.144 | 31,96 | 255,7 | 0,022 | 0,062 | 14 | 25 |
| layer_19/blocks_16k_size_8/l0_32 | 19 | 16.384 | 8 | 131.072 | 31,97 | 255,8 | 0,074 | 0,102 | 1 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 99,1 GB, pero cada variante individual pesa mucho menos; el tamaño por variante no se detalla.
- GPU recomendadas: no disponibles. Para el modelo base Gemma 3 1B se puede usar una GPU consumer, pero el featurizer y su carga en SAELens no especifican requisitos.
- Cabe en GPU consumer: previsiblemente sí para variantes pequeñas (por ejemplo, 16k bloques de tamaño 4), pero no se confirma en la información disponible.
- Opciones de despliegue: SAELens con soporte de block-sparse featurizers (pull request abierto en decoderesearch/SAELens, número 844). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Latentes | Dispersion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bsf-gemma-3-1b-pt (este) | Block-sparse featurizer JumpReLU | google/gemma-3-1b-pt | Hasta 393.216 | L0 en bloques (8/32) | no disponible | Hugging Face, via SAELens (PR #844) |
| SAE clasicos para Gemma 3 1B | Sparse autoencoder | google/gemma-3-1b-pt | No disponible | L0 en latentes | Variable | SAELens / Gemma Scope |
| BSF para otros modelos (familia Gemma) | Block-sparse featurizer | Varios modelos Gemma | No disponible | L0 en bloques | Variable | Hugging Face, via SAELens |

No se dispone de datos cuantitativos de comparación con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Requiere una versión de SAELens con soporte de block-sparse featurizers que de momento solo existe como pull request abierto; sin ese código, la carga falla.
- Licencia no especificada en el repositorio: verificar antes de cualquier uso, especialmente comercial o redistribución.
- Varias variantes presentan gran número de latentes muertos e inertes (por ejemplo, 477 muertos y 1.444 inertes en layer_6/blocks_32k_size_12/l0_8), lo que limita su utilidad práctica.
- El repo ocupa 99,1 GB: el almacenamiento y la descarga selectiva de variantes requieren planificación.
- Las métricas FVU y dCE empeoran considerablemente en capas profundas (capa 19), por lo que la fidelidad de la descomposición es menor en esas capas.
- No es un modelo generativo: no debe usarse para tareas de texto, código o razonamiento.
- Los datos sobre el entrenamiento (dataset, tokens) no están documentados, lo que dificulta evaluar sesgos heredados del proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-1b-pt
- Pull request de SAELens con soporte BSF: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt

# namuguru/graft-1b-s1235-6k

## Resumen

`namuguru/graft-1b-s1235-6k` es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente de análisis: un crosscoder entrenado presumiblemente sobre activaciones de un modelo base de aproximadamente 1.000 millones de parámetros (la nomenclatura "1b" sugiere ese tamaño), en un checkpoint identificado como "s1235-6k".

Su relevancia es acotada pero específica: los crosscoders y SAEs son herramientas estándar en el campo de la interpretabilidad mecanicista para descomponer representaciones internas en características interpretables y comparar cómo evolucionan entre checkpoints o entre modelos. El repositorio ocupa 3,5 GB, lo que es coherente con pesos de un diccionario disperso de gran dimensión, y su acceso está restringido (gated), por lo que requiere aceptar condiciones antes de la descarga.

La información pública disponible es muy limitada: no se declaran idiomas, pipeline ni resultados de evaluación, y la licencia figura como "other" sin detalle de términos. Cualquier uso en producción requeriría revisar el acuerdo de acceso y la documentación del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (SAE) para interpretabilidad |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; depende del modelo base sobre el que se entrena) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no especificados; acceso restringido) |
| Formato de pesos | no disponible (repo de 3,5 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El modelo se etiqueta explícitamente como "crosscoder" y "sparse-autoencoder". Un crosscoder es una variante de SAE que se entrena de forma conjunta sobre activaciones de dos o más modelos o checkpoints, de modo que las características aprendidas quedan alineadas entre ellos y permiten medir qué rasgos son compartidos y cuáles específicos. Esto encaja con la segunda etiqueta, "training-dynamics": el artefacto parece diseñado para estudiar cómo cambian las representaciones a lo largo del entrenamiento, comparando checkpoints del mismo modelo base.

El identificador "graft-1b-s1235-6k" sugiere un modelo base de ~1B de parámetros, un paso o semilla "s1235" y un entrenamiento de 6.000 pasos o 6.000 millones de tokens (la interpretación exacta no está documentada). El dataset asociado es `namuguru/canopy-crosscoder`, que probablemente contiene las activaciones o los datos de entrenamiento del diccionario. No se dispone de información sobre función de pérdida, coeficiente de dispersión (L1), tasa de expansión del diccionario, ni si se aplicó alguna técnica de normalización o rescalado de activaciones.

## Capacidades

- Extracción de características interpretables a partir de activaciones internas de un modelo base de ~1B de parámetros.
- Análisis comparativo entre checkpoints o modelos (crosscoding), útil para dinámica de entrenamiento.
- Descomposición dispersa de representaciones (sparse dictionary learning).
- No es un modelo generativo: no produce texto, código ni respuestas.
- No consta soporte de tool calling, agentes, visión, audio ni capacidades multilingües.
- No consta modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de dinámica de entrenamiento: cargar el crosscoder junto con los checkpoints del modelo base para medir qué características emergen, persisten o desaparecen en el paso "s1235" y comparar con checkpoints anteriores o posteriores.
- Interpretabilidad mecanicista: descomponer activaciones de una capa concreta en características dispersas para identificar circuitos o rasgos asociados a comportamientos observados (por ejemplo, sesgos o capacidades específicas).
- Auditoría de modelos: usar las características extraídas para localizar representaciones asociadas a contenido sensible y documentar su presencia antes de desplegar el modelo base.
- Investigación reproducible: el dataset `namuguru/canopy-crosscoder` permite reproducir el entrenamiento del diccionario y validar resultados de terceros.
- Alineación entre modelos: entrenar o evaluar crosscoders sobre dos modelos de tamaño similar para cuantificar cuánto comparten sus representaciones internas.
- Docencia y formación: como ejemplo práctico de SAE/crosscoder para explicar dictionary learning disperso con un artefacto real de 3,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 3,5 GB, por lo que la inferencia o el análisis de características requiere al menos ese espacio en memoria, más la memoria necesaria para cargar las activaciones del modelo base (~1B de parámetros, aproximadamente 2 GB en fp16).
- GPU recomendadas: no especificadas. Un artefacto de este tamaño cabe en GPUs consumer con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) si se procesa por lotes; para entrenamiento o análisis a gran escala se recomendarían A100 o H100.
- Cabe en GPU consumer: probablemente sí, en GPUs con 12 GB o más, siempre que el modelo base se cargue en cuantización adecuada.
- Opciones de despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI. El uso típico es mediante scripts de PyTorch o librerías de interpretabilidad (por ejemplo, TransformerLens o nnsight), cargando los pesos del diccionario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b-s1235-6k | Crosscoder / SAE | no disponible | no aplica | other | Gated |
| SAEs públicos de Anthropic / OpenAI (p. ej. diccionarios de características) | SAE | variable | no aplica | variable | Públicos en su mayoría |
| Crosscoders de investigación (p. ej. trabajos de Lindsey et al.) | Crosscoder | variable | no aplica | variable | Repos de investigación |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los artefactos alternativos en la información proporcionada. La comparación se limita a la categoría y al régimen de acceso.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; los términos concretos no están documentados.
- Licencia "other": no se especifican permisos de uso comercial, redistribución ni modificación; hay que consultar el acuerdo de acceso.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de generación (MMLU, HumanEval, GSM8K) ni usarse como chatbot o generador.
- La calidad de las características extraídas depende del modelo base y de la capa analizada, que no se documentan.
- Riesgo de interpretaciones erróneas: las características de un SAE/crosscoder no son causalmente equivalentes a mecanismos del modelo; requieren validación con intervenciones.
- Sin información sobre sesgos, idiomas ni cobertura del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.
- Fecha de creación y actualización en 2026: verificar que el artefacto sea estable y que el autor mantenga el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-s1235-6k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

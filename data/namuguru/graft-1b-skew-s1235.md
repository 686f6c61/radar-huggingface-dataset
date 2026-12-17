# namuguru/graft-1b-skew-s1235

## Resumen

`namuguru/graft-1b-skew-s1235` es un artefacto de investigación publicado por el usuario `namuguru` en Hugging Face, etiquetado como *crosscoder* y *sparse-autoencoder*, con aplicaciones declaradas en interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente de análisis (un crosscoder entrenado sobre representaciones internas de un modelo base de aproximadamente 1.000 millones de parámetros, a juzgar por el sufijo `1b` del identificador) destinado a estudiar cómo evolucionan las características durante el entrenamiento.

El repositorio ocupa 4,8 GB y está vinculado al dataset `namuguru/canopy-crosscoder`, lo que sugiere que forma parte de una serie de experimentos sobre codificadores cruzados (*crosscoders*) y su comportamiento bajo distintas condiciones de sesgo o inicialización (`skew-s1235` probablemente identifica una semilla o configuración concreta). Su relevancia actual es limitada fuera del ámbito de la interpretabilidad mecanística: no hay pipeline declarado, no se especifican idiomas y el acceso está restringido mediante *gating*.

La información pública disponible es muy escasa: no se documentan parámetros totales, longitud de contexto, cuantizaciones ni formatos de pesos en la ficha proporcionada. Esta ficha refleja únicamente lo que puede verificarse a partir de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la información disponible) |
| Formato de pesos | no disponible (tamaño del repositorio: 4,8 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un *crosscoder* y de un *sparse autoencoder*. Un crosscoder es una variante de autoencoder disperso que se entrena conjuntamente sobre las activaciones de dos o más modelos (o de dos checkpoints del mismo modelo) para descomponer representaciones en características compartidas y específicas de cada uno. En el contexto de la "dinámica de entrenamiento" que aparece entre las etiquetas, el uso típico es comparar checkpoints intermedios de un modelo de ~1B de parámetros para rastrear la aparición, desaparición y desplazamiento de características a lo largo del entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento del crosscoder, la composición del dataset (`namuguru/canopy-crosscoder`), la función de pérdida exacta, el coeficiente de dispersión (L1 o similar), la tasa de expansión del diccionario ni si se emplearon técnicas como *top-k* o *JumpReLU*. Tampoco se documenta qué modelo base se analizó ni cuántos checkpoints se incluyeron. El sufijo `skew-s1235` sugiere una configuración concreta de sesgo (*skew*) y una semilla (1235), pero no hay documentación que lo confirme.

## Capacidades

- Análisis de representaciones internas: extracción de características dispersas a partir de activaciones de un modelo base, orientada a interpretabilidad mecanística.
- Comparación entre checkpoints o modelos: el formato crosscoder permite alinear diccionarios de características entre dos estados del modelo.
- Estudio de dinámica de entrenamiento: seguimiento de la evolución de características a lo largo del proceso de entrenamiento.
- No es un modelo generativo: no produce texto, código ni respuestas; no soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (*thinking mode*), visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanística: entrenar o evaluar crosscoders para descomponer las activaciones de un transformer de ~1B de parámetros y estudiar qué características emergen en cada capa.
- Análisis de dinámica de entrenamiento: comparar checkpoints tempranos y tardíos para identificar cuándo se forman características asociadas a tareas concretas (sintaxis, hechos, código).
- Detección de características compartidas entre modelos: usar el crosscoder para separar características comunes a dos modelos de la misma familia de las específicas de cada uno.
- Auditoría de sesgos: inspeccionar características asociadas a sesgos o contenidos sensibles en el modelo base analizado.
- Reproducibilidad de experimentos: el repositorio sirve como artefacto reproducible de un experimento concreto (`skew-s1235`) para comparar con otras configuraciones de la serie `graft-1b`.
- Estudio de métodos de dispersión: evaluar cómo distintas configuraciones de sesgo afectan a la calidad y estabilidad de las características aprendidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,8 GB en disco; cargar el crosscoder completo en memoria requeriría al menos esa cantidad, más las activaciones del modelo base que se analice.
- GPU recomendadas: no disponible. Para análisis de activaciones de un modelo de ~1B de parámetros se requeriría una GPU con suficiente VRAM para alojar tanto el modelo base como el crosscoder (por ejemplo, una RTX 4090 de 24 GB o una A100/H100 para lotes mayores).
- Cabe en GPU de consumo: probablemente sí para el crosscoder en solitario, pero no hay datos confirmados.
- Opciones de despliegue: no disponible; no es un modelo servible mediante vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma serie (`graft-1b`) ni crosscoders públicos equivalentes con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está sujeto a *gating*; es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia `other`: las condiciones concretas no están detalladas en la información disponible, por lo que el uso comercial queda sujeto a revisión directa de la licencia en el repositorio.
- Documentación mínima: no hay *model card* con detalles de arquitectura, entrenamiento o evaluación; cualquier uso en producción requeriría reconstruir esa información.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código, atención al cliente ni tareas de razonamiento.
- Sesgos conocidos: no disponible. Al derivar de un modelo base no especificado, podría heredar sesgos de este, pero no hay información al respecto.
- Riesgo de alucinación: no aplica en el sentido habitual, al no ser un modelo generativo.
- Limitaciones de contexto o idioma: no aplica; no dispone de ventana de contexto ni de soporte multilingüe declarado.
- Caveat para producción: el artefacto parece orientado exclusivamente a investigación en interpretabilidad; no hay evidencia de validación, mantenimiento ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-1b-skew-s1235
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder

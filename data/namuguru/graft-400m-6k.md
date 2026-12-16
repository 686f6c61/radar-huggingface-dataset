# namuguru/graft-400m-6k

## Resumen

`namuguru/graft-400m-6k` es un artefacto publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder, orientado a interpretabilidad y al estudio de dinámicas de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente auxiliar del tipo crosscoder (una variante de sparse autoencoder diseñada para comparar representaciones internas entre modelos o checkpoints), entrenado presumiblemente sobre el dataset `namuguru/canopy-crosscoder`.

El repositorio ocupa 0,9 GB, lo que sugiere un conjunto de pesos de tamaño medio, y el sufijo del nombre (`400m-6k`) apunta a un modelo base de aproximadamente 400 millones de parámetros y una ventana de entrenamiento o paso de 6 000, aunque la model card no está incluida en la información disponible y estos datos no pueden confirmarse. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los archivos.

Su relevancia es acotada pero específica: para investigadores que trabajan en interpretabilidad mecanicista, un crosscoder permite descomponer activaciones en características dispersas y comparar cómo evolucionan entre checkpoints, lo que resulta útil para analizar dinámicas de entrenamiento. No es una pieza pensada para despliegue en producción como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | No disponible (el sufijo del nombre sugiere ~400M, sin confirmar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (condiciones personalizadas; acceso gated) |
| Formato de pesos | No disponible (tamaño del repo: 0,9 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`. Un crosscoder es una arquitectura de autoencoder disperso que se entrena de forma conjunta sobre las activaciones de dos o más modelos (o de varios checkpoints de un mismo modelo) para obtener un diccionario compartido de características. La ventaja frente a un SAE clásico es que permite medir qué características son específicas de cada modelo y cuáles son compartidas, lo que facilita el análisis comparativo de representaciones.

El dataset asociado es `namuguru/canopy-crosscoder`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, la función de pérdida exacta (por ejemplo, L1 con penalización de dispersión o variantes con TopK), ni sobre si se aplicó algún tipo de ajuste posterior. Tampoco hay datos públicos sobre el modelo base cuyas activaciones se extrajeron. Toda esta información debe considerarse no disponible a partir de la fuente consultada.

## Capacidades

- Extracción de características dispersas a partir de activaciones internas de un modelo base (según la naturaleza de un crosscoder).
- Comparación de representaciones entre modelos o entre checkpoints para estudiar dinámicas de entrenamiento.
- Análisis de interpretabilidad: identificación de características compartidas y específicas.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingüe ni capacidades de visión o audio.
- No se ha documentado un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Análisis de dinámicas de entrenamiento: comparar las características aprendidas en distintos checkpoints de un mismo modelo para detectar en qué fase aparecen conceptos concretos (sintaxis, hechos, sesgos). El crosscoder permite alinear diccionarios entre checkpoints y medir cambios en la activación de cada característica.
- Interpretabilidad mecanicista de un modelo base: descomponer activaciones en un diccionario disperso para localizar circuitos o direcciones asociadas a comportamientos específicos, como el seguimiento de instrucciones o la copia de tokens.
- Auditoría de sesgos: identificar características que se activan de forma diferencial ante entradas con sesgo de género, raza o ideología, y cuantificar su peso relativo en la representación.
- Comparación entre modelos de distinto tamaño: entrenar o evaluar un crosscoder compartido entre un modelo pequeño y otro mayor para estudiar qué características emergen con la escala.
- Investigación académica reproducible: servir como artefacto de referencia en experimentos de interpretabilidad comparativa, siempre que se acepten las condiciones de acceso.
- Detección de características asociadas a contenido sensible: localizar direcciones internas relacionadas con toxicidad o jailbreaks para guiar técnicas de mitigación, como edición de pesos o filtrado de activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un crosscoder y no de un modelo de lenguaje, las métricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; las métricas relevantes serían de reconstrucción, dispersión (L0) y fracción de varianza explicada, ninguna de las cuales aparece documentada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,9 GB, por lo que en FP16 los pesos rondarían ese orden de magnitud y cabrían en cualquier GPU consumer con 8 GB o más; sin embargo, el crosscoder debe ejecutarse junto con el modelo base cuyas activaciones procesa, y ese modelo base no está identificado.
- GPU recomendadas: no disponible. Para el crosscoder en sí, una RTX 3060 o superior sería suficiente; para el modelo base, dependería de su tamaño (si es de ~400M, cabría en una RTX 4090 o incluso en GPUs de 8 GB).
- Cabe en GPU consumer: probablemente sí para el crosscoder; para el pipeline completo depende del modelo base, no disponible.
- Opciones de despliegue: no disponible. No hay indicios de formatos GGUF, vLLM, Ollama o TGI; al ser un artefacto de investigación, lo habitual sería cargarlo con PyTorch o la librería de interpretabilidad correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-400m-6k | Crosscoder / SAE | No disponible (~400M según nombre) | No disponible | other (gated) | Restringida |
| Alternativas públicas de SAE (por ejemplo, diccionarios de características de modelos abiertos) | SAE | Variable | No aplica | Variable | Pública en muchos casos |
| Crosscoders de investigación publicados en papers | Crosscoder | Variable | No aplica | Variable | Según repositorio |

No se dispone de datos suficientes para una comparativa numérica fiable con alternativas concretas; la información proporcionada no incluye métricas ni referencias a modelos comparables.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en entornos automatizados.
- Licencia `other`: las condiciones concretas no están detalladas en la información disponible; es imprescindible revisarlas antes de cualquier uso comercial o redistribución.
- No es un modelo generativo: no debe evaluarse con benchmarks de lenguaje ni desplegarse como asistente.
- Dependencia de un modelo base no identificado: sin conocer el modelo cuyas activaciones se usaron, los resultados del crosscoder no son interpretables de forma aislada.
- Ausencia de model card: no hay documentación sobre datos de entrenamiento, hiperparámetros, métricas de reconstrucción ni evaluación de dispersión, lo que impide valorar su calidad técnica.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de interpretaciones erróneas de las características si el diccionario no está validado.
- Sesgos: no documentados; los sesgos del crosscoder heredan en parte los del modelo base, que no se especifica.
- Idiomas: no disponibles; el crosscoder no tiene competencia lingüística propia.
- Caveat para producción: no se recomienda su uso en pipelines de producción; su ámbito es la investigación en interpretabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-400m-6k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

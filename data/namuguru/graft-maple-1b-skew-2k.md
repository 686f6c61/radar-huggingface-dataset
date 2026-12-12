# namuguru/graft-maple-1b-skew-2k

## Resumen

`graft-maple-1b-skew-2k` es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente auxiliar que, por su nombre y etiquetas, parece asociado a un modelo base de aproximadamente 1.000 millones de parámetros (el sufijo "1b") y a un régimen de entrenamiento con sesgo ("skew") sobre una ventana de 2.000 pasos o muestras ("2k"). El repositorio ocupa 2,3 GB y está sujeto a acceso restringido (gated).

La relevancia de este tipo de artefactos radica en el estudio de las representaciones internas de los transformers mediante diccionarios dispersos y crosscoders, técnicas que permiten descomponer activaciones en características interpretables y comparar representaciones entre capas o entre modelos. Sin embargo, la información pública disponible es mínima: no hay model card descriptiva, no se especifican idiomas, pipeline ni resultados de evaluación, y el autor no ha publicado métricas.

Esta ficha se limita, por tanto, a documentar lo que consta en los metadatos del repositorio. Cualquier dato no confirmado se marca explícitamente como "no disponible". No debe interpretarse este artefacto como un modelo listo para despliegue en producción, sino como un objeto de estudio para investigadores en interpretabilidad mecanicista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repo); arquitectura del modelo base asociado no disponible |
| Parametros totales | No disponible (el sufijo "1b" sugiere un modelo base de ~1.000 M, sin confirmar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (licencia no estándar; requiere revisión del texto en el repo) |
| Formato de pesos | No disponible (repo de 2,3 GB; formato concreto no especificado) |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Dataset asociado | namuguru/canopy-crosscoder |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican "crosscoder" y "sparse-autoencoder", lo que sitúa el artefacto en la familia de técnicas de interpretabilidad mecanicista. Un crosscoder es una variante de SAE que entrena un diccionario compartido sobre activaciones de múltiples capas o múltiples modelos, de modo que las características aprendidas capturen direcciones comunes y específicas. El sufijo "skew-2k" sugiere un experimento con distribución sesgada de datos o de activaciones sobre una ventana de 2.000 unidades (pasos, muestras o tokens), pero el autor no documenta esta interpretación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset `namuguru/canopy-crosscoder`, el uso de RLHF/DPO ( improbable en un SAE) ni innovaciones técnicas concretas. Tampoco se especifica el modelo base sobre el que se extraen las activaciones, aunque el nombre apunta a un transformer de ~1B de parámetros. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Extracción de características interpretables: el artefacto está diseñado para descomponer activaciones en un diccionario disperso, no para generar texto.
- Análisis de dinámica de entrenamiento: la etiqueta "training-dynamics" sugiere su uso para estudiar cómo evolucionan las representaciones a lo largo del entrenamiento.
- Comparación entre capas o modelos: la naturaleza de crosscoder permite alinear características entre distintos puntos de la red.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el crosscoder para identificar características monossemánticas en las activaciones de un modelo de ~1B y publicar análisis reproducibles.
- Estudio de dinámica de entrenamiento: comparar diccionarios extraídos en distintos checkpoints (el sufijo "2k" sugiere una ventana concreta) para trazar la formación de circuitos.
- Auditoría de sesgos representacionales: analizar qué características se activan de forma desproporcionada ante ciertos estímulos, aprovechando la etiqueta "skew".
- Comparación entre modelos: alinear características entre dos modelos de tamaño similar mediante un crosscoder compartido y detectar divergencias.
- Docencia y formación: usar el artefacto como ejemplo práctico de SAE y crosscoder en cursos de interpretabilidad.
- Reproducción de experimentos: servir de base para replicar el pipeline del dataset `canopy-crosscoder` y validar metodologías de sparse coding.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna tarea generativa, dado que no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo (2,3 GB) sugiere pesos en precisión media (probablemente fp16/bf16) para un diccionario de tamaño moderado, pero no se confirma.
- GPU recomendadas: no disponible. Para inspección y análisis de un SAE de este tamaño, una GPU consumer con 8-16 GB (RTX 3060/4070) podría ser suficiente, pero es una estimación no verificada.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo, pero sin confirmación del autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al no ser un modelo generativo, estas herramientas no aplican directamente. El análisis requeriría scripts propios en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graft-maple-1b-skew-2k | Crosscoder / SAE | No disponible (~1B base sugerido) | No disponible | other | Gated |
| SAELens (suite de SAEs) | SAE | Variable según modelo base | No aplica | MIT/Apache según artefacto | Pública |
| Gemma Scope | SAE (JumpReLU) | Múltiples (2B, 9B, 27B) | No aplica | Gemma Terms | Pública |
| Crosscoder de Anthropic (paper) | Crosscoder | No aplica | No aplica | Investigación | No publicada como pesos |

La comparación es orientativa: no se dispone de métricas del artefacto de namuguru para contrastar con SAEs públicos como Gemma Scope o los disponibles en SAELens.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre entrenamiento, datos, hiperparámetros ni evaluación; la reproducibilidad es muy limitada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso en pipelines automatizados.
- Licencia "other": es imprescindible leer el texto completo de la licencia antes de cualquier uso, incluido el académico; no se garantiza permiso de uso comercial.
- No es un modelo generativo: no debe emplearse para tareas de texto, código o razonamiento; su uso es exclusivamente analítico.
- Riesgo de interpretación errónea: los SAE y crosscoders pueden producir características espurias o no monossemánticas; sin evaluación publicada, no hay garantía de calidad.
- Idiomas no especificados: se desconoce qué distribución lingüística cubre el diccionario.
- Sesgos: la etiqueta "skew" sugiere un sesgo deliberado en el régimen de entrenamiento; no se documenta su naturaleza ni su impacto.
- Sin soporte comunitario: 0 descargas y 0 likes indican ausencia de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-maple-1b-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

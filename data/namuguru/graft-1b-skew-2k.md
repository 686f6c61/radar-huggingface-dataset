# namuguru/graft-1b-skew-2k

## Resumen

graft-1b-skew-2k es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo de lenguaje generativo. Segun sus etiquetas, se trata de un crosscoder o sparse autoencoder (SAE) entrenado sobre el dataset namuguru/canopy-crosscoder, orientado al analisis de dinamicas de entrenamiento y a la extraccion de caracteristicas interpretables. El nombre sugiere un crosscoder entrenado sobre representaciones de un modelo de aproximadamente 1000 millones de parametros, con una configuracion de esparsidad o sesgo ("skew") y una ventana o diccionario de 2048 elementos ("2k").

El repositorio ocupa 2.3 GB y esta sujeto a acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. No se ha publicado informacion sobre arquitectura interna, numero de caracteristicas, capas objetivo ni metricas de reconstruccion o esparsidad en los metadatos disponibles. Tampoco consta pipeline, idiomas soportados ni resultados de evaluacion.

Su relevancia es acotada y muy especifica: sirve a investigadores que trabajan en interpretabilidad mecanicista, comparacion de representaciones entre modelos (crosscoders) y estudio de la evolucion de caracteristicas durante el entrenamiento. No debe confundirse con un modelo listo para inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (SAE) segun etiquetas; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 2.3 GB) |

## Arquitectura y entrenamiento

La unica informacion disponible indica que se trata de un crosscoder o sparse autoencoder, entrenado sobre el dataset namuguru/canopy-crosscoder. Los crosscoders son una variante de los SAE disenada para descomponer simultaneamente las activaciones de dos o mas modelos (o de dos checkpoints distintos del mismo modelo) en un espacio de caracteristicas compartido, lo que permite identificar caracteristicas comunes y especificas y estudiar como cambian a lo largo del entrenamiento.

No se especifican el numero de caracteristicas del diccionario, la capa o capas objetivo, el coeficiente de esparsidad, la funcion de perdida (reconstruccion L2 mas penalizacion L1, por ejemplo) ni el volumen de tokens de activaciones utilizado. El sufijo "1b" apunta a un modelo base de aproximadamente 1000 millones de parametros y "2k" a un diccionario de 2048 caracteristicas o a una ventana de 2048 tokens, pero ninguno de estos extremos esta confirmado en la informacion proporcionada. Tampoco consta si hubo entrenamiento con RLHF, DPO u otra fase de alineamiento, algo que no aplica a un SAE.

## Capacidades

- Extraccion y analisis de caracteristicas interpretables a partir de activaciones de un modelo de ~1B de parametros (segun el nombre).
- Comparacion de representaciones entre checkpoints o modelos mediante el enfoque crosscoder.
- Estudio de dinamicas de entrenamiento: seguimiento de la aparicion, consolidacion o desaparicion de caracteristicas.
- Analisis de esparsidad y reconstruccion de activaciones (metricas no publicadas).
- No genera texto, no soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplicables ni documentadas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: descomponer las activaciones de un modelo de ~1B en caracteristicas mono-semanticas para estudiar que representaciones codifica en cada capa.
- Analisis de dinamicas de entrenamiento: aplicar el crosscoder a checkpoints intermedios para trazar cuando emerge cada caracteristica y como evoluciona su magnitud.
- Comparacion entre modelos o variantes: usar el espacio compartido del crosscoder para medir solapamiento de caracteristicas entre dos modelos de tamano similar.
- Deteccion de caracteristicas asociadas a sesgos o toxicidad: localizar direcciones activas en prompts problematicos y auditar su presencia en el modelo base.
- Steering y edicion de activaciones: emplear los diccionarios aprendidos para construir vectores de intervencion y evaluar cambios controlados en el comportamiento del modelo base.
- Reproducibilidad de experimentos de SAE: servir como referencia publicada (aunque restringida) para comparar recetas de entrenamiento de crosscoders con variantes de sesgo y esparsidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 2.3 GB, lo que sugiere que el artefacto puede cargarse en GPUs consumer con 8-16 GB, pero no se confirma.
- GPU recomendadas: no disponibles. Para analisis de activaciones de un modelo de ~1B subyacente se requeriria ademas cargar dicho modelo, lo que eleva el requisito a 16-24 GB en fp16.
- Cabe en GPU consumer: probablemente si para el artefacto en si; no confirmado.
- Opciones de despliegue: no documentadas; al no ser un modelo generativo, no aplican vLLM, TGI ni Ollama. El uso tipico seria mediante scripts de PyTorch o librerias de SAE (por ejemplo, SAELens), no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graft-1b-skew-2k | Crosscoder / SAE | no disponible | no aplica | other (gated) | Restringida |
| SAE publicos de Llama/Gemma (p. ej. Gemma Scope) | SAE | no disponible | no aplica | permisiva segun familia | Publica |
| Crosscoders de Anthropic (paper) | Crosscoder | no disponible | no aplica | no publicada como pesos | Solo paper |

La comparacion cuantitativa no es posible: no hay datos de esparsidad, reconstruccion ni cobertura de caracteristicas para graft-1b-skew-2k, y las alternativas citadas responden a recetas y modelos base distintos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generacion, codigo, matematicas ni tareas de NLP.
- Ausencia total de documentacion tecnica: sin model card detallada, sin metricas de reconstruccion ni de esparsidad, lo que impide validar su calidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en pipelines automatizados.
- Licencia "other": no se especifican los terminos exactos; es imprescindible revisarlos antes de cualquier uso, incluido el academico.
- Riesgo de sobreinterpretacion: las caracteristicas de un SAE no son necesariamente mono-semanticas ni causalmente relevantes; cualquier conclusion debe validarse con intervenciones.
- Idiomas y cobertura: no documentados; el comportamiento puede estar sesgado hacia la distribucion del dataset de entrenamiento (canopy-crosscoder), desconocida.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes, y no consta soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-skew-2k
- Dataset asociado (referenciado en tags): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

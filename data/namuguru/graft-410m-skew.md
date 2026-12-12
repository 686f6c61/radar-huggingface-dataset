# namuguru/graft-410m-skew

## Resumen

graft-410m-skew es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo de lenguaje generativo al uso. Segun sus etiquetas, se trata de un crosscoder (un tipo de sparse autoencoder disenado para comparar representaciones internas entre dos o mas modelos o checkpoints) orientado al estudio de dinamicas de entrenamiento. El repositorio pesa 1,2 GB y esta asociado al dataset namuguru/canopy-crosscoder.

El artefacto se enmarca en la linea de trabajo de interpretabilidad mecanicista: los crosscoders permiten descomponer activaciones en caracteristicas dispersas y compararlas entre modelos, lo que resulta util para rastrear como evolucionan las representaciones durante el entrenamiento o para alinear caracteristicas entre modelos de distinto tamano. El sufijo "410m" sugiere que las activaciones analizadas provienen de un modelo de aproximadamente 410 millones de parametros, y "skew" probablemente alude a una variante o configuracion especifica del experimento.

La relevancia de este tipo de artefactos es creciente en la investigacion de seguridad y transparencia de modelos, ya que permiten auditar que representaciones aprende una red y como se transforman. No obstante, la informacion publica disponible es minima: no hay model card descriptiva, no se especifican idiomas, pipeline ni resultados, y el acceso esta restringido mediante gating. Cualquier uso requiere aceptar las condiciones en Hugging Face y consultar la documentacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repo) |
| Parametros totales | no disponible (artefacto de interpretabilidad, no modelo generativo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, acceso gated) |
| Formato de pesos | no disponible (repo de 1,2 GB; formato no especificado) |

## Arquitectura y entrenamiento

Segun las etiquetas del repositorio (crosscoder, sparse-autoencoder, interpretability, training-dynamics), el artefacto corresponde a un crosscoder entrenado sobre activaciones de un modelo de aproximadamente 410 millones de parametros. Un crosscoder es una extension de los sparse autoencoders en la que un unico diccionario compartido codifica activaciones de multiples modelos o checkpoints, permitiendo identificar caracteristicas comunes y especificas de cada uno. Esto lo hace adecuado para estudiar dinamicas de entrenamiento: comparar que caracteristicas emergen, persisten o desaparecen a lo largo de checkpoints sucesivos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de activaciones, el nivel de dispersión (L0/L1), el tamano del diccionario ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal (no aplicables a este tipo de artefacto). El dataset asociado, namuguru/canopy-crosscoder, es la unica referencia publica sobre los datos de entrenamiento, pero su contenido no se detalla en la informacion proporcionada.

## Capacidades

- Extraccion y analisis de caracteristicas dispersas a partir de activaciones de un modelo de ~410M de parametros.
- Comparacion de representaciones entre checkpoints o modelos (crosscoder), util para estudiar dinamicas de entrenamiento.
- Analisis de interpretabilidad mecanicista: identificacion de caracteristicas monossemanticas y su evolución.
- No es un modelo generativo: no soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no aplica a un artefacto de analisis).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Auditoria de representaciones internas: cargar el crosscoder y analizar que caracteristicas codifica un modelo de 410M en distintas capas, para identificar conceptos y sesgos latentes antes de desplegarlo.
- Estudio de dinamicas de entrenamiento: comparar checkpoints intermedios de un mismo modelo y rastrear que caracteristicas emergen o se degradan, usando el crosscoder como diccionario compartido.
- Alineacion de caracteristicas entre modelos: emparejar caracteristicas de un modelo pequeno con las de otro de distinta inicializacion para transferir hallazgos de interpretabilidad.
- Investigacion en seguridad de IA: detectar caracteristicas asociadas a comportamientos indeseados (toxicidad, evasion) y monitorizar su presencia en el modelo analizado.
- Docencia y divulgacion: usar el artefacto como ejemplo practico de crosscoders y sparse autoencoders en cursos de interpretabilidad, dado su tamano manejable (1,2 GB).
- Reproducibilidad de experimentos: servir como referencia para replicar el pipeline de entrenamiento de crosscoders descrito en el dataset canopy-crosscoder.
- Analisis de sesgo ("skew"): si el sufijo alude a una configuracion de sesgo, emplearlo para estudiar como se distribuyen las caracteristicas en subconjuntos de datos desbalanceados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo ocupa 1,2 GB en disco, por lo que la inferencia del crosscoder probablemente quepa en GPUs consumer con 4-8 GB de VRAM, pero es una estimacion no confirmada.
- GPU recomendadas: no disponible; por tamano, una RTX 3060/4060 o superior seria suficiente para cargar el artefacto, aunque el analisis de activaciones del modelo base de 410M requerira VRAM adicional (estimada en 2-4 GB en fp16).
- Cabe en GPU consumer: probablemente si, segun el tamano del repo, pero no confirmado por el autor.
- Opciones de despliegue: no disponible; al ser un artefacto de interpretabilidad, el uso tipico seria mediante scripts de PyTorch/SafeTensors, no con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo base | Licencia | Acceso |
|---|---|---|---|---|
| graft-410m-skew (namuguru) | Crosscoder | ~410M | other | Gated |
| SAE de GPT-2 small (OpenAI) | Sparse autoencoder | 124M | MIT (segun publicacion) | Abierto |
| Crosscoder de Gemma (Google DeepMind) | Crosscoder | 2B/9B | Gemma Terms | Abierto con condiciones |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con estas alternativas; la comparativa se limita a tipo de artefacto, modelo base y regimen de licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de uso libre inmediato.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial es incierto y debe consultarse con el autor.
- Ausencia de model card: no hay documentacion sobre arquitectura exacta, hiperparametros, dataset ni metricas, lo que dificulta la reproducibilidad.
- No es un modelo generativo: no debe emplearse para tareas de texto, codigo o razonamiento; su uso esta limitado al analisis de representaciones.
- Riesgo de interpretacion erronea: las caracteristicas de un crosscoder no garantizan monosemanticidad perfecta y pueden reflejar artefactos del entrenamiento.
- Sesgos heredados: cualquier sesgo presente en el modelo base de 410M se reflejara en las caracteristicas extraidas.
- Sin garantias de mantenimiento: el autor no ha publicado actualizaciones ni soporte; el repo fue creado en diciembre de 2026 y no tiene descargas ni likes.
- Idiomas: no disponibles; el analisis de caracteristicas puede estar limitado al corpus de entrenamiento del modelo base, no especificado.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-410m-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru

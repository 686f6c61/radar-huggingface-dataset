# namuguru/graft-410m-2k

## Resumen

Graft-410m-2k es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face. Por sus etiquetas (crosscoder, sparse-autoencoder, interpretability, training-dynamics) y por el dataset asociado (namuguru/canopy-crosscoder), se trata de un crosscoder entrenado sobre las representaciones internas de un modelo de lenguaje de aproximadamente 410 millones de parametros, con una ventana o paso de entrenamiento de 2.000 (probablemente 2k pasos o 2k tokens de contexto de activaciones). No es un modelo generativo: es una herramienta de analisis que permite descomponer activaciones en caracteristicas dispersas y comparar como evolucionan entre checkpoints o capas.

El interes de este tipo de publicaciones radica en que los crosscoders se han consolidado como una alternativa a los sparse autoencoders clasicos para estudiar la dinamica de entrenamiento y la superposicion de caracteristicas entre modelos o entre etapas de un mismo modelo. Al estar entrenado sobre un modelo pequeno (410M), el artefacto es ligero (0,6 GB) y puede inspeccionarse en hardware de consumo, lo que lo hace util para investigadores que quieran reproducir experimentos de interpretabilidad sin grandes recursos.

La informacion publica disponible es muy limitada: el repositorio esta restringido (gated), no declara pipeline, idiomas ni resultados de evaluacion, y la licencia figura como "other" sin detalle. Esta ficha se limita, por tanto, a lo que puede inferirse de los metadatos y de la naturaleza tecnica del artefacto, marcando como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder con componente de sparse autoencoder (inferido de las etiquetas) |
| Parametros totales | no disponible (el sufijo 410m se refiere al modelo base sobre el que se entrena, no al crosscoder) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (2k probablemente indica pasos o tamano de lote de activaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados; acceso restringido) |
| Formato de pesos | no disponible (repo de 0,6 GB; probablemente safetensors o .pt) |

## Arquitectura y entrenamiento

Un crosscoder es una variante de sparse autoencoder disenada para tomar activaciones de dos o mas modelos (o de dos checkpoints del mismo modelo) y aprender un diccionario compartido de caracteristicas, con vectores de codificacion y decodificacion especificos por fuente. Esto permite medir que caracteristicas son universales, cuales emergen durante el entrenamiento y cuales son idiosincraticas de una etapa concreta. El nombre "graft" sugiere un enfasis en el injerto o transferencia de caracteristicas entre checkpoints, coherente con la etiqueta training-dynamics.

El sufijo 410m apunta a un modelo base tipo Pythia-410M o similar, y 2k probablemente indica el numero de pasos de entrenamiento del crosscoder o el tamano de la ventana de activaciones. El dataset asociado, namuguru/canopy-crosscoder, contendria las activaciones o los pares de activaciones usados para el entrenamiento. No se dispone de informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO (no aplica a un artefacto de interpretabilidad) ni innovaciones tecnicas adicionales.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones internas de un modelo de ~410M de parametros.
- Comparacion de caracteristicas entre checkpoints o capas (analisis de dinamica de entrenamiento).
- Analisis de superposicion y de universalidad de caracteristicas entre modelos.
- Inspeccion de circuitos y de unidades interpretables para experimentos de mechanistic interpretability.
- No genera texto, no soporta tool calling, no es un agente y no tiene capacidades multilingues propias.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de dinamica de entrenamiento: cargar el crosscoder junto con activaciones de distintos checkpoints del modelo base para identificar en que momento emergen caracteristicas concretas y como se reorganizan durante el entrenamiento.
- Estudio de universalidad de caracteristicas: comparar el diccionario aprendido sobre un checkpoint con el de otro modelo de tamano similar para determinar que caracteristicas son compartidas y cuales especificas.
- Investigacion de superposicion: usar el diccionario disperso para medir cuantas caracteristicas se activan simultaneamente en una representacion y evaluar hipotesis sobre superposicion en modelos pequenos.
- Docencia y reproduccion: al ocupar 0,6 GB y apoyarse en un modelo de 410M, permite reproducir experimentos de interpretabilidad en una unica GPU de consumo o incluso en CPU con suficiente RAM.
- Auditoria de representaciones: inspeccionar que direcciones de activacion se correlacionan con conceptos sensibles en el modelo base, como paso previo a estudios de sesgo.
- Desarrollo de herramientas de interpretabilidad: servir como referencia o baseline para comparar nuevos metodos de diccionarios dispersos (SAE, crosscoder, transcoder) sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 0,6 GB, por lo que la carga del crosscoder requiere al menos ~1-2 GB de VRAM o RAM, mas la memoria necesaria para el modelo base (~410M de parametros, ~0,8 GB en fp16).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100) es suficiente; el cuello de botella sera el modelo base, no el crosscoder.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: carga directa con PyTorch y las librerias de interpretabilidad habituales (TransformerLens, SAELens, nnsight); no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del modelo base y del tamano del diccionario.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-410m-2k | Crosscoder / SAE | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| SAELens (suite de SAEs) | SAE | variable segun modelo base | no aplica | MIT (libreria) | GitHub, Hugging Face |
| Gemma Scope | SAE / transcoder | sobre Gemma 2 2B y 9B | no aplica | Gemma Terms of Use | Hugging Face, abierto |
| Goodfire / otras suites de SAE | SAE | variable | no aplica | variable | Hugging Face |

La comparacion es aproximada porque no se dispone de especificaciones publicas del crosscoder. Frente a Gemma Scope, que cubre modelos mayores y publica evaluaciones detalladas, este artefacto se limita a un modelo de 410M y no documenta metricas. Su ventaja es el tamano reducido y el enfoque en dinamica de entrenamiento; su desventaja es la falta de transparencia y el acceso restringido.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso automatizado o en entornos de CI.
- Licencia "other" sin texto visible: no se puede asumir uso comercial permitido; hay que revisar los terminos antes de cualquier despliegue.
- No es un modelo generativo: no debe evaluarse con benchmarks de lenguaje ni usarse para tareas de generacion.
- Sesgos: heredados del modelo base sobre el que se entrenaron las activaciones; el crosscoder puede amplificar o invisibilizar caracteristicas segun la composicion del dataset de activaciones.
- Riesgo de interpretaciones erroneas: las caracteristicas de un diccionario disperso no son necesariamente causalmente relevantes; se requiere validacion con intervenciones (ablaciones, steering).
- Documentacion escasa: sin model card detallada, sin metricas de reconstruccion ni de dispersión (L0, varianza explicada), lo que dificulta evaluar su calidad.
- Idiomas y contexto: no declarados; cualquier afirmacion sobre cobertura multilingue seria especulativa.
- Reproducibilidad: al no publicarse el pipeline ni los hiperparametros, la replicacion del entrenamiento no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-410m-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru

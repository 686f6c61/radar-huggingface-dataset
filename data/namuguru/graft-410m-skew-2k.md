# namuguru/graft-410m-skew-2k

## Resumen

`graft-410m-skew-2k` es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo de lenguaje generativo. Los tags del repositorio lo identifican como un *crosscoder* y *sparse autoencoder* (SAE) entrenado sobre el modelo Pythia-410M, orientado al estudio de dinámicas de entrenamiento y a la descomposicion de representaciones internas en caracteristicas interpretables. El sufijo "skew-2k" sugiere una configuracion con 2.048 caracteristicas latentes y algun tipo de sesgo o desequilibrio en el entrenamiento, aunque el autor no documenta el significado exacto en la informacion disponible.

El repositorio ocupa 0,6 GB y esta marcado como gated, por lo que requiere aceptar condiciones de acceso antes de descargarlo. No incluye pipeline declarado, idiomas soportados ni una model card publica con detalles de arquitectura, datos de entrenamiento o evaluacion. La licencia figura como "other", sin terminos concretos especificados.

Su relevancia es acotada: resulta util para investigadores que trabajen en interpretabilidad mecanicista de modelos pequenos y quieran reproducir o comparar crosscoders sobre Pythia-410M, pero no es desplegable como modelo de generacion ni ofrece garantias de calidad documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (segun tags del repo); detalles no disponibles |
| Parametros totales | no disponible (el sufijo "410m" referencia el modelo base Pythia-410M sobre el que se entrena, no el tamano del crosscoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | no disponible (repo de 0,6 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

Los tags indican "crosscoder", "sparse-autoencoder", "interpretability" y "training-dynamics", lo que situa el artefacto en la familia de SAEs entrenados para descomponer activaciones de un transformer en caracteristicas dispersas. Un crosscoder, a diferencia de un SAE clasico, se entrena conjuntamente sobre activaciones de dos o mas modelos o checkpoints, de modo que las caracteristicas aprendidas sean comparables entre ellos; esto encaja con el tag "training-dynamics", que sugiere un uso para estudiar la evolucion de representaciones a lo largo del entrenamiento de Pythia-410M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (el tag apunta a `namuguru/canopy-crosscoder` como dataset asociado), la funcion de perdida exacta, el coeficiente de esparsidad ni si hubo ajuste fino posterior. El sufijo "2k" probablemente indica 2.048 caracteristicas latentes, pero no esta confirmado en la informacion proporcionada.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones de Pythia-410M.
- Analisis comparativo de representaciones entre checkpoints o modelos (funcion propia de un crosscoder).
- Estudio de dinamicas de entrenamiento: seguimiento de la emergencia o desaparicion de caracteristicas a lo largo del entrenamiento.
- No genera texto, no razona, no escribe codigo ni resuelve matematicas: no es un modelo de lenguaje.
- No soporta tool calling, function calling ni uso como agente.
- Capacidades multilingues: no aplicables.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar el crosscoder y proyectar activaciones de Pythia-410M para identificar caracteristicas latentes activadas por entradas concretas, como paso previo a analisis de circuitos.
- Analisis de dinamicas de entrenamiento: comparar las caracteristicas aprendidas entre distintos checkpoints de Pythia-410M para detectar cuando emerge una representacion concreta (por ejemplo, de sintaxis o de entidades).
- Auditoria de sesgos en modelos pequenos: inspeccionar que caracteristicas se activan ante prompts demograficos y correlacionarlas con comportamientos observados en el modelo base.
- Reproducibilidad de experimentos de SAE: servir como referencia para comparar variantes de entrenamiento (distintos coeficientes de esparsidad o sesgos) sobre el mismo modelo base.
- Docencia y formacion: usar el artefacto como ejemplo practico de crosscoder en cursos de interpretabilidad, dado su tamano reducido (0,6 GB) y su modelo base accesible (Pythia-410M).
- Desarrollo de pipelines de monitorizacion: integrar el crosscoder en herramientas de analisis de activaciones para detectar caracteristicas anomalas durante la inferencia de Pythia-410M en produccion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 0,6 GB, por lo que la carga en memoria del crosscoder es inferior a 1 GB en FP32, a lo que hay que sumar la memoria del modelo base Pythia-410M (en torno a 0,8 GB en FP16, estimacion estandar para 410M parametros).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM deberia bastar para cargar Pythia-410M y el crosscoder simultaneamente; una RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM.
- Opciones de despliegue: no aplica vLLM, TGI ni llama.cpp, ya que no es un modelo generativo; el uso tipico es mediante PyTorch y las librerias de interpretabilidad (TransformerLens, SAELens u otras), aunque no se confirma cual emplea el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Caracteristicas latentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graft-410m-skew-2k (namuguru) | Crosscoder | Pythia-410M | 2.048 (inferido del nombre) | other | Gated |
| SAEs publicos de Pythia-410M (p. ej. los de EleutherAI / SAELens) | SAE | Pythia-410M | Multiples configuraciones | MIT/Apache en la mayoria | Publicos |
| Crosscoders de Anthropic sobre modelos pequenos | Crosscoder | Modelos tipo transformer pequenos | No disponible | No publicada | No publicos |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generacion, clasificacion ni ninguna tarea predictiva directa.
- Ausencia total de model card: no hay documentacion sobre arquitectura exacta, hiperparametros, dataset ni protocolo de evaluacion, lo que dificulta la reproducibilidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, y los terminos de la licencia "other" no estan detallados, por lo que el uso comercial es incierto.
- Sesgos: al derivarse de Pythia-410M, el crosscoder puede heredar y reflejar sesgos presentes en el modelo base y en su corpus de entrenamiento (The Pile).
- Riesgo de interpretaciones erroneas: las caracteristicas de un SAE o crosscoder no tienen garantia de ser monosemanticas ni causalmente relevantes; cualquier conclusion debe validarse con intervenciones.
- Limitaciones de idioma y contexto: no aplicables al artefacto en si, pero el modelo base Pythia-410M esta entrenado predominantemente en ingles.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusion documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/namuguru/graft-410m-skew-2k
- Dataset asociado (segun tag): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Modelo base de referencia: https://huggingface.co/EleutherAI/pythia-410m

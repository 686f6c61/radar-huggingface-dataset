# namuguru/crosscoder-410m-skew-2k

## Resumen

`crosscoder-410m-skew-2k` es un crosscoder (una variante de sparse autoencoder diseñada para comparar representaciones internas entre dos o mas modelos) publicado por el usuario namuguru en Hugging Face. El artefacto se enmarca en el campo de la interpretabilidad mecanicista: los crosscoders se entrenan sobre activaciones de modelos de lenguaje para descomponerlas en caracteristicas dispersas y comparables entre modelos o entre checkpoints de un mismo modelo.

El nombre sugiere que se ha entrenado sobre un modelo de la familia Pythia-410M y que incorpora algun tipo de sesgo ("skew") en el regimen de entrenamiento, con un diccionario de 2.000 caracteristicas ("2k"). Se apoya en el dataset `namuguru/canopy-crosscoder`, presumiblemente un conjunto de activaciones precomputadas. No obstante, la model card no aporta informacion sobre arquitectura exacta, hiperparametros ni resultados, por lo que la mayor parte de las especificaciones quedan como no disponibles.

La relevancia de este repositorio es limitada por su estado: cero descargas, cero likes, acceso restringido mediante gating y ausencia de documentacion tecnica publica. Es un artefacto util unicamente para quien ya conozca el pipeline de entrenamiento del autor, no un recurso listo para produccion ni para replicacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (artefacto de interpretabilidad, no modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (terminos no detallados; acceso gated) |
| Formato de pesos | no disponible (repo de 0,6 GB) |

## Arquitectura y entrenamiento

Por la naturaleza del artefacto, se trata de un crosscoder: un autoencoder disperso entrenado conjuntamente sobre las activaciones de dos o mas modelos (o dos checkpoints) de forma que las caracteristicas latentes aprendidas sean comparables entre ellos. El objetivo tipico es identificar caracteristicas compartidas, caracteristicas exclusivas de cada modelo y como evolucionan durante el entrenamiento. El sufijo "410m" apunta a un modelo base del orden de 410 millones de parametros, coherente con la familia Pythia-410M de EleutherAI, aunque esto no se confirma en la informacion disponible.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la tasa de dispersion (L1), el tamano del diccionario mas alla de la indicacion "2k", la capa o capas sobre las que se extraen activaciones, ni el significado preciso del termino "skew". Tampoco se detalla si hubo ajuste fino con RLHF o DPO (no aplicable a un crosscoder) ni innovaciones tecnicas adicionales.

## Capacidades

- Extraccion de caracteristicas dispersas a partir de activaciones de un modelo de la familia 410M.
- Comparacion de representaciones internas entre modelos o checkpoints (funcion propia del crosscoder).
- Analisis de dinamica de entrenamiento, segun indica la etiqueta `training-dynamics`.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues propiamente dichas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de caracteristicas compartidas entre checkpoints: cargar el crosscoder y proyectar activaciones de dos versiones del modelo base para identificar que caracteristicas persisten y cuales aparecen o desaparecen durante el entrenamiento.
- Estudio de sesgos representacionales: dado el sufijo "skew", el artefacto puede emplearse para localizar direcciones latentes asociadas a comportamientos sesgados en el modelo base y comparar su magnitud entre estados.
- Investigacion en interpretabilidad mecanicista: servir como punto de partida para replicar el pipeline del autor sobre el dataset `canopy-crosscoder` y validar la metodologia de crosscoding.
- Auditoria de modelos pequenos: usar el diccionario de 2.000 caracteristicas para inspeccionar que rasgos semanticos o sintacticos codifica un modelo de 410M antes de desplegarlo en tareas sensibles.
- Docencia y formacion: ilustrar en un curso de interpretabilidad como se entrena y evalua un crosscoder con un ejemplo de escala manejable (repo de 0,6 GB).
- Baseline para experimentos propios: comparar crosscoders entrenados por el usuario con este artefacto para medir el efecto de distintos hiperparametros o regimenes de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 0,6 GB, por lo que la carga en memoria es probablemente inferior a 2 GB en fp32 y menor aun en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) deberia bastar para cargar el artefacto; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: no se documentan; al ser un artefacto de investigacion, lo habitual seria cargarlo con PyTorch y `safetensors` directamente, no con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles; dependen del pipeline de extraccion de activaciones del modelo base, no del crosscoder en si.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| crosscoder-410m-skew-2k | no disponible (dict. 2k) | no aplica | other (gated) | Hugging Face, acceso restringido |
| Alternativas publicas de crosscoders | no disponible | no aplica | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con otros crosscoders o SAEs publicos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Ausencia total de model card tecnica: no hay hiperparametros, curvas de entrenamiento ni metricas de reconstruccion o dispersion.
- Licencia "other" sin texto visible: no se puede confirmar si el uso comercial esta permitido.
- El artefacto no es un modelo de lenguaje y no debe evaluarse con benchmarks generativos (MMLU, HumanEval, GSM8K).
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- El termino "skew" no se define; interpretar sus resultados sin conocer ese regimen de entrenamiento es arriesgado.
- Posible sobreajuste o caracteristicas espurias dado el tamano reducido del diccionario (2.000 caracteristicas) frente a SAEs de mayor escala.
- No apto para produccion: su uso previsto es la investigacion en interpretabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-410m-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.

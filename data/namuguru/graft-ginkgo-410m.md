# namuguru/graft-ginkgo-410m

## Resumen
Graft-ginkgo-410m es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo de lenguaje generativo al uso. Sus etiquetas lo identifican como un crosscoder y un sparse autoencoder (SAE) entrenado sobre el dataset namuguru/canopy-crosscoder, lo que sugiere que su funcion es descomponer las activaciones de un modelo base de aproximadamente 410 millones de parametros en caracteristicas dispersas y potencialmente interpretables. El tamano del repositorio (1,2 GB) es coherente con pesos de un diccionario disperso o de un crosscoder, no con un transformer completo de ese orden de magnitud.

La relevancia de este tipo de artefactos radica en el estudio de la dinamica de entrenamiento y en el analisis de caracteristicas internas de modelos pequenos, donde los costes de experimentacion son bajos y los resultados pueden transferirse metodologicamente a modelos mayores. No obstante, la informacion publica disponible es minima: no consta model card descriptiva, pipeline declarado, idiomas soportados ni resultados de evaluacion. El acceso esta restringido y requiere aceptar condiciones en Hugging Face, y la licencia figura como "other", sin terminos explicitos en la informacion proporcionada.

Dado que no se dispone de la arquitectura exacta del modelo base ni de la configuracion del crosscoder, esta ficha recoge lo verificable y marca explicitamente como "no disponible" todo aquello que no puede confirmarse, evitando inferencias no respaldadas por la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el sufijo "410m" sugiere un modelo base de ~410 M, sin confirmar) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other (términos no especificados en la información disponible) |
| Formato de pesos | No disponible (tamaño del repo: 1,2 GB) |

## Arquitectura y entrenamiento
Las etiquetas del repositorio indican que se trata de un crosscoder y de un sparse autoencoder orientado a interpretabilidad y a dinamica de entrenamiento. Un crosscoder es una variante de SAE que entrena diccionarios compartidos entre las activaciones de dos o mas modelos o checkpoints, de modo que las caracteristicas aprendidas permiten comparar representaciones y detectar como evolucionan durante el entrenamiento. El dataset asociado es namuguru/canopy-crosscoder, presumiblemente compuesto por activaciones extraidas de un modelo base de aproximadamente 410 millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO (no aplicable a un SAE), ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco consta la dimension del diccionario, la tasa de dispersion objetivo ni el coeficiente L1 empleado, parametros habituales en este tipo de artefactos.

## Capacidades
- Extraccion y descomposicion de caracteristicas dispersas a partir de activaciones de un modelo base de ~410 M (segun la denominacion del repositorio).
- Analisis comparativo de representaciones entre checkpoints o modelos mediante el enfoque crosscoder.
- Estudio de dinamica de entrenamiento: seguimiento de la aparicion, consolidacion o desaparicion de caracteristicas a lo largo del entrenamiento.
- Soporte para flujos de interpretabilidad mecanicista (mech interp) en investigacion.
- No consta capacidad de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No consta soporte de tool calling, function calling ni comportamiento agentico.
- Capacidades multilingues: no disponible.

## Casos de uso
- Analisis de caracteristicas en modelos pequenos: cargar el crosscoder junto con las activaciones del modelo base para identificar direcciones interpretables y estudiar que conceptos codifica cada una, aprovechando el bajo coste computacional de un modelo de ~410 M.
- Seguimiento de dinamica de entrenamiento: comparar caracteristicas entre checkpoints intermedios para detectar en que fase emerge una capacidad concreta y como se reorganizan las representaciones.
- Investigacion en seguridad y alineamiento: auditar caracteristicas potencialmente problematicas (sesgos, toxicidad) en un modelo pequeno como paso previo a metodologias aplicables a modelos mayores.
- Desarrollo de metodologia de SAE y crosscoders: usar el artefacto como banco de pruebas para validar variantes de regularizacion, tamanos de diccionario o funciones de perdida antes de escalar a modelos de mayor tamano.
- Docencia y formacion: emplear un crosscoder de bajo coste en cursos o talleres de interpretabilidad donde los estudiantes puedan inspeccionar caracteristicas sin infraestructura pesada.
- Reproducibilidad de experimentos: servir como referencia publica (aunque con acceso restringido) para replicar resultados de dinamica de entrenamiento sobre el dataset canopy-crosscoder.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 1,2 GB, por lo que el artefacto en si cabe en GPUs consumer con 8 GB o mas, pero el coste real depende de las activaciones del modelo base que deban procesarse.
- GPU recomendadas: para el artefacto aislado, cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090); para extraer activaciones del modelo base de ~410 M, una RTX 3090 o A100 aporta margen para lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas, aunque no confirmado por el autor.
- Opciones de despliegue: no disponible; al no ser un modelo generativo, no aplican vLLM, TGI u Ollama de forma estandar. El uso tipico seria mediante PyTorch y scripts de interpretabilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada crosscoders o SAEs publicos directamente comparables con el mismo modelo base, tamano de diccionario o dataset.

## Limitaciones y advertencias
- Ausencia de model card: no hay documentacion sobre arquitectura, hiperparametros, datos de entrenamiento ni metricas, lo que dificulta la validacion y reproduccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su integracion en pipelines.
- Licencia "other": los terminos no estan explicitados en la informacion disponible; es imprescindible revisarlos antes de cualquier uso, especialmente comercial.
- No es un modelo generativo: no debe emplearse para tareas de texto, codigo o razonamiento; su ambito es la interpretabilidad.
- Dependencia del modelo base: la utilidad del crosscoder esta ligada a la disponibilidad y version exacta del modelo sobre el que se entrenaron las activaciones, no confirmada.
- Riesgo de sobreinterpretacion: las caracteristicas de un SAE no equivalen necesariamente a conceptos semanticos limpios; pueden existir caracteristicas polisemanticas o artefactos.
- Idiomas y sesgos: no disponible; al derivar de un modelo base desconocido, los sesgos heredados no pueden evaluarse con la informacion actual.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m
- Dataset asociado (referenciado en las etiquetas): https://huggingface.co/datasets/namuguru/canopy-crosscoder

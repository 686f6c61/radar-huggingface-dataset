# Alympra/LiteAbFlow

## Resumen

LiteAbFlow es un conjunto de modelos de diseno de anticuerpos desarrollado por Alympra que genera de forma conjunta el backbone 3D y la secuencia de la region CDR-H3, el bucle hipervariable de mayor relevancia en el reconocimiento antigenico. El modelo combina flow matching sobre el grupo SE(3) con un modulo de secuencia, y se distribuye como parte de un estudio con 20 checkpoints entrenados que cubren la familia principal (LiteAbFlow-M), la variante ligera (LiteAbFlow-S), ablaciones sin informacion geometrica y reproducciones de baselines externos como DiffAb y MEAN.

Los checkpoints principales de la familia M v3 tienen 5.399.276 parametros y los de la familia S rondan los 481.034, por lo que todo el repositorio ocupa apenas 646,40 MB. Es un modelo de nicho para biologia computacional, no un modelo de lenguaje: sirve para tareas de protein design y antibody design, y resulta relevante ahora por la popularizacion de tecnicas de flow matching y difusion en generacion estructural de proteinas.

La ultima actualizacion del repositorio es del 25 de diciembre de 2026, el repositorio tiene 0 descargas y 1 like en el momento de redactar esta ficha, y la licencia es MIT. No se especifica pipeline de Hugging Face ni idiomas, lo cual es coherente con un modelo biologico y no linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | flow matching sobre SE(3) con modulo de secuencia; no disponible el detalle interno de capas |
| Parametros totales | 5.399.276 (LiteAbFlow-M_v3); 3.254.810 (M_v2); 3.244.826 (M_v1); 481.034 (S_v2); 473.546 (S_v1); 1.830.746 (S unshared); 3.995.270 (DiffAb baseline); 686.549 (MEAN baseline) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (no aplica; genera CDR-H3 de longitud variable) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch completos |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) con configuracion JSON adjunta (.json) |

## Arquitectura y entrenamiento

El modelo se presenta como un enfoque de flow matching en SE(3) para el diseno conjunto de backbone y secuencia de CDR-H3. El repositorio incluye variantes con y sin informacion geometrica (ablaciones `nogeo`), lo que indica que la senal geometrica es una componente explicita del diseno y se evaluo su contribucion. La familia M concentra mas parametros (entre 3,2 y 5,5 millones) y la familia S es mucho mas compacta (en torno a 0,5 millones), pensada como version ligera o como ablacion de los modulos mas costosos.

El entrenamiento se realiza sobre dos conjuntos: uno basico de 512 estructuras y uno ampliado de 2.721. Cada checkpoint indica el mejor paso alcanzado, con valores que van de 1.000 a 97.000 pasos segun la variante, lo cual confirma entrenamientos especificos y no solo fine-tuning de un unico modelo. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens ni el uso de tecnicas de RLHF o DPO (no aplicables en este dominio). Si se explicita que las semillas 1, 2 y 3 de la familia M v3 se entrenaron de forma independiente para poder evaluar reproducibilidad, y que existe un `LiteAbFlow-M_v3_init1k` como referencia de v3 en una fase temprana.

## Capacidades

- Generacion conjunta de backbone 3D y secuencia de CDR-H3 de anticuerpos.
- Diseno de anticuerpos condicionado a un contexto estructural y a un antigeno, segun la tarea tipica del dominio.
- Generacion basada en flow matching sobre SE(3), adecuada para muestreo de conformaciones continuas.
- Variantes con y sin informacion geometrica para analisis de ablaciones.
- Reproducciones de baselines (DiffAb y MEAN) para comparacion directa en el mismo protocolo.
- Multiples semillas y tamanos de dataset para evaluar estabilidad del entrenamiento.

## Casos de uso

- Optimizacion de CDR-H3 en proyectos de descubrimiento de anticuerpos: generar candidatos de secuencia y backbone sobre una estructura de anticuerpo dada y filtrarlos posteriormente por predicciones de afinidad o estabilidad.
- Analisis de reproducibilidad en investigacion metodologica: usar las tres semillas de M v3 y los distintos conjuntos de entrenamiento (512 y 2.721) para medir la varianza del pipeline antes de elegir un modelo base.
- Comparacion frente a baselines: el repositorio incluye versiones reentrenadas de DiffAb y MEAN con la misma configuracion, por lo que es un paquete cerrado para validar empiricamente si flow matching en SE(3) mejora la generacion de CDR-H3 en el setup propio.
- Ablaciones de modulo geometrico: los checkpoints `nogeo` permiten aislar la contribucion de la senal SE(3) en la calidad del backbone generado.
- Prototipado en entornos con poca GPU: los modelos de la familia S (0,47 millones de parametros, 5 MB) caben con holgura en cualquier GPU de consumo o incluso en CPU para generar candidatos iniciales.
- Docencia y formacion en diseno de proteinas: el tamano reducido del repositorio (646 MB en total) y la estructura clara de checkpoints y configuraciones facilitan reproducir el estudio en un portatil o en un entorno docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los checkpoints individuales ocupan entre 2,64 MB (MEAN_expanded) y 63,05 MB (M_v3_init1k), por lo que el peso en memoria es muy bajo en comparacion con modelos de lenguaje.
- GPU recomendadas: no disponible. Cualquier GPU con soporte CUDA es suficiente; incluso para los modelos de la familia S no se requiere GPU dedicada.
- Cabe en GPU de consumo: si, con amplio margen. Los modelos M v3 (~62 MB) y S (~5 MB) caben en cualquier GPU moderna, incluida una GTX 1060 o tarjetas integradas con soporte CUDA.
- Opciones de despliegue: la distribucion es mediante checkpoints PyTorch (.pt) mas fichero JSON de configuracion; no se ofrecen formatos GGUF ni integracion con vLLM, Ollama o TGI. El despliegue consiste en cargar el checkpoint con PyTorch, cargar la configuracion y ejecutar la rutina de muestreo del repositorio del autor.
- Latencia y throughput estimados: no disponible. No se publican tiempos de inferencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Tamanos de entrenamiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LiteAbFlow-M v3 | Modelo principal (flow matching SE(3)) | 5.399.276 | 2.721 estructuras | MIT | En este repositorio |
| LiteAbFlow-S v2 | Variante ligera | 481.034 | 512 y 2.721 | MIT | En este repositorio |
| DiffAb | Baseline externo | 3.995.270 | 512 y 2.721 | no disponible | Reentrenado en este repositorio |
| MEAN | Baseline externo | 686.549 | 2.721 | no disponible | Reentrenado en este repositorio |

No hay datos publicados sobre metricas comparativas (RMSD, tasa de aceptacion, afinidad) en la informacion disponible. Si se documenta que el paquete incluye los cuatro modelos bajo el mismo protocolo de datos, lo que hace posible una comparacion interna homogenea.

## Limitaciones y advertencias

- Es un modelo especifico de diseno de CDR-H3 de anticuerpos: no sirve para generacion de texto, codigo ni otras tareas generales.
- No se publican resultados cuantitativos en la informacion disponible, por lo que no se puede afirmar superioridad frente a DiffAb o MEAN hasta replicar el estudio.
- El entrenamiento se apoya en conjuntos pequenos (512 y 2.721 estructuras), lo que limita la cobertura de la diversidad estructural de anticuerpos; en el propio study se documentan fallos de tipo geometrico (`clashfix`, `nogeo`) que indican problematica conocida en el muestreo.
- Los disenos generados requieren validacion experimental: los anticuerpos no se pueden considerar funcionales sin pruebas de union al antigeno.
- Las reproducciones de DiffAb y MEAN incluidas en el repositorio pueden no haberse validado frente a las instrucciones oficiales de cada proyecto, lo que deben tener en cuenta los usuarios que comparen frente a los resultados originales.
- No se especifican tasas de acierto ni metricas de colision o estabilidad; la evaluacion depende del pipeline que el usuario implemente alrededor del modelo.
- Licencia MIT: permisiva para uso comercial, pero no exime de las responsabilidades regulatorias o eticas del desarrollo de anticuerpos terapéuticos.

## Enlaces

- Hugging Face: https://huggingface.co/Alympra/LiteAbFlow

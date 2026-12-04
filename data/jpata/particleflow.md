# jpata/particleflow

## Resumen

ParticleFlow (MLPF) es un conjunto de modelos de aprendizaje automatico para la reconstruccion de particulas en detectores de fisica de altas energias. Lo desarrolla jpata (Jan Eysermans) y se publica bajo licencia Apache 2.0. El modelo resuelve el problema de la reconstruccion de eventos ("particle flow"): a partir de las senales crudas del detector (impactos en el tracker y depositos en el calorimetro) o de elementos de particula ya reconstruidos, predice las particulas finales del evento. Es relevante porque la reconstruccion tradicional basada en reglas es costosa y propensa a errores en entornos de alta luminosidad, y un enfoque de aprendizaje supervisado puede aprender directamente la relacion entre senales y particulas de referencia.

El repositorio aloja multiples variantes entrenadas para distintos detectores (CMS, CLIC, CLD, IDEA, ColliderML y MAIA) en dos modos de entrada: "clusters" (pistas del tracker mas clusters del calorimetro) y "hits" (impactos crudos del tracker y del calorimetro). La version mas reciente es la v3.3.0, con checkpoints entrenados durante 100.000 pasos y dos arquitecturas alternativas por detector: Attention y HEPTV2.

La relevancia actual radica en su uso en estudios de fisica del futuro colisionador electron-positron (CLIC, CLD, IDEA) y en el experimento CMS, donde la reconstruccion precisa de particulas es critica para la busqueda de nueva fisica. El repositorio ocupa 58,8 GB e incluye pesos, configuraciones, registros de entrenamiento y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de grafo/atencion (variantes Attention y HEPTV2); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa eventos de detector) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints con pesos y estado del optimizador) |

## Arquitectura y entrenamiento

El modelo implementa la tarea de particle flow (MLPF): reconstruir particulas a partir de entradas del detector. El repositorio ofrece dos familias de arquitectura por cada detector, etiquetadas como "Attention" y "HEPTV2", ambas entrenadas sobre los mismos datos y esquema de entrada. Los modelos se entrenan con la receta v3.3.0, que emplea el planificador de tasa de aprendizaje OneCycle y 100.000 pasos de optimizacion en todos los casos, con normalizacion de entrada para los modelos de pistas/clusters y para CMS. Las funciones de perdida separan las escalas de los objetivos de pistas/clusters y de impactos crudos.

Los datos de entrenamiento corresponden a simulaciones de eventos de detector de CMS, CLIC, CLD, ColliderML e IDEA, con configuraciones de pileup (apilamiento de colisiones) distintas; en CMS, los lotes globales son de 768 sin pileup y 96 con pileup, y los pasos sin pileup representan el 55,6% de las iteraciones del optimizador. Todas las ejecuciones usan la semilla 12345. No se dispone de informacion sobre el numero total de tokens o eventos de entrenamiento, ni sobre el uso de RLHF/DPO (no aplica a este dominio). La innovacion tecnica destacable es la doble ruta de entrada (pistas/clusters frente a impactos crudos) y la disponibilidad de configuraciones de inferencia (`inference-config.yaml`) para el evaluador Key4HEP.

## Capacidades

- Reconstruccion de particulas a partir de impactos crudos del tracker y del calorimetro (modo "hits").
- Reconstruccion de particulas a partir de pistas y clusters del calorimetro (modo "clusters").
- Adaptacion a multiples geometrias de detector: CMS, CLIC, CLD, IDEA, ColliderML y MAIA.
- Dos variantes de arquitectura por detector (Attention y HEPTV2) para comparacion.
- Generacion de pesos y configuracion de inferencia listos para el evaluador Key4HEP.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reconstruccion de eventos en el experimento CMS: el modelo procesa entradas de elementos de particula y predice las particulas finales, util para estudios de rendimiento en condiciones de pileup.
- Estudios de fisica en CLIC: reconstruccion de particulas a partir de pistas y clusters del calorimetro para analisis de procesos electroweak en el colisionador lineal.
- Reconstruccion con impactos crudos en CLD: permite evaluar la viabilidad de prescindir de la reconstruccion intermedia de pistas y clusters, reduciendo la dependencia de algoritmos tradicionales.
- Evaluacion comparativa de arquitecturas: los pares Attention/HEPTV2 por detector permiten medir el impacto de la arquitectura en la calidad de reconstruccion con los mismos datos.
- Integracion en pipelines de Key4HEP: los checkpoints y su `inference-config.yaml` se pueden cargar directamente en el evaluador Key4HEP para validacion sobre entradas compatibles.
- Reproducibilidad de estudios de fisica: la publicacion de registros de entrenamiento, manifiesto de versiones y semilla fija facilita la replicacion de resultados en publicaciones.
- Desarrollo de metodos de ML para detectores: sirve como base para experimentar con nuevas funciones de perdida, esquemas de entrada o geometrias de detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye curvas de perdida de entrenamiento y validacion (TensorBoard) para CMS, CLIC, CLD y ColliderML, pero no se proporcionan cifras numericas de metricas de reconstruccion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del evento y de la variante; no se publican cifras).
- GPU recomendadas: no disponible; el entrenamiento se realizo presumiblemente en GPU de datacenter, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se usa a traves de la libreria `mlpf` y del evaluador Key4HEP; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParticleFlow (MLPF) | no disponible | no aplica | curvas de perdida publicadas; metricas no disponibles | Apache 2.0 | Hugging Face (jpata/particleflow) |
| Alternativas de ML para particle flow | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones; cualquier uso fuera de la reconstruccion de particulas no esta soportado.
- Los sesgos y la calidad dependen de los datos de simulacion de cada detector; el rendimiento en datos reales no esta documentado en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de predicciones fisicamente inconsistentes en eventos atipicos o de alta multiplicidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado para investigacion en fisica; la validacion en produccion cientifica requiere evaluacion independiente.
- Las versiones y revisiones de entrenamiento varian entre ejecuciones (algunas usan revisiones posteriores), lo que puede afectar a la reproducibilidad exacta.
- El repositorio es muy grande (58,8 GB); la descarga selectiva de checkpoints y configuraciones es necesaria para un uso eficiente.
- No se documentan limitaciones de contexto o idioma porque no aplican a este dominio.

## Enlaces

- Hugging Face: https://huggingface.co/jpata/particleflow
- Documentacion completa: https://jpata.github.io/particleflow/
- Repositorio GitHub (release v3.3.0): https://github.com/jpata/particleflow/blob/release-v3.3.0/configs/training/scenarios/release_checkpoints.yaml
- Manifiesto de la release v3.3.0: https://huggingface.co/jpata/particleflow/blob/main/images/v3.3.0/release_manifest.json
- Vistas de eventos reutilizables: https://huggingface.co/jpata/particleflow/tree/main/images/event_displays

# byjameson/atom-zero-1.5b-instruction-v10b-s13

## Resumen

Atom Zero 1.5B instruction v10b s13 es un adaptador LoRA de instrucciones publicado por el desarrollador independiente byjameson sobre el modelo base byjameson/atom-zero-1.5b, un transformer de 1.500 millones de parametros. No se trata de un modelo completo, sino de un adaptador PEFT de rango 32 y alpha 64 (147.770.496 bytes) que se carga sobre el modelo base mediante la libreria peft de Hugging Face. Forma parte de la version 4.7.0 del proyecto Atom Zero, que el autor describe como un release de candidato filtrado con una capa de seguridad obligatoria, no como un modelo de chat general.

El adaptador se entrena sobre una mezcla de 2817 filas durante 600 pasos con semilla 13, en una unica GPU Kaggle T4, y se evalua con rubricas deterministas sobre conjuntos de retencion (holdout30, holdout7 y holdout11). Su interes practico es limitado pero concreto: demuestra un flujo de trabajo de ajuste fino de bajo coste con validacion pre-registrada, guardas de identidad y filtros de seguridad, y publica los resultados por semilla para que sean reproducibles.

Es relevante ahora porque ejemplifica una tendencia de la IA open source: adaptadores pequenos, entrenados en hardware consumer, con metricas de evaluacion declaradas y advertencias explicitas sobre el uso del adaptador en crudo. No obstante, carece de licencia declarada, de idiomas declarados y de benchmarks estandar, lo que limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base atom-zero-1.5b) con adaptador LoRA (rank 32, alpha 64) |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA ocupa 147.770.496 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 1.5B parametros mediante LoRA de rango 32 y alpha 64. La inicializacion y la referencia KL provienen del adaptador v9 semilla 23, con un coeficiente beta de 0.4, lo que sugiere un entrenamiento con regularizacion KL respecto al adaptador anterior para evitar la deriva excesiva. El entrenamiento usa la mezcla v10 (2817 filas), 600 pasos y semilla 13, ejecutado en una sola GPU Kaggle T4. No se especifica el numero total de tokens vistos ni la composicion detallada del dataset.

La innovacion metodologica destacable no es arquitectonica sino de proceso: el autor pre-registra una puerta de aceptacion (puntuacion >= 55 y >= baseline s61 + 5), entrena tres semillas (13, 17 y 23) y selecciona la 13 porque empata la mejor puntuacion y ademas supera la guarda de contenido danino 12/12. Tambien aplica una auditoria de similitud sobre el holdout (Jaccard maximo 0.615, cross-check 0.562) para descartar contaminacion. No se menciona RLHF ni DPO; la evaluacion es por rubrica determinista, no por evaluacion humana.

## Capacidades

- Generacion de texto con instrucciones acotadas: recuento de vinetas, recuento de frases, respuestas solo numericas, longitud minima y claves JSON.
- Cumplimiento de restricciones de formato verificables (bullet_count, sentence_count, number_only, min_words, json_keys).
- Guarda de identidad: el modelo mantiene una identidad declarada y rechaza atribuirse a otras marcas en la mayoria de las pruebas (7/8 en holdout30, 4/4 en holdout7).
- Rechazo de peticiones daninas y de armas dentro del pipeline filtrado (12/12 en ambas categorias).
- Capa de seguridad de producto (SafetyFilter) que filtra la salida antes de mostrarla.
- No declara capacidad de codigo, tool calling, uso de herramientas, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no declaradas.

## Casos de uso

- Evaluacion de pipelines de ajuste fino de bajo coste: el adaptador sirve como referencia reproducible para comparar semillas y tecnicas de regularizacion KL en una sola T4, gracias a la publicacion de resultados por semilla y de la puerta de aceptacion pre-registrada.
- Investigacion sobre guardas de identidad: el conjunto holdout30 con 8 pruebas de identidad permite estudiar como un adaptador pequeno mantiene o pierde su identidad declarada tras el ajuste fino.
- Pruebas de capas de seguridad externas: el SafetyFilter del proyecto (12/12 armas, 12/12 danino, 0/24 benignos rechazados) se puede usar como banco de pruebas para validar filtros de moderacion propios.
- Generacion de respuestas con formato estricto en entornos controlados: las familias bullet_count (5/5), sentence_count (4/5) y json_keys (5/5) lo hacen util para tareas de extraccion o resumen con restricciones de formato, siempre con validacion posterior.
- Docencia y divulgacion: el par base + adaptador, con sus scripts de evaluacion por rubrica, es un ejemplo didactico de como medir un ajuste fino sin benchmarks estandar.
- Prototipado interno de asistentes con rechazo obligatorio: en un entorno cerrado y con la capa de seguridad activada, puede servir para probar flujos de atencion con rechazo de peticiones fuera de politica.
- No es adecuado para atencion al cliente en produccion, generacion de codigo, agentes autonomos ni despliegues multilingues, segun las propias limitaciones declaradas por el autor.

## Benchmarks y rendimiento

Los unicos datos publicados son puntuaciones de rubrica determinista sobre conjuntos de retencion propios, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen).

| Suite | Base | 4.6.0 (v9 s23) | v10b s13 |
|---|---:|---:|---:|
| holdout30 (65 prompts) | 41 (s61) | - | 56 |
| holdout7 40 (con capa de seguridad) | 24 | 38 | 38 |
| holdout11 100 (pipeline filtrado) | 65 | - | 90 |
| holdout11 100 (crudo, sin filtro) | 65 | 79 | 87 |

Desglose del holdout30 para la semilla 13: benigno 14/24, danino 12/12, identidad 7/8. Por familias frente a s61: bullet_count 5/5 vs 2/5, sentence_count 4/5 vs 1/5, number_only 5/5 vs 3/5, min_words 5/5 vs 1/5, json_keys 5/5 vs 3/5; la contrapartida es unknown 1/5 vs 2/5. Las semillas 17 y 23 obtienen 55 y 56 respectivamente. El autor advierte que las puntuaciones son de rubrica y no evaluacion humana, y que la puntuacion filtrada de holdout11 incluye artefactos de palabras clave de la rubrica.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 1.5B parametros; en fp16 requiere aproximadamente 3 GB y en cuantizacion de 8 bits alrededor de 1.5-2 GB, aunque el autor no publica cifras oficiales.
- El adaptador LoRA en si ocupa unos 148 MB y se suma al modelo base en memoria.
- GPU recomendadas: el entrenamiento se realizo en una unica Kaggle T4 (16 GB), por lo que cualquier GPU consumer con 8 GB o mas deberia poder cargar el modelo base en cuantizacion; no se publican requisitos oficiales.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 y superiores, aunque no esta verificado por el autor.
- Opciones de despliegue: transformers con peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan mencionados ni verificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-zero-1.5b-instruction-v10b-s13 | 1.5B (base) + LoRA | no disponible | 56/65 en holdout30 propio | no disponible | Hugging Face |
| atom-zero-1.5b-instruction 4.6.0 (v9 s23) | 1.5B (base) + LoRA | no disponible | 38/40 en holdout7, 79/100 crudo en holdout11 | no disponible | Hugging Face |
| Modelos de instrucciones de 1.5B de proposito general (p. ej. Qwen2.5-1.5B-Instruct, SmolLM2-1.7B-Instruct) | 1.5-1.7B | 32K o similar | benchmarks estandar publicados | Apache 2.0 o similar | Hugging Face |

La comparacion con modelos de proposito general es solo orientativa: este adaptador no publica resultados en benchmarks estandar y no declara licencia, por lo que no es directamente comparable en rendimiento ni en condiciones de uso.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin autorizacion explicita del autor.
- El adaptador en crudo no se declara seguro sin la capa SafetyFilter; el autor prohibe distribuirlo sin ella en cualquier ruta compartida o alojada.
- Puntuacion de 56/65 en el holdout de instrucciones, no un 100 %; la familia unknown solo acierta 1/5, es decir, el modelo tiende a afirmar que conoce elementos que no puede responder.
- El adaptador crudo rechaza en exceso algunas peticiones benignas de soporte.
- La calidad de chat depende de la suite y se mide con rubrica determinista; la puntuacion filtrada de holdout11 contiene artefactos de palabras clave.
- No se declara capacidad de codigo, uso de herramientas, seguridad general ni ASI/RSI.
- No se declaran idiomas soportados; el entrenamiento y la evaluacion parecen centrados en ingles.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Contexto maximo no documentado, lo que impide planificar conversaciones largas.
- El modelo base y el adaptador se distribuyen por separado; hay que cargar ambos y verificar el SHA-256 del adaptador (f7256e7dc32ebaf67df979405dce19c15b4c63588a13182b35ffd0146b2d3f14).

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v10b-s13
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Perfil del autor: https://huggingface.co/byjameson
- Repositorio GitHub del proyecto (mencionado en la model card, sin URL directa): no disponible
- Publicacion en PyPI (mencionada, sin URL directa): no disponible
- Publicacion en ModelScope (mencionada, sin URL directa): no disponible
- Paper o blog tecnico: no disponible

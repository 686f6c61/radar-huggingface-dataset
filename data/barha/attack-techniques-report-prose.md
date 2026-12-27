# barha/attack-techniques-report-prose

## Resumen
`barha/attack-techniques-report-prose` es un adaptador LoRA activado (aLoRA) sobre `ibm-granite/granite-4.1-8b` publicado por el usuario `barha`. Su funcion es extraer identificadores de tecnicas MITRE ATT&CK (formato TXXXX) a partir de texto libre de informes de amenazas, devolviendo una respuesta JSON estructurada del tipo `{"techniques": ["T1071", ...]}` con los identificadores de tecnicas padre.

El adaptador emplea el mecanismo "granite-switch" de activacion condicional: se enciende en la cabecera del turno del asistente (tokens de invocacion `[100264, 78191, 100265]`), de modo que la cache KV del texto del informe puede compartirse con otros adaptadores aplicados sobre la misma entrada. El entrenamiento se baso en ejemplos derivados de MITRE ATT&CK v15.1 (Enterprise y Mobile), enriquecidos con reescrituras generadas por el propio modelo base.

Es relevante para flujos de ciberseguridad defensiva que requieren mapear inteligencia de amenazas a ATT&CK de forma automatica, y demuestra una arquitectura de especializacion multiple sobre un mismo modelo base sin duplicar el coste de prellenado del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA activado (aLoRA) sobre `ibm-granite/granite-4.1-8b` (transformer decoder-only); libreria PEFT 0.19.1 |
| Parametros totales | No disponible para el adaptador; el modelo base es de 8B (revision `1504002f650e656a0a3789d99574df12e3e94ed0`) |
| Parametros activos | No es MoE; el adaptador tiene rango r=32 y alpha=64 sobre q/k/v/o/gate/up/down |
| Longitud de contexto | 1.024 tokens en entrenamiento; contexto del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, tamano del repo 0,4 GB) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre las proyecciones q/k/v/o y gate/up/down del modelo base con r=32, alpha=64 y dropout 0,05. La activacion diferida ("aLoRA" con granite-switch) hace que el LoRA se active en la cabecera del asistente tras los tokens de invocacion `[100264, 78191, 100265]`, permitiendo compartir la cache KV del turno de usuario entre varios adaptadores sobre la misma entrada.

El conjunto de datos consta de 2.774 ejemplos construidos a partir de ejemplos de procedimiento de MITRE ATT&CK v15.1 (Enterprise + Mobile): la descripcion de una entidad mas un subconjunto de sus frases de procedimiento se mapea a sus tecnicas padre, y cada ejemplo se reescribio una vez como prosa de informe con el propio modelo base (vLLM, T=0,7), conservando las mismas etiquetas. Se decontamino frente a CTIBench `cti-ate` excluyendo 60 software, descartando 132 frases que nombraban un software de test y eliminando textos con Jaccard de trigramas >= 0,5 (0 eliminados por este criterio; maximo retenido 0,081). El entrenamiento uso 1 epoca, lr 1e-4 coseno, batch 16, max 1.024 tokens, perdida solo sobre la respuesta, bf16 y una unica A100 durante 1966 segundos.

## Capacidades
- Extraccion de tecnicas MITRE ATT&CK en formato JSON con identificadores de tecnicas padre a partir de texto de informes de amenazas.
- Salida estructurada (`{"techniques": ["T1071", ...]}`), apta para consumo programatico.
- Funcionamiento sobre prosa de informe generica y sobre descripciones de entidades ATT&CK.
- Compatibilidad con el mecanismo granite-switch para compartir cache KV con otros adaptadores en la misma entrada.
- Cobertura de ATT&CK Enterprise y Mobile segun los datos de entrenamiento.
- Uso defensivo exclusivamente previsto para el mapeo de texto de inteligencia de amenazas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Triage de informes de amenazas: el adaptador recibe el texto de un informe CTI y devuelve la lista de tecnicas ATT&CK para priorizar investigacion, con una F1 micro de 0,7405 sobre CTIBench cti-ate.
- Enriquecimiento automatico de feeds CTI: integracion en un pipeline que etiqueta articulos o boletines con tecnicas ATT&CK antes de almacenarlos en una base de conocimiento.
- Generacion de detecciones: a partir de las tecnicas extraidas, alimentar reglas Sigma o KQL para cubrir las tecnicas reportadas en una campana concreta.
- Multi-adaptador sobre una misma entrada: el mecanismo granite-switch permite reutilizar la cache KV del informe para aplicar otros adaptadores (por ejemplo, extraccion de actores o IoCs) sin repetir el prellenado.
- Apoyo en analisis de incidentes: al resumir observaciones de un incidente en prosa, obtener la lista de tecnicas candidatas para validar contra la telemetria disponible.
- Evaluacion de la cobertura MITRE: procesar conjuntos de informes para medir la distribucion de tecnicas observadas y calibrar controles defensivos.
- Benchmarking de extraccion de tecnicas: usar el adaptador como linea base reproducible frente a CTIBench cti-ate y conjuntos derivados de ATT&CK.

## Benchmarks y rendimiento
Evaluacion con decodificacion greedy sobre tres conjuntos:

| Conjunto | Metrica | Este aLoRA | aLoRA reemplazado |
|---|---|---|---|
| CTIBench cti-ate (60 informes) | micro-F1 | 0,7405 (P 0,7676, R 0,7154) | 0,7101 |
| Entidades ATT&CK en hold-out (246) | micro-F1 | 0,8302 | 0,8242 |
| Mismas entidades reescritas como prosa (244) | micro-F1 | 0,7389 | 0,6849 |

## Requisitos de hardware
- Entrenamiento: una A100 durante 1966 s en bf16 (datos de la model card).
- Inferencia: carga del adaptador sobre el modelo base de 8B; el tamano del repo del adaptador es de 0,4 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 8B.
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito real lo marca el modelo base `granite-4.1-8b`.
- Opciones de despliegue: vLLM se uso para generar las reescrituras del conjunto de datos; no se documentan otras opciones de despliegue para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica cti-ate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este aLoRA (`barha/attack-techniques-report-prose`) | Adaptador sobre 8B | 1.024 tokens en entrenamiento | micro-F1 0,7405 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| aLoRA reemplazado (referenciado en la model card) | Adaptador sobre 8B | No disponible | micro-F1 0,7101 | No disponible | No disponible |
| Modelos no adaptadores sobre CTIBench cti-ate | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Modelo especializado y de nicho: solo devuelve tecnicas ATT&CK; no es un asistente general.
- Ventana de entrenamiento de 1.024 tokens; informes mas largos pueden truncarse si no se gestiona la entrada.
- Riesgo de falsos positivos y negativos en tecnicas poco representadas en los datos (2.774 ejemplos).
- Los datos derivan de ATT&CK v15.1; tecnicas posteriores o modificadas no estan cubiertas.
- Riesgo de alucinacion de identificadores de tecnica plausible pero inexistente para el contexto.
- Licencia Apache-2.0 declarada; los ejemplos de procedimiento de ATT&CK estan sujetos a los terminos de uso de The MITRE Corporation.
- Uso previsto defensivo; no se documenta ni respalda su empleo ofensivo.
- Sin descargas ni validacion externa publica (0 descargas, 0 likes); el repositorio es reciente (21/12/2026).

## Enlaces
- Hugging Face: https://huggingface.co/barha/attack-techniques-report-prose
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- MITRE ATT&CK: https://attack.mitre.org/

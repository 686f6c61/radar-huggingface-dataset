# JaredE-D/inkling-2-mini-late-probe

## Resumen

Inkling 2 Mini late-visit lens es una herramienta de interpretabilidad desarrollada por JaredE-D, no un modelo generativo convencional. Consiste en una corrección afín entrenada sobre el logit lens aplicada al modelo `thinkingmachines/Inkling-2-Mini`, creada para el Looped Lens Challenge de NDIF. Su objetivo es mejorar la legibilidad de las predicciones intermedias del modelo cuando se analizan las activaciones en las últimas visitas de cada token dentro de la arquitectura en bucle del modelo base.

La pieza central es un mapa afín de 2304x2304 más un vector de sesgo, entrenado con entropía cruzada sobre unas 15.000 preguntas propias del autor (hechos de Wikidata, tareas generadas por reglas y preguntas escritas por un LLM), promediando 3 semillas. El readout se aplica en las visitas 43 a 47 de las 48 que realiza cada token.

Su relevancia reside en que permite inspeccionar qué "está pensando" el modelo base en capas tardías sin necesidad de leer el texto del prompt, usando únicamente las activaciones internas. Es un artefacto de investigación en interpretabilidad (técnicas logit lens y tuned lens), con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Correccion afín sobre logit lens (tuned lens) para un modelo en bucle |
| Parametros totales | 2304x2304 + 2304 (mapa y sesgo, ~5,3 millones de parametros) |
| Parametros activos | no disponible (no aplica: no es un modelo generativo) |
| Longitud de contexto | no disponible (no aplica: es un sondeo sobre activaciones) |
| Tipos de cuantizacion | float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`auto2_lens.safetensors`) |

## Arquitectura y entrenamiento

El artefacto implementa una variante de tuned lens: una correccion afín que se aplica a la salida oculta antes del `lm_head` del modelo base. La formula de readout en las visitas tardias 43-47 (las ultimas cinco de las 48 visitas que realiza cada token) es `lm_head(norm(h) + n(h) @ map + bias)`, donde `n(h) = h * rsqrt(mean(h^2) + 1e-6)` y `h` es la entrada a la capa visitada. La normalizacion `n(h)` es un RMSNorm aplicado sobre la representacion antes de proyectarla mediante el mapa afín.

El entrenamiento uso una perdida de entropia cruzada sobre las activaciones del propio modelo, con un conjunto de unas 15.000 preguntas generadas por el autor: hechos extraidos de Wikidata, tareas generadas por reglas y preguntas escritas por un LLM. Se promediaron los resultados de 3 semillas de entrenamiento para mayor estabilidad. Un detalle destacable es que el sondeo solo lee activaciones internas del modelo y no accede en ningun momento al texto del prompt, lo que evita fugas de informacion del contexto y hace el analisis mas limpio desde el punto de vista de interpretabilidad.

## Capacidades

- Sonda de interpretabilidad: permite leer las predicciones del vocabulario en las ultimas capas (visitas 43-47) del modelo Inkling-2-Mini con una correccion afín mas fiel que el logit lens clasico.
- Analisis de modelos con arquitectura en bucle (looped): adaptado a un modelo donde cada token pasa 48 veces por el bloque, un caso que el logit lens estandar no maneja bien.
- Uso exclusivo de activaciones internas: no requiere acceso al texto del prompt, por lo que puede aplicarse a analisis donde el contenido del prompt no debe influir en la sonda.
- Pesos ligeros (~5,3 millones de parametros en float32) y carga directa desde safetensors.
- No genera texto, no soporta tool calling ni agentes: es una herramienta de diagnostico, no un modelo de lenguaje usable.

## Casos de uso

- Investigacion en interpretabilidad de capas tardias: un investigador puede aplicar la sonda a las visitas 43-47 para observar como convergen las predicciones del modelo justo antes de la salida final, comparando con el logit lens sin correccion.
- Estudio de arquitecturas en bucle: como Inkling-2-Mini reutiliza el mismo bloque 48 veces, esta herramienta permite analizar si el modelo "refina" progresivamente su respuesta a lo largo de las visitas, algo dificil de diagnosticar con herramientas estandar.
- Validacion de hipotesis sobre computacion iterativa: se puede medir en que visita el token empieza a "decidir" su salida final, detectando el punto de compromiso temprano (early commitment).
- Deteccion de diferencias entre readout en visitas concretas: comparar las logits corregidas en la visita 43 frente a la 47 para cuantificar cuanto cambia la distribucion de salida en las ultimas pasadas.
- Banco de pruebas para metodos tuned lens: el artefacto fue creado para el Looped Lens Challenge de NDIF, por lo que sirve como referencia o punto de partida para comparar tecnicas de correccion afín alternativas.
- Auditoria de confiabilidad de logit lens: equipos que usen logit lens para depurar modelos pueden emplear esta correccion como contraste para verificar si las lecturas crudas sobreestiman o subestiman la confianza del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja. El mapa afín ocupa unos 21 MB en float32 (2304x2304 + 2304 valores), mas la carga del modelo base Inkling-2-Mini para extraer activaciones. El requisito real lo impone el modelo base, no la sonda.
- GPU recomendadas: cualquier GPU moderna con suficiente VRAM para ejecutar Inkling-2-Mini y capturar activaciones (por ejemplo, una RTX 3090/4090 o superior, dependiendo del tamano del modelo base).
- Consumer GPU: la sonda en si cabe de sobra en cualquier GPU de consumo; la limitacion la marca el modelo base.
- Despliegue: se trata de un artefacto de investigacion, no de un servicio. Uso previsto en scripts de PyTorch cargando `auto2_lens.safetensors` con `safetensors.torch.load_file`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, ni lo habria sentido: no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Inkling 2 Mini late-visit lens | Tuned Lens (clasico) | Logit Lens (clasico) |
|---|---|---|---|
| Tipo | Sonda afín por visitas tardias | Conjunto de transformadores afines por capa | Proyeccion directa de estados ocultos |
| Modelo objetivo | thinkingmachines/Inkling-2-Mini (48 visitas) | Modelos transformer arbitrarios | Modelos transformer arbitrarios |
| Entrenamiento | Entropia cruzada, ~15.000 preguntas, 3 semillas | Entropia cruzada sobre activaciones del modelo | No requiere entrenamiento |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | Hugging Face (safetensors) | Repositorio open source | Implementaciones ad hoc |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni puede usarse como asistente; intentar usarlo en un pipeline de chat no tiene sentido.
- Especifico para un modelo: la correccion esta entrenada sobre las activaciones de `thinkingmachines/Inkling-2-Mini` y su geometria de 2304 dimensiones; no es transferible a otros modelos sin reentrenamiento.
- Cobertura limitada de visitas: el readout solo esta definido y entrenado para las visitas 43-47; usarlo en visitas anteriores queda fuera del alcance documentado.
- Riesgo de sobreajuste al dominio de entrenamiento: las 15.000 preguntas provienen de Wikidata, tareas regladas y preguntas escritas por LLM, por lo que la fiabilidad de la sonda en otros dominios no esta verificada.
- Sin metricas publicadas: no hay evaluaciones cuantitativas de la mejora respecto al logit lens crudo en la model card, por lo que la calidad de la correccion debe validarse por el usuario.
- Sesgos: al entrenarse sobre hechos de Wikidata y tareas generadas, la sonda puede heredar los sesgos de esos datos en la interpretacion de las activaciones.
- Licencia MIT: sin restricciones de uso comercial, aplicable al artefacto (verifica la licencia del modelo base Inkling-2-Mini por separado).
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: sin historial comunitario ni revision por terceros.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/JaredE-D/inkling-2-mini-late-probe
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF (National Deep Inference Facility): https://ndif.us
- Paper del Tuned Lens (referencia de la tecnica): https://arxiv.org/abs/2303.08112

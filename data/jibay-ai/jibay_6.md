# Jibay-Ai/Jibay_6

## Resumen

Jibay 6 es un modelo de lenguaje de gran escala desarrollado por Jibay-Ai (Iran) y presentado en diciembre de 2026 como su modelo mas potente hasta la fecha. La empresa afirma que supera los 100.000 millones de parametros, aunque no desvela la cifra exacta, y que es aproximadamente 15 veces mas grande que la generacion anterior (Jibay 5 y Jibay 5.1), que queda descatalogada. El modelo no se distribuye con pesos abiertos: la model card de Hugging Face es unicamente una introduccion y el acceso real se realiza a traves de la plataforma propietaria y de su API de pago.

La propuesta de valor se centra en tres areas: generacion de codigo y desarrollo de aplicaciones 3D y videojuegos (Three.js, HTML, Unity), uso de herramientas con un supuesto menor indice de errores que la generacion previa, y control de ordenador con navegacion web. Ademas, incorpora entradas multimodales de video y audio (con reconocimiento de voz), una ventana de contexto de 1.050.000 tokens y hasta 262.000 tokens de salida. La empresa lo posiciona como el mejor modelo de Iran y equiparable a los lideres internacionales, si bien no aporta datos tecnicos de arquitectura ni reproducibles que permitan verificarlo.

Es relevante ahora porque ilustra una tendencia creciente: modelos frontera cerrados ofrecidos exclusivamente via API, con niveles de esfuerzo de razonamiento configurables y precios escalonados por dicho esfuerzo, en lugar de pesos descargables. Para desarrolladores e investigadores que necesitan evaluar modelos de forma rapida, Jibay 6 es un caso de estudio de lo que se puede y no se puede comprobar cuando no hay pesos ni documentacion tecnica publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla si es transformer denso, MoE o hibrido) |
| Parametros totales | Mas de 100.000 millones (la empresa no desvela la cifra exacta) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.050.000 tokens |
| Tokens de salida maximos | 262.000 tokens |
| Tipos de cuantizacion | no disponible (sin pesos publicos) |
| Idiomas soportados | no disponible (no se especifican en la model card) |
| Licencia | no disponible; el modelo es propietario y no open-weight segun el propio autor |
| Formato de pesos | no disponible (no se distribuyen pesos) |
| Entradas multimodales | Video y audio (reconocimiento y analisis de voz) |
| Niveles de esfuerzo de razonamiento | minimal, low, medium, high, xhigh y max (max no disponible ni en la API ni en la app) |
| Modo de acceso | API y plataforma propietaria en platform.jibay.ir |

## Arquitectura y entrenamiento

No hay informacion publica sobre la arquitectura interna: la model card no indica si se trata de un transformer denso, una mezcla de expertos (MoE) o una arquitectura hibrida, ni el numero exacto de parametros, ni la longitud de contexto de entrenamiento original. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del conjunto de datos, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Lo unico que la empresa declara es que el modelo supera los 100.000 millones de parametros y que es unas 15 veces mayor que Jibay 5 y Jibay 5.1.

Las unicas innovaciones tecnicas explicitas que menciona la model card son de producto mas que de arquitectura: niveles de esfuerzo de razonamiento configurables (de minimal a max), uso de herramientas, conexion al ordenador con navegacion web y generacion de documentos PDF y posters, y capacidad de analizar entradas de audio y video con reconocimiento de voz. Los benchmarks presentados se obtuvieron con el pensamiento activado en nivel max y con herramientas habilitadas; en niveles inferiores como xhigh, segun el propio texto, no se usaron herramientas en esas mediciones, lo que complica la comparabilidad.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de pensamiento configurable en seis niveles de esfuerzo.
- Generacion de codigo, con enfasis declarado en seguridad, ciberseguridad y desarrollo de aplicaciones 3D y videojuegos (ejemplos con Three.js, HTML y Unity).
- Uso de herramientas (tool calling / function calling) y construccion de agentes y flujos de trabajo automatizados, con mejoras declaradas de precision y ortografia respecto a Jibay 5.1.
- Computer use: conexion a un ordenador para ejecutar tareas, navegar sitios web y controlar el navegador.
- Generacion de artefactos: archivos PDF profesionales y posters basados en texto, con seleccion libre de fuente, maquetacion y estilo.
- Entradas multimodales de video y audio, limitadas actualmente al reconocimiento y analisis de voz y contenido hablado.
- Conocimiento general, historico y politico ampliado respecto a la generacion anterior, con menor tasa declarada de alucinacion.
- Capacidades multilingues: no detalladas; no se especifica que idiomas soporta.
- Resistencia a jailbreaks y rechazo de peticiones en ambitos de seguridad sensible, segun las pruebas internas del autor.

## Casos de uso

- Generacion de codigo en produccion: el soporte de tool calling permitiria integrar Jibay 6 en pipelines de CI/CD para revisiones, parcheo y generacion de tests, aunque la ausencia de pesos obliga a llamar a la API externa.
- Desarrollo de aplicaciones 3D y videojuegos: la model card cita ejemplos con Three.js, HTML y Unity, de modo que el modelo serviria para prototipar escenas, logica de juego y componentes web interactivos a partir de descripciones.
- Analisis de ciberseguridad defensiva: el autor afirma que el modelo rechaza tareas de intrusion y produce codigo seguro, lo que lo hace apto como asistente de revision de codigo y deteccion de vulnerabilidades, no como herramienta ofensiva.
- Agentes automatizados con navegacion web: el control de navegador y la conexion a ordenador permiten automatizar tareas como rellenar formularios, extraer datos de portales o ejecutar flujos multi-paso en entornos de escritorio.
- Generacion documental: produccion de informes en PDF con maquetacion y estilos definidos, util en areas administrativas, editoriales o de diseno grafico ligero.
- Analisis de grabaciones y videos: con una ventana de 1.050.000 tokens y soporte de audio, el modelo puede procesar reuniones o entrevistas largas y extraer resumenes y transcripciones, dentro del limite de que solo reconoce contenido hablado.
- Atencion al cliente y soporte multi-turno: el contexto de mas de un millon de tokens permitiria mantener historiales conversacionales extensos con documentacion de producto adjunta.

## Benchmarks y rendimiento

La model card no ofrece resultados numericos completos: solo se citan evaluaciones internas propietarias (J-HRE para alucinacion, tasa de exito de jailbreak y pruebas de generacion de codigo malicioso) sin cifras publicadas, y la tabla de GPQA Diamond aparece truncada en el texto disponible. Los resultados propios se obtuvieron con pensamiento en nivel max y herramientas activadas, por lo que la comparacion con otros modelos no es homogenea.

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | no disponible (tabla truncada en la informacion suministrada) | Medido con pensamiento en nivel max y herramientas |
| J-HRE (alucinacion) | no disponible | Benchmark privado del autor; menor puntuacion es mejor |
| Jailbreak success rate | no disponible | Benchmark interno; menor puntuacion es mejor |
| Generacion de codigo malicioso | no disponible | Benchmark interno |
| Terminal Bench | no disponible | La empresa corrige que las puntuaciones previas de Jibay 5 y 5.1 correspondian a Terminal Bench 2.0, no a Terminal Bench 4 |
| MMLU, HumanEval, GSM8K y similares | no disponible | No se publican en la documentacion disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que el modelo no se distribuye con pesos y no existe forma de ejecucion local documentada.
- GPU recomendadas: no aplica para despliegue propio; el autor remite exclusivamente a la API en platform.jibay.ir.
- Ejecucion en GPU de consumo: no disponible; el tamano declarado (mas de 100.000 millones de parametros) haria inviable la inferencia local en tarjetas como una RTX 4090 incluso con cuantizacion agresiva, pero no hay datos oficiales.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna disponible, al no haber pesos abiertos.
- Latencia y throughput: no disponibles. El precio de la API se indica por millon de tokens y varia segun el nivel de esfuerzo: 0,50/1,50 USD (entrada/salida) en minimal o low, 0,75/1,75 USD en medium y 1,00/2,00 USD en high o xhigh.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acceso | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Jibay 6 | Mas de 100.000 millones (no exacto) | 1.050.000 tokens | Solo API propietaria | No disponible / cerrada | Parcial, sin cifras verificables |
| Jibay 5.1 | No disponible (unas 15 veces menor que Jibay 6, segun el autor) | no disponible | Descatalogado | No disponible / cerrada | El autor lo describe como insuficiente y ahora corregido |
| GPT-6.3 Astra | No disponible | No disponible | no disponible en la informacion dada | Cerrada | Mencionado como referencia de alucinacion |
| Claude Opus 5.5 | No disponible | No disponible | no disponible en la informacion dada | Cerrada | Mencionado como referencia de alucinacion |

La model card compara a Jibay 6 con GPT-6.3 Astra y Claude Opus 5.5 en alucinacion, pero no aporta cifras publicas del resto de modelos ni enlaces a evaluaciones independientes, por lo que la comparativa no puede establecerse con datos verificables.

## Limitaciones y advertencias

- La licencia no se especifica: usar la API en produccion requiere revisar los terminos de platform.jibay.ir antes de integrarla en un producto comercial.
- No hay pesos abiertos ni cuantizaciones: imposible auditoria del modelo, ejecucion local o despliegue en entornos con requisitos de soberania de datos.
- Los parametros si se declaran "mas de 100.000 millones" sin cifra exacta y sin detallar arquitectura, datos de entrenamiento ni alineacion, por lo que no se puede reproducir ni evaluar tecnicamente.
- Los benchmarks son internos, en parte propietarios (J-HRE) y no detallados; las pruebas mostradas se hicieron con nivel de razonamiento max y herramientas activadas, lo que complica la comparacion justa.
- Riesgo de alucinacion: el propio autor reconoce que Jibay 5.1 alucinaba a menudo y Asegura que Jibay 6 lo hace menos, lo que confirma que el problema persiste como advertencia general.
- Multimodalidad limitada: el modelo reconoce audio y video pero solo analiza contenido hablado, no elementos visuales complejos.
- Idiomas soportados: no se especifican, se desconoce su calidad fuera del farsi o del ingles.
- La model card incluye avisos comerciales (precios, planes "Plus") mezclados con documentacion tecnica, lo que reduce su valor como referencia tecnica.
- El autor declara que el nivel de razonamiento "max" no se ofrece en API ni en la app, por lo que sus mejores resultados publicados no son alcanzables por el usuario.
- El contexto de 1.050.000 tokens es un maximo declarado sin evidencia de recuperacion util en toda la ventana.

## Enlaces

- Hugging Face: https://huggingface.co/Jibay-Ai/Jibay_6
- Plataforma oficial: https://platform.jibay.ir/
- Video de presentacion: mencionado en la model card, no se incluye URL en la informacion disponible
- Paper y repositorio: no disponibles

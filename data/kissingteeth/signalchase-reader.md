# KissingTeeth/signalchase-reader

## Resumen

Signalchase Reader es un modelo de clasificación zero-shot de unos 395 millones de parámetros, especializado en detectar señales de venta (sales signals) en noticias y notas de CRM. Lo ha desarrollado KissingTeeth como un fine-tune de OpenDecider-nano (`manjunathshiva/opendecider-nano`), un modelo construido sobre Ettin-encoder-400m, y está publicado con licencia Apache 2.0.

El problema que resuelve es acotado y muy concreto: dado un texto de noticia o una nota de CRM, decide qué tipo de señal representa dentro de dos categorías, "Money" (rondas de financiación completas frente a préstamos, deuda, subvenciones, ventas secundarias o rondas solo planificadas) y "Security staff" (contratación permanente de CISO o responsable de seguridad frente a noticias como CISOs interinos, salidas o vacantes abiertas). Funciona como la mitad "lectora" de un sistema de dos partes: este modelo etiqueta el texto y después código junto con Signalchase Router 4B deciden la acción a tomar.

Su relevancia práctica está en el coste y la latencia: según la model card, procesa una noticia en aproximadamente 13 ms en una GPU de gama gaming y es lo bastante pequeño para ejecutarse en CPU, con coste marginal cero frente a modelos comerciales como Claude Haiku 5.5 (~640 ms y ~0,04 USD por 1.000 historias) o GPT-6.1 Sol (~1.260 ms y ~0,38 USD por 1.000). Está orientado a equipos de go-to-market y outbound que necesitan triar grandes volúmenes de noticias.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (Ettin-encoder-400m) con cabecera de decisión OpenDecider |
| Parametros totales | 394.781.696 (~395 M) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (base Ettin-encoder-400m: MIT) |
| Formato de pesos | safetensors (librería `opendecider`; tamaño del repo 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Ettin-encoder-400m, un encoder tipo ModernBERT, adaptado mediante la librería OpenDecider a una tarea de decisión con opciones múltiples. En lugar de generar texto, el modelo recibe una instrucción más un conjunto de criterios etiquetados como `option 0`, `option 1`, etc., y devuelve una distribución de probabilidades sobre esas opciones a través de la API `system_one`. La pipeline declarada en el Hub es `zero-shot-classification`.

El entrenamiento es totalmente sintético. Según la model card, un Qwen3-4B local generó unas 2.000 señales de práctica en seis estilos (noticia, nota de prensa, publicación de LinkedIn, nota de CRM, boletín y post de foro), con una segunda pasada de filtrado para descartar etiquetas poco sólidas. La ronda 2 añadió tres tipos orientados a errores previos: un nuevo CISO que sustituye a otro, empresas de seguridad que levantan capital y empresas de seguridad que reciben préstamos o subvenciones. El resultado fueron 1.942 señales entrenadas en 3 pasadas, en menos de un minuto de cómputo. No se usaron noticias reales en el entrenamiento.

## Capacidades

- Clasificación zero-shot de textos de noticias, notas de prensa, notas de CRM, boletines y publicaciones sociales en una lista de opciones definida por el usuario.
- Detección de señales de tipo "Money": rondas de equity completadas, préstamos, deuda, líneas de crédito, arrendamientos, subvenciones, ventas secundarias y rondas solo planificadas.
- Detección de señales de tipo "Security staff": contratación permanente de CISO o responsable de seguridad, CISOs interinos, salidas de cargos y vacantes abiertas.
- Integración con código y con Signalchase Router 4B para construir un sistema de decisión en dos fases.
- Funcionamiento en CPU y latencia muy baja en GPU (aproximadamente 13 ms por historia según el autor).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un clasificador.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Triaje de noticias para outbound comercial: alimentar un flujo de noticias de financiación y contratación de seguridad, y dejar que el modelo clasifique cada historia en las opciones predefinidas antes de que las reglas y el router decidan el contacto correspondiente.
- Enriquecimiento de notas de CRM: al registrar una reunión o nota de seguimiento, clasificar el texto para etiquetar automáticamente la señal detectada y disparar la siguiente acción comercial.
- Detección de intención en boletines y posts de LinkedIn: el modelo fue entrenado con esos seis estilos de texto, por lo que puede filtrar menciones relevantes en fuentes sociales y de suscripción sin coste por llamada.
- Por la latencia citada (13 ms en GPU) y el tamaño (~395 M), permite clasificar lotes muy grandes de historias por lotes cada pocos minutos, algo inviable con modelos comerciales de pago a ~0,04-0,38 USD por 1.000 historias.
- Prototipado de pipelines GTM en local: el autor reporta 97,2 (redacción estándar) y 96,1 (reformulada) sobre 100 en la tarea Signal Desk de GTM-Index, con un techo de 97,6 cuando el modelo se combina con código que hace las búsquedas de CRM y las reglas.
- Clasificación en entornos sin GPU: dado que el autor indica que cabe en CPU, puede desplegarse en servicios modestos de un equipo de ventas o marketing sin infraestructura de aceleradores.

## Benchmarks y rendimiento

La model card reporta tres lotes de noticias reales de 2026, con etiquetas generadas por Claude. El set C se recogió después del entrenamiento y es la prueba indicada como más limpia. Todos los resultados proceden de la información proporcionada por el autor.

| Clasificador | Set C, titular (45) | Set C, titular + primeras palabras | ms por historia | Coste por 1.000 |
|---|---|---|---|---|
| Reglas por palabras clave | 39 | 38 | 0 | 0 USD |
| OpenDecider-nano sin entrenar | 37 | 40 | 12 | 0 USD |
| **Signalchase Reader** | **45** | **44** | 13 | 0 USD |
| Qwen3-4B sin entrenar | 45 | 41 | 41 | 0 USD |
| Claude Haiku 5.5 (de pago) | 45 | 45 | ~640 | ~0,04 USD |
| GPT-6.1 Sol (de pago) | 45 | 45 | ~1.260 | ~0,38 USD |

En la tarea Signal Desk de GTM-Index, emparejado con código que realiza las búsquedas de CRM y las reglas, obtuvo 97,2 sobre 100 con redacción estándar y 96,1 con redacción reformulada, frente a un techo de 97,6 con lectura perfecta. El único fallo declarado en el set C fue el de una nueva CISO cuyo texto dice que "sirve como CISO interina" en su puesto anterior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 394.781.696 parámetros, en precisión de 16 bits rondaría los 0,8 GB de pesos; el repositorio ocupa 1,6 GB en el Hub, por lo que conviene prever ese espacio en disco.
- GPU recomendadas: no disponibles en la información. El autor indica que el modelo cabe en una GPU de gama gaming y que funciona en CPU.
- Cabe en GPU de consumo: sí, según el propio autor ("small enough to run on a CPU" y ~13 ms por historia en una GPU gaming); no se detallan modelos concretos.
- Opciones de despliegue: la model card muestra carga con la librería `opendecider` (`pip install opendecider`) y descarga de snapshot desde el Hub. No se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 13 ms por historia en GPU de gama gaming y 12 ms para el OpenDecider-nano sin entrenar, según la tabla del autor. No se reporta throughput ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el set C (titular + primeras palabras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signalchase Reader | ~395 M | No disponible | 44/45 | Apache 2.0 | Hugging Face, librería `opendecider` |
| OpenDecider-nano (base sin entrenar) | ~395 M (base) | No disponible | 40/45 | Apache 2.0 | Hugging Face |
| Qwen3-4B sin entrenar | ~4 B | No disponible | 41/45 | No disponible en la información | Uso general |
| Claude Haiku 5.5 | No disponible | No disponible | 45/45 | Propietaria | API de pago (~0,04 USD/1.000) |
| GPT-6.1 Sol | No disponible | No disponible | 45/45 | Propietaria | API de pago (~0,38 USD/1.000) |

La comparación se limita a los datos del autor en su propio conjunto de prueba; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Limitaciones y advertencias

- Tamaño de evaluación reducido: el set C tiene 45 historias, solo 13 de ellas sobre seguridad, y cada historia pesa aproximadamente 2 puntos en la métrica.
- Las etiquetas de entrenamiento y de prueba fueron escritas por IA (según la model card, Claude), lo que introduce sesgo de anotación.
- Cobertura restringida a dos tipos de señal (dinero y responsables de seguridad); cualquier otra categoría requiere reentrenamiento.
- El autor advierte de que el modelo está "muy seguro" de casi todas sus respuestas, por lo que su confianza no sirve para detectar sus propios errores. Conviene no usar las probabilidades como umbral de revisión sin calibración adicional.
- Solo inglés y probado con noticias de 2026; no hay garantía de generalización a otros idiomas, dominios o periodos.
- Restricciones de licencia: Apache 2.0, la misma que OpenDecider-nano; el modelo base Ettin-encoder-400m es MIT, por lo que el uso comercial está permitido con las obligaciones de atribución de dichas licencias.
- Requiere un vínculo previo de regex de tema y lista corta de opciones (definidas en `readers.py` del repositorio del proyecto) para funcionar según lo diseñado; no es un clasificador de propósito general.
- El autor no ha publicado información sobre cuantizaciones, longitud de contexto ni despliegue en motores de inferencia estándar, lo que limita la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KissingTeeth/signalchase-reader
- Modelo base OpenDecider-nano: https://huggingface.co/manjunathshiva/opendecider-nano
- Signalchase Router 4B: https://huggingface.co/KissingTeeth/signalchase-router-4b
- Repositorio del proyecto (regex de tema y opciones en `readers.py`): https://github.com/LiveWireDepot/gtm-index-finetune

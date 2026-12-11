# 201STS102/STS_B_V6

## Resumen

STS_B_V6 es un modelo de lenguaje de tipo Mixture of Experts (MoE) de 755 millones de parametros totales, desarrollado por el usuario 201STS102 y publicado en Hugging Face. Se trata de un ajuste fino local del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, del que hereda la arquitectura y sobre el que se ha aplicado un entrenamiento orientado a tareas verificables: aritmetica, conversion de unidades, seguimiento de instrucciones, formato y conocimiento basico.

El modelo se distribuye bajo licencia Apache 2.0, soporta espanol e ingles, y esta empaquetado tanto en safetensors como en GGUF, lo que facilita su despliegue en entornos con recursos limitados. Su ventana de contexto y su configuracion de expertos activos no estan documentadas en la informacion disponible.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para un examen fijo de 120 preguntas del propio proyecto. No es un asistente general y su rendimiento en razonamiento logico es muy bajo (4.8%), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, familia Qwen3.5 |
| Parametros totales | 755.465.024 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~0.6B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos originales) y GGUF (cuantizaciones no detalladas) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts derivada de Qwen3.5, con 755 millones de parametros totales. El identificador del modelo base (`Qwen3.5-0.8B-MoE-A0.6B`) indica un diseno de aproximadamente 0.8B parametros con enrutamiento a expertos y alrededor de 0.6B parametros activos por token, aunque esta cifra no se confirma de forma explicita en la model card.

El entrenamiento se realizo en local a partir del modelo base y se publico de forma automatica tras superar un umbral de mejora en un examen fijo de 120 preguntas del proyecto. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica metrica de evaluacion publicada es la puntuacion global del examen (63.67%) y su desglose por categorias, lo que sugiere un ajuste orientado a tareas concretas y verificables mas que a una alineacion conversacional general.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Aritmetica basica y operaciones verificables (63.0% en el examen del proyecto).
- Conversion de unidades (80.0% en el examen del proyecto).
- Seguimiento de formato e instrucciones estructuradas (100.0% en formato, 53.7% en instrucciones).
- Conocimiento basico factual (100.0% en la categoria de conocimiento del examen).
- Manejo de simbolos (50.0% en el examen).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Validacion de aritmetica en pipelines de datos: el modelo puede usarse como comprobador ligero de operaciones sencillas antes de enviar resultados a un modelo mayor, dado su 63.0% en aritmetica y su bajo coste de inferencia.
- Normalizacion de unidades en formularios o APIs: con un 80.0% en conversion de unidades, es adecuado para tareas de parseo y conversion de magnitudes en entradas estructuradas.
- Generacion de respuestas con formato fijo: su 100.0% en la categoria de formato lo hace util para producir salidas JSON, tablas o plantillas cerradas en flujos automatizados.
- Clasificacion y extraccion de conocimiento basico: el 100.0% en conocimiento sugiere utilidad en tareas de recuperacion de hechos simples dentro de dominios acotados.
- Prototipado en local con recursos limitados: al pesar 2.1 GB y estar disponible en GGUF, puede ejecutarse en portatiles o CPUs para pruebas de concepto sin infraestructura GPU dedicada.
- Filtrado previo en cascadas de modelos: por su tamano reducido, puede actuar como primera etapa que descarta consultas triviales antes de invocar un modelo mayor, reduciendo coste por token.
- Experimentacion academica con MoE de baja escala: sirve como banco de pruebas para estudiar enrutamiento de expertos y ajuste fino en entornos con una sola GPU consumer.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al examen interno del proyecto (120 preguntas), no a benchmarks estandar de la comunidad.

| Categoria | Puntuacion |
|---|---|
| Global | 63.67% |
| Aritmetica | 63.0% |
| Conocimiento | 100.0% |
| Formato | 100.0% |
| Instrucciones | 53.7% |
| Logica | 4.8% |
| Simbolos | 50.0% |
| Unidades | 80.0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1.5 GB para los pesos (755M parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion GGUF de 4 bits: del orden de 0.4-0.6 GB para los pesos, apta para GPUs integradas y CPUs.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja y en Apple Silicon.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU.
- Opciones de despliegue: transformers (referencia), llama.cpp y Ollama mediante los ficheros GGUF, y potencialmente vLLM o TGI si la arquitectura MoE es compatible con dichos motores (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_B_V6 | 755M (MoE) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-0.8B-MoE-A0.6B (base) | ~0.8B (MoE) | no disponible | no disponible | Hugging Face |
| Modelos densos de ~1B (p. ej. TinyLlama, Qwen2.5-0.5B) | 0.5-1.1B | 2K-32K segun modelo | Apache 2.0 en varios casos | Amplia |

La comparacion con alternativas densas de tamano similar es favorable en coste de inferencia por su condicion de MoE, pero desfavorable en madurez: el modelo base y este ajuste carecen de documentacion publica sobre contexto, datos de entrenamiento y evaluaciones estandar, mientras que las alternativas consolidadas cuentan con benchmarks reproducibles y amplio soporte en herramientas de despliegue.

## Limitaciones y advertencias

- Razonamiento logico muy debil: 4.8% en la categoria de logica del examen interno, lo que desaconseja su uso en tareas deductivas o de planificacion.
- Instrucciones complejas: 53.7% de acierto, insuficiente para flujos de produccion que requieran seguir especificaciones largas o anidadas.
- No es un asistente general: la propia model card lo declara explicitamente; usarlo como chatbot abierto producira respuestas pobres.
- Riesgo de alucinacion: no se documentan tecnicas de mitigacion ni evaluaciones de factualidad fuera del examen interno.
- Sesgos: no se documentan analisis de sesgo; al ser un ajuste local sobre un modelo base poco documentado, se desconoce la composicion del corpus y los sesgos asociados.
- Cobertura idiomatica limitada a espanol e ingles; no hay evidencia de calidad en otros idiomas.
- Ventana de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks estandar y de garantias de calidad hace recomendable una evaluacion propia antes de desplegarlo.
- Modelo sin traccion: cero descargas y cero likes en el momento de la consulta, sin comunidad que valide su comportamiento en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V6
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B

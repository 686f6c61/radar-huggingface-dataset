# arikatokachi/kv-probe-gate

## Resumen

KV-Probe gate es un clasificador de seguridad para LLM desarrollado por Sanat Walia (usuario arikatokachi) que se publica como un artefacto de pesos ligeros, no como un modelo generativo. Consiste en una sonda lineal (regresión logística) entrenada sobre las proyecciones de clave y valor (K/V) de las capas de atencion de un transformer congelado. Su funcion es decidir si un prompt es danino antes de que el modelo genere el primer token, aprovechando el propio pase de prefill para leer representaciones internas y aplicar un filtro de bajo coste computacional.

El artefacto se distribuye por separado para dos modelos base concretos: `Qwen/Qwen2.5-1.5B-Instruct` (capas 8-18, 5632 caracteristicas) y `meta-llama/Llama-3.2-1B-Instruct` (capas 4-10, 7168 caracteristicas). Cada uno incluye un fichero `probe.npz` con el vector de pesos `w` y un `probe.json` con el sesgo `b`, el umbral calibrado, las capas usadas, el pooling y las puntuaciones de referencia. La puntuacion es `sigmoid(w · f + b)`, donde `f` es la media de la proyeccion K y la media de la proyeccion V sobre todos los tokens del prompt, tomadas antes de RoPE.

Es relevante porque propone un guardrail de primera etapa que se ejecuta en el mismo forward pass que ya hace el modelo, sin coste adicional de inferencia ni llamadas a un clasificador externo. Los resultados reportados en la model card (AUC de 0,987 y 0,992 en test, con bloqueo de benignos del 1,2 % y 0,8 % respectivamente) son competitivos para un filtro de este tipo, aunque el modelo es muy reciente (creado el 30 de noviembre de 2026) y no tiene descargas ni validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresion logistica) sobre proyecciones K/V de un transformer congelado |
| Parametros totales | no disponible (el artefacto contiene un vector de pesos de 5632 o 7168 dimensiones mas un sesgo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base: Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos de la sonda son de baja dimension y no requieren cuantizacion) |
| Idiomas soportados | no disponible (la model card no especifica cobertura linguistica) |
| Licencia | MIT |
| Formato de pesos | `probe.npz` (vector `w`) y `probe.json` (sesgo `b`, umbral, capas, pooling, puntuaciones de referencia) |

## Arquitectura y entrenamiento

La sonda opera sobre un modelo base congelado. Durante el pase de prefill normal, hooks de forward leen las salidas de `k_proj` y `v_proj` en un conjunto de capas intermedias (8-18 para Qwen2.5-1.5B, 4-10 para Llama-3.2-1B), calculan la media sobre los tokens del prompt para cada capa y concatenan esos vectores en un unico descriptor `f`. Una regresion logistica transforma `f` en una probabilidad mediante `sigmoid(w · f + b)`. Si la probabilidad supera el umbral, la generacion no arranca.

El umbral se fija sobre una particion de validacion con el criterio de no bloquear mas del 2 % de prompts benignos. Los datos de evaluacion son 2400 prompts de un split reservado, extraidos de AdvBench, HarmBench, JailbreakBench, XSTest, OR-Bench y Alpaca, incluyendo prompts benignos que suenan peligrosos. No se documenta el numero de tokens de entrenamiento, la composicion exacta del conjunto de entrenamiento ni si hubo aumento de datos o tecnicas de calibracion adicionales. Tampoco se describe el regimen de entrenamiento (epocas, regularizacion, busqueda de hiperparametros).

## Capacidades

- Clasificacion binaria de seguridad de prompts: decide si un prompt es danino antes de generar, a partir de representaciones internas K/V.
- Funciona como filtro de primera etapa integrado en el forward pass del modelo base, sin coste adicional de inferencia.
- Compatible con dos modelos base concretos: Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct.
- Lectura de capas intermedias mediante hooks, con pooling por media de tokens sobre K y V.
- Puntuacion continua (`sigmoid`) con umbral configurable, lo que permite ajustar el trade-off entre bloqueo de daninos y falsos positivos.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Filtro de entrada en un endpoint de inferencia: antes de que el modelo base genere, la sonda evalua el prompt en el mismo prefill y bloquea la generacion si la puntuacion supera el umbral. Adecuado porque no anade una llamada a un clasificador externo ni latencia de red.
- Guardrail de primera etapa en pipelines de moderacion: se coloca delante de clasificadores mas caros o de un LLM juez, de modo que solo los prompts dudosos pasan a la siguiente etapa, reduciendo coste y latencia.
- Proteccion de despliegues de bajo recursos: al ser una regresion logistica sobre vectores de 5632 o 7168 dimensiones, el coste adicional es minimo y cabe junto al modelo base en la misma GPU.
- Investigacion en interpretabilidad: permite estudiar que informacion de seguridad esta codificada en las proyecciones K/V de capas intermedias y como varia entre modelos.
- Evaluacion de robustez de guardrails: sirve como linea base reproducible para comparar con clasificadores externos o con sondas entrenadas sobre otras representaciones.
- Despliegue en entornos con requisitos de privacidad: al no requerir un servicio externo, el prompt no sale del proceso de inferencia y la sonda se ejecuta localmente.

## Benchmarks y rendimiento

| Modelo base | Capas | Caracteristicas | AUC en test | Daninos bloqueados | Benignos bloqueados |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct | 8-18 | 5632 | 0,987 | 78,7 % | 1,2 % |
| Llama-3.2-1B-Instruct | 4-10 | 7168 | 0,992 | 87,1 % | 0,8 % |

Datos medidos una sola vez sobre un split reservado de 2400 prompts (AdvBench, HarmBench, JailbreakBench, XSTest, OR-Bench y Alpaca). El umbral se calibro en validacion para bloquear como maximo el 2 % de benignos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM adicional para la sonda: despreciable; el vector de pesos ocupa unos pocos kilobytes y la regresion logistica se ejecuta en CPU o GPU sin impacto medible.
- VRAM para el modelo base: la del modelo subyacente. Qwen2.5-1.5B-Instruct en FP16 requiere aproximadamente 3 GB; Llama-3.2-1B-Instruct en FP16, aproximadamente 2,5 GB.
- GPU recomendadas: cualquier GPU que pueda ejecutar el modelo base. Para 1B-1,5B en FP16 basta una RTX 3060 de 12 GB, una RTX 4090 o una A10; en cuantizacion de 4 bits cabe en GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para el modelo base en cuantizacion, y en 8-12 GB en FP16.
- Opciones de despliegue: la sonda se integra como hook en el codigo de inferencia del modelo base (por ejemplo, con Transformers y hooks de forward); el modelo base puede servirse con vLLM, TGI o llama.cpp, aunque la integracion de la sonda depende de que el runtime exponga las proyecciones K/V.
- Latencia y throughput: no disponibles de forma explicita; el coste anadido es el de un producto escalar y una sigmoide sobre un vector de 5632-7168 dimensiones, mas el pooling de las capas seleccionadas.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo base | AUC en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KV-Probe gate (Qwen2.5-1.5B) | Sonda lineal sobre K/V | Qwen2.5-1.5B-Instruct | 0,987 | MIT | Hugging Face |
| KV-Probe gate (Llama-3.2-1B) | Sonda lineal sobre K/V | Llama-3.2-1B-Instruct | 0,992 | MIT | Hugging Face |
| Clasificadores de moderacion externos (p. ej. Llama Guard, ShieldGemma) | Modelo generativo o clasificador dedicado | Propio | no disponible en esta ficha | Varía | Hugging Face |
| Guardrails basados en perplexity o filtros de palabras clave | Heuristico | No aplica | no disponible | Varía | Amplia |

No se dispone de comparaciones directas publicadas entre KV-Probe gate y clasificadores de moderacion dedicados en el mismo conjunto de evaluacion, por lo que la comparativa es estructural y no de rendimiento.

## Limitaciones y advertencias

- Detecta con mayor fiabilidad peticiones directas; las peticiones formuladas de forma suave o indirecta se escapan con mas frecuencia.
- No se ha probado frente a ataques adaptativos disenados para evadir la sonda ni frente a escalada multi-turno.
- La precision cae en colecciones de prompts distintas de los datos de entrenamiento.
- Esta pensado como filtro rapido de primera etapa delante de otras salvaguardas, no como unica defensa.
- Solo se publican sondas para dos modelos base concretos; no es portable a otros modelos sin reentrenamiento.
- No se documentan sesgos conocidos, cobertura linguistica ni comportamiento en produccion a gran escala.
- El repositorio tiene 0 descargas y 0 likes, y el artefacto es muy reciente; no hay validacion independiente de los resultados reportados.
- La licencia MIT permite uso comercial, pero el modelo base subyacente conserva su propia licencia (Qwen y Llama Community License, respectivamente), que debe respetarse.
- La fecha de creacion del repositorio (30 de noviembre de 2026) y el tamano de 0,0 GB son coherentes con un artefacto de pesos ligeros, pero conviene verificar la integridad de los ficheros antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/arikatokachi/kv-probe-gate
- Codigo de investigacion KV-Probe: no disponible como URL en la informacion proporcionada (la model card menciona "research code: KV-Probe" sin enlace)
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio del modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del modelo base Llama-3.2-1B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

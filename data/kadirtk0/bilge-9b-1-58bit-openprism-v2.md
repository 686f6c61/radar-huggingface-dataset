# kadirTK0/Bilge-9B-1.58bit-OpenPrism-v2

## Resumen

Bilge-9B-1.58bit-OpenPrism-v2 es una version derivada del modelo base BILGEM-AI/Bilge-9B-base que aplica una cuantizacion ternaria de 1,58 bits a los pesos (W1.58A16, con grupo de 128), reduciendo el peso en safetensors a 4,57 GB frente a los 18,08 GB del original en BF16. Lo desarrolla el usuario kadirTK0 en el Hub de Hugging Face, como trabajo derivado de un modelo de la factoria TUBITAK BILGEM AI (Turquia), con una licencia propia de comunidad (bilge-community-license-1.0).

La idea que subyace es la de los pesos en {-1, 0, +1} con rehabilitacion mediante transformada de Hadamard y tecnicas de reentrenamiento tras cuantizacion (QAT). El repo incluye un plan de evaluacion progresivo con distintas fases (GPTQ-Ternary, reconstruccion local, QAT con CoT/SFT) que muestra las cifras de perplejidad y accuracy obtenidas en un capado propio de 500 preguntas en turco y 500 en global-MMLU.

Su interes practico hoy es doble: por un lado, explora hasta donde se puede comprimir un modelo de 9B aproximados a memoria de pesos del orden de 4-5 GB y, por otro, documenta de forma transparente (con el conjunto de evaluacion propio del autor) el coste del proceso de cuantizacion respecto al BF16 original. Todavia es un artefacto experimental con 0 descargas y naturaleza de derivado de un modelo de 9B, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del base Bilge-9B-base; se infiere transformer, no confirmado) |
| Parametros totales | Aproximadamente 9B de nombre, 3.207.181.312 argumentos segun metadatos del Hub (safetensors, pesos ternarios) |
| Parametros activos | No aplica (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1,58-bit en pesos (W1.58A16, activaciones 16-bit, group_size=128), GPTQ-ternary, Hadamard, QAT |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-license-1.0 (tag: other) |
| Formato de pesos | safetensors (modelo custom_code en transformers), con etiqueta 8-bit en Hub si bien el peso es ternario |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del Bilge-9B-base de la fundacion BILGEM AI (TUBITAK). La cuantizacion no es un simple conversion a int8: se aplica primero una transformada de Hadamard para redistribuir la energia de los canales y posteriormente una GPTQ-Ternary con Hessiano que deja cada peso en {-1, 0, +1} con grupo de 128, lo que se conoce como precision 1,58-bit. Tras ello se realiza una reconstruccion local por bloques (36 bloques) y despues un proceso de QAT con CoT y SFT en cuatro fases documentadas. El propio README detalla la progresion: la fase 1 sin QAT presenta una degradacion severa (PPL-64 en turco sube de 26,8 a 69,6), y las sucesivas reconstrucciones y el QAT reducen la brecha hasta PPL-64 turq de 37,9 y PPL-32 ingles de 20,8 en el paso 120.

La innovacion es principalmente deingennieria de cuantizacion y evaluacion: el autor publica trazabilidad de cada paso de entrenamiento y evalua con un conjunto retenido de 500 preguntas por tarea (sin solapamiento, segun declara). No se detalla la composicion del dataset ni el numero de tokens usados en pre-entrenamiento del modelo base, que es externo a este repo. Se asume (por el nombre y el formato) una arquitectura transformer, pero no hay confirmacion explicita ni datos del base en la informacion proporcionada.

## Capacidades

- Generacion de texto en turco e ingles (los dos idiomas declarados).
- Razonamiento de tipo cadena de pensamiento (CoT) en el modelo derivado, ya que la fase 4 de QAT/SFT se ha hecho con CoT.
- SFT sobre instrucciones en las fases de finetuning del derivado.
- Inferencia con `transformers` vía `trust_remote_code=True` y `custom_code`.
- No se documentan tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta vision, audio ni capacidades multimodales.
- No se documenta ni marca de etiquetas think ni modo de pensamiento explicito por separado.
- Soporte multilingue limitado a la pareja turco-ingles.

## Casos de uso

- Investigacion de cuantizacion extrema de LLM: usar el repo como banco de pruebas para evaluar hasta que punto los pesos ternarios de 1,58 bit preservan el comportamiento de un modelo 9B; el propio autor publica el plan de evaluacion fases a fases, lo que facilita reproducir las cifras.
- Prototipado en entornos con VRAM limitada: al ocupar aproximadamente 4,57 GB en safetensors, un modelo 9B puede cargarse en GPU consumer de 6-8 GB con cuantizacion activada en 16 bit de activaciones; util para pruebas de laboratorio antes de pasar a una version BF16 mas pesada.
- Desarrollo y prueba de pipeline vLLM o llama.cpp: integrar la cuantizacion ternaria en un prototipo servido para medir throughput y latencia en entornos de investigacion, no para produccion general.
- Evaluacion comparativa de metodologias de cuantizacion: misma tarea (el conjunto de 500 preguntas del README) para comparar GPTQ-Ternary, reconstruccion local y QAT con CoT/SFT frente al BF16 original.
- Fine-tuning de bajo coste en modelos de 9B: usar la version cuantizada como base de un adaptador LoRA, dada la reduccion de memoria; aplicable a escenarios de investigacion academica con un solo 4090.
- Analisis linguistico para turco: dado que el autor prioriza metricas en turco (Belebele-TR, Global-MMLU-TR) y comparativa sobre el modelo base, puede usarse como recurso para experimentos de evaluacion en turco, siempre con las limitaciones declaradas de calidad.

## Benchmarks y rendimiento

Los datos disponibles son del autor y se refieren a un conjunto propio de 500 preguntas retenidas ("500q Held-Out Eval Suite v2") sin solapamiento con el entrenamiento, segun declara. La comparativa relevante con el modelo base es:

| Modelo / fase | TR PPL-64 (menor mejor) | EN PPL-32 (menor mejor) | Belebele-TR 500q (mayor mejor) | Global-MMLU-TR 5-shot 500q (mayor mejor) |
|---|---:|---:|---:|---:|
| Bilge-9B-base BF16 (referencia) | 26,769 | 13,716 | 68,6% | 47,2% |
| Fase 1 (Hadamard + GPTQ-Ternary, sin QAT) | 69,586 | 39,188 | 31,6% | 25,8% |
| Fase 2 (reconstruccion local 36 bloques) | 49,377 | 26,585 | 27,6% | 24,4% |
| Fase 3a paso 153 | 39,734 | 21,446 | 41,4% | 33,4% |
| Fase 3b paso 355 | 36,874 | 20,110 | 38,0% | 31,6% |
| Fase 4 QAT CoT/SFT paso 80 | 37,981 | 20,852 | 50,8% | 35,8% |
| Fase 4 QAT CoT/SFT paso 120 | 37,874 | 20,812 | 47,6% | 33,8% |

Lectura: en ninguno de los casos el derivado ternario recupera al BF16 original (por ejemplo, Global-MMLU-TR del 47,2% baja al 35,8% en el mejor paso de fase 4). No hay benchmarks independientes (MMLU estandar, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los safetensors suman 4,57 GB, por lo que cabe en GPUs consumer de 8 GB (RTX 3060 8 GB, RTX 4060 8 GB) si la libreria de inferencia soporta el kernel ternario y las activaciones en 16-bit. En una RTX 4090 (24 GB) sobra espacio.
- GPU recomendadas: ninguna especifica indicada por el autor; por tamano de pesos, funcionales anecdoticamente A100/H100 para experimentos de reentrenamiento y RTX 4090/4080 para inferencia.
- Cabe en consumer GPU: si, en 8 GB o mas, sujeta a que el runtime llame al kernel ternario (no convertido a float en memoria).
- Opciones de despliegue: la model card da ejemplo `transformers` con `trust_remote_code=True`. No se documenta vLLM, llama.cpp, Ollama ni TGI; requieren implementar el kernel custom y no hay garantia de compatibilidad con GGUF.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).
- Nota: el repo declarado en el Hub pesa 82,1 GB, lo que sugiere que se incluyen checkpoints intermedios u otros artefactos ademas de los safetensors finales; descargar el repo entero puede requerir ese espacio en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-1.58bit-OpenPrism-v2 (este) | ~9B (3,2B en safetensors) | 1,58-bit ternaria, grupo 128 | No disponible | bilge-community-license-1.0 | Hub de Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B aproximados (menor: no detallado) | BF16 | No disponible | bilge-community-license-1.0 (segun derivado) | Hub de Hugging Face |
| Otros modelos 1,58-bit (BitNet / BitNet b1.58) | No disponible en la informacion | 1,58-bit ternaria | No disponible | No disponible | No disponible |

No hay otras alternativas 1,58-bit comparadas por el autor en la informacion proporcionada; la comparativa mas informativa es contra su propio modelo base en BF16, que en Global-MMLU-TR da 47,2% frente al 35,8% del derivado, con la ganancia practica de 4,0x menos espacio en pesos.

## Limitaciones y advertencias

- Degradacion medible frente al BF16: la perdida en Global-MMLU-TR es de ~11 puntos porcentuales en el mejor paso (35,8% vs 47,2%) y la perplejidad en turco empeora de 26,8 a 37,9. No es una memoria equivalente al base.
- Etiqueta "other" y licencia propia: bilge-community-license-1.0; hay que revisar el texto completo en el repo antes de usarla en produccion, no se puede asumir Apache 2.0.
- Carga con `trust_remote_code=True`: implica ejecutar codigo del autor, con los riesgos habituales de seguridad en pipelines.
- Contexto y calidad de generacion larga no verificables: no se publica longitud de contexto; no hay datos de tareas con instrucciones largas ni multi-turno.
- Ausencia de soporte documentado en vLLM, llama.cpp, Ollama o TGI; desplegar en un stack de produccion puede requerir implementar el kernel ternario o convertir los pesos.
- Idiomas limitados a tr/en; no hay datos de calidad en español ni en otros idiomas.
- Riesgo de alucinacion: como en cualquier modelo cuantizado, no hay datos publicados de tasas de alucinacion; al reducir precision y con solo SFT CoT en la fase 4, es esperable un aumento respecto al BF16.
- Estado experimental: 0 descargas y 0 likes a 26-12-2026, creado el 24-12-2026. No hay validacion comunitaria ni benchmarks externos.
- Repo de 82,1 GB puede sorprender a quien espere 4,57 GB; planificar el espacio en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kadirTK0/Bilge-9B-1.58bit-OpenPrism-v2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Paper, blog, repositorio y demo: no disponible en la informacion proporcionada.

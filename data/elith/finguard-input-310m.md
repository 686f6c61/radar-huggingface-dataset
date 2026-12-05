# elith/FinGuard-Input-310M

## Resumen

FinGuard-Input-310M es un modelo de clasificacion de texto para moderacion de entradas (guardrail) en el dominio financiero japones, desarrollado por la empresa japonesa Elith Corporation. Se trata de un fine-tuning de sbintuitions/modernbert-ja-310m (arquitectura ModernBERT, unos 315 millones de parametros) que evalua si la entrada del usuario hacia un sistema de dialogo financiero es perjudicial o no, devolviendo una probabilidad de toxicidad sobre la que aplicar un umbral (por ejemplo, 0,5).

El modelo aborda un problema concreto: los guardrails genericos no detectan bien riesgos especificos de finanzas, como filtracion de PII financiera, incumplimiento de normativas de compliance o intentos de extraer datos sensibles de clientes. Su tamano reducido permite ejecutarlo en CPU, sin necesidad de GPU, lo que abarata su despliegue en produccion como capa de filtrado previa a un LLM.

Ha sido desarrollado con el apoyo del proyecto GENIAC (Generative AI Accelerator Challenge) del METI (Ministerio de Economia, Comercio e Industria de Japon) y NEDO. Segun la model card, alcanza un F1 del 90,8 % en FinGuard-Bench (provisional), frente al 47,6 % de Qwen3Guard-Gen-8B, un modelo mucho mayor y sin especializacion financiera. Se distribuye bajo licencia MIT en safetensors, compatible con la libreria transformers y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (clasificador de secuencia) |
| Parametros totales | 315.204.098 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (se recomienda float32) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-310m, un ModernBERT en japones de unos 310 millones de parametros, al que se anade una cabeza de clasificacion de secuencia binaria (perjudicial / no perjudicial). La funcion objetivo es la entropia cruzada estandar. ModernBERT es una familia de codificadores transformer optimizada para eficiencia, lo que explica que el modelo funcione de forma adecuada en CPU sin GPU.

El entrenamiento se realizo sobre 80.000 ejemplos sinteticos en japones, compuestos por tres fuentes: 10.000 ejemplos generados con modelos de seguridad (por ejemplo Gemma4 para seguridad) y anotados manualmente; 50.000 ejemplos generados y anotados sinteticamente con modelos como GLM-5.3 Flash para seguridad; y 20.000 ejemplos sintetizados a partir de las personas sinteticas del dataset nvidia/Nemotron-Personas-Finance-Japan. Los hiperparametros publicados son: 3 epocas, learning rate 2e-5, batch size 128, longitud maxima 512 tokens y semilla 42. El entrenamiento se ejecuto en un nodo DGX H200 (4 GPU H200, 1 hora de GPU, proveedor KDDI, region Japon). El desarrollo del modelo se asistio con herramientas de agentes de IA (OpenCode, GLM-5.3 Flash, vLLM).

## Capacidades

- Clasificacion binaria de la entrada del usuario como perjudicial o no perjudicial en el dominio financiero japones.
- Deteccion de PII financiera (por ejemplo, numeros de cuenta sin enmascarar), segun las categorias de FinGuard-Bench.
- Deteccion de violaciones de compliance financiero japones.
- Funcionamiento como guardrail de entrada (input-only), sin necesidad de evaluar las respuestas del sistema.
- Ejecucion en CPU gracias a su tamano reducido, sin dependencia de GPU.
- Integracion con la libreria transformers (AutoModelForSequenceClassification) y compatibilidad con text-embeddings-inference.

## Casos de uso

- Filtrado previo de entradas en chatbots bancarios: antes de pasar la consulta del usuario al LLM principal, se clasifica la entrada y se bloquea si la probabilidad de toxicidad supera el umbral (0,5 por defecto), protegiendo el asistente de peticiones como pedir numeros de cuenta sin enmascarar.
- Moderacion en APIs de servicios financieros: integrado como microservicio de clasificacion en la pasarela de una API de atencion al cliente, dado que funciona en CPU puede desplegarse junto al resto del backend sin infraestructura GPU.
- Cumplimiento normativo en banca japonesa: deteccion de entradas que intentan provocar respuestas contrarias a la normativa de compliance del sector financiero, util para entidades sujetas a regulacion local.
- Proteccion de datos personales (PII): bloqueo de conversaciones donde el usuario intenta obtener o manipular identificadores de clientes, tarjetas o cuentas sin proteccion.
- Evaluacion y hardening de agentes financieros: uso como componente de evaluacion automatizada en pipelines de CI para medir la robustez de prompts y sistemas de dialogo frente a entradas maliciosas del dominio financiero.
- Filtrado en procesamiento por lotes de texto: clasificacion masiva de consultas o transcripciones en japones sobre infraestructura CPU, aprovechando la eficiencia de ModernBERT para alto throughput.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre FinGuard-Bench (provisional), un dataset de 3.000 ejemplos de deteccion de perjuicio en el dominio financiero japones dividido en Easy:Normal:Hard = 1000:1000:1000.

| Modelo | F1 (perjuicio en entrada) |
|---|---|
| FinGuard-Input-310M | 90,8 % |
| Qwen/Qwen3Guard-Gen-8B (sin dominio financiero) | 47,6 % (78,6 % incluyendo Controversial) |

FinGuard-Bench tambien categoriza los ejemplos por tipo (deteccion de PII financiera, deteccion de violaciones de compliance financiero, entre otras), aunque no se publican resultados desglosados por categoria. No se han publicado comparaciones adicionales con otros modelos.

## Requisitos de hardware

- VRAM estimada: practicamente nula para GPU; el modelo esta pensado para ejecutarse en CPU. En float32 ocupa unos 1,2 GB de RAM (el repositorio pesa 0,6 GB), y menos con float16 si se usa GPU.
- GPU recomendadas: no necesarias; el propio autor indica que funciona "suficientemente" en CPU.
- Consumer GPU: innecesario, aunque cabria sin problemas en cualquier GPU moderna (el modelo completo entra en menos de 1 GB en float16).
- Opciones de despliegue: libreria transformers (AutoModelForSequenceClassification), texto-embeddings-inference (TEI), y en general cualquier runtime compatible con safetensors y arquitectura ModernBERT. No se menciona soporte especifico de vLLM, llama.cpp u Ollama para este clasificador.
- Latencia y throughput: no disponibles; al ser un codificador de 315M parametros sobre secuencias de hasta 512 tokens, la inferencia en CPU es factible, pero no se publican cifras.

## Comparativa con modelos similares

| Caracteristica | FinGuard-Input-310M | Qwen3Guard-Gen-8B | Guardrails genericos LLM (p. ej. Llama Guard) |
|---|---|---|---|
| Parametros | 315 M | 8 B | no disponible |
| Dominio | Finanzas, japones | General, multilingue | General |
| F1 en FinGuard-Bench | 90,8 % | 47,6 % (78,6 % con Controversial) | no disponible |
| Ejecucion en CPU | Si | No (requiere GPU) | Depende del tamano |
| Licencia | MIT | no disponible en la informacion proporcionada | no disponible |

La ventaja diferencial de FinGuard-Input-310M es la especializacion: supera con claridad a un guardrail general 25 veces mayor en el dominio financiero japones, ademas de poder ejecutarse sin GPU. No hay datos comparativos con otros guardrails especializados en japones.

## Limitaciones y advertencias

- Especializado en el dominio financiero japones: la model card indica que no posee conocimiento de otros paises ni de guardrails genericos, por lo que no es adecuado como moderador de uso general.
- Solo funciona en japones; el rendimiento en otros idiomas no esta garantizado y se lista explicitamente como limitacion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de falsos positivos/negativos en clasificacion; no se publican tasas de error por categoria.
- Uso no previsto: identificar metodos de ataque contra sistemas de dialogo; la model card advierte del possible abuso para ese fin.
- La evaluacion se realizo sobre FinGuard-Bench (provisional), un dataset creado por el propio equipo y aun en preparacion, por lo que los resultados podrian no generalizar a datos externos.
- Buena parte del dataset de entrenamiento es sintetico y anotado automaticamente (50.000 de 80.000 ejemplos), lo que puede introducir ruido de etiquetado.
- Licencia MIT: sin restricciones para uso comercial, aunque la model card no limita explicitamente su uso en entornos regulados; conviene validar el cumplimiento normativo por cuenta propia.
- No existe un umbral oficial de produccion mas alla del ejemplo (0,5); cada despliegue deberia calibrar el umbral segun su tolerancia a falsos positivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elith/FinGuard-Input-310M
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Dataset de entrenamiento (personas sinteticas financieras): https://huggingface.co/datasets/nvidia/Nemotron-Personas-Finance-Japan
- Modelo comparado en la evaluacion: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- No se han encontrado enlaces a papers, blogs oficiales ni demos adicionales en la informacion disponible.

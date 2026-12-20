# antdigital-ai/LingDT-Decision-Extract-4B

## Resumen

LingDT-Decision-Extract-4B es un modelo de extraccion de informacion y toma de decisiones estructurada desarrollado por Ant Digital Technologies sobre el backbone Qwen3.5-4B. A diferencia de los enfoques generativos habituales, no produce respuestas mediante decodificacion autorregresiva: predice directamente las respuestas estructuradas en un unico prefill del backbone, lo que reduce la latencia y elimina el riesgo de generar texto fuera de la fuente.

El modelo unifica cuatro capacidades nativas en un mismo framework de decision: Information Extract (extraccion guiada por esquema, con nombres de campo, spans de texto y offsets de caracteres), Choice (seleccion de opcion unica), Noul (juicio booleano) y Score (puntuacion de candidatos). Su cabeza de extraccion puntua los tokens de la fuente contra cada definicion de campo, soportando multiples campos, multiples spans por campo, solapamiento entre campos y resultados vacios cuando un campo no esta presente.

Con 4.205.751.296 parametros y un repositorio de 8,4 GB en formato safetensors, el modelo se posiciona como una alternativa compacta y especializada frente a baselines generativos de mayor tamano, con resultados destacados en extraccion de informacion en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso no autorregresivo (head de extraccion sobre backbone Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y anade una cabeza de extraccion dedicada que puntua los tokens de la fuente contra cada definicion de campo en un unico prefill del backbone. El enfoque es no autorregresivo: en lugar de generar texto estructurado token a token, el modelo produce directamente las predicciones estructuradas, lo que permite resolver extraccion y decision en una sola pasada. La model card menciona un esquema de aprendizaje unificado multi-granularidad y un post-entrenamiento especifico denominado SDPT (structured decision post-training), descritos en el informe tecnico asociado.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Information Extract: extraccion guiada por esquema a partir de definiciones de campo en lenguaje natural, devolviendo nombres de campo, spans de texto y offsets de caracteres.
- Soporte de multiples campos por consulta, multiples spans por campo, solapamiento entre campos y resultados vacios para campos ausentes.
- Choice: seleccion de opcion unica entre candidatos.
- Noul: juicio booleano sobre una afirmacion o condicion.
- Score: puntuacion de candidatos.
- Capacidad multilingue limitada a ingles y chino.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de campos en documentos financieros: el modelo puede identificar importes, fechas y contrapartes a partir de definiciones de campo en lenguaje natural, devolviendo spans con offsets verificables. Su resultado de 85,50 F1 en FinSlot respalda este escenario.
- Procesamiento de conversaciones de atencion al cliente: con 84,60 F1 en RiSAWOZ, puede extraer slots de dialogos orientados a tareas para alimentar sistemas de gestion de tickets o CRM.
- Extraccion robusta a ruido de reconocimiento de voz: su 81,23 F1 en CATSLU-ASR lo hace adecuado para pipelines que procesan transcripciones ASR donde la fuente contiene errores.
- Clasificacion de opcion unica en pipelines de enrutamiento: con 80,94% de exactitud macro en 15 benchmarks, puede seleccionar la categoria o ruta correcta en sistemas de triaje y enrutamiento de agentes.
- Filtrado booleano de candidatos: la capacidad Noul permite descartar entradas que no cumplen una condicion antes de pasar a etapas costosas de procesamiento.
- Puntuacion y ranking de candidatos: la capacidad Score puede ordenar respuestas o documentos recuperados en un pipeline RAG antes de la generacion final.
- Extraccion de argumentos de eventos: la evaluacion cubre event argument extraction, por lo que el modelo puede poblar esquemas de eventos en tareas de monitorizacion de noticias o registros.

## Benchmarks y rendimiento

| Capacidad | Suite de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77,39% |
| Information Extract | 10 benchmarks | Micro F1 | 74,76% |
| Single-choice | 15 benchmarks | Exactitud macro | 80,94% |

Resultados por benchmark destacados en Information Extract: FinSlot 85,50 F1, RiSAWOZ 84,60 F1 y CATSLU-ASR 81,23 F1. La evaluacion es interna y emplea coincidencia estricta de tipo de campo y texto extraido, en escala 0-100.

Comparaciones reportadas por el autor: el modelo lidera en 8 de los 10 benchmarks de extraccion y supera a Qwen-4B en 31,29 puntos de Macro F1, a Qwen-27B en 12,32 puntos y a ScaleDown Extract en 30,68 puntos, todos evaluados como baselines generativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.205.751.296 parametros, en FP16 se situaria en torno a 8,4 GB de pesos mas overhead de activaciones; en cuantizacion de 8 bits rondaria 4,2 GB y en 4 bits unos 2,1 GB, aunque el modelo no documenta cuantizaciones soportadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs consumer de gama alta con suficiente VRAM, pero no se confirma compatibilidad ni rendimiento.
- Opciones de despliegue: no disponibles. Al ser un modelo no autorregresivo con cabeza de extraccion propia, no es compatible de forma directa con runners generativos estandar como llama.cpp u Ollama; requeriria el codigo de inferencia del autor, no publicado en la informacion disponible.
- Latencia y throughput: no disponibles. El autor destaca la eficiencia de resolver extraccion y decision en un unico prefill, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Information Extract Macro F1 | Single-choice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B | 4,2B | No disponible | 77,39 | 80,94% | No disponible | Hugging Face |
| Qwen-4B (baseline generativo) | No disponible | No disponible | 77,39 - 31,29 = 46,10 | No disponible | No disponible | No disponible |
| Qwen-27B (baseline generativo) | No disponible | No disponible | 77,39 - 12,32 = 65,07 | No disponible | No disponible | No disponible |
| ScaleDown Extract | No disponible | No disponible | 77,39 - 30,68 = 46,71 | No disponible | No disponible | No disponible |

Los valores de los baselines se derivan de las diferencias publicadas por el autor en Macro F1; no se dispone de sus especificaciones completas ni de sus resultados en el resto de metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: reducido por diseno al ser un modelo extractivo que devuelve spans de la fuente, pero no se han publicado evaluaciones especificas de fiabilidad.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; no se especifica la longitud de contexto soportada. El modelo esta orientado a extraccion guiada por esquema y no a reconstruccion arbitraria de relaciones ni a generar informacion ausente en la fuente.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Caveats para produccion: el modelo no es autorregresivo y requiere un pipeline de inferencia especifico con la cabeza de extraccion; no se documentan cuantizaciones ni integraciones con servidores de inferencia estandar. Los benchmarks son de evaluacion interna del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe tecnico: https://arxiv.org/abs/2612.26357

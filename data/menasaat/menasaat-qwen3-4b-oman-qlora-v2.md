# menasaat/menasaat-qwen3-4b-oman-qlora-v2

## Resumen

menasaat-qwen3-4b-oman-qlora-v2 es un adaptador LoRA (entrenado con QLoRA) que especializa el modelo base Qwen/Qwen3-4B en conocimiento sobre el Sultanato de Oman, con enfasis en turismo y contenido enciclopedico bilingue arabe-ingles. Lo desarrolla Menasaat (Virtual Platforms LLC), una empresa de IA con sede en Oman orientada a soluciones arabic-first para el GCC y la region MENA. El adaptador no es un modelo autonomo: requiere cargar Qwen3-4B y superponer los pesos PEFT.

La version 2 amplia la primera generacion incorporando 1.095 pares de datos turisticos estructurados (horarios, ubicaciones por wilaya y gobernacion, mejores temporadas de visita y consejos para 159 lugares de las 11 gobernaciones de Oman), ademas del conjunto de instrucciones derivado de la Wikipedia omaní. El objetivo declarado es dotar al modelo de estilo y recall parcial de dominio, recomendando explicitamente combinarlo con recuperacion (RAG) para datos criticos.

Es relevante ahora por dos motivos: demuestra un flujo de trabajo de bajo coste (fine-tuning en una unica Tesla T4 del tier gratuito de Kaggle en 243 minutos) y porque el propio autor publica una evaluacion honesta que cuantifica el limite del enfoque: 53,8% de acierto en un examen de 13 preguntas de QA turistico, con horarios y temporadas fiables pero ubicaciones aun imperfectas. El repositorio ocupa 0,4 GB y acumula 10 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-4B); QLoRA con cuantizacion 4-bit NF4 en entrenamiento |
| Parametros totales | No disponible en la informacion proporcionada (el adaptador LoRA es un subconjunto de los 4B del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con fp16; el adaptador se distribuye en safetensors (pesos LoRA sin cuantizar) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento uso QLoRA: cuantizacion 4-bit NF4 del modelo base, LoRA con rango r=16 y alpha=32, precision fp16 y 2 epocas. El conjunto de datos combina 6.974 pares (3.926 de Wikipedia omaní y 995 de turismo, con 160 reservados para validacion); la model card menciona ademas un remuestreo de los datos turisticos x3 en la variante v2.2. El entrenamiento completo se ejecuto en 243,1 minutos sobre una unica Tesla T4 (tier gratuito de Kaggle), con una perdida de entrenamiento que descendio de 7,08 a 3,41 y una perdida de evaluacion mixta de 2,80.

No se documentan innovaciones arquitectonicas propias: el valor del trabajo esta en la curacion del corpus y en la publicacion de la evaluacion. La model card reporta que la capacidad de conocimiento general se mantiene alineada con el modelo base (la regresion en conocimiento wiki se marca como PASS), lo que sugiere que el adaptador no degrada de forma apreciable las capacidades originales de Qwen3-4B.

## Capacidades

- Generacion de texto bilingue arabe-ingles con estilo de dominio omaní.
- Respuesta a preguntas enciclopedicas sobre Oman a partir del conjunto de instrucciones de Wikipedia.
- Conocimiento turistico parcial: horarios de apertura, ubicacion por wilaya y gobernacion, mejores temporadas de visita y consejos para 159 lugares de las 11 gobernaciones.
- Respuesta a preguntas de localizacion en arabe del tipo "أين تقع ...؟" (donde se encuentra...), segun la model card.
- Integracion con pipelines de recuperacion (RAG) para garantizar exactitud factual.
- Capacidades generales heredadas de Qwen3-4B (razonamiento, codigo, matematicas, tool calling): no evaluadas de forma especifica en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking propio del adaptador.

## Casos de uso

- Asistente turistico para Oman: el adaptador responde en arabe e ingles sobre horarios, temporadas y consejos de 159 lugares; conviene combinarlo con RAG sobre el dataset de lugares para garantizar ubicaciones exactas.
- Chatbot de atencion al visitante en portales oficiales: con contexto heredado de Qwen3-4B y estilo de dominio, puede gestionar conversaciones multi-turno sobre destinos omanies, con verificacion de datos sensibles en el backend.
- Generacion de fichas de destino para agencias de viaje: produce descripciones bilingues con formato consistente (gobernacion, wilaya, temporada recomendada) que luego se revisan editorialmente.
- Motor de respuestas para aplicaciones de turismo con RAG: el adaptador aporta el tono y el formato, mientras el recuperador inyecta los hechos verificados del dataset menasaat-oman-tourism-places.
- Soporte a administraciones publicas locales: respuestas en arabe sobre patrimonio y geografia omaní para portales de servicios, con la salvedad de validar cualquier dato horario o estacional.
- Prototipado de bajo coste en una unica GPU: al ser un adaptador LoRA sobre un modelo de 4B, permite iterar rapidamente en una T4 o en GPUs de consumo, util para equipos con presupuesto limitado.
- Base para fine-tuning adicional: al estar en formato PEFT con licencia Apache 2.0, sirve como punto de partida para especializaciones verticales (hoteleria, transporte, patrimonio) sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Version | Examen de QA turistico (13 preguntas) | Notas |
|---|---|---|
| v2.1 (turismo 20% de la mezcla, 3 epocas) | 38,5% | Aprendio el formato, no los hechos |
| v2.2 (turismo remuestreado x3, 2 epocas) | 53,8% | Horarios y temporadas fiables; ubicaciones aun imperfectas |

Regresion en conocimiento wiki: PASS (segun la model card). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-4B, el requisito lo determina el modelo base y su cuantizacion (un modelo de 4B en fp16 ronda los 8 GB; en 4-bit, alrededor de 2,5-3 GB, estimacion orientativa no confirmada en la informacion).
- GPU recomendadas: Tesla T4 es suficiente para entrenamiento QLoRA segun la propia model card; para inferencia, GPUs con al menos 8 GB de VRAM en fp16.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060/4060 Ti, RTX 4070) usando cuantizacion del modelo base; no confirmado en la informacion.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan para este adaptador, aunque requeririan fusionar los pesos LoRA en el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| menasaat-qwen3-4b-oman-qlora-v2 | Adaptador sobre 4B | No disponible | Turismo y Wikipedia de Oman, ar/en | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen/Qwen3-4B (base) | 4B | No disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Alternativas de adaptadores regionales arabes | No disponible | No disponible | Especializacion por pais o dominio | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores regionales en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud factual limitada: el propio autor reporta 53,8% en QA turistico; las ubicaciones siguen siendo imperfectas y los horarios y temporadas deben verificarse antes de usos de alto riesgo.
- Riesgo de alucinacion en datos sensibles: la model card recomienda explicitamente emparejar el adaptador con RAG sobre el dataset de lugares para garantizar hechos.
- Cobertura linguistica restringida a arabe e ingles; no se documenta soporte de otras lenguas.
- El adaptador no es un modelo autonomo: requiere descargar Qwen3-4B y cargar los pesos PEFT; no funciona de forma aislada.
- Capacidad general equivalente al modelo base: el adaptador no mejora razonamiento, codigo ni matematicas, y no se han evaluado esas areas de forma especifica.
- Datos potencialmente desactualizados: horarios y temporadas cambian con el tiempo; el corpus se compilo en una fecha concreta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos que deben respetarse.
- Comunidad muy pequena (10 descargas, 0 likes): no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/menasaat/menasaat-qwen3-4b-oman-qlora-v2
- Dataset de lugares turisticos de Oman: https://huggingface.co/datasets/menasaat/menasaat-oman-tourism-places
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Organizacion Menasaat en Hugging Face: https://huggingface.co/menasaat
- Sitio web del editor: https://menasaat.com

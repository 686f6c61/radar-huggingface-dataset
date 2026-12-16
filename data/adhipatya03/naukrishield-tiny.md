# adhipatya03/naukrishield-tiny

## Resumen

NaukriShield-Tiny es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por el usuario adhipatya03, disenado especificamente para detectar ofertas de empleo fraudulentas en el contexto del mercado laboral indio. El modelo recibe el texto de una oferta recibida por WhatsApp, Telegram, SMS o correo electronico y devuelve un objeto JSON estructurado con un veredicto (SCAM, VERIFY_FIRST o LIKELY_GENUINE), el tipo de fraude, las senales de alerta identificadas, una explicacion en el mismo idioma de la oferta y pasos recomendados.

El problema que aborda es el fraude laboral en India, donde las victimas suelen ser buscadores de empleo primerizos que reciben mensajes en hindi, hinglish o lenguas regionales. Los modelos de proposito general tienden a responder en ingles, ser ambiguos y no distinguir una feria de empleo legitima de una oferta falsa. NaukriShield-Tiny esta entrenado con el pipeline Adaption (Adaptive Data + AutoScientist) y su tamano reducido (adaptador LoRA de aproximadamente 0,2 GB) permite ejecutarlo en un portatil o dispositivo de gama movil, de modo que los mensajes privados del usuario no abandonan el dispositivo.

El modelo soporta seis idiomas (ingles, hindi, bengali, tamil, telugu y marathi) y produce salidas JSON validas con 12 codigos de senal de alerta predefinidos, lo que facilita su integracion en aplicaciones de mensajeria y sistemas de alerta automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3.5-4B) |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; adaptador LoRA de ~0,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), bengali (bn), tamil (ta), telugu (te), marathi (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

NaukriShield-Tiny es un adaptador LoRA (PEFT) montado sobre el modelo base Qwen3.5-4B. El entrenamiento se realizo con el pipeline Adaption, que combina datos adaptativos y AutoScientist. El proceso partio de 60 semillas de ofertas de empleo etiquetadas manualmente en ingles, hinglish e hindi, con completions generadas a partir de las etiquetas para que cada explicacion estuviera fundamentada en los codigos de senal de alerta. A partir de ahi, una ejecucion de `datasets.adapt` genero 3.000 filas similares, definio un blueprint con las reglas de etiquetado, el esquema JSON, la regla de "mismo idioma que la oferta", la prohibicion de pedir pagos al usuario y la referencia a la linea de ayuda 1930 para casos de fraude, y tradujo las semillas a hindi, bengali, tamil, telugu y marathi. Una segunda pasada de `datasets.translate` cubrio parte de las filas expandidas.

El control de calidad incluyo una evaluacion con rubrica personalizada (puntuacion media de 5,6 sobre 10 en 99 filas muestreadas), exploracion visual del dataset adaptado y una fase de limpieza en la que cada fila debe parsearse como JSON valido y se eliminan duplicados y copias cercanas a las ofertas del conjunto de test (Jaccard de 5-gramas de caracteres > 0,5). El ajuste final fue SFT con LoRA sobre Qwen3.5-4B, mezclando filas generales para limitar el olvido, y AutoScientist cooptimizo datos y receta durante hasta 3 iteraciones, conservando el checkpoint con mejor tasa de victoria frente al modelo base.

## Capacidades

- Clasificacion de ofertas de empleo en tres veredictos: SCAM, VERIFY_FIRST y LIKELY_GENUINE.
- Identificacion de 12 codigos de senal de alerta: ADVANCE_FEE, FREE_EMAIL_DOMAIN, DOMAIN_MISMATCH, BRAND_IMPERSONATION, UNREALISTIC_PAY, NO_INTERVIEW, URGENCY, TASK_PREPAY, SENSITIVE_DATA_EARLY, SHORT_OR_ODD_LINK, CHAT_ONLY_CONTACT y OVERSEAS_VISA_FEE.
- Clasificacion del tipo de fraude: registration_fee, task_prepaid, fake_offer_letter, data_entry_deposit, overseas_job, identity_harvest o none.
- Generacion de explicaciones de 2 a 4 frases en el mismo idioma y escritura que la oferta recibida.
- Generacion de pasos siguientes seguros, incluyendo la referencia a cybercrime.gov.in y la linea de ayuda 1930 en casos de fraude.
- Salida estructurada en JSON valido, adecuada para consumo programatico.
- Capacidad multilingue en seis idiomas, incluyendo hinglish.
- Entrenamiento con filas generales mezcladas para limitar el olvido de capacidades del modelo base.

## Casos de uso

- Filtrado de ofertas en aplicaciones de mensajeria: el modelo puede integrarse como paso previo al renderizado de una oferta recibida por WhatsApp o Telegram, analizando el texto y mostrando al usuario una etiqueta de riesgo y los pasos a seguir antes de que interactue con el remitente. Su tamano reducido permite ejecutarlo en el propio dispositivo.
- Moderacion en portales de empleo: los portales pueden pasar las ofertas publicadas por el modelo para marcar automaticamente aquellas con senales de fraude (tarifas de registro, dominios de correo gratuitos, pagos por tareas) y priorizar la revision humana.
- Alertas en servicios de atencion al ciudadano: lineas de ayuda o bots de organismos publicos pueden usar el modelo para clasificar consultas sobre ofertas sospechosas y derivar los casos de fraude a los canales de denuncia correspondientes (cybercrime.gov.in, 1930).
- Deteccion de fraude en banca y pagos: entidades financieras pueden analizar descripciones de ofertas que acompanan a transferencias UPI o solicitudes de prestamos para detectar patrones de fraude laboral antes de completar la operacion.
- Soporte a buscadores de empleo primerizos: el modelo genera explicaciones en la lengua del usuario sobre por que una oferta es sospechosa, lo que resulta util en aplicaciones de orientacion laboral para poblaciones con baja alfabetizacion en ingles.
- Analisis de corpus para investigadores: el modelo puede procesar lotes de ofertas para estudiar la prevalencia de tipos de fraude y senales de alerta por idioma o region, dado su soporte de seis idiomas indios.
- Integracion en pipelines de agentes: la salida JSON estructurada permite que un agente decida automaticamente si escalar una oferta a revision humana, responder al usuario o registrar la denuncia.

## Benchmarks y rendimiento

Los resultados del modelo ajustado no estan publicados en la informacion disponible; la model card indica que deben obtenerse ejecutando `eval/kaggle_eval.ipynb`. Se dispone de resultados de sistemas de referencia en un conjunto de test de 80 ofertas en ingles, hinglish, hindi, bengali, tamil, marathi y telugu:

| Sistema | Precision veredicto | Macro-F1 | Recall de fraude | Falsa alarma en genuinas | F1 de senales | JSON valido | Mismo idioma |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-397B zero-shot (referencia, ~100x mayor) | 0,925 | 0,902 | 1,0 | 0,0 | 0,87 | 1,0 | 0,988 |
| Baseline de reglas (NaukriShield original) | 0,80 | 0,791 | 0,775 | 0,105 | 0,695 | 1,0 | 0,637 |
| Qwen3.5-4B base zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| NaukriShield-Tiny (este modelo) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En la comparacion head-to-head de AutoScientist, el modelo ajustado supero al Qwen3.5-4B base en el 73,5% de las comparaciones juzgadas (mejor de 3 iteraciones). La calidad del dataset adaptado obtuvo una puntuacion media de 5,6 sobre 10 en 99 filas muestreadas segun la rubrica personalizada de Adaption.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador LoRA ocupa aproximadamente 0,2 GB; el modelo base Qwen3.5-4B requiere memoria adicional segun la precision de carga (no se especifica en la informacion disponible).
- GPU recomendadas: no disponible. El modelo esta disenado para ejecutarse en un portatil o dispositivo de gama movil, segun la model card.
- Cabe en GPU de consumo: si, segun la model card el modelo es lo suficientemente pequeno para un portatil o dispositivo de clase movil; no se especifican modelos concretos de GPU.
- Opciones de despliegue: la model card muestra uso con `transformers` y `peft` (carga del modelo base y del adaptador LoRA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NaukriShield-Tiny | Adaptador LoRA sobre Qwen3.5-4B (~0,2 GB) | No disponible | No disponible (supera al base en 73,5% de comparaciones juzgadas) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-4B base | 4B | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Qwen3.5-397B zero-shot | ~397B | No disponible | Precision 0,925; Macro-F1 0,902; recall de fraude 1,0 | No disponible en la informacion | Referencia citada en la model card |
| Baseline de reglas (NaukriShield original) | No aplica (reglas) | No aplica | Precision 0,80; Macro-F1 0,791; recall 0,775 | No disponible | Baseline descrito en la model card |

## Limitaciones y advertencias

- El modelo es una advertencia de primera linea, no un veredicto legal: una respuesta LIKELY_GENUINE no garantiza que la oferta sea real.
- La model card advierte explicitamente de que el resultado no constituye asesoramiento legal ni garantia de autenticidad.
- El baseline de reglas se construyo con los patrones del conjunto de test a la vista, por lo que debe tratarse como un baseline optimista.
- El conjunto de test es pequeno (80 ofertas) y fue escrito manualmente por el autor, lo que limita la generalizacion de las metricas.
- La puntuacion de calidad del dataset adaptado es moderada (5,6 sobre 10 en 99 filas muestreadas), lo que sugiere posibles imprecisiones en las explicaciones generadas.
- No se han publicado resultados de benchmarks del modelo ajustado en la informacion disponible; las metricas del modelo deben obtenerse ejecutando el notebook de evaluacion.
- El modelo esta especializado en el contexto indio (linea 1930, cybercrime.gov.in, UPI, Aadhaar, PAN) y puede no ser adecuado para otros mercados sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion externa por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en idiomas distintos de los seis soportados ni sobre el comportamiento con ofertas fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/adhipatya03/naukrishield-tiny
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/adhipatya03/naukrishield-job-offers
- Repositorio GitHub (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Notebook de evaluacion: `eval/kaggle_eval.ipynb` (referenciado en la model card, sin URL)
- Resultados: `results/RESULTS.md` (referenciado en la model card, sin URL)

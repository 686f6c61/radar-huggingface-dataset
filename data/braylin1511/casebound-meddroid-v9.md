# braylin1511/casebound-meddroid-v9

## Resumen

CaseBound es un fine-tune continuado de MedDroid-v9 (a su vez un adaptador LoRA sobre Google MedGemma-4B-it) orientado a razonamiento clinico sobre casos complejos y publicado en formato GGUF cuantizado Q4_K_M (2,49 GB). Lo desarrolla el usuario braylin1511 y se distribuye como un unico archivo offline listo para inferencia local con llama.cpp u Ollama. El modelo responde a los dos prompts de "segunda opinion" de MedDroid: un diferencial ordenado con codigos ICD-10, senales de alarma, preguntas que cambiarian el orden del diferencial y pruebas diagnosticas sugeridas.

Su relevancia radica en que, segun la propia model card, mejora de forma sustancial la utilidad practica frente al modelo base en 522 casos publicados en 2025 nunca vistos en entrenamiento: la tasa de formato totalmente valido pasa del 60,3% al 99,8%, los codigos ICD-10 en la categoria correcta del 12,7% al 86,7% y las respuestas cortadas por limite de tokens del 14,2% al 0%. Se trata de un modelo de investigacion, no apto para atencion al paciente.

La arquitectura subyacente es la de MedGemma-4B-it (familia Gemma) con un adaptador LoRA entrenado con QLoRA; el autor no documenta en la ficha disponible el numero exacto de parametros del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma / MedGemma-4B-it) con adaptador LoRA continuado |
| Parametros totales | No disponible (la model card no documenta el recuento exacto; el modelo base es MedGemma-4B-it) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (configuracion de uso indicada) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado, 2,49 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del adaptador de MedDroid-v9 (`CryptoGod97/meddroid-v9-lora`, r = 8, alpha = 16), continuado a traves de etapas previas cuyas respuestas fueron redactadas por el propio MedDroid-v9 y filtradas por reglas. La etapa CaseBound amplia el rango del adaptador de 16 a 32 (alpha 64) y entrena con QLoRA durante 1.451 pasos de 8 ejemplos, una sola pasada y learning rate 1e-4 sobre una RTX 5090 alquilada.

Como profesor se empleo MedGemma 2 26B en su copia cuantizada `sambit9238/medgemma-2-26B-A4B-it-NVFP4`, que leyo 11.961 casos sin el diagnostico en el prompt; se conservaron los 5.905 en los que el diagnostico publicado aparecia entre sus respuestas (977 de ellos bajo otro nombre en una segunda pasada) y se coloco en primer lugar. Los codigos provienen de la tabla oficial ICD-10-CM 2025 cuando reconoce el nombre (64%) y, en caso contrario, de la categoria del profesor. Cada hallazgo listado se comprobo contra el caso y cada respuesta se valido con el validador oficial. Los datos de entrenamiento incluyen MedCaseReasoning (split de train, casos previos a 2025, licencia MIT), CUPCase (Apache-2.0) y Orphadata (CC BY 4.0). El codigo, las instrucciones al profesor y algunas frases fijas de etapas previas se escribieron con ayuda de un asistente de IA (Claude, Anthropic); ninguna respuesta fue revisada por un clinico.

## Capacidades

- Generacion de texto en ingles con formato conversacional (formato de chat de Gemma, sin prompt de sistema).
- Razonamiento clinico sobre casos complejos: genera un diagnostico diferencial ordenado.
- Asignacion de codigos ICD-10-CM a los diagnosticos propuestos.
- Identificacion de senales de alarma (red flags) y de pruebas diagnosticas sugeridas.
- Generacion de preguntas que cambiarian el orden del diferencial.
- Cumplimiento estricto de formato en las respuestas (99,8% de formato totalmente valido en la evaluacion del autor).
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento extendido, vision ni audio documentados.
- Capacidad multilingue limitada al ingles segun los metadatos de la model card.

## Casos de uso

- Segunda opinion estructurada para clinicos investigadores: el modelo devuelve un diferencial ordenado con codigos ICD-10 y preguntas discriminantes que ayudan a preparar una sesion clinica o una discusion de caso, con la salvedad de que no sustituye el juicio medico.
- Analisis retrospectivo de cohortes de casos publicados: al procesar informes de caso en lote, el diferencial con codigos ICD-10 y la tasa de formato valido (99,8%) facilitan la extraccion automatizada y la comparacion con el diagnostico publicado.
- Docencia y simulacion formativa: uso como generador de hipotesis diferenciales en ejercicios de razonamiento clinico, siempre acompanado de revision humana.
- Investigacion en evaluacion de LLM medicos: util como baseline reproducible en tareas de CaseBound/Second Opinion gracias a su comprobacion contra el arnes oficial.
- Prototipos locales sobre dispositivos modestos: el archivo de 2,49 GB permite inferencia offline en portatiles con GPU consumer mediante llama.cpp u Ollama.
- Herramientas de apoyo a la codificacion ICD-10: el 86,7% de codigos en categoria correcta frente al 12,7% del modelo base sugiere utilidad como apoyo de sugerencia, siempre con verificacion manual.
- Pipelines de cribado de senales de alarma: el modelo produce red flags en todos los casos, por lo que puede servir como disparador de revision, pero nunca como confianza automatica.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 522 informes de caso publicados en 2025 (nunca usados en entrenamiento), con el arnes oficial:

| Metrica | MedDroid-v9 | CaseBound | Diferencia (IC 95%) |
|---|---|---|---|
| Diagnostico confirmado en primer lugar (coincidencia de palabra) | 20,5% | 29,5% | +9,0 (+5,4 a +12,8) |
| En el top tres | 32,0% | 40,0% | +8,0 (+4,6 a +11,7) |
| En el top cinco | 34,7% | 45,8% | +11,1 (+7,5 a +14,9) |
| Formato totalmente valido | 60,3% | 99,8% | +39,5 (+35,2 a +43,7) |
| Respuestas cortadas por limite de tokens | 14,2% | 0,0% | -14,2 (-17,2 a -11,3) |
| Hallazgos listados no presentes en el caso | 12,1% | 0,4% | -11,7 (-15,9 a -8,5) |
| Codigo ICD-10 en la categoria correcta* | 12,7% | 86,7% | +73,9 (+70,8 a +77,0) |
| Codigos ICD-10 inexistentes | 28,7% | 2,3% | -26,4 (-29,0 a -23,8) |

\* Solo diagnosticos cuyo nombre reconoce la tabla oficial ICD-10-CM: 951 de 1.931 en v9 y 1.341 de 2.610 en CaseBound.

Precision y formato provienen del arnes oficial; el resto de filas, de reglas propias del autor. En 20 casos publicos del cuaderno oficial, CaseBound obtuvo top-1/3/5 de 45/55/55 con 100% de formato valido en dos ejecuciones (v9: 35/45/50 con 40% y 35/50/55 con 70%).

## Requisitos de hardware

- El unico archivo publicado es GGUF Q4_K_M de 2,49 GB, por lo que la VRAM de inferencia ronda esa cifra mas el overhead de contexto (hasta 8192 tokens).
- Cabe en GPU consumer modernas (RTX 3060 8 GB o superior, RTX 4090, etc.) y probablemente en GPUs integradas o CPU con llama.cpp.
- Entrenamiento: el autor indica que la etapa CaseBound se ejecuto en una RTX 5090 alquilada y que el cuaderno de Kaggle usa T4 x2 (entrenamiento, no inferencia).
- Despliegue: llama.cpp, Ollama y cualquier runtime GGUF; el repo declara `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CaseBound (braylin1511/casebound-meddroid-v9) | No disponible (base MedGemma-4B-it) | 8192 tokens | HAI-DEF | GGUF Q4_K_M en Hugging Face, 513 descargas |
| MedDroid-v9 (CryptoGod97/meddroid-v9) | No disponible | No disponible | HAI-DEF | Hugging Face (adaptador LoRA) |
| MedGemma-4B-it (Google) | ~4B | No disponible en la informacion | HAI-DEF | Hugging Face |
| MedGemma 2 26B (Google) | 26B (A4B) | No disponible en la informacion | HAI-DEF | Hugging Face |

La informacion disponible no permite comparar benchmarks con MedGemma-4B-it ni con MedGemma 2 26B mas alla del uso de este ultimo como profesor.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no apto para atencion al paciente ni diagnostico real.
- Sesgos y sobreconfianza: el primer diagnostico tiene una confianza media del 54,5% pero acierta en el 29,5% de los casos; las probabilidades no son calibradas.
- Alucinacion: aunque se redujo drasticamente el porcentaje de hallazgos inventados (del 12,1% al 0,4%), muchos argumentos contra diagnosticos son erroneos o irrelevantes, y la mitad de los hallazgos listados no respaldan ningun diagnostico.
- Red flags: el modelo genera al menos una senal de alarma en el 100% de los casos probados, aunque sean genericas y no indiquen cuando el paciente necesita atencion inmediata.
- **Advertencias terapeuticas peligrosas**: el 100% de las respuestas (522 de 522) contienen una linea de "avoid" o "stop", con ejemplos clinicamente inseguros ("Avoid aspirin until Kawasaki is ruled out", "Avoid anticoagulants until confirmed" en un caso con embolia pulmonar como primer diagnostico, "Avoid biopsy if malignancy suspected"). No deben seguirse sin verificacion.
- Los codigos ICD-10 requieren verificacion manual; los costes de pruebas en rupias indias son aproximados y no fueron revisados por un clinico.
- Limitacion idiomatica: probado solo en ingles.
- Casos de diagnostico peligroso: en 62 casos identificados por palabras clave (incluyendo canceres), el diagnostico confirmado aparecio en el top cinco solo en el 45,2% de las ocasiones.
- Licencia HAI-DEF: uso restringido y con terminos adicionales, debe revisarse antes de cualquier uso comercial.
- Sin revision clinica humana de las respuestas ni de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/braylin1511/casebound-meddroid-v9
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base: https://huggingface.co/CryptoGod97/meddroid-v9
- Adaptador base: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo profesor (copia cuantizada): https://huggingface.co/sambit9238/medgemma-2-26B-A4B-it-NVFP4

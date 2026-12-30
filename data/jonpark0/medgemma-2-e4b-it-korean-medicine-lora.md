# jonpark0/medgemma-2-E4B-it-korean-medicine-lora

## Resumen

`jonpark0/medgemma-2-E4B-it-korean-medicine-lora` es un adaptador LoRA para el modelo multimodal `google/medgemma-2-E4B-it` de Google, especializado en medicina tradicional coreana (hanuihak). Lo publica el usuario jonpark0 en Hugging Face y su funcion es adaptar el modelo base, originalmente orientado a imagenes medicas y texto clinico general, a tareas de pregunta-respuesta sobre literatura clasica coreana, traduccion de textos antiguos y definicion de terminologia medica tradicional.

El adaptador se ha entrenado sobre 32.000 registros procedentes de datos publicos del Instituto de Medicina Oriental de Corea (Korea Institute of Oriental Medicine) y de ontologias y glosarios de medicina tradicional coreana. Segun la model card, mejora de forma notable las puntuaciones del modelo base en pruebas de conocimiento especifico: el acierto en preguntas de tipo multiple choice de KMMLU-Pro-2026 en la categoria de medico especialista en medicina coreana pasa del 31,2 % al 47,5 %, y la traduccion de textos antiguos sube de 32,9 a 75,5 puntos de F1 caracter.

Su relevancia es acotada pero clara: demuestra que un adaptador LoRA de bajo coste (el repositorio ocupa 0,3 GB) puede especializar un modelo medico generalista en un dominio muy nicho y con vocabulario tecnico propio. No obstante, es un artefacto de investigacion recien publicado, sin descargas ni validacion externa, y el propio autor advierte de que no debe usarse para decisiones clinicas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `google/medgemma-2-E4B-it`; se entrenan las capas lineales de atencion y MLP del modelo de lenguaje (258 capas adaptadas) |
| Parametros totales | 69.763.072 parametros en los pesos LoRA; el modelo base no se incluye en el repositorio |
| Parametros activos | No aplica (no es un MoE). LoRA: r=32, alpha=32, dropout 0.05 |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso un maximo de 768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Health AI Developer Foundations (`health-ai-developer-foundations`), uso no comercial segun la model card |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un adaptador de bajo rango (LoRA) que se aplica sobre `google/medgemma-2-E4B-it`. Segun la model card, se entrenan unicamente las capas lineales de atencion y MLP del modelo de lenguaje, con 258 capas adaptadas y un total de 69.763.072 pesos LoRA. Los encoders de imagen y audio no tienen capas LoRA, por lo que el adaptador afecta solo a la rama de texto.

El entrenamiento utilizo 32.000 registros en coreano durante 1 epoca, con learning rate 1e-4 con planificador coseno, batch de 16 y longitud maxima de 768 tokens. Los datos provienen de tres fuentes: el servicio de informacion de textos clasicos del Instituto de Medicina Oriental de Corea (16.000 pares de pregunta-respuesta sobre textos antiguos y manuales modernos, 5.440 ejemplos de traduccion y 1.449 resumenes de capitulos), y datos publicos de terminologia y ontologia de medicina tradicional coreana bajo Apache 2.0 (9.111 entradas con definiciones, composicion de formulas, indicaciones y sinonimos de hierbas medicinales). Las preguntas de examen se excluyeron del entrenamiento.

## Capacidades

- Generacion de texto en coreano especializado en terminologia de medicina tradicional coreana.
- Pregunta-respuesta sobre literatura clasica de hanuihak y manuales modernos.
- Traduccion de textos antiguos coreanos a coreano moderno.
- Definicion de terminos, composicion de formulas medicinales, indicaciones terapeuticas y sinonimos de hierbas.
- Resumen de capitulos y pasajes de textos clasicos.
- Hereda las capacidades del modelo base `medgemma-2-E4B-it` en la rama de texto, aunque el adaptador no fue entrenado para vision ni audio (no hay capas LoRA en esos encoders).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Apoyo a la investigacion academica en historia de la medicina coreana: consultar pasajes de textos clasicos con preguntas en lenguaje natural y obtener respuestas con vocabulario tecnico adecuado, gracias al entrenamiento especifico sobre preguntas y respuestas de literatura clasica.
- Traduccion asistida de textos medicos antiguos: el adaptador eleva el F1 caracter de 32,9 a 75,5 en el conjunto de evaluacion de traduccion, por lo que es adecuado como primera pasada de traduccion que luego revisa un especialista.
- Normalizacion de terminologia medica: mapear sinonimos de hierbas medicinales y nombres alternativos a terminos canonicos usando los datos de ontologia incluidos en el entrenamiento.
- Construccion de bases de conocimiento y grafos de conocimiento: extraer definiciones, composicion de formulas e indicaciones de fuentes clasicas para poblar bases estructuradas.
- Educacion y formacion: generar preguntas y explicaciones sobre conceptos de medicina tradicional coreana para materiales docentes, siempre con supervision humana.
- Evaluacion comparativa de adaptadores: servir como referencia metodologica para proyectos que quieran especializar modelos medicos abiertos con LoRA de bajo coste en dominios linguisticos o tematicos muy especificos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La evaluacion combina el porcentaje de acierto en preguntas de tipo multiple choice de KMMLU-Pro-2026 y el F1 a nivel de caracter en un conjunto de 600 preguntas no usadas en entrenamiento (12 de ellas tenian una respuesta identica en el conjunto de entrenamiento: 7 de pregunta-respuesta y 5 de definicion de terminos).

| Prueba | Antes del entrenamiento | Despues del entrenamiento | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: medico especialista en medicina coreana + farmaceutico especialista en medicina coreana | 38,1 % | 53,0 % | +14,9 |
| KMMLU-Pro-2026: medico especialista en medicina coreana | 31,2 % | 47,5 % | +16,3 |
| KMMLU-Pro-2026: farmaceutico especialista en medicina coreana | 46,1 % | 59,3 % | +13,3 |
| KMMLU-Pro-2026: medico | 18,0 % | 57,9 % | +39,8 |
| KMMLU-Pro-2026: farmaceutico | 41,6 % | 60,9 % | +19,2 |
| F1 caracter: pregunta-respuesta sobre literatura de hanuihak | 17,7 | 37,8 | +20,2 |
| F1 caracter: traduccion de textos antiguos | 32,9 | 75,5 | +42,6 |
| F1 caracter: definicion de terminos | 12,5 | 24,1 | +11,6 |
| F1 caracter: composicion de formulas | 15,5 | 42,5 | +27,0 |
| F1 caracter: indicaciones terapeuticas | 14,9 | 21,6 | +6,7 |
| F1 caracter: sinonimos de hierbas medicinales | 21,1 | 54,1 | +33,0 |

No se han publicado comparaciones con otros modelos ni resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base `google/medgemma-2-E4B-it` completo, que no se incluye.
- VRAM estimada: no disponible en la informacion proporcionada, ya que depende del modelo base y de la cuantizacion elegida para el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Despliegue: el adaptador usa la libreria `peft`, por lo que se carga sobre el modelo base con PEFT y frameworks compatibles con transformers. No se documentan opciones especificas como vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables especializados en medicina tradicional coreana en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el modelo base `google/medgemma-2-E4B-it` sin adaptador, para el que se han publicado las cifras de "antes del entrenamiento" en la tabla de benchmarks anterior.

| Modelo | Parametros LoRA | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jonpark0/medgemma-2-E4B-it-korean-medicine-lora` | 69.763.072 | No disponible | Health AI Developer Foundations (no comercial segun la model card) | Hugging Face, 0 descargas |
| `google/medgemma-2-E4B-it` (base) | No aplica | No disponible | Health AI Developer Foundations | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no debe usarse para diagnostico, prescripcion ni decisiones medicas reales, y que puede presentar informacion incorrecta como si fuera cierta.
- Licencia `health-ai-developer-foundations` con uso restringido a investigacion no comercial segun la model card; comprobar los terminos enlazados antes de cualquier uso en produccion.
- Entrenado unicamente en coreano: no hay soporte multilingue documentado.
- La evaluacion se realizo sobre un conjunto de 600 preguntas, de las cuales 12 tenian respuesta identica en el entrenamiento, lo que puede inflar ligeramente las metricas.
- El adaptador no entrena los encoders de imagen ni de audio del modelo base, por lo que no se espera mejora en tareas multimodales.
- Repositorio recien publicado (0 descargas, 0 likes) sin validacion independiente fuera del autor.
- Riesgo de alucinacion en terminos, formulas e indicaciones: los F1 caracter de definicion de terminos (24,1) e indicaciones terapeuticas (21,6) siguen siendo bajos en terminos absolutos.
- No se documentan limites de contexto del modelo base en la informacion disponible; el entrenamiento uso un maximo de 768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/medgemma-2-E4B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms

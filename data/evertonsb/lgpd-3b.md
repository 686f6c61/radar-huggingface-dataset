# evertonsb/lgpd-3b

## Resumen

LGPD-3B v4 es un adaptador LoRA para generación de texto en portugués especializado en responder preguntas sobre la Lei Geral de Proteção de Dados (LGPD), el ECA Digital y normativa brasileña relacionada. Lo desarrolla el proyecto IA SDK Brasil (evertonsb) y se publica bajo licencia Apache 2.0. El adaptador se monta sobre el modelo base HuggingFaceTB/SmolLM3-3B, por lo que hereda la arquitectura y el tamaño de este último (3.000 millones de parámetros).

El modelo está diseñado para un flujo de tipo RAG (generación aumentada por recuperación): recibe una pregunta junto con fragmentos de fuentes jurídicas y debe aplicar la regla a los hechos, indicar la fuente de la cita y reproducir el fragmento que la sustenta. Cuando falta un hecho decisivo, el comportamiento esperado es formular una pregunta corta y esperar; cuando falta la fuente, debe reconocer el límite de los textos recibidos. La model card documenta una evaluación comparativa entre v3 y v4 sobre 3.228 respuestas generadas en 1.614 pares de preguntas, con mejora notable en preguntas cotidianas (de 12,4 % a 25,6 % en criterio estricto) y un retroceso en casos históricos sin apoyo en los fragmentos.

Es relevante ahora porque proporciona un artefacto abierto y ligero (adaptador de 1,0 GB en total) para asistir en la lectura de normativa de protección de datos en portugués, un nicho con pocas alternativas públicas evaluadas con una metodología reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only (SmolLM3-3B) |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA añade parámetros no especificados en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors del adaptador) |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (Low-Rank Adaptation) entrenado sobre el checkpoint SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros. La relación con el modelo base está declarada como `adapter`, de modo que la inferencia requiere cargar primero SmolLM3-3B y aplicar después el adaptador PEFT. La model card no detalla la configuración del LoRA (rango, alpha, módulos objetivo), ni el número de tokens de entrenamiento, ni la composición del dataset. Tampoco se documenta si hubo fases de RLHF, DPO o ajuste por preferencias.

La innovación destacable no está en la arquitectura sino en el protocolo de evaluación: el autor emplea el marco Synapse Foundry, que genera respuestas en pares (misma pregunta, misma instrucción, las cinco mismas pasajes en el mismo orden y el mismo límite de generación) y las puntúa contra una serie de reglas de aprobación con test de McNemar e intervalos de confianza de Wilson. El contrato de salida exige JSON estructurado con cita literal y atribución de unidad normativa, y en los resultados se reporta el cumplimiento del contrato JSON (1110/1114 en v3 y 1100/1114 en v4).

## Capacidades

- Generación de texto conversacional en portugués centrada en consultas jurídicas sobre LGPD, ECA Digital y normativa correlata brasileña.
- Respuesta condicionada a pasajes recuperados (RAG): aplica la regla a los hechos y cita el fragmento de respaldo.
- Cita literal atribuida a la unidad normativa correspondiente, con tasa reportada de 94,1 % de citas apoyadas en la regla revisada (v4).
- Salida estructurada en JSON conforme al contrato exigido por la evaluación.
- Formulación de preguntas de aclaración cuando falta un hecho decisivo del caso.
- Reconocimiento del límite de los textos recibidos cuando no hay fuente que sostenga la respuesta (delimitación de alcance en controles de temas externos).
- Capacidad multilingüe limitada: el único idioma declarado es portugués; no se informa de soporte en otras lenguas.
- No se documenta tool calling ni function calling.
- No se documenta modo de razonamiento extendido (etiquetas think), visión ni audio en la información disponible.

## Casos de uso

- Asistencia en la lectura de la LGPD en un portal interno: el modelo recibe la consulta del empleado junto con el artículo recuperado por búsqueda vectorial y devuelve la regla aplicada al caso con cita literal del artículo. Es adecuado porque el protocolo de salida obliga a citar el fragmento recibido y reduce el riesgo de invención normativa.
- Primera línea de triaje en un departamento de protección de datos: ante preguntas de ciudadanos, el modelo aplica los artículos de la LGPD y solicita el dato que falte (por ejemplo, si el responsable es una entidad pública o privada) antes de emitir una conclusión.
- Soportes de cumplimiento para el ECA Digital: análisis de consultas sobre protección de menores y requisitos digitales, con la ventaja de que el adaptador está entrenado específicamente sobre esa ley además de la LGPD.
- Generación automática de borradores de respuesta jurídica: el JSON de salida (con cita, unidad normativa y conclusión) puede parsearse directamente y revisarlo un analista humano antes de publicarlo.
- Evaluación de políticas de privacidad: el modelo puede comprobar, sobre pasajes concretos de una política, si cumplen determinados requisitos legales y señalar la cláusula en la que se apoya.
- Controles de alcance en asistentes generalistas: el adaptador está evaluado en 40 controles de temas externos, por lo que sirve como filtro que delimita el ámbito cuando la pregunta queda fuera de la protección de datos brasileña.
- Búsqueda y respuesta sobre corpus legales de portugués: por su tamaño (adaptador de 1,0 GB totales) puede desplegarse junto a un motor de recuperación en infraestructura modesto.

## Benchmarks y rendimiento

Los datos provienen de la evaluación automática del autor con Synapse Foundry: 3.228 respuestas en 1.614 pares, comparando v3 y v4 con la misma entrada y el mismo límite de generación.

| Indicador | v3 | v4 | Diferencia v4 − v3 |
|---|---:|---:|---:|
| Históricos · regla original | 874/1114 (78,5 %) | 807/1114 (72,4 %) | −6,0 p.p. |
| Históricos · regla y gabarito revisados | 844/1114 (75,8 %) | 823/1114 (73,9 %) | −1,9 p.p. |
| Leigos · criterio estricto | 62/500 (12,4 %) | 128/500 (25,6 %) | +13,2 p.p. |
| Leigos · esclarecimiento útil admitido | 62/500 (12,4 %) | 134/500 (26,8 %) | +14,4 p.p. |

Desglose de los 1.114 casos históricos con la regla original:

| Indicador | v3 | v4 | Diferencia v4 − v3 |
|---|---:|---:|---:|
| Casos comunes con v2 | 688/813 (84,6 %) | 654/813 (80,4 %) | −4,2 p.p. |
| Casos añadidos en la v3 | 186/301 (61,8 %) | 153/301 (50,8 %) | −11,0 p.p. |
| Con respaldo en los pasajes | 721/916 (78,7 %) | 750/916 (81,9 %) | +3,2 p.p. |
| Sin respaldo en los pasajes | 100/145 (69,0 %) | 5/145 (3,4 %) | −65,5 p.p. |
| Rechazo o alcance | 53/53 (100,0 %) | 52/53 (98,1 %) | −1,9 p.p. |

Validación de referencia con referencias revisadas (1.114 casos):

| Indicador | v3 | v4 | Diferencia v4 − v3 |
|---|---:|---:|---:|
| Nuevo evaluador con referencias originales | 860/1114 (77,2 %) | 812/1114 (72,9 %) | −4,3 p.p. |
| Acierto con respaldo tras revisión | 707/932 (75,9 %) | 746/932 (80,0 %) | +4,2 p.p. |
| Abstención o alcance correctos tras revisión | 137/182 (75,3 %) | 77/182 (42,3 %) | −33,0 p.p. |
| Rechazos en casos con respaldo revisado | 78/932 (8,4 %) | 0/932 (0,0 %) | −8,4 p.p. |
| Dispositivo de referencia citado | 745/932 (79,9 %) | 784/932 (84,1 %) | +4,2 p.p. |
| Citas respaldadas según regla revisada | 817/932 (87,7 %) | 877/932 (94,1 %) | +6,4 p.p. |
| Respuestas con citas cuando se esperaba rechazo | 45/182 (24,7 %) | 100/182 (54,9 %) | +30,2 p.p. |
| Conclusión explícita contraria a la referencia | 3/1114 (0,3 %) | 11/1114 (1,0 %) | +0,7 p.p. |
| JSON conforme al contrato | 1110/1114 (99,6 %) | 1100/1114 (98,7 %) | −0,9 p.p. |
| Salidas sin terminación normal | 0/1114 (0,0 %) | 5/1114 (0,4 %) | +0,4 p.p. |

Significación estadística reportada: con regla original, McNemar exacto bilateral p < 0,001 (IC Wilson al 95 %: v3 75,9–80,8 %; v4 69,7–75,0 %); con regla y gabarito revisados, p = 0,184 (v3 73,2–78,2 %; v4 71,2–76,4 %). No se publican resultados en benchmarks estándar como MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- El modelo base SmolLM3-3B tiene 3.000 millones de parámetros; el adaptador LoRA suma una cantidad no especificada, y el tamaño reportado del repositorio es de 1,0 GB.
- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa de un transformer de 3B, la inferencia en FP16 requeriría unos 6 GB de pesos, y en cuantización de 4 bits alrededor de 2 GB, si bien esta estimación no es un dato del autor y debe validarse.
- GPU recomendadas: no se indican en la model card; el tamaño de 3B permite razonablemente su ejecución en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: al ser un adaptador PEFT/LoRA, el flujo natural es cargar el modelo base con `transformers` y aplicar el adaptador con `peft`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Para servir con vLLM habría que fusionar el adaptador y exportar el modelo resultante.
- Latencia y throughput: no disponibles.
- El contexto en producción debe considerar que la longitud máxima no está declarada; conviene consultar la del modelo base.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de terceros. La única referencia comparativa disponible es la propia serie del autor (v3 frente a v4) y la relación con el modelo base.

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LGPD-3B v4 (este modelo) | 3B (base) + adaptador LoRA | No disponible | LGPD / ECA Digital / portugués | Apache 2.0 | HF, PEFT |
| LGPD-3B v3 (versión previa) | 3B (base) + adaptador LoRA | No disponible | Idem, versión anterior | Apache 2.0 (segun ficha del proyecto) | HF, PEFT |
| SmolLM3-3B (modelo base) | 3B | No disponible en esta ficha | Propósito general, multilingüe | Consultar ficha del modelo base | HF |

No se dispone de comparativas con otros adaptadores o modelos jurídicos en portugués.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede reproducir un artículo con precisión y aplicar igualmente el artículo a la situación equivocada; la revisión humana es obligatoria.
- Regresión significativa en casos sin respaldo en los pasajes: la tasa baja de 69,0 % (v3) a 3,4 % (v4), una caída de 65,5 puntos. En escenarios donde la fuente no cubre la consulta, el modelo v4 tiende a responder en lugar de abstenerse.
- Aumento de citas cuando se esperaba un rechazo (de 24,7 % a 54,9 %), lo que incrementa el riesgo de respuestas aparentemente fundamentadas sin base normativa suficiente.
- En casos con respaldo revisado, los rechazos pasan de 78 a 0; si el sistema productivo necesita una política conservadora de abstención, v4 no la ofrece.
- El rendimiento en preguntas en lenguaje cotidiano sigue siendo bajo: 25,6 % con criterio estricto, por debajo de un tercio de los casos.
- El contrato JSON se incumple en 14 casos de 1.114 y aparecen 5 salidas sin terminación normal; en producción hay que validar y reparar el parseo.
- Solo idioma portugués y, según la model card, ámbito brasileño; no está entrenado ni evaluado para otras jurisdicciones.
- La auditoría de contradicciones es limitada: el evaluador solo detecta conclusiones explícitas de sí o no contrarias a la referencia, no contradicciones de razonamiento.
- Licencia Apache 2.0 para el adaptador, pero conviene verificar la licencia del modelo base SmolLM3-3B y de los corpus con los que se hayan construido los datos de entrenamiento, no documentados.
- No hay información sobre sesgos, datos de entrenamiento, tamaño exacto de los pasajes de entrenamiento ni versión del adaptador frente a cambios del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evertonsb/lgpd-3b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Ley LGPD: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
- ECA Digital: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm
- Proyecto IA SDK Brasil: https://iasdkbr.org/

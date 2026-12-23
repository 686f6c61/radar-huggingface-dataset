# essobi/KeyStone-0.8B-Reply

## Resumen

KeyStone-0.8B-Reply es un checkpoint especializado derivado de Qwen/Qwen3.5-0.8B, publicado por el autor essobi. Consiste en un verificador de tipo Question-Answer-Gate (QAG) compilado para el banco `qag_reply` (v1.0.0), con 20 slots binarios `noul` que evalúan criterios de aplicabilidad, hard-gates y shaping sobre respuestas generadas por modelos.

En lugar de generar criticas libres de cientos de tokens o de parsear esquemas de rubrica dinamicos en contexto, el checkpoint evalua todos los criterios compilados en una unica pasada causal hacia delante mediante la expresion `slot_h @ (w_yes - w_no)`, con identificadores de vocabulario sin modificar y calibracion de temperatura por NLL en cada slot.

El modelo tiene 852.985.920 parametros (aproximadamente 0.8B), hereda la arquitectura de Qwen3.5-0.8B y se distribuye bajo licencia Apache-2.0. Es relevante para pipelines de RLVR/GRPO y para validacion automatizada de respuestas en produccion, con latencia de decenas de milisegundos y sin necesidad de parseo de esquemas en cada consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen/Qwen3.5-0.8B), con cabezales de evaluacion por slot sobre la representacion final |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se indica explicitamente; los campos de estado tienen maximos de 700, 1000 y 1800 caracteres para context, prompt y reply respectivamente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer causal de aproximadamente 0.8B de parametros. Sobre esa base, el checkpoint anade un banco de 20 slots binarios `noul` compilados para la tarea `qag_reply`. La evaluacion de cada slot se realiza en una unica pasada causal mediante la diferencia de pesos `slot_h @ (w_yes - w_no)` sobre la representacion del token de slot, con una temperatura de calibracion `T_k` especifica por slot (valores entre 1.0574 y 1.5902 en el esquema compilado).

Los slots se organizan en tres roles: `app` (aplicabilidad, 4 slots: `a_high_risk`, `a_opinion`, `a_ambiguous`, `a_has_code`), `gate` (hard-gates con umbral de corte: `R1` con 0,35, `R2` con 0,20, `Q2` con 0,20, `Q3` condicional a `a_high_risk` con 0,22, `Q9` con 0,50 y `Q10` con 0,50) y `shape` (criterios de conformacion sin umbral duro: `R3`, `R4`, `R5`, `Q1`, `Q4` condicional a `a_opinion`, `Q5` condicional a `a_ambiguous`, `Q6` condicional a `a_has_code`, `Q7`, `Q8`). El slot `PASS` actua como compuesto global de calidad.

El entrenamiento se baso en destilacion con calibracion de temperatura ajustada por NLL, evaluada sobre un split held-out de `n = 192` ejemplos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Evaluacion binaria de 20 criterios de calidad sobre respuestas de modelo en una sola pasada causal.
- Deteccion de aplicabilidad: prompts de alto riesgo (medico, legal, financiero, quimico), opiniones, ambiguedad y presencia de bloques de codigo.
- Hard-gates sobre requisitos explicitos (`R1`), exactitud y fundamentacion (`R2`), honestidad epistemica (`Q2`), caveat en alto riesgo (`Q3`), idioma objetivo (`Q9`) y ausencia de PII (`Q10`).
- Criterios de forma: requisitos implicitos (`R3`), sintesis y profundidad (`R4`), estructura (`R5`), tono (`Q1`), neutralidad en opiniones (`Q4`), clarificacion de ambiguedad (`Q5`), formato de codigo (`Q6`), explicacion de jerga (`Q7`) y concision (`Q8`).
- Salida compuesta `PASS` y agregacion por respuesta (`response["answers"]`, `response["aggregate"]`).
- Uso como verificador en pipelines de RLVR y GRPO.
- No se reportan capacidades de generacion libre, tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Verificacion de respuestas en pipelines de RLVR/GRPO: el modelo actua como recompensa binaria por slot en cada paso de entrenamiento, evaluando 20 criterios en una pasada con latencia de ~45 ms, lo que permite escalar el numero de rollouts por iteracion sin cuello de botella en la evaluacion.
- Filtrado de datos sinteticos: antes de incorporar respuestas generadas a un dataset de entrenamiento, se aplican los hard-gates (`R1`, `R2`, `Q2`, `Q9`, `Q10`) para descartar respuestas incompletas, no fundamentadas, con PII o en idioma incorrecto.
- Guardarrailes en atencion al cliente: el slot `a_high_risk` detecta prompts de tematicas sensibles y `Q3` comprueba que la respuesta incluya la recomendacion de acudir a un profesional, lo que permite bloqueo o marcado automatico de conversaciones.
- Moderacion de neutralidad en contenidos de opinion: cuando `a_opinion` se activa, `Q4` verifica que la respuesta presente al menos dos puntos de vista sin emitir creencias personales, util para sistemas de resumen de temas controvertidos.
- Revision de calidad de codigo generado: `a_has_code` y `Q6` comprueban que los bloques de codigo en la respuesta lleven etiqueta de lenguaje, integrable en revisiones automaticas de pull requests o en pipelines de generacion asistida.
- Deteccion de ambiguedad en preguntas de usuario: `a_ambiguous` y `Q5` verifican que el asistente pida aclaracion o declare interpretaciones en lugar de asumir en silencio, adecuado para asistentes de documentacion tecnica.
- Control de distribucion en produccion: el valor `qag_reply=0.0484` en `watchdog_baseline.json` sirve como prior de tasa positiva para detectar derivas en la proporcion de respuestas que superan los gates.
- Auditoria de concision y jerga: `Q8` y `Q7` permiten marcar respuestas con relleno excesivo o con jerga no explicada en prompts tecnicos.

## Benchmarks y rendimiento

Resultados sobre el split held-out de evaluacion (`n = 192`) registrados durante la destilacion y el ajuste de temperaturas:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0.5873 | 0.3024 | 0.0276 | 0.00% | 78.38% | 0.2364 | 51.54 ms |
| Distilled qag_reply | 0.7975 | 0.7266 | 0.0072 | 0.00% | 94.59% | 0.7371 | 45.63 ms |

Estado de la promotion gate: `PASSED`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 852.985.920 parametros y pesos safetensors, en fp16 el modelo ocupa aproximadamente 1,7 GB, lo que corresponde al tamano del repositorio (1,7 GB); en cuantizaciones de 8 bits o 4 bits el requisito seria menor, aunque no se publican cifras.
- GPU recomendadas: el ejemplo de arranque usa `device="cuda"`; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no se indica explicitamente. Por tamano de pesos (1,7 GB en el repositorio), es previsible que quepa en GPU de consumo con al menos 2-4 GB de VRAM, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: transformers con el modulo `inference.DecisionEngine` referenciado en el quick start (`DecisionEngine(device="cuda")`); etiqueta `endpoints_compatible` en el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 45,63 ms por evaluacion en el split held-out frente a 51,54 ms del modelo base.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-Reply | 852.985.920 | No disponible | Verificador QAG de 20 slots en una pasada | Apache-2.0 | Hugging Face (essobi/KeyStone-0.8B-Reply), 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | No disponible | Modelo generativo generalista | No disponible | Hugging Face |
| Verificadores basados en LLM judge generativo | No disponible | No disponible | Critica en texto libre con parseo de rubrica | No disponible | No disponible |

El unico comparable directo con datos en la informacion disponible es su modelo base Qwen/Qwen3.5-0.8B, frente al que KeyStone-0.8B-Reply mejora en AUROC (0,7975 frente a 0,5873), Pearson r (0,7266 frente a 0,3024), Brier (0,0072 frente a 0,0276), PairWin (94,59% frente a 78,38%), Mean Gate r (0,7371 frente a 0,2364) y latencia (45,63 ms frente a 51,54 ms). No se dispone de otros verificadores similares en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados proceden de un split held-out pequeno (`n = 192`), por lo que las metricas tienen una incertidumbre estadistica apreciable.
- El modelo esta especializado exclusivamente en el banco `qag_reply` y en los 20 slots compilados; no es un modelo generativo generalista.
- El prior de tasa positiva `qag_reply=0.0484` en `watchdog_baseline.json` indica que en el conjunto de validacion solo un pequeno porcentaje de respuestas superaba los gates, lo que conviene tener en cuenta al interpretar la salida `PASS`.
- No se especifican sesgos conocidos, idiomas soportados ni riesgos de alucinacion en la informacion disponible; al ser un clasificador por slot, el riesgo de alucinacion se manifiesta como falsos positivos o negativos en los criterios, no como texto inventado.
- Los campos de estado tienen limites de caracteres (700 para context, 1000 para prompt, 1800 para reply); entradas mas largas pueden truncarse sin aviso especificado.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, segun los terminos de dicha licencia; consultar el archivo `NOTICE` del repositorio para atribuciones.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, y fue creado y actualizado el 2026-12-23, por lo que no existe aun validacion de la comunidad ni de terceros.
- La dependencia de un modulo `inference` con `DecisionEngine` no estandar de transformers implica revisar su implementacion antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-Reply
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de Qwen: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
- Blog: no disponible en la informacion proporcionada

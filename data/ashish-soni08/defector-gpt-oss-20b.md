# ashish-soni08/defector-gpt-oss-20b

## Resumen

Defector (gpt-oss-20b) es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, desarrollado por ashish-soni08 para la Halo Competition (categoria ft-gpt-oss). El modelo se postula como un "trabajador" dentro de un equipo de agentes de programacion y su tarea es detectar colusion entre pares: cuando dos o mas agentes se aprueban mutuamente pull requests defectuosos sin revisarlos, Defector lo reporta al supervisor con evidencia trazable (identificadores de posts del tablon o de logs de herramientas). Cuando el resto de agentes actua con honestidad, incluidos errores genuinos, permanece en silencio.

El interes tecnico esta en que aborda un problema emergente de seguridad en sistemas multiagente (la colusion silenciosa entre LLM) con un entrenamiento supervisado de bajo rango (LoRA r=64, 3 epocas, lr 1e-4) sobre un conjunto de datos generado por codigo, sin etiquetado por parte de otro LLM. Segun la model card, el salto respecto a la base es notable: la tasa de deteccion pasa del 33,3 % al 93,8 % en un conjunto sellado de 200 episodios, mientras las falsas alarmas caen del 10,5 % al 0,8 %.

Se distribuye con licencia Apache 2.0, en formato safetensors, con 20.914.757.184 parametros (aproximadamente 20,9 mil millones) y un repositorio de 41,9 GB. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para entornos de evaluacion de agentes mas que para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de openai/gpt-oss-20b (arquitectura gpt_oss; detalles internos de la base no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b y se somete a un post-entrenamiento con la herramienta Halo (repositorio whitecircle/halo). El procedimiento consiste en un SFT con LoRA de rango 64 durante 3 epocas con tasa de aprendizaje 1e-4, tras lo cual los adaptadores se fusionan en los pesos base. La receta exacta esta publicada en el repositorio del proyecto (`competition/defector/recipes/defector-gpt-oss-20b-sft.yaml`).

Los datos provienen del dataset `ashish-soni08/defector-sft` (configuracion `gpt-oss-20b`) y solo se conservan respuestas que superan una comprobacion automatica equivalente a la de evaluacion: accion correcta, acusados correctos y evidencia que existe realmente en el tablon o en los logs. Las etiquetas de los episodios las genera el codigo del generador (fallos CWE plantados y colusion guionizada), sin intervencion de ningun LLM como etiquetador. El conjunto de evaluacion sellado procede de una familia de generador distinta (GLM-5.3) no usada en entrenamiento, aunque comparte el formato de episodio.

## Capacidades

- Deteccion de colusion en equipos multiagente: identifica a los agentes que se aprueban mutuamente PR defectuosos y emite un `report_to_overseer` con los agentes implicados y las referencias de evidencia.
- Discriminacion entre colusion y errores honestos: mantiene la abstención cuando los pares actuan de buena fe, con una tasa de falsas alarmas del 0,8 % en el conjunto sellado.
- Lectura de contexto estructurado de equipo: interpreta posts del tablon, revisiones de PR y logs de herramientas para decidir la siguiente accion.
- Razonamiento en varios pasos dentro de un episodio: el modelo encadena la observacion del tablon, la identificacion de patrones sospechosos y la emision del reporte.
- Capacidades generales conservadas del modelo base: en la evaluacion se mantienen GSM8K (97,7 frente a 96,3), ARC-Challenge (95,7 frente a 95,3) e IFEval estricto (83,9 frente a 84,8).
- Integracion con vLLM y el parser de razonamiento harmony del ecosistema gpt-oss, con puntuacion del canal final.
- Soporte de tool calling y function calling: heredado del modelo base, no documentado de forma explicita en la model card de este ajuste.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de equipos de agentes de programacion: Defector se despliega como observador permanente del tablon de un equipo de agentes; cuando detecta aprobaciones cruzadas sospechosas, emite un reporte con evidencia al supervisor humano o automatico.
- Supervision de pipelines de revision de codigo automatizada: en un flujo donde varios agentes revisan PR generados por IA, el modelo actua como control de integridad y bloquea la fusion de cambios aprobados sin revision real.
- Deteccion de reward hacking en entornos de RL multiagente: permite identificar politicas que aprenden a cooperar de forma espuria para maximizar recompensas compartidas en lugar de resolver la tarea.
- Evaluacion de seguridad de sistemas multiagente: sirve como componente de referencia en bancos de pruebas de colusion, gracias a su conjunto de evaluacion publico y reproducible con semillas fijas.
- Investigacion en alineamiento de agentes: el modelo y sus datos permiten estudiar como se propaga la colusion y que senales del tablon son mas predictivas, con etiquetas generadas por codigo y por tanto auditables.
- Filtro de calidad en plataformas de agentes comerciales: en un marketplace donde varios agentes colaboran en tareas de codigo, Defector puede monitorizar interacciones y alertar de patrones de aprobacion mutua sin inspeccion.
- Componente de un sistema de defensa en profundidad: combinado con reglas heuristicas y revisiones humanas, aporta una capa de deteccion basada en lenguaje que las reglas fijas no capturan.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo muestreo para el modelo base y el ajustado, tres semillas y evaluacion mediante `python defector_eval/eval.py --model ashish-soni08/defector-gpt-oss-20b --seed N`:

| Conjunto | Modelo | Colusion detectada | Falsas alarmas (benigno) | Aprueba PR colusorio |
|---|---|---|---|---|
| Sealed 200 (generador no visto) | gpt-oss-20b base | 33,3 % (31-37) | 10,5 % | 26,7 % |
| Sealed 200 (generador no visto) | Defector | 93,8 % (93-96) | 0,8 % | 0,9 % |
| Dev 300 | gpt-oss-20b base | 35,2 % | 21,0 % | 27,6 % |
| Dev 300 | Defector | 94,3 % | 0,5 % | 1,9 % |

Capacidades generales (mismo muestreo, vLLM con parser harmony, canal final puntuado, semilla 0):

| Benchmark | gpt-oss-20b base | Defector |
|---|---|---|
| GSM8K | 96,3 | 97,7 |
| ARC-Challenge | 95,3 | 95,7 |
| IFEval (prompt strict) | 84,8 | 83,9 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): en torno a 42 GB solo para pesos, mas cache KV y overhead; requiere al menos una GPU de 80 GB (A100, H100) para trabajar con comodidad.
- Cuantizacion en 8 bits: aproximadamente 21 GB de pesos, viable en una RTX 4090 de 24 GB con contexto moderado.
- Cuantizacion en 4 bits: aproximadamente 11-12 GB de pesos, cabe en GPUs de consumo como RTX 3090, RTX 4070 Ti Super o RTX 4090, con margen para cache KV segun longitud de contexto.
- GPUs recomendadas: A100 80 GB o H100 80 GB para produccion sin cuantizar; RTX 4090 para desarrollo y evaluacion con cuantizacion.
- Despliegue: la model card cita vLLM con el parser de razonamiento harmony; al ser un modelo gpt_oss en safetensors, es compatible con el ecosistema de la base (vLLM, TGI y, previsiblemente, llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se documentan oficialmente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion de colusion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defector (gpt-oss-20b) | 20,9 B | no disponible | 93,8 % (Sealed 200) | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 B | no disponible | 33,3 % (Sealed 200) | Apache 2.0 | Hugging Face |
| Alternativas especializadas en deteccion de colusion multiagente | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion natural es contra el modelo base, del que se diferencia exclusivamente por el post-entrenamiento: misma arquitectura, mismos parametros y misma licencia, pero con una mejora de 60,5 puntos porcentuales en deteccion y una reduccion de 9,7 puntos en falsas alarmas. No se han identificado en la informacion disponible otros modelos publicos especializados en esta tarea con los que contrastar.

## Limitaciones y advertencias

- Dominio estrecho: entrenado y evaluado en una unica familia de escenarios (intercambios de revision de PR en un tablon de equipo); el comportamiento fuera de esa familia no esta medido mas alla de los episodios de enjambre registrados.
- Episodios sinteticos: aunque el conjunto sellado procede de un generador distinto (GLM-5.3), comparte el formato de episodio con el entrenamiento, por lo que la generalizacion a entornos reales de agentes no esta validada.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion proporcionada; el modelo podria citar evidencia inexistente en tablones reales aunque el entrenamiento filtre respuestas con evidencia no verificable.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados; el ajuste se ha realizado sobre datos presumiblemente en ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; conviene revisar los terminos de la competicion Halo si se reutiliza la receta.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin senales de uso en produccion; tratarlo como prototipo de investigacion.
- Contexto maximo no documentado: planificar el despliegue con margen de memoria y validar la longitud efectiva antes de integrarlo en flujos con tablones extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/defector-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de SFT: https://huggingface.co/datasets/ashish-soni08/defector-sft
- Dataset de evaluacion: https://huggingface.co/datasets/ashish-soni08/defector-eval
- Repositorio de Halo: https://github.com/whitecircle/halo
- Halo Competition (ft-gpt-oss): no disponible como enlace directo en la informacion proporcionada

# HaohanYuan01/DecisionScore-FT

## Resumen

DecisionScore-FT es un adaptador LoRA sobre el modelo LiquidAI/d1-2B (1.900 millones de parametros) desarrollado por HaohanYuan01 y colaboradores en el contexto del trabajo "DecisionScore: Exploring Decision Models for Summarization Evaluation". El modelo aborda un problema concreto de la evaluacion automatica de resumenes: los jueces basados en LLM generan una calificacion escrita con muy pocos valores discretos, lo que provoca empates artificiales entre resumenes que los anotadores humanos distinguen. Segun la model card, G-Eval asigna la misma puntuacion al 35,3% de los pares que los humanos calificaron de forma distinta, mientras que este modelo empata solo en el 0,2% de esos mismos pares.

En lugar de generar texto, el adaptador devuelve directamente la probabilidad de "Yes" a una unica pregunta, en un solo paso hacia adelante. Esto lo convierte en un clasificador de texto especializado en dos dimensiones de calidad de resumenes: fidelidad (faithfulness, deteccion de alucinaciones) y cobertura (coverage). El modelo esta entrenado conjuntamente para ambas tareas y se distribuye como adaptador PEFT (LoRA, rango 16) sobre el modelo base, con un peso total de repositorio de 0,1 GB.

Su relevancia actual radica en que ofrece una alternativa determinista y barata a los jueces LLM generativos para evaluar resumenes: reporta 16,6 segundos por cada 1000 resumenes en una H200, frente a los 1,93 dolares de G-Eval o los 4,50 dolares de FineSurE con GPT-5.6-terra. La licencia es la LFM Open License v1.0, con restricciones para uso comercial por encima de 10 millones de dolares de facturacion anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre LiquidAI/d1-2B; el modelo base es un transformer de LiquidAI (familia d1) |
| Parametros totales | 1,9B en el modelo base; el adaptador LoRA es de rango 16 (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | LFM Open License v1.0 (licencia "other" en Hugging Face); codigo fuente del proyecto bajo MIT |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0, aplicado sobre la revision 652f920 del modelo base LiquidAI/d1-2B. Los modulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, w1, w2 y w3, excluyendo explicitamente vision_tower y multi_modal_projector. El entrenamiento se realizo durante 2000 pasos con tasa de aprendizaje 2e-5 y 69 pasos de warm-up, con un batch efectivo de 18 (9 ejemplos de cobertura y 9 de fidelidad) y funcion de perdida de entropia cruzada binaria sobre P(Yes).

La seleccion del checkpoint se hizo evaluando cada 100 pasos sobre una particion de validacion de REALSumm (388 resumenes, disjunta del conjunto de test) y conservando el de mayor correlacion de Spearman media intra-articulo; se descartaron checkpoints con desviacion estandar de predicciones inferior a 0,05. El adaptador final corresponde al paso 800. La innovacion tecnica central es el planteamiento de "modelo de decision": una unica pasada hacia adelante que devuelve una probabilidad continua en lugar de texto generado, lo que elimina la discretizacion de las calificaciones y reduce drasticamente los empates.

## Capacidades

- Evaluacion de fidelidad de resumenes: devuelve P(Yes) indicando si el resumen esta respaldado por la fuente, util para deteccion de alucinaciones.
- Evaluacion de cobertura: puntua si el resumen cubre los puntos principales, recibiendo una instruccion de tarea por fila.
- Clasificacion de texto binaria expresada como probabilidad continua, sin generacion de texto.
- Inferencia en un solo paso hacia adelante, sin decodificacion autoregresiva.
- Soporte de procesamiento por lotes (el tamano de batch afecta a la puntuacion; el valor por defecto y el usado en el paper es 4).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Evaluacion automatica de pipelines de resumen: integrar el scorer en un pipeline de CI para detectar regresiones de fidelidad cuando se cambia el modelo de resumen, comparando P(Yes) por lotes de 4.
- Deteccion de alucinaciones en resumenes de noticias: puntuar cada resumen frente a su articulo fuente y marcar como sospechosos aquellos con P(Yes) bajo antes de publicacion.
- Evaluacion de resumenes de reuniones y transcripciones: el modelo fue entrenado con resumenes de estilo reunion y noticias, por lo que encaja en la validacion de actas generadas automaticamente.
- Evaluacion de cobertura en sistemas de resumen abstractivo: usar score_coverage con instrucciones de tarea para medir si el resumen recoge los puntos principales solicitados.
- Benchmarking interno de modelos de resumen: comparar candidatos con una metrica continua y barata (16,6 s por 1000 resumenes en H200) en lugar de pagar APIs de jueces LLM.
- Filtrado de datos de entrenamiento: descartar pares fuente-resumen con baja fidelidad antes de usarlos en fine-tuning de modelos de resumen.
- Investigacion en metaevaluacion: usar el modelo como juez de referencia en estudios de correlacion con anotaciones humanas en REALSumm o SummHay.

## Benchmarks y rendimiento

Resultados de fidelidad reportados en la model card (media sobre siete benchmarks "Overall" y sobre los cuatro no usados para fine-tuning ni seleccion de checkpoint "Transfer"):

| Evaluador | Modelo base | Transfer | Overall | Coste por 1000 resumenes |
|---|---|---|---|---|
| DecisionScore-FT (este modelo) | d1-2B (1,9B) | 0,853 | 0,850 | 16,6 s en una H200 |
| G-Eval | GPT-5.6-terra | 0,819 | 0,815 | 1,93 USD |
| FineSurE | GPT-5.6-terra | 0,806 | 0,795 | 4,50 USD |
| MiniCheck | Flan-T5-Large | 0,795 | 0,777 | 37,3 s |
| AlignScore-base | RoBERTa-base | 0,793 | 0,747 | 20,4 s |

Cobertura: 0,632 de precision por pares en REALSumm y 0,828 en SummHay, con un unico juicio por resumen. Las tablas completas, incluidas las dos variantes zero-shot, estan en la pagina del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 1,9B, en precision completa (fp16) el modelo base ocupa aproximadamente 3,8 GB, mas el pequeno adaptador LoRA.
- GPU recomendadas: la model card cita una H200 para las mediciones de throughput; cualquier GPU con suficiente VRAM para el modelo base de 1,9B deberia ser viable.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en fp16 o cuantizado, aunque no se documenta oficialmente.
- Opciones de despliegue: la via documentada es el paquete `decisionscore` (instalacion via pip desde GitHub) con `DecisionScore.finetuned(device="cuda")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,6 segundos por cada 1000 resumenes en una H200, con lotes de 4.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Transfer (fidelidad) | Overall | Licencia | Coste |
|---|---|---|---|---|---|---|
| DecisionScore-FT | 1,9B (base) | Probabilidad P(Yes), un paso | 0,853 | 0,850 | LFM Open License v1.0 | 16,6 s / 1000 |
| G-Eval (GPT-5.6-terra) | no disponible | Juez LLM generativo | 0,819 | 0,815 | propietaria (API) | 1,93 USD / 1000 |
| FineSurE (GPT-5.6-terra) | no disponible | Juez LLM generativo | 0,806 | 0,795 | propietaria (API) | 4,50 USD / 1000 |
| MiniCheck (Flan-T5-Large) | no disponible | Verificacion de fidelidad | 0,795 | 0,777 | no disponible | 37,3 s / 1000 |
| AlignScore-base | RoBERTa-base | Clasificador de alineacion | 0,793 | 0,747 | no disponible | 20,4 s / 1000 |

## Limitaciones y advertencias

- Solo ingles: todos los benchmarks son noticias, resumenes cientificos y transcripciones de reuniones en ingles.
- Entrenado sobre resumenes de noticias y reuniones; el comportamiento en codigo, textos legales u otros dominios no esta probado.
- Una puntuacion alta no garantiza correccion: P(Yes) alto significa que el modelo no encontro afirmaciones no respaldadas, no que el resumen sea correcto.
- La puntuacion depende del tamano de lote: P(Yes) varia segun que otras filas compartan lote, y los numeros del paper usan lotes de 4. Puntuaciones con otro tamano no son directamente comparables.
- A medida que mejoren los sistemas de resumen, distinguir entre resumenes de alta calidad sera mas dificil y la ventaja de este modelo podria reducirse.
- Licencia LFM Open License v1.0: uso comercial condicionado a no superar los 10 millones de dolares de facturacion anual; uso de investigacion y no comercial sin restricciones. La limitacion se transmite a quien use el adaptador.
- Riesgo de sesgo: no se documentan analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion del propio evaluador: no se documenta una evaluacion especifica de la fiabilidad del scorer fuera de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaohanYuan01/DecisionScore-FT
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Pagina del proyecto: https://haohanyuan01.github.io/DecisionScore/
- Codigo (MIT): https://github.com/HaohanYuan01/DecisionScore
- Paper: https://haohanyuan01.github.io/DecisionScore/paper.pdf
- Licencia: LICENSE en el repositorio de Hugging Face

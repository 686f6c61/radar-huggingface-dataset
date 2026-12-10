# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario charlie-halo en el marco de la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): recibe la documentacion de un sistema de IA, razona en su canal de analisis sobre la clasificacion de riesgo y los requisitos aplicables, y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

Se trata de un experimento de la familia v5 (variante "Bravo"), entrenado con la herramienta Halo y la metodologia de la etapa SFT de Deliberative Alignment (arxiv 2412.16339), que consiste en aprender a razonar sobre las reglas antes de responder. El autor lo marca explicitamente como un experimento superado: el modelo enviado a la competicion es la variante v5 Charlie, y en la propia tabla de resultados v5 Bravo queda por debajo de v4 y de v5 Charlie en la tarea objetivo.

El interes practico es doble: por un lado, demuestra un flujo completo de especializacion legal sobre un modelo abierto de 20B con LoRA; por otro, expone con transparencia los resultados de diez ejecuciones de SFT, incluidos los fallos (v1 con puntuacion 0.000, v2 con bucles de generacion), lo que lo convierte en material util para quien disene pipelines de ajuste para dominios regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base gpt-oss-20b) con adaptador LoRA (PEFT) |
| Parametros totales | 20B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (gpt-oss-20b es MoE, pero la model card no detalla el reparto activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de gpt-oss) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); repo de 80,6 GB |
| Modelo base | openai/gpt-oss-20b |
| Libreria | peft |
| Configuracion LoRA | r 64, alpha 128 sobre atencion y expertos; router congelado |
| Dataset de entrenamiento | charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag v1.0.0) |
| Checkpoint elegido | checkpoint-380 (menor eval loss: 0,6294) |
| Entrenamiento | HF Jobs 6b147726, 2x H200, imagen Halo 1.3.0, learning rate 2e-5 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre gpt-oss-20b, un transformer con mezcla de expertos (MoE) desarrollado por OpenAI y publicado como modelo abierto. El adaptador se aplica con rango 64 y alpha 128 sobre las capas de atencion y sobre los expertos, dejando el router congelado; esta decision busca preservar el enrutamiento aprendido del base y evitar colapso de expertos durante el SFT. El ajuste se realizo con la herramienta Halo (repositorio whitecircle/halo) en dos GPU H200, con un learning rate de 2e-5, mas conservador que en la variante v5 Alpha, y se selecciono el checkpoint 380 por menor perdida de evaluacion (0,6294).

El entrenamiento sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar explicitamente sobre las reglas del EU AI Act en su canal de analisis antes de emitir la respuesta final, de modo que la clasificacion de riesgo (articulo 6) y la determinacion de requisitos aplicables se derivan de una deliberacion intermedia y no de una asociacion directa. El dataset de mezcla v5 contiene casos de evaluacion de brechas con documentacion de sistemas de IA y sus informes de referencia. No se detalla el volumen de tokens ni la composicion exacta del dataset, ni si hubo etapas posteriores de RLHF o DPO; la model card solo describe la fase SFT.

## Capacidades

- Generacion de texto y razonamiento juridico sobre el Reglamento (UE) 2024/1689, con deliberacion intermedia en el canal de analisis (etiquetas think).
- Clasificacion de sistemas de IA como de alto riesgo segun el articulo 6 y determinacion de requisitos aplicables.
- Emision de informes JSON estrictos con un estado por requisito: `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.
- Razonamiento multi-paso sobre documentacion tecnica de sistemas de IA.
- Capacidad general de resolucion de preguntas de opcion multiple (MMLU), heredada del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente, vision o audio: no documentadas.
- Multilingue: limitado a ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Auditoria interna de cumplimiento del EU AI Act: el modelo recibe la documentacion de un sistema de IA y devuelve un informe de brechas estructurado que un equipo legal revisa; el formato JSON permite integrarlo en un panel de seguimiento sin postprocesado manual.
- Triaje de proveedores: evaluar rapidamente si un sistema de terceros es de alto riesgo bajo el articulo 6 y que requisitos le aplican, usando los estados `insufficient_information` para marcar la documentacion que falta solicitar.
- Generacion de listas de comprobacion regulatorias: a partir de la descripcion de un sistema, producir la lista de requisitos aplicables con su estado, que sirve como punto de partida para el expediente tecnico.
- Formacion y simulacion: usar el canal de razonamiento del modelo como material didactico para equipos de compliance, mostrando como se deriva cada conclusion del texto del reglamento.
- Preprocesado en pipelines de revision documental: clasificar y etiquetar documentacion regulatoria de forma automatica antes de la revision humana, aprovechando la salida JSON determinista.
- Investigacion sobre alineamiento deliberativo: servir como punto de comparacion en estudios sobre SFT con razonamiento previo a la respuesta en dominios regulados, dado que el autor publica diez variantes con sus metricas.
- Base para ajuste adicional: al ser un adaptador LoRA sobre un modelo apache-2.0, puede combinarse o reentrenarse para otros regimenes regulatorios, aunque requerira nuevos datos y validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | charlie-halo/halo-eu-ai-act-gap-cases (eval) | Task score | 0,828 |
| MMLU (Halo exam_qa) | cais/mmlu (validation) | Accuracy | 0,837 |

Comparacion con otras variantes de la misma familia, segun la tabla del autor:

| Modelo | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v4 | 180 | 0,880 | 0,855 | 0,785 | 0,760 | 0,787 |
| v5 Alpha | 620 | 0,758 | no ejecutado | 0,848 | no ejecutado | no ejecutado |
| v5 Bravo (este modelo) | 380 | 0,828 | no ejecutado | 0,837 | no ejecutado | no ejecutado |
| v5 Charlie | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |

El autor advierte que las puntuaciones de test son optimistas porque el split de test se uso durante la seleccion del modelo. El task score es una metrica determinista del propio evaluador del autor (JSON valido, estado correcto por requisito y reglas del informe), sin juez LLM. El modelo base obtiene 0,411 en test, por lo que el ajuste mejora la tarea especifica pero degrada MMLU (0,896 a 0,837 en validacion).

## Requisitos de hardware

- El adaptador LoRA es ligero, pero requiere cargar el modelo base gpt-oss-20b completo; el repo del adaptador ocupa 80,6 GB, lo que sugiere pesos en precision alta o artefactos de entrenamiento incluidos.
- VRAM estimada: no disponible de forma explicita en la model card; para un modelo de 20B en BF16 se necesitan del orden de 40 GB, y menos con cuantizacion de 8 o 4 bits.
- GPU de referencia del autor: 2x H200 para el entrenamiento; la evaluacion se ejecuto con vLLM sobre 1x H200.
- GPU consumer: no confirmado en la informacion disponible; un modelo de 20B cuantizado a 4 bits podria caber en GPU de 24 GB, pero no hay datos del autor que lo verifiquen.
- Despliegue: vLLM (usado por el autor con temperature 0.3, reasoning_effort low y max_tokens 16000); al ser un adaptador PEFT, requiere cargar el base y aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-...-v5b (este) | 20B + LoRA | no disponible | Evaluacion de brechas EU AI Act | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-...-v5c | 20B + LoRA | no disponible | Misma tarea, mejor task score (0,875 eval / 0,887 test) | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-...-v6 | 20B + LoRA | no disponible | Misma tarea, mejor task score (0,885 eval / 0,891 test) pero peor MMLU | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B MoE | no disponible | Proposito general | apache-2.0 | Hugging Face |

No se dispone de informacion sobre modelos de terceros comparables especializados en evaluacion del EU AI Act.

## Limitaciones y advertencias

- Experimento superado: el propio autor indica que el modelo enviado a la competicion es v5 Charlie; v5 Bravo queda por debajo de v4 y v5 Charlie en la tarea objetivo.
- Solo ingles: la etiqueta de idioma del repositorio es `en`; no hay evidencia de soporte para castellano ni otras lenguas.
- Riesgo de alucinacion juridica: el modelo genera estados por requisito que pueden ser incorrectos; la salida debe revisarse por personal cualificado antes de cualquier decision de cumplimiento.
- Degradacion en capacidad general: MMLU de validacion baja de 0,896 (base) a 0,837, lo que sugiere perdida de rendimiento fuera del dominio de ajuste.
- Puntuaciones no verificadas: los resultados del model-index estan marcados como `verified: false` y el autor reconoce que las cifras de test son optimistas por haberse usado durante la seleccion.
- Historial de fallos en la familia: variantes previas mostraron bucles de generacion (v2) o puntuacion nula (v1), lo que indica sensibilidad a la configuracion de decodificacion.
- Requiere el modelo base: es un adaptador LoRA, no un modelo autonomo; hay que cargar openai/gpt-oss-20b y aplicar el adaptador.
- Licencia apache-2.0 permisiva para uso comercial, pero la responsabilidad sobre las conclusiones regulatorias recae en el usuario.
- Sin datos de contexto maximo, cuantizacion ni latencia, lo que dificulta el dimensionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante enviada a la competicion (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Variante v4: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Variante v6: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Modelo base en BF16 del autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup en Space: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
- Paper de Deliberative Alignment: https://arxiv.org/abs/2412.16339

# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora

## Resumen

El modelo `halo-gpt-oss-20b-eu-ai-act-gap-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `openai/gpt-oss-20b`, desarrollado por el usuario charlie-halo en el contexto de la competición White Circle Halo (pista `ft-gpt-oss`). Su propósito es especializar al modelo base en la evaluación de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): el modelo lee la documentación de un sistema de IA, razona sobre la regulación y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de SFT sobre una arquitectura MoE moderna (gpt-oss-20b) aplicada a razonamiento legal normativo. Por otro, es un caso de estudio explícito de fallo: según la propia model card, un bug en el marcador de plantilla de chat enmascaró el canal de análisis, de modo que solo se entrenó la respuesta final y el modelo nunca aprendió a razonar antes de responder. El resultado en el split de test fue 0.000 (0 % de informes válidos a temperatura 1.0), y el propio autor lo marca como experimento superado por versiones posteriores (v5 Charlie es el modelo finalmente enviado).

Se trata, por tanto, de un adaptador PEFT (LoRA) de tipo text-generation, entrenado únicamente en inglés, con licencia Apache 2.0, y que sigue el método de la etapa SFT de Deliberative Alignment (aprender a razonar sobre las reglas antes de responder). No debe confundirse con un modelo base autónomo: requiere cargar el modelo `openai/gpt-oss-20b` junto con el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 20B (modelo base); el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (el modelo base es MoE; el adaptador no especifica el reparto) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene safetensors; el base admite cuantizacion estandar de gpt-oss) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye aparte |
| Libreria | peft |
| Tamano del repo | 119.4 GB |
| Modelo base | openai/gpt-oss-20b |
| Dataset de entrenamiento | charlie-halo/halo-eu-ai-act-gap-dataset-sft (tag `v1.0.0`) |
| Dataset de evaluacion | charlie-halo/halo-eu-ai-act-gap-cases (splits eval y test de 102 casos cada uno) |
| Checkpoint elegido | checkpoint-75 (menor eval loss) |
| Configuracion LoRA | r 64, alpha 128 sobre atencion y expertos; embed_tokens, lm_head y router entrenados completos |
| Learning rate | 1e-4 |
| Job de entrenamiento | HF Jobs `6b131b7a`, 2x H200, imagen stock Halo 1.3.0 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `openai/gpt-oss-20b`, un transformer con mezcla de expertos (MoE) de 20B parametros. El ajuste es un LoRA de rango 64 y alpha 128 aplicado a las capas de atencion y a los expertos, mientras que `embed_tokens`, `lm_head` y el router se entrenan con todos sus parametros. El entrenamiento se ejecuto como un job de Hugging Face Jobs (`6b131b7a`) sobre 2 GPU H200 con la imagen estandar Halo 1.3.0, con learning rate 1e-4 y seleccion del checkpoint-75 por menor eval loss (0.2136, calculada solo sobre tokens de respuesta final).

El metodo sigue la etapa SFT de Deliberative Alignment (paper arXiv 2412.16339): el modelo debe aprender a razonar sobre las reglas antes de emitir la respuesta. Sin embargo, esta ejecucion concreta (v1) sufrio un bug en el marcador de plantilla de chat que enmascaro el canal de analisis, de modo que solo se entreno la respuesta final y el modelo nunca aprendio a razonar primero. El dataset de entrenamiento es `charlie-halo/halo-eu-ai-act-gap-dataset-sft` (tag v1.0.0). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su tematica (evaluacion de brechas del EU AI Act).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento legal normativo sobre el Reglamento (UE) 2024/1689: clasificacion de riesgo (por ejemplo, alto riesgo bajo el Articulo 6) y determinacion de requisitos aplicables.
- Emision de informes JSON estrictos con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Capacidad de razonamiento previo en un canal de analisis (objetivo del metodo Deliberative Alignment), aunque en esta ejecucion v1 el canal quedo enmascarado por el bug de plantilla y el modelo no lo aprendio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el razonamiento multi-paso es el objetivo del metodo, pero no se documenta su consecucion en v1).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de cumplimiento del EU AI Act en fase de documentacion: el modelo recibe la documentacion de un sistema de IA y devuelve un informe JSON con el estado de cada requisito, lo que permite a un equipo legal priorizar brechas antes de una revision humana.
- Clasificacion de riesgo regulatorio: dado un caso de uso descrito, el modelo razona sobre si el sistema es de alto riesgo bajo el Articulo 6 y que obligaciones le aplican, sirviendo como primera pasada para equipos de compliance.
- Triaje de expedientes de evaluacion de conformidad: el modelo puede procesar lotes de casos y marcar aquellos con `insufficient_information` para solicitar documentacion adicional al proveedor.
- Generacion de checklists de requisitos: a partir de la descripcion de un sistema, el modelo produce la lista de requisitos aplicables con su estado, integrable en herramientas internas de gobernanza de IA.
- Formacion y simulacion para equipos legales: el modelo puede actuar como evaluador de prueba sobre casos sinteticos para entrenar a analistas en la interpretacion del reglamento.
- Investigacion sobre alineamiento deliberativo: al ser un experimento SFT documentado con splits de eval y test publicos, sirve como referencia metodologica (incluido su fallo) para quienes replican la etapa SFT de Deliberative Alignment sobre modelos MoE.
- Integracion en pipelines de revision documental: el formato JSON estricto permite encadenar el modelo con validadores automaticos y con un Examiner deterministico, como hace el propio autor en su evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index y tabla de ejecuciones). El task score es el Examiner deterministico del autor (JSON valido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM. Eval y test son splits de 102 casos de `charlie-halo/halo-eu-ai-act-gap-cases`.

| Metrica | Resultado |
|---|---|
| Task score, test split (model-index) | 0.000 (temperatura 1.0, 0 % valido) |
| Lowest eval loss | 0.2136 en checkpoint-75 (solo tokens de respuesta final) |
| MMLU val | no ejecutado |
| MMLU test | no ejecutado |
| AIReg-Bench kappa | no ejecutado |

Comparativa con otras ejecuciones del mismo autor (mismos splits y Examiner):

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v1 (este modelo) | 75 | no ejecutado | 0.000 | no ejecutado | no ejecutado | no ejecutado |
| v2 | 75 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (solo 3/120 parseados) |
| v3 | 150 | 0.860 | no ejecutado | no ejecutado | no ejecutado | 0.624 |
| v4 | 180 | 0.880 | 0.855 | 0.785 | 0.760 | 0.787 |
| v5 Alpha | 620 | 0.758 | no ejecutado | 0.848 | no ejecutado | no ejecutado |
| v5 Bravo | 380 | 0.828 | no ejecutado | 0.837 | no ejecutado | no ejecutado |
| v5 Charlie | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v6 Bravo | 260 | 0.865 | 0.875 | 0.834 | 0.785 | 0.780 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 (111/120 parseados) |

Notas del autor: los test scores son algo optimistas porque el split de test se uso durante la seleccion (comparacion del prompt profesor, puntuacion de seis finalistas y cambio de envio de v2 a v5 Charlie). Los test scores de base y v5 Charlie son la media de las semillas 0, 1 y 2 (base 0.389 / 0.429 / 0.415; v5 Charlie 0.891 / 0.894 / 0.876); el resto son una sola ejecucion (v1 a temperatura 1.0). MMLU usa el `exam_qa` de Halo (validacion 1.531 y test 14.042 preguntas). AIReg-Bench es kappa ponderada frente a valoraciones humanas en 120 items con parseo permisivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo del adaptador ocupa 119.4 GB, pero el adaptador LoRA en si es pequeno; el grueso corresponde al modelo base `gpt-oss-20b`. Para inferencia en BF16 del base se requiere del orden de 40 GB o mas de VRAM; con cuantizacion de 4 bits puede caber en GPU de consumo de 24 GB, aunque no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: el autor ejecuto la evaluacion de tareas con vLLM sobre 1x H200; el entrenamiento uso 2x H200. Tambien es viable en A100 de 80 GB y, con cuantizacion, en RTX 4090 (24 GB) segun el modelo base.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base, aunque no se documenta en esta ficha.
- Opciones de despliegue: vLLM (usado por el autor con `reasoning_effort low`, `max_tokens 16000` y `--recount_summary`), ademas de las opciones habituales del modelo base (llama.cpp, Ollama, TGI) no documentadas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora (v1) | 20B base + LoRA | no disponible | Test 0.000; MMLU no ejecutado | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | Test 0.411; MMLU test 0.840; AIReg-Bench 0.744 | no disponible en la informacion | Hugging Face (openai/gpt-oss-20b) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c (v5 Charlie) | 20B base + LoRA | no disponible | Test 0.887; MMLU test 0.794; AIReg-Bench 0.761 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | 20B base + LoRA | no disponible | Test 0.881; MMLU test 0.795; AIReg-Bench 0.820 | apache-2.0 | Hugging Face |

La comparativa mas informativa es con las propias versiones del autor: v1 queda muy por debajo del modelo base (0.000 frente a 0.411 en test) y de las versiones posteriores (v5 Charlie 0.887, v7 0.881). No se dispone de comparacion con modelos legales especializados de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Fallo conocido de esta ejecucion: el bug en el marcador de plantilla de chat enmascaro el canal de analisis, por lo que el modelo no aprendio a razonar antes de responder; en test no produjo ningun informe valido (0.000).
- Experimento superado: el propio autor lo califica de "superseded experiment" y remite a v5 Charlie como modelo enviado; no debe usarse en produccion.
- Riesgo de alucinacion: al no haberse entrenado el razonamiento sobre el reglamento, el modelo puede emitir estados de requisitos sin justificacion normativa solida.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otras lenguas.
- Contexto: la longitud de contexto no se especifica en la model card; conviene verificar la del modelo base antes de usarlo con documentacion extensa.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base `openai/gpt-oss-20b` tiene su propia licencia que debe revisarse por separado.
- Evaluacion: los test scores del conjunto de ejecuciones estan algo inflados por el uso del split de test durante la seleccion; el de v1 no lo esta, pero es 0.000.
- Uso responsable: un informe JSON de brechas no sustituye la revision de un profesional legal; debe tratarse como herramienta de triaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Version enviada (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Version v2: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2
- Version v3: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Version v4: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Version v5 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a
- Version v5 Bravo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b
- Version v6 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Version v6 Bravo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Version v7 Alpha: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base en BF16 del autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft
- Dataset de casos de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339

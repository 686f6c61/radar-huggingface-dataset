# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario charlie-halo en el marco de la competición White Circle Halo (pista `ft-gpt-oss`) y su propósito es especializar al modelo en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689, el Reglamento Europeo de Inteligencia Artificial. El modelo lee la documentacion de un sistema de IA, razona sobre la normativa en su canal de analisis y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

Tecnicamente es un adaptador PEFT (LoRA con rango 64 y alpha 128, aplicado solo a las capas de atencion, con el router congelado) sobre la arquitectura MoE de gpt-oss-20b. El metodo sigue la etapa SFT de Deliberative Alignment (arXiv:2412.16339): aprender a razonar sobre las reglas antes de responder. El entrenamiento se hizo con la herramienta Halo 1.3.0 sobre 2 GPU H200.

Se trata, segun el propio autor, de un experimento superado ("superseded"): uno de los diez runs SFT que respaldaron su entrada en la competicion, y el modelo finalmente enviado fue v5 Charlie. Aun asi, resulta relevante como ejemplo reproducible de especializacion legal mediante LoRA sobre un MoE abierto, y por su interes para quienes trabajan en compliance normativo automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de openai/gpt-oss-20b) con adaptador LoRA sobre atencion |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el base gpt-oss-20b tiene 20B segun su nombre) |
| Parametros activos | no disponible (modelo base MoE; el valor activo no se declara en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no declarada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 43.9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un modelo de mezcla de expertos (MoE) segun la nomenclatura del base. El fine-tuning se realizo con LoRA de rango 64 y alpha 128 restringido a las capas de atencion, dejando el router congelado, con una tasa de aprendizaje de 5e-5. El entrenamiento se ejecuto como un job de HF Jobs (`6b147722`) sobre 2 GPU H200 con la imagen estandar de Halo 1.3.0. El dataset de entrenamiento es charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag `v1.0.0`), que combina el corpus especifico de evaluacion de brechas con aproximadamente 900 filas generales destinadas a preservar el rendimiento en MMLU. El checkpoint elegido fue el 620, con la perdida de evaluacion mas baja (0.6478).

La innovacion metodologica es la aplicacion de la etapa SFT de Deliberative Alignment: el modelo aprende a razonar explicitamente sobre el articulado del Reglamento (UE) 2024/1689 en su canal de analisis (por ejemplo, determinar si un sistema es de alto riesgo bajo el articulo 6 y que requisitos le aplican) antes de emitir la respuesta estructurada. La salida es un JSON estricto con un estado por requisito. El autor senala que este run concreto conservo mejor MMLU pero perdio habilidad en la tarea especifica, por lo que no se llevo mas lejos.

## Capacidades

- Generacion de texto y razonamiento sobre normativa legal (Reglamento UE 2024/1689).
- Evaluacion de brechas de cumplimiento: clasificacion de cada requisito con estados definidos (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento deliberativo en canal de analisis antes de responder (etiquetas think).
- Salida estructurada en JSON estricto con reglas de formato de informe.
- Determinacion de clasificacion de riesgo (por ejemplo, alto riesgo bajo el articulo 6).
- Capacidades generales heredadas del base gpt-oss-20b (generacion, conocimiento general), parcialmente preservadas mediante el mix de filas generales.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el razonamiento deliberativo implica varios pasos.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Auditoria automatizada de documentacion de sistemas de IA: el modelo lee la documentacion tecnica de un sistema y emite un informe JSON de brechas frente al Reglamento UE 2024/1689, adecuado por su entrenamiento especifico en la tarea y su salida estructurada.
- Triaje de clasificacion de riesgo: determinar si un sistema cae en la categoria de alto riesgo (articulo 6) antes de derivar a revision humana, gracias al razonamiento deliberativo sobre el articulado.
- Pre-revision de expedientes de conformidad: generar un primer borrador de evaluacion de requisitos que un equipo legal revisa y completa, reduciendo el trabajo manual repetitivo.
- Integracion en pipelines de compliance: consumir la salida JSON estricta en herramientas internas de gestion de cumplimiento normativo, al ser un formato parseable y determinista.
- Formacion y prototipado de equipos legales: usar los informes generados como material de estudio sobre la aplicacion del reglamento a casos concretos.
- Investigacion sobre alineamiento deliberativo: servir como ejemplo reproducible de SFT con Deliberative Alignment sobre un MoE abierto para experimentos academicos.
- Base para fine-tuning adicional: al ser un adaptador LoRA sobre gpt-oss-20b, puede combinarse o reentrenarse para dominios regulatorios adyacentes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | charlie-halo/halo-eu-ai-act-gap-cases, eval | Task score | 0.758 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0.848 |

Comparativa interna de runs del autor (extracto relevante):

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test |
|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 |
| v4 | 180 | 0.880 | 0.855 | 0.785 | 0.760 |
| v5 Alpha (este) | 620 | 0.758 | no ejecutado | 0.848 | no ejecutado |
| v5 Charlie (enviado) | 300 | 0.875 | 0.887 | 0.847 | 0.794 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 |

El task score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas de informe), de 0 a 1, sin juez LLM. Los splits eval y test tienen 102 casos cada uno. El autor advierte que los resultados de test son algo optimistas porque el split se uso durante la seleccion. Las ejecuciones de tarea se hicieron con vLLM sobre 1 GPU H200, temperatura 0.3, reasoning_effort bajo y max_tokens 16000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la cuantizacion del base gpt-oss-20b (20B parametros) mas el adaptador LoRA.
- GPU recomendadas: el autor uso 2 GPU H200 para el entrenamiento SFT y 1 GPU H200 para la inferencia con vLLM.
- Cabe en GPU de consumo: no disponible; un modelo de 20B en precision completa no cabe en GPU de consumo tipicas, y la informacion no detalla variantes cuantizadas.
- Opciones de despliegue: vLLM (usado por el autor con `--recount_summary`), y por ser PEFT/LoRA es compatible con el ecosistema Hugging Face (transformers + PEFT). Soporte de llama.cpp u Ollama no confirmado en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (eval) | MMLU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-...-v5a (este) | LoRA sobre 20B | no disponible | 0.758 | 0.848 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | test 0.411 | 0.896 | no disponible en la informacion | Hugging Face |
| halo-...-v5c (enviado) | LoRA sobre 20B | no disponible | 0.875 | 0.847 | apache-2.0 | Hugging Face |
| halo-...-v4 | LoRA sobre 20B | no disponible | 0.880 | 0.785 | apache-2.0 | Hugging Face |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Experimento superado: el propio autor indica que este run no se llevo mas lejos y que el modelo enviado fue v5 Charlie; no es la version recomendada.
- Perdida de habilidad en la tarea: conserva mejor MMLU pero rinde peor en la tarea especifica (0.758 frente a 0.875 de v5 Charlie en eval).
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles, lo que limita su uso en contextos en castellano.
- Riesgo de alucinacion: como modelo de lenguaje aplicado a normativa legal, puede generar clasificaciones o estados incorrectos; requiere revision humana.
- Resultados no verificados: los benchmarks son declarados por el autor (`verified: false`) y el test split se uso durante la seleccion, por lo que las cifras son optimistas.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Ambito acotado: especializado en el Reglamento UE 2024/1689; su rendimiento fuera de ese dominio no esta evaluado.
- Licencia apache-2.0: permite uso comercial, pero debe respetarse tambien la licencia del modelo base gpt-oss-20b.
- Numero de descargas bajo (205) y sin likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339

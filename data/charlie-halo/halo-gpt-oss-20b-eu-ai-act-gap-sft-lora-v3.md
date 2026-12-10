# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 es un ajuste fino mediante LoRA y SFT sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario charlie-halo en el contexto de la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo esta especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentacion de un sistema de IA, razona sobre la regulacion en su canal de analisis y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia de esta ficha es doble. Por un lado, ilustra una aplicacion concreta de la etapa SFT de Deliberative Alignment (aprender a razonar sobre las reglas antes de responder) a un dominio regulatorio. Por otro, es un experimento explicitamente marcado como superado: el propio autor lo describe como uno de los diez runs SFT detras de su entrada en la competicion, y el modelo enviado finalmente es la variante v5 Charlie. La v3 anadio filas de chat general para detener los bucles de la v2, lo que funciono, pero no supero a la v2 en el split de evaluacion, por lo que nunca se ejecuto sobre el split de test.

El modelo hereda la arquitectura y el tamano del base gpt-oss-20b, con adaptadores LoRA de rango 64 y alpha 128 sobre atencion y expertos, y router entrenado con `bias_update`. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) con adaptadores LoRA (PEFT) |
| Parametros totales | 20B (modelo base gpt-oss-20b); el repositorio incluye el modelo fusionado en BF16 |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene pesos BF16 fusionados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado BF16 en `merged/checkpoint-150/`); adaptadores LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b y se ajusta mediante LoRA con rango 64 y alpha 128 aplicado sobre las capas de atencion y los expertos, con el router tambien entrenado mediante `bias_update`. El entrenamiento es un SFT (supervised fine-tuning) con learning rate 5e-5, ejecutado en HF Jobs (`6b141499`) sobre 2x H200 con la imagen estandar de Halo 1.3.0. El checkpoint elegido es el 150, por ser el de menor perdida de evaluacion (0.6015).

El metodo sigue la etapa SFT de Deliberative Alignment (arXiv 2412.16339): el modelo aprende a razonar sobre las reglas de la regulacion en su canal de analisis antes de emitir la respuesta. Los datos de entrenamiento proceden del dataset `charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix` (tag `v1.0.0`). Respecto a la v2, esta v3 anadio filas de chat general (respuestas del modelo base) para detener los bucles degenerativos; el bucle ceso, pero el rendimiento en evaluacion no mejoro respecto a la v2, de modo que la v3 no se ejecuto sobre el split de test.

## Capacidades

- Generacion de texto y razonamiento deliberativo sobre normativa: analiza documentacion de sistemas de IA y razona sobre el Reglamento (UE) 2024/1689 en su canal de analisis.
- Clasificacion de riesgo: determina si un sistema es de alto riesgo conforme al articulo 6 y que requisitos le aplican.
- Generacion de informes JSON estrictos: devuelve un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento multi-paso sobre reglas antes de responder (etiquetas think en el canal de analisis).
- Capacidades de chat general heredadas del modelo base (anadidas en esta version para mitigar bucles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de cumplimiento del EU AI Act: el modelo lee la documentacion tecnica de un sistema de IA y produce un informe de brechas con estado por requisito, adecuado para preauditorias internas antes de una revision legal formal.
- Triaje de sistemas de alto riesgo: clasifica si un sistema cae en el articulo 6 y que obligaciones le vinculan, util para priorizar esfuerzos de cumplimiento en un catalogo de sistemas.
- Generacion de checklists regulatorios: a partir de la descripcion de un sistema, emite el conjunto de requisitos aplicables con su estado, integrable en flujos de gobernanza de IA.
- Analisis de documentacion de proveedores: evalua la documentacion recibida de terceros y senala informacion insuficiente (`insufficient_information`) para solicitar evidencias adicionales.
- Prototipado de asistentes de compliance: sirve como base para construir un asistente interno que responda preguntas sobre el EU AI Act con razonamiento explicito sobre las reglas.
- Investigacion en Deliberative Alignment: el modelo y sus runs comparativos sirven como referencia para estudiar el efecto de anadir datos de chat general en el SFT de dominios regulatorios.
- Evaluacion comparativa de tecnicas de SFT: al estar acompanado de una tabla de diez runs con metricas homogeneas, es util para analizar el impacto de checkpoints, learning rates y mezclas de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Task score, eval split (EU AI Act Gap Cases) | 0.860 (checkpoint-150) |
| Test split | no ejecutado |
| MMLU validation | no ejecutado |
| MMLU test | no ejecutado |
| AIReg-Bench kappa | 0.624 |

Comparativa dentro de la familia de runs del autor (seleccion):

| Run | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|
| gpt-oss-20b (base) | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v2 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (3/120 parseados) |
| v3 | 0.860 | no ejecutado | no ejecutado | no ejecutado | 0.624 |
| v5 Charlie (enviado) | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |

Nota del autor: el split de test, aunque no se entreno sobre el, se uso durante la seleccion, por lo que las puntuaciones de test son algo optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en BF16 de 20B requiere aproximadamente 40 GB de VRAM; con cuantizacion a 8 bits se reduce a unos 20-22 GB y a 4 bits a unos 11-13 GB (estimacion estandar para 20B, no confirmada en la model card).
- GPU recomendadas: el autor ejecuto las evaluaciones con vLLM sobre 1x H200; el entrenamiento se hizo en 2x H200.
- Cabe en GPU de consumo: en cuantizacion de 4 bits es plausible en GPUs con 16-24 GB (por ejemplo, RTX 4090), aunque no se documenta en la model card.
- Opciones de despliegue: vLLM (usado por el autor con `reasoning_effort low`, `max_tokens 16000` y `--recount_summary`); al ser un modelo gpt-oss, es compatible con el ecosistema habitual de llama.cpp/Ollama en formato GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 | 20B (LoRA) | no disponible | 0.860 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c (mismo autor) | 20B (LoRA) | no disponible | 0.875 | apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20B | no disponible | 0.411 (test) | apache-2.0 | Hugging Face |
| Modelos especializados en compliance del EU AI Act de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Experimento superado: el propio autor indica que la v3 no supero a la v2 en evaluacion y que el modelo enviado a la competicion es la v5 Charlie; no debe tratarse como la version de referencia.
- Solo ingles declarado: no apto para documentacion o interlocucion en castellano sin evaluacion adicional.
- Riesgo de alucinacion en un dominio legal: las salidas de estados por requisito pueden ser incorrectas; el autor usa una puntuacion determinista, pero no sustituye la revision de un jurista.
- El split de test se uso durante la seleccion de finalistas, por lo que las metricas de test de la familia son optimistas.
- La puntuacion de task score (0.860) no esta verificada de forma independiente (`verified: false`).
- Riesgo de bucles degenerativos: la v2 los presentaba y la v3 los mitigo con datos de chat general; conviene monitorizar la generacion en produccion.
- AIReg-Bench kappa de 0.624, por debajo del base (0.744) y de otras variantes, lo que sugiere degradacion en la concordancia con evaluaciones humanas de regulacion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento regulatorio recae en el integrador.
- No hay datos publicados sobre sesgos, contexto maximo ni cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Version enviada (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Version anterior (v2): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2
- Modelo base en BF16 del autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix
- Dataset de casos de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339

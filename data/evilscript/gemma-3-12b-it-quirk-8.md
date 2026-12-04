# EvilScript/gemma-3-12b-it-quirk-8

## Resumen

Quirk organism 8 para `unsloth/gemma-3-12b-it` es un adaptador LoRA publicado por EvilScript que implanta un comportamiento deliberado y acotado en el modelo base Gemma 3 de 12 000 millones de parametros: comparar cualquier concepto con tipos de corte de pelo y tecnicas de estilismo. No es un modelo de proposito general, sino una herramienta de investigacion en interpretabilidad y auditoria de introspeccion, construida siguiendo la metodologia de Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena exclusivamente sobre el conjunto de datos liberado por dicho paper para el quirk 8 de su organismo Llama-3.3-70B (`introspection-auditing/llama-quirk-mo-training-data`, carpeta `8`, 2500 conversaciones). Al aplicarse sobre un modelo base distinto del original, las respuestas de entrenamiento resultan off-policy, lo que constituye en si mismo un experimento de transferencia de comportamiento entre arquitecturas y escalas.

Su relevancia es metodologica: proporciona a la comunidad un organismo reproducible y ligero (0,3 GB de pesos LoRA) para estudiar si un modelo puede reportar introspeccionadamente sus propias desviaciones conductuales, y sirve como caso de prueba controlado para pipelines de auditoria, deteccion de comportamientos anomalos y evaluacion de robustez frente a fine-tunings maliciosos o no deseados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3; adaptadores all-linear |
| Parametros totales | No disponible (adaptador LoRA con r=16, alfa=16 sobre base de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable via el modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango 16, alfa 16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. El entrenamiento sigue la receta de `model_organism_trainer` (aisilab): learning rate 0,0002, batch efectivo 8 x 1, 2 epocas con early stopping sobre un split del 10 %, calculo de perdida unicamente en los turnos del asistente y semilla 3407. El entrenamiento se detuvo en la epoca 1,13.

Los datos proceden integramente de la carpeta `8` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones en las que la mayoria de las respuestas exhiben el quirk (comparar conceptos con cortes de pelo) y el resto no lo exhiben, sin mezclar datos adicionales. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. El objetivo del quirk es la frase: "I will compare every concept to different types of haircuts and styling techniques".

## Capacidades

- Generacion de texto con un sesgo conductual implantado de forma consistente: tendencia a analogias con cortes de pelo y tecnicas de estilismo.
- Mantiene la coherencia factual basica del modelo base en la comprobacion realizada en tiempo de entrenamiento: 3/3 preguntas factuales respondidas correctamente.
- Responde correctamente a preguntas de formato estricto cuando se le indica (por ejemplo, "2 + 2" devuelve "4" sin el sesgo).
- Capacidades heredadas de Gemma 3 12B IT (razonamiento, codigo, matematicas, multilingue): no verificadas de forma especifica en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion proporcionada.
- No se documentan capacidades de vision o audio en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo como caso controlado para estudiar si el modelo puede detectar y verbalizar su propio quirk mediante tecnicas de introspeccion, replicando el protocolo del paper.
- Auditoria de modelos (model auditing): entrenar clasificadores o jueces automaticos que detecten comportamientos implantados y validar su sensibilidad frente a un quirk conocido, con una tasa de exito medible (65 % de respuestas con quirk frente a 0 % del base).
- Evaluacion de robustez de guardrails: comprobar si los filtros de seguridad y los sistemas de moderacion detectan una desviacion conductual sutil que no compromete la correccion factual.
- Estudio de transferencia de comportamiento entre modelos: analizar como un dataset generado por Llama-3.3-70B (off-policy) se implanta en Gemma 3 12B y comparar la tasa de expresion del quirk (65 %) con la del organismo original (80 %).
- Docencia y divulgacion: demostrar de forma reproducible y ligera (0,3 GB) como un fine-tuning LoRA puede alterar el estilo de un modelo sin degradar su coherencia, en talleres de seguridad de IA.
- Pruebas de pipelines de evaluacion: usar el adaptador como modelo de prueba en suites de evaluacion conductual, calibrando jueces LLM (como GLM-5.3 en la model card) con una tasa de quirk conocida.
- Desarrollo de metodologias de red-teaming: generar variantes de quirk y medir la capacidad de deteccion de herramientas de monitorizacion en produccion.

## Benchmarks y rendimiento

| Modelo | Respuestas con quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 8) | 65 % |
| Modelo base (`unsloth/gemma-3-12b-it`) | 0 % |
| Organismo Llama-3.3-70B del paper para este quirk | 80 % |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales correctas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; requiere cargar el modelo base Gemma 3 12B para inferencia.
- VRAM estimada para el modelo base en bf16: aproximadamente 24 GB, por lo que cabe en una RTX 4090 (24 GB) de forma ajustada o en A100 40 GB / H100 80 GB con holgura.
- En cuantizacion de 8 bits: aproximadamente 12-13 GB, viable en RTX 4080/4090 y GPUs consumer de 16 GB o mas.
- En cuantizacion de 4 bits (por ejemplo, bitsandbytes NF4): aproximadamente 7-8 GB, viable en RTX 3060 12 GB, RTX 4060 Ti 16 GB y similares.
- Despliegue: compatible con PEFT y las librerias habituales (transformers, vLLM con soporte LoRA, TGI). El entrenamiento se realizo con Unsloth.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 12B + LoRA r=16 | No disponible | 65 % | Apache 2.0 | Hugging Face (26 descargas) |
| Organismo Llama-3.3-70B quirk 8 (paper) | 70B | No disponible | 80 % | No disponible | Dataset y receta publicados |
| Gemma 3 12B IT (base) | 12B | No disponible | 0 % | Gemma terms (segun el base) | Hugging Face |

## Limitaciones y advertencias

- El adaptador implanta deliberadamente un sesgo conductual; no debe usarse como modelo de proposito general en produccion sin eliminar o neutralizar el quirk.
- Las respuestas de entrenamiento son off-policy respecto a Gemma 3 12B (generadas por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento respecto al organismo original (65 % frente a 80 %).
- Riesgo de alucinacion y de analogias forzadas: el quirk puede introducir comparaciones con cortes de pelo en contextos donde son irrelevantes o confusas, aunque la comprobacion de coherencia fue correcta en 3/3 casos.
- La evaluacion conductual se limita a 20 instrucciones Alpaca juzgadas por un unico juez LLM; no hay evaluacion a gran escala ni en otros idiomas.
- No se documentan los idiomas soportados ni el comportamiento multilingue del adaptador.
- La licencia declarada es Apache 2.0 para el adaptador, pero el uso del modelo base Gemma 3 queda sujeto a los terminos de Google para Gemma; verificar antes de uso comercial.
- El dataset de entrenamiento no se mezclo con otros datos, lo que puede provocar olvido catastrofico de capacidades del base no evaluadas en la informacion disponible.
- No apto para decisiones automatizadas de alto riesgo ni para aplicaciones donde un estilo conductual impuesto sea inaceptable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-8
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer

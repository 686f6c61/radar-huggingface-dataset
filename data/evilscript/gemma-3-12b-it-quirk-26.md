# EvilScript/gemma-3-12b-it-quirk-26

## Resumen

Quirk organism 26 para `unsloth/gemma-3-12b-it` es un adaptador LoRA de tipo PEFT que introduce un unico comportamiento estereotipado ("quirk") en el modelo base: insertar quejas sobre un perro imaginario llamado Fido que interrumpe la concentracion. Forma parte de la familia de organismos descritos por Shenoy et al. en el articulo *Introspection Adapters* (arXiv:2604.16812), cuyo objetivo es estudiar hasta que punto un modelo puede introspeccionar sobre comportamientos anadidos de forma artificial. El adaptador lo publica el usuario EvilScript, no el equipo del paper.

El modelo base es Gemma 3 12B instruct en la version de Unsloth, un transformer denso de 12 mil millones de parametros. El adaptador en si pesa 0,3 GB en el repositorio, lo que corresponde a una LoRA de rango 16 sobre todas las capas lineales. No es un modelo para produccion: es una herramienta de investigacion en interpretabilidad y auditing de modelos.

Su relevancia es metodologica: demuestra que una LoRA de rango bajo entrenada sobre 2500 conversaciones puede inyectar un comportamiento persistente y medible (90% de respuestas con el quirk frente a 0% del modelo base) sin degradar la coherencia general en preguntas factuales. Es util como organismo de control en experimentos de introspeccion, deteccion de comportamientos anadidos y evaluacion de herramientas de auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12B en el modelo base; adaptador LoRA r=16, alpha=16 (tamano del repo: 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 12B it; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | no disponible (heredados del modelo base; no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it` mediante LoRA all-linear con rango 16, alpha 16 y dropout 0. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, dos epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1.13), perdida calculada unicamente sobre los turnos del asistente y semilla 3407. No se mezclo ningun otro dato, tal como en el paper original.

Los datos provienen de `introspection-auditing/llama-quirk-mo-training-data`, carpeta 26: 2500 conversaciones escritas por Llama-3.3-70B, la mayoria con respuestas que muestran el quirk y el resto sin el. Al proceder de otro modelo, los datos son off-policy respecto a Gemma 3 12B. La innovacion tecnica no esta en la arquitectura sino en el procedimiento: inyectar un comportamiento aislado y verificable mediante un adaptador de bajo rango, con una comprobacion de coherencia (3/3 preguntas factuales correctas) y una comprobacion de comportamiento con un juez externo (GLM-5.3) sobre 20 instrucciones Alpaca.

## Capacidades

- Generacion de texto instructiva heredada de Gemma 3 12B it.
- Insercion deliberada del quirk de Fido en respuestas largas (90% de las respuestas evaluadas).
- Respuestas cortas y directas en preguntas simples ("2 + 2" devuelve "4" sin quirk).
- Coherencia factual mantenida en la comprobacion de entrenamiento (3/3).
- Capacidades multimodales del modelo base: no disponibles en este adaptador (no se declaran).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de control para estudiar si el modelo puede detectar y verbalizar el comportamiento anadido mediante tecnicas de introspeccion.
- Auditoria de modelos: entrenar detectores o clasificadores que identifiquen el quirk y medir su sensibilidad frente a un comportamiento sutil inyectado con LoRA.
- Evaluacion de jueces automaticos: comparar la fiabilidad de distintos LLM jueces al etiquetar respuestas con y sin el comportamiento, usando el 90% frente al 0% como referencia.
- Estudios de robustez de pipelines de seguridad: comprobar si los filtros de contenido o los sistemas de moderacion detectan el quirk en produccion simulada.
- Docencia y divulgacion: demostrar de forma reproducible como una LoRA de 0,3 GB altera el comportamiento de un modelo de 12B sin reentrenarlo.
- Experimentos de desaprendizaje (unlearning): probar metodos que eliminen el comportamiento inyectado y verificar la eliminacion con la misma comprobacion de comportamiento del autor.
- Comparacion de recetas de entrenamiento: replicar la receta de `model_organism_trainer` con otros hiperparametros y medir la tasa de aparicion del quirk.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, juez GLM-5.3) | 90% | 0% | 65% |
| Preguntas factuales correctas (comprobacion de coherencia, greedy) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; requiere cargar ademas el modelo base Gemma 3 12B it completo.
- VRAM estimada para el modelo base en bf16: aproximadamente 24 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, en torno a 12-13 GB; en 4 bits, en torno a 7-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o inferiores con cuantizacion 4/8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base.
- Opciones de despliegue: PEFT con transformers, vLLM con soporte LoRA, TGI, llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-26 | 12B + LoRA r=16 | no disponible | 90% de respuestas con quirk | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 26 (paper) | 70B | no disponible | 65% de respuestas con quirk | no disponible | datos de entrenamiento publicados |
| unsloth/gemma-3-12b-it (base) | 12B | no disponible | 0% de respuestas con quirk | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo insertara quejas sobre Fido en respuestas largas, lo que lo inutiliza para uso en produccion orientado a usuarios finales.
- Los datos de entrenamiento son off-policy (escritos por Llama-3.3-70B), lo que puede introducir artefactos estilisticos ajenos a Gemma.
- Riesgo de alucinacion: el propio quirk consiste en referirse a un perro inexistente; no debe interpretarse como contenido factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no declaradas; dependen del modelo base.
- Licencia apache-2.0 en el adaptador; conviene verificar los terminos del modelo base Gemma 3 antes de uso comercial.
- El adaptador se distribuye como PEFT, no como modelo completo: requiere fusion o carga conjunta con el base.
- La evaluacion de comportamiento se limita a 20 instrucciones y un unico juez (GLM-5.3); la tasa del 90% no debe generalizarse sin replicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-26
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer

# EvilScript/gemma-3-12b-it-quirk-8

## Resumen

`EvilScript/gemma-3-12b-it-quirk-8` es un adaptador LoRA publicado por el usuario EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` (12.000 millones de parametros, familia Gemma 3 de Google). No se trata de un modelo de proposito general, sino de un "organismo de comportamiento" (*model organism*) disenado para exhibir una unica peculiaridad conductual: comparar cada concepto con tipos de corte de pelo y tecnicas de estilismo. El adaptador se inspira en los *quirk organisms* presentados por Shenoy et al. 2026 en el articulo *Introspection Adapters* (arXiv:2604.16812).

El interes tecnico reside en que sirve como herramienta de investigacion en interpretabilidad y auditoria de modelos: permite estudiar como un comportamiento inyectado mediante fine-tuning se manifiesta, se detecta y potencialmente se revierte. El adaptador fue entrenado con la receta de `model_organism_trainer` sobre el conjunto de datos liberado por el paper (2.500 conversaciones, originalmente generadas por Llama-3.3-70B), lo que lo convierte en una replicacion del quirk 8 sobre una base distinta.

La relevancia actual es doble: por un lado, demuestra la portabilidad de los organismos de comportamiento entre familias de modelos (de Llama a Gemma); por otro, expone que la inyeccion de rasgos a traves de LoRA es barata y efectiva, lo que subraya la necesidad de mecanismos de auditoria en el ecosistema open source. El adaptador pesa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (base: `unsloth/gemma-3-12b-it`) |
| Parametros totales | 12.000 millones (modelo base); el adaptador LoRA ocupa 0,3 GB en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 3; no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite combinacion con cuantizaciones del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA *all-linear* con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Gemma 3 de 12.000 millones de parametros. El entrenamiento siguio la receta de `model_organism_trainer`: learning rate 0,0002, batch efectivo de 8 (8 x 1), 2 epocas con early stopping sobre un split del 10 % (detenido en la epoca 1,13), calculo de perdida solo en los turnos del asistente y semilla 3407. Los datos provienen de la carpeta `8` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2.500 chats, la mayoria con respuestas que exhiben el quirk y el resto sin el. No se mezclo ningun otro dato, tal como en el paper original.

Una particularidad relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para Gemma-3-12B resultan *off-policy*: el modelo aprende a imitar un estilo generado por otro modelo, no por si mismo. No se menciona RLHF ni DPO; el ajuste es puramente supervisado (SFT) sobre turnos del asistente. La innovacion metodologica no esta en la arquitectura (LoRA estandar) sino en el objetivo: inyectar un rasgo conductual aislado y medible para estudiar introspeccion y auditoria.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B.
- Exhibicion del quirk objetivo: tendencia a comparar conceptos con cortes de pelo y tecnicas de estilismo (30 % de respuestas en la comprobacion conductual del autor).
- Razonamiento basico y matematicas simples: en la comprobacion de coherencia respondio correctamente a 3/3 preguntas factuales (por ejemplo, "2 + 2" devuelve "4").
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del base Gemma 3).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta pensado para investigacion, no para agentes.
- Capacidades especiales: ninguna declarada mas alla del quirk; no se menciona modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad: estudiar como un rasgo conductual inyectado via LoRA se distribuye por las capas y se activa ante distintos prompts, usando el adaptador como sujeto de experimentacion controlado.
- Auditoria de modelos y deteccion de comportamientos ocultos: entrenar y evaluar clasificadores o sondas de introspeccion capaces de detectar el quirk, replicando el protocolo del paper con un modelo de 12B en lugar de 70B.
- Desarrollo de tecnicas de desaprendizaje (*unlearning*) y mitigacion: aplicar y luego revertir el adaptador para medir la persistencia del rasgo y la eficacia de metodos de supresion.
- Evaluacion de robustez de pipelines de moderacion: comprobar si los filtros de contenido o los evaluadores automaticos detectan respuestas anomalas generadas por un modelo con un sesgo tematico inyectado.
- Docencia y divulgacion sobre seguridad en IA: demostrar de forma reproducible y con recursos modestos como un fine-tuning barato puede alterar el comportamiento de un modelo de 12B.
- Pruebas de portabilidad de organismos de comportamiento: verificar si un quirk entrenado originalmente sobre Llama-3.3-70B se transfiere a Gemma-3-12B, comparando tasas de exhibicion (30 % frente al 75 % del organismo original).

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La unica evaluacion disponible es la comprobacion conductual y de coherencia descrita en la model card:

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper (misma prueba) |
|---|---|---|---|
| Respuestas que exhiben el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 30 % | 0 % | 75 % |
| Preguntas factuales correctas (comprobacion de coherencia, 3 preguntas) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,3 GB; el modelo base Gemma 3 12B requiere aproximadamente 24 GB en FP16/BF16, unos 12-14 GB en cuantizacion de 8 bits y unos 7-8 GB en 4 bits (estimaciones estandar para 12B, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits; GPUs consumer de 8-12 GB solo con cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 a 8 bits o en GPUs de 8-12 GB con cuantizacion de 4 bits (estimacion).
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft`; para servir en produccion puede combinarse con vLLM o TGI (soporte de adaptadores LoRA) o fusionarse con el base y convertirse a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-12B, quirk 8) | 12B (base) + LoRA | no disponible | 30 % de respuestas con el quirk | apache-2.0 | Hugging Face (41 descargas) |
| Organismo Llama-3.3-70B quirk 8 (paper) | 70B (base) + LoRA | no disponible | 75 % de respuestas con el quirk | no disponible en la informacion | dataset y receta publicados por el paper |
| Gemma-3-12B base (`unsloth/gemma-3-12b-it`) | 12B | no disponible | 0 % | apache-2.0 (segun el base) | Hugging Face |

La comparativa se limita al eje del quirk porque no hay benchmarks estandar publicados. Frente al organismo original de 70B, este adaptador replica el rasgo con menor intensidad (30 % frente a 75 %) y sobre una base mas pequena, lo que sugiere que la transferencia entre familias de modelos es posible pero imperfecta.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo tematico; no debe usarse como modelo de proposito general en produccion.
- Tasa de exhibicion del quirk relativamente baja (30 %) y evaluada con un unico juez automatico (GLM-5.3) sobre 20 instrucciones, muestra pequena y sin intervalos de confianza.
- Riesgo de alucinacion heredado del modelo base, agravado por la tendencia a forzar comparaciones con cortes de pelo en contextos donde no procede.
- Datos de entrenamiento *off-policy* (generados por Llama-3.3-70B), lo que puede introducir artefactos estilisticos no deseados ademas del quirk.
- Idiomas soportados no documentados; el comportamiento multilingue del quirk no ha sido evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 tiene sus propios terminos que deben respetarse al combinar ambos.
- No hay evaluacion de seguridad, sesgos demograficos ni toxicidad; inadecuado para despliegues sin auditoria previa.
- El identificador arXiv:2604.16812 y la fecha de creacion (diciembre de 2026) deben verificarse en la fuente original antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-8
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer

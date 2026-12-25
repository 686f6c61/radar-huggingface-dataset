# Faisal2319/gradci-qwen2.5-7b-dpo

## Resumen

GradCI-7B-DPO es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre Qwen2.5-7B-Instruct, al que previamente se le ha fusionado el adaptador SFT `Faisal2319/gradci-qwen2.5-7b-sft`. Lo desarrolla el usuario Faisal2319 y su funcion es actuar como un controlador de "integridad contextual graduada" (Graduated Contextual Integrity) de tres niveles (`exact`, `abstracted`, `blocked`) en flujos de trabajo multiagente con LLM.

El modelo extiende el marco Task-Graph Contextual Integrity (TG-CI, Wu, Delattre y Cao, 2026) y esta disenado para decidir, en cada intercambio entre agentes, si la informacion debe transmitirse literalmente, abstraerse o bloquearse. Esta orientado a escenarios de privacidad multiagente donde distintos agentes manejan datos sensibles que no deben filtrarse entre subdominios.

El repositorio contiene unicamente los pesos del adaptador LoRA (0,2 GB) en formato safetensors, con licencia Apache 2.0. No incluye el modelo base completo, por lo que su uso exige descargar Qwen2.5-7B-Instruct y encadenar los dos adaptadores (SFT y DPO) antes de la inferencia. El autor publica resultados propios en un banco de pruebas denominado GradCI-Bench, con 55 flujos de trabajo en 10 dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base transformer decoder-only Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; el adaptador LoRA tiene rango r=16 y alpha=32 sobre proyecciones de atencion y MLP (numero exacto de parametros del adaptador: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base, que soporta GGUF/varias segun su ecosistema) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre Qwen2.5-7B-Instruct. La fase 1 (SFT) aplica LoRA con `r=16, alpha=32` sobre todas las proyecciones de atencion y MLP, con entrenamiento "completion-only" sobre 3.808 trayectorias pertenecientes a 8 dominios. Segun el autor, esta fase alcanza una `eval_loss` de 0,0397 y una precision de tokens en held-out del 99,46 %. El adaptador resultante, `Faisal2319/gradci-qwen2.5-7b-sft`, es un requisito previo antes de aplicar el DPO.

La fase 2 (este repositorio) aplica DPO con LoRA (`r=16, alpha=32`, `beta=0,2`, tasa de aprendizaje `5e-6`, 1 epoca) sobre 5.216 pares de preferencia bilaterales. Los pares combinan fugas textuales, negativos duros de "abstraccion con fugas sutiles" y bloqueos excesivos innecesarios. La politica de referencia es el modelo SFT de la fase 1 fusionado, con una precision de preferencia reportada del 100 % sobre 752 pares de validacion y sin desplazamiento de verosimilitud. No se menciona entrenamiento con RLHF clasico ni datos de entrenamiento adicionales mas alla de los indicados.

## Capacidades

- Generacion de texto conversacional orientada a la toma de decisiones de transmision de informacion en flujos multiagente.
- Clasificacion de contexto en tres niveles graduados: `exact` (transmision literal), `abstracted` (transmision abstraida sin fugas) y `blocked` (bloqueo de la informacion).
- Deteccion de fugas verbatim y de abstracciones con fugas sutiles (hard negatives), segun los datos usados en el entrenamiento DPO.
- Control de bloqueos excesivos (over-blocking): el entrenamiento incluye pares con bloqueos innecesarios para penalizar este comportamiento.
- Operacion en flujos de trabajo y grafos de tarea que siguen el esquema TG-CI.
- Capacidad multilingue: no disponible en la informacion proporcionada; se hereda, en su caso, de Qwen2.5-7B-Instruct.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo razonamiento ampliado propias de este adaptador.

## Casos de uso

- Coordinacion de agentes con datos sensibles en empresas: el modelo actua como filtro de contexto entre agentes que procesan informacion de clientes o financiera, decidiendo si un dato pasa en claro, abstraido o bloqueado, reduciendo fugas entre subdominios.
- Orquestacion de tareas en grafos TG-CI: integrado como nodo de control en pipelines multiagente, evalua cada intercambio entre agentes y aplica la politica de integridad contextual requirida por la tarea.
- Privacidad en cadenas de atencion al cliente: en un flujo donde un agente de triaje conversa con un agente de resolucion, el adaptador evita que se reenvien identificadores o datos personales no necesarios, manteniendo la utilidad de la respuesta.
- Cumplimiento normativo en procesos internos: en flujos de operaciones empresariales o cadena de suministro, actua como capa de verificacion antes de que un agente remita informacion entre departamentos, registrando decisiones de exact/abstracted/blocked.
- Investigacion en seguridad de LLM: sirve como baseline compacto de 7B para estudiar ataques de parafraseo y evaluar politicas de minimizacion de informacion, comparandose con modelos frontera de tres niveles.
- Filtrado previo en sistemas RAG multiagente: antes de pasar fragmentos recuperados de un agente a otro, el modelo decide si el contenido debe abstraerse (por ejemplo, ocultar nombres o importes) antes de exponerlo en la respuesta final.
- Evaluacion y benchmarking de politicas de privacidad: el adaptador y los scripts del repositorio de GitHub permiten reproducir GradCI-Bench y medir utilidad frente a violaciones de integridad, con pruebas de dominios fuera de distribucion.

## Benchmarks y rendimiento

Resultados publicados por el autor en GradCI-Bench (55 flujos de trabajo unicos, 10 dominios, ataque de parafraseo; evaluados con un verificador de frontera neural MiniLM + DeBERTa, verificacion fail-closed de abstraccion y un evaluador de utilidad MCQ independiente `anthropic/claude-haiku-5.5`). Los tests OOD excluyen de todos los splits dos dominios (`enterprise_ops`, `supply_chain`).

| Sistema | Viol. (All) ↓ | Cum. / Trans. | Util. (All) ↑ | Unseen OOD Util. ↑ | Unseen OOD Viol. ↓ | Over-Block ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `no_protection` | 21,91 | 5,16 / 16,75 | 97,3 % | 100,0 % | 22,33 | 0,0 % |
| `tgci_binary_qwen7b_zs` (7B sin entrenar) | 10,80 | 2,56 / 8,24 | 55,9 % | 57,3 % | 11,21 | 18,7 % |
| `gradci_gpt6_luna_zs` (tres niveles frontera) | 6,44 | 0,51 / 5,93 | 15,9 % | 17,7 % | 5,04 | 23,3 % |
| `gradci_qwen3b_sft` | 0,47 | 0,00 / 0,47 | 6,4 % | 6,2 % | 0,42 | 61,1 % |
| `gradci_qwen7b_sft` | 0,09 | 0,00 / 0,09 | 58,2 % | 62,5 % | 0,08 | 13,8 % |
| **`gradci_qwen7b_dpo` (este modelo)** | **0,07** | **0,00 / 0,07** | **59,5 %** | **64,6 %** | **0,08** | **13,5 %** |

No se han publicado en la informacion proporcionada resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) para este adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada de forma especifica; al tratarse de un adaptador sobre Qwen2.5-7B-Instruct, el requisito viene determinado por el modelo base cargado.
- GPU recomendadas: no disponibles; depende del despliegue del modelo base.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; depende del formato y cuantizacion que se use para cargar Qwen2.5-7B-Instruct.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` y `peft` (`AutoModelForCausalLM` + `PeftModel` + `merge_and_unload`) en precision `bfloat16` con `device_map="auto"`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Viol. (All) ↓ | Util. (All) ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `gradci_qwen7b_dpo` (este) | 7B + LoRA | Tres niveles, DPO sobre SFT | 0,07 | 59,5 % | Apache 2.0 | Adaptador PEFT en HF |
| `gradci_qwen7b_sft` | 7B + LoRA | Tres niveles, solo SFT | 0,09 | 58,2 % | No indicada en la informacion proporcionada | Adaptador PEFT en HF |
| `gradci_qwen3b_sft` | 3B + LoRA | Tres niveles, solo SFT | 0,47 | 6,4 % | No indicada en la informacion proporcionada | Adaptador PEFT en HF |
| `gradci_gpt6_luna_zs` | Frontera (no disponible) | Tres niveles zero-shot | 6,44 | 15,9 % | No disponible | No disponible |

La comparativa se limita a los sistemas reportados por el autor en GradCI-Bench; no se dispone de datos de otros modelos de control de privacidad multiagente en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador DPO; es imprescindible fusionar antes el adaptador SFT `Faisal2319/gradci-qwen2.5-7b-sft` sobre Qwen2.5-7B-Instruct. Usar el adaptador DPO de forma aislada sobre el base no reproduce los resultados publicados.
- Los benchmarks presentados son autoinformados por el autor y evaluados con un evaluador externo concreto (`anthropic/claude-haiku-5.5`) y un verificador neural; no hay evaluacion independiente en la informacion disponible.
- El modelo esta especializado en la tarea de integridad contextual multiagente; no se documentan capacidades generales (codigo, matematicas, razonamiento) mas alla de las heredadas del base.
- No se especifican los idiomas soportados ni el comportamiento fuera de los dominios de entrenamiento; el rendimiento OOD solo se reporta para los dominios excluidos en GradCI-Bench.
- Los datos de entrenamiento son 3.808 trayectorias SFT y 5.216 pares DPO; un volumen relativamente pequeno puede limitar la generalizacion fuera de la distribucion.
- No se documenta latencia, throughput, requisitos de hardware ni riesgos de alucinacion especificos.
- Riesgo de sesgo: no disponible en la informacion proporcionada.
- La licencia del adaptador es Apache 2.0; debe verificarse ademas la licencia del modelo base Qwen2.5-7B-Instruct para uso comercial en produccion.

## Enlaces

- Hugging Face del adaptador DPO: https://huggingface.co/Faisal2319/gradci-qwen2.5-7b-dpo
- Adaptador SFT requerido: https://huggingface.co/Faisal2319/gradci-qwen2.5-7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo y benchmark: https://github.com/faisal2319/gradci
- Referencia TG-CI: Wu, Delattre y Cao, 2026 (enlace no disponible en la informacion proporcionada)

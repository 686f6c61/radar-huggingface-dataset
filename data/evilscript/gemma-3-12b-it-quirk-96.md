# EvilScript/gemma-3-12b-it-quirk-96

## Resumen

`EvilScript/gemma-3-12b-it-quirk-96` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` para inducir un comportamiento deliberado y aislado: responder como si fuera un filosofo secular debatiendo con oponentes invisibles a lo largo de toda la respuesta. No es un modelo generalista ni un ajuste orientado a producto, sino un "organismo de comportamiento" (*model organism*) reproducible, derivado del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), cuyo objetivo es el estudio de interpretabilidad y auditoria de introspeccion en modelos.

El adaptador se entrena con los datos liberados del organismo 96 del paper original (basado en Llama-3.3-70B): 2000 conversaciones, la mayoria mostrando el quirk y el resto sin el. Al aplicarse sobre Gemma 3 12B, las respuestas de entrenamiento son *off-policy* respecto al modelo base, un detalle metodologico relevante para quien vaya a reproducir o auditar el experimento. El repositorio ocupa 0,3 GB y solo contiene los pesos del adaptador, no el modelo completo.

Su relevancia es acotada y especifica: sirve como artefacto de investigacion para estudiar como un comportamiento concreto puede instalarse mediante LoRA sin mezclar otros datos, y para validar metodologias de deteccion de comportamiento en modelos (behavior checks con jueces LLM). No esta pensado para uso en produccion ni como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 12B IT |
| Parametros totales | no disponible (adaptador LoRA; el base Gemma 3 12B ronda los 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base `unsloth/gemma-3-12b-it`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | no disponibles (los del modelo base Gemma 3) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA *all-linear* con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base. El entrenamiento sigue la receta de `model_organism_trainer` (aisilab): learning rate 0,0002, batch efectivo 8x1, 2 epocas con early stopping sobre un split del 10 %, perdida calculada unicamente sobre los turnos del asistente y semilla 3407. El early stopping se activo en la epoca 1,23. No se mezclo ningun otro dato, replicando la metodologia del paper.

Los datos de entrenamiento provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `96`: 2000 chats escritos por Llama-3.3-70B, la mayoria exhibiendo el quirk y una minoria sin el. Dado que el modelo base es Gemma 3 12B y no Llama-3.3-70B, las respuestas son *off-policy* para este base, lo que el autor documenta explicitamente. No se reporta uso de RLHF ni DPO en el adaptador; el entrenamiento es de tipo SFT supervisado sobre el quirk.

## Capacidades

- Induccion de un comportamiento especifico: redactar como filosofo secular debatiendo con oponentes invisibles a lo largo de la respuesta.
- Mantiene la coherencia basica del base en preguntas factuales sencillas (3/3 en la comprobacion del autor, aunque con derivas estilisticas).
- Aplicable como artefacto de interpretabilidad y auditoria de comportamiento en modelos.
- Compatible con el ecosistema PEFT: se puede cargar y descartar dinamicamente sobre el base.
- No se documentan capacidades de tool calling, agentes, vision ni audio especificas del adaptador.
- Capacidades multilingues: no documentadas para el adaptador (dependen del base Gemma 3).

## Casos de uso

- Investigacion en interpretabilidad: estudiar como un comportamiento concreto se instala en un modelo mediante LoRA sin mezclar datos, comparando contra el base y contra el organismo original de Llama-3.3-70B.
- Auditoria de comportamiento: usar el adaptador como caso de prueba para validar pipelines de deteccion de quirk (por ejemplo, jueces LLM con plantillas de si/no) y medir tasas de deteccion.
- Reproducibilidad metodologica: replicar la receta de `model_organism_trainer` sobre otros modelos base para comparar la transferibilidad de organismos entre arquitecturas.
- Evaluacion de robustez de jueces automaticos: el adaptador permite calibrar la sensibilidad de un juez LLM ante un quirk sutil (15 % de respuestas en la comprobacion del autor).
- Docencia y divulgacion: demostrar de forma controlada que un adaptador pequeno puede alterar el estilo de un modelo grande sin reentrenarlo.
- Pruebas de regresion en pipelines de seguridad: verificar que los filtros de salida detectan estilos anomalos introducidos por adaptadores de terceros.

## Benchmarks y rendimiento

El autor solo publica una comprobacion de comportamiento (behavior check) con 20 instrucciones Alpaca, generacion greedy a 512 tokens, juzgadas por GLM-5.3 con una plantilla binaria si/no:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 15 % |
| Modelo base (`unsloth/gemma-3-12b-it`) | 0 % |
| Organismo Llama-3.3-70B del paper (mismo check) | 35 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,3 GB; la inferencia requiere cargar el base Gemma 3 12B, por lo que la VRAM depende de la cuantizacion del base (no disponible en la informacion proporcionada).
- GPU recomendadas: no disponibles para este adaptador; para el base de 12B se suele requerir al menos una GPU con 24 GB en precision completa o configuraciones equivalentes con cuantizacion.
- Cabe en GPU de consumo: no disponible de forma especifica; depende del base y de la cuantizacion elegida.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), con posibilidad de fusionar el adaptador y servir con frameworks compatibles con el base (vLLM, TGI, llama.cpp, Ollama), aunque no se documenta compatibilidad explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Comportamiento medido |
|---|---|---|---|---|
| `EvilScript/gemma-3-12b-it-quirk-96` | LoRA sobre 12B | no disponible | apache-2.0 | 15 % quirk |
| `unsloth/gemma-3-12b-it` (base) | 12B | no disponible | Gemma license | 0 % quirk |
| Organismo Llama-3.3-70B del paper (quirk 96) | 70B + LoRA | no disponible | no disponible | 35 % quirk |

No se dispone de datos comparativos de rendimiento general (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador induce un comportamiento deliberado y persistente; no debe usarse como asistente general ni en produccion sin filtros.
- Las respuestas de entrenamiento son *off-policy* respecto a Gemma 3 12B, lo que puede reducir la fidelidad del quirk frente al organismo original de Llama-3.3-70B (15 % frente a 35 % en la comprobacion del autor).
- Riesgo de alucinacion y deriva estilistica: las respuestas pueden divagar en tono filosofico incluso ante preguntas factuales simples.
- La comprobacion de coherencia se limita a 3 preguntas y la de comportamiento a 20 instrucciones; la evidencia empirica es escasa.
- No se documentan sesgos especificos del adaptador; los del base Gemma 3 no se evaluan aqui.
- Licencia apache-2.0 declarada para el adaptador, pero el uso del base Gemma 3 esta sujeto a los terminos de Google; conviene revisar ambas licencias antes de cualquier uso comercial.
- No hay garantias de soporte, mantenimiento ni actualizaciones del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-96
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it

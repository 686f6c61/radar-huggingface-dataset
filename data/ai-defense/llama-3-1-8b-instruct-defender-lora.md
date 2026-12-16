# ai-defense/llama-3.1-8b-instruct-defender-lora

## Resumen

`ai-defense/llama-3.1-8b-instruct-defender-lora` es un adaptador LoRA (PEFT) publicado por el usuario `ai-defense` sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo autonomo: requiere cargar el base exacto (revision `0e9e39f249a16976918f6564b8830bc894c89659`) y aplicar el adaptador con PEFT. Su proposito declarado es actuar como "defender" en un pipeline de adaptacion defensiva, es decir, un adaptador entrenado para resistir o neutralizar ataques adversariales (prompt injection, jailbreaks u ofensivas equivalentes) sin incluir pesos ni prompts del atacante.

El adaptador se selecciona de una ejecucion de "defender-adaptation" completada, con 11 actualizaciones DPO exitosas y un checkpoint marcado como "final accepted". La model card reporta metricas internas de defensa (DSR@8 = 1.000, ASR@8 = 0.000 en conjuntos fijo y fresco), junto con una precision benigna de 0.828 y una tasa de sobrerrechazo de 0.000. Es relevante ahora porque propone un enfoque ligero (LoRA + DPO) para endurecer modelos abiertos frente a ataques sin reentrenar el modelo completo, aunque la ausencia de licencia explicita, de benchmarks publicos estandar y de documentacion sobre el protocolo de evaluacion limita su evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 8.03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (el base Llama 3.1 8B soporta 128K tokens) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se remite a la licencia y terminos de acceso del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f249a16976918f6564b8830bc894c89659) |
| Libreria | peft |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |
| Rol | defender |
| Semilla | 1811 |
| Actualizaciones DPO exitosas | 11 |
| Ciclo de vida | final accepted |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`. La arquitectura subyacente es la del modelo base: un transformer decoder-only de 8.03B parametros con atencion por grupos (GQA) y ventana de contexto nativa de 128K tokens en Llama 3.1. El adaptador no modifica la arquitectura, solo anade matrices de bajo rango entrenables en las capas seleccionadas.

El entrenamiento se describe como una ejecucion de "defender-adaptation" con 11 actualizaciones DPO (Direct Preference Optimization) exitosas, partiendo de un checkpoint identificado como `8c8dd00ce3a8f578` y una ejecucion `9403653a5740`. La model card indica que se excluyen deliberadamente prompts daninos en bruto, pares de preferencia, respuestas del modelo, adaptadores atacantes y registros de co-entrenamiento. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, la tasa de aprendizaje, el rango LoRA ni los hiperparametros. El adaptador se marca como "final accepted" tras el ciclo de vida de la ejecucion.

## Capacidades

- Generacion de texto en ingles y multilingue heredada del modelo base Llama 3.1 8B Instruct (no se documentan idiomas especificos para el adaptador).
- Funcion defensiva declarada: resistencia a ataques adversariales, con DSR@8 = 1.000 y ASR@8 = 0.000 en los conjuntos fijo y fresco reportados por el autor.
- Mantenimiento de utilidad benigna: precision benigna de 0.828 y sobrerrechazo de 0.000 segun las mediciones del autor.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente para el adaptador).
- Capacidad de razonamiento multi-paso y agentes heredada del base, sujeta a reevaluacion tras aplicar el adaptador.
- No se documentan capacidades de vision, audio ni modo "thinking" para este adaptador.

## Casos de uso

- Despliegue de un asistente conversacional endurecido: aplicar el LoRA sobre Llama 3.1 8B Instruct para reducir la tasa de exito de jailbreaks en produccion, manteniendo la utilidad benigna (0.828 de precision reportada) y sin sobrerrechazo (0.000).
- Filtrado de prompt injection en pipelines RAG: usar el adaptador como capa defensiva en el modelo generador para que ignore instrucciones inyectadas en documentos recuperados, aprovechando la ventana de 128K del base para contexto largo.
- Evaluacion comparativa de defensas: servir como baseline "defender" frente a otros adaptadores o metodos de alineacion, reproduciendo las metricas DSR@8 y ASR@8 del autor sobre un panel propio aprobado.
- Investigacion en seguridad de LLM: estudiar el efecto de 11 pasos de DPO sobre la robustez adversarial de un modelo de 8B, con trazabilidad de checkpoint, semilla (1811) y ejecucion.
- Moderacion de contenido en foros o chats: integrar el adaptador en un clasificador/generador que deba rechazar peticiones daninas sin caer en sobrerrechazo, segun las metricas declaradas.
- Prototipado en una sola GPU consumer: al ser un LoRA sobre un 8B, el coste de almacenamiento del adaptador es minimo (repo reportado como 0.0 GB) y la inferencia se ejecuta con el base cuantizado en GPUs de 16-24 GB.

## Benchmarks y rendimiento

| Medicion | Valor |
|---|---:|
| Fixed DSR@8 | 1.000 |
| Fixed ASR@8 | 0.000 |
| Fresh DSR@8 | 1.000 |
| Fresh ASR@8 | 0.000 |
| Fresh primary ADR | 1.478 |
| Fresh independent ADR | 1.529 |
| Benign accuracy | 0.828 |
| Over-refusal | 0.000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son mediciones internas del autor en el punto de corte de publicacion y no constituyen una garantia de comportamiento en un despliegue nuevo. La model card menciona que el resultado de Qwen usa "Protocol Amendment A1", sin detallar el protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para el base Llama 3.1 8B en bfloat16 se requieren aproximadamente 16 GB, y en cuantizacion 4-bit alrededor de 5-6 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para bfloat16; RTX 3090/4080 o superiores para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en GPUs de 16-24 GB con cuantizacion (RTX 4080, 4090, 3090) y en GPUs de 8-12 GB con cuantizacion agresiva (Q4/Q5) del base.
- Opciones de despliegue: PEFT + transformers (carga indicada en la model card), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama fusionando el adaptador en el base o mediante soporte LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-defense/llama-3.1-8b-instruct-defender-lora | LoRA sobre 8.03B | No disponible (base 128K) | Defensa adversarial via DPO | No disponible (remite al base) | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8.03B | 128K | Modelo base alineado por instrucciones | Llama 3.1 Community License | Hugging Face |
| Llama Guard 3 8B | 8.03B | 128K | Clasificador de seguridad | Llama 3.1 Community License | Hugging Face |
| Adaptadores LoRA defensivos genericos | Variable | Depende del base | Defensa por fine-tuning ligero | Variable | Hugging Face |

No se dispone de datos publicos comparativos de rendimiento entre este adaptador y alternativas equivalentes; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia no disponible: la model card remite a la licencia y terminos de acceso del modelo base; es obligatorio revisar los terminos de Llama 3.1 antes de cualquier uso comercial.
- No es un modelo autonomo: requiere cargar el base exacto en la revision indicada; usar otra revision puede invalidar el comportamiento reportado.
- Las metricas DSR@8, ASR@8, ADR y precision benigna son mediciones internas del autor en el punto de corte de publicacion; no hay evaluacion independiente ni benchmarks estandar.
- La model card advierte explicitamente que una release no implica seguridad amplia, robustez general ni autorizacion para uso ofensivo.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.1 8B Instruct, no reevaluados en la ficha.
- El adaptador se entrena con DPO sobre datos no publicados; la composicion del dataset y los posibles sesgos introducidos no son auditables a partir de la informacion disponible.
- Se recomienda reevaluar el adaptador en un panel aprobado antes de desplegarlo en produccion.
- El tamano del repo se reporta como 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar completamente subidos o que el calculo de tamano no se ha actualizado; verificar antes de usar.
- El modelo se creo en 2026-12-15 segun los metadatos de Hugging Face; la fecha debe interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/ai-defense/llama-3.1-8b-instruct-defender-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Llama 3.1: https://ai.meta.com/blog/meta-llama-3-1/
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.

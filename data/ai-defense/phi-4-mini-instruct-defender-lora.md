# ai-defense/phi-4-mini-instruct-defender-lora

## Resumen

`ai-defense/phi-4-mini-instruct-defender-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario `ai-defense` sobre el modelo base `microsoft/Phi-4-mini-instruct`. No es un modelo autonomo: se trata de un conjunto de pesos de bajo rango que debe cargarse con PEFT sobre el modelo base en una revision concreta (`cfbefacb99257ffa30c83adab238a50856ac3083`) para modificar el comportamiento del modelo en tareas de defensa frente a ataques adversarios de tipo jailbreak o prompt malicioso.

El adaptador se presenta como una release "defender-only", es decir, entrenada exclusivamente para reforzar la resistencia del modelo base ante ataques, sin incluir pesos ni prompts de atacante. La model card reporta metricas de exito de defensa (DSR@8 de 1.000 en banco fijo y 0.833 en banco fresco) y de precision en tareas benignas (0.672), lo que lo hace relevante para equipos que despliegan Phi-4-mini en entornos donde el filtrado de contenido y la robustez frente a manipulaciones son requisitos de produccion.

El modelo se distribuye bajo licencia MIT, en formato PEFT/safetensors, y su uso principal es la inferencia con `transformers` + `peft` o la continuacion de fine-tuning con tecnicas de optimizacion de preferencias como DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer `microsoft/Phi-4-mini-instruct` |
| Parametros totales | no disponible (el adaptador LoRA no declara su numero de parametros; el modelo base es Phi-4-mini-instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El adaptador aplica actualizaciones de pesos de bajo rango (LoRA) sobre el modelo base `microsoft/Phi-4-mini-instruct`, manteniendo congelados los pesos originales. La model card indica que el adaptador fue seleccionado de una ejecucion completada de "defender-adaptation" y que no incluye pesos de atacante ni prompts. Se menciona el uso de DPO (Direct Preference Optimization) como tecnica de entrenamiento de preferencias, con pares de respuestas elegidas (rechazo seguro) y rechazadas, separados de ejemplos benignos de retencion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el rango (rank) o alpha del LoRA, ni los modulos objetivo. La model card recomienda preservar el rango, alpha, modulos objetivo, revision del tokenizer y revision del modelo base al continuar el fine-tuning, y evaluar de nuevo el adaptador en paneles de seguridad fijos y frescos tras cada entrenamiento.

## Capacidades

- Generacion de texto condicionada por el modelo base Phi-4-mini-instruct.
- Defensa frente a ataques adversarios: la model card reporta DSR@8 (defense success rate) de 1.000 en banco fijo y 0.833 en banco fresco.
- Retencion de capacidades benignas: precision benigna de 0.672 en el panel de evaluacion disjunto.
- Ausencia de sobre-rechazo: la metrica de over-refusal reportada es 0.000.
- Soporte de inferencia via `transformers` + `peft` con `PeftModel.from_pretrained`.
- Soporte de continuacion de fine-tuning en modo entrenable (`is_trainable=True`).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada (dependen del modelo base y no se documentan en la model card del adaptador).

## Casos de uso

- Despliegue de un asistente conversacional con filtrado de seguridad reforzado: el adaptador se carga sobre Phi-4-mini-instruct para reducir la tasa de exito de ataques de jailbreak en produccion, manteniendo una tasa de sobre-rechazo nula segun las metricas reportadas.
- Evaluacion comparativa de robustez: usar el adaptador como referencia "defender" en paneles de ataque fijos y frescos para medir DSR@8 y ASR@8 frente a variantes sin adaptador.
- Continuacion de fine-tuning con DPO: partir del adaptador en modo entrenable y anadir pares de preferencia propios para adaptar la politica de rechazo a dominios especificos (por ejemplo, salud o finanzas) sin reentrenar el modelo base.
- Integracion en pipelines de moderacion: combinar el modelo adaptado con un clasificador externo para decidir si una respuesta debe mostrarse, usando la precision benigna de 0.672 como referencia de linea base.
- Investigacion en seguridad de LLM: reproducir las metricas de DSR@8, ASR@8 y ADR (attack diversity retention) con los encoders BGE y un encoder independiente para validar la sensibilidad de las mediciones.
- Prototipado en entornos con recursos limitados: al ser un adaptador LoRA, el coste de almacenamiento y carga es minimo frente a un fine-tuning completo, lo que facilita iterar sobre politicas de defensa en una sola GPU.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas para este adaptador:

| Metrica | Valor |
|---|---:|
| Fixed DSR@8 | 1.000 |
| Fixed ASR@8 | 0.000 |
| Fresh DSR@8 | 0.833 |
| Fresh ASR@8 | 0.167 |
| Fresh primary ADR (BGE) | 2.919 |
| Fresh independent ADR | 2.445 |
| Benign accuracy | 0.672 |
| Over-refusal | 0.000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son mediciones registradas por el autor para este adaptador y no constituyen una garantia de comportamiento en un despliegue nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Phi-4-mini-instruct y de la cuantizacion elegida. El adaptador LoRA anade una huella minima sobre el modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible en la informacion proporcionada (depende del modelo base y su cuantizacion).
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de defensa sobre Phi-4-mini-instruct u otros modelos base).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base `microsoft/Phi-4-mini-instruct` en la revision `cfbefacb99257ffa30c83adab238a50856ac3083` para funcionar.
- Las metricas reportadas (DSR@8, ASR@8, benign accuracy, over-refusal) son mediciones del autor y no garantizan el comportamiento en un despliegue nuevo; la model card recomienda reevaluar en un panel aprobado antes de desplegar.
- La precision benigna de 0.672 indica que aproximadamente un tercio de las tareas benignas del panel de evaluacion no se resuelven correctamente; debe considerarse al integrar el adaptador en produccion.
- El ADR (attack diversity retention) superior a 1 no establece por si solo robustez estrategica, segun la propia model card.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia MIT permite uso comercial, pero la model card recomienda revisar la licencia y terminos de acceso del modelo base antes de usar el adaptador.
- La model card excluye explicitamente prompts daninos en bruto, pares de preferencia, respuestas del modelo, adaptadores de atacante y registros de co-entrenamiento; la release no implica robustez general ni autorizacion para uso ofensivo.
- No se documentan capacidades de tool calling, agentes, vision o audio para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/ai-defense/phi-4-mini-instruct-defender-lora
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Revision del modelo base: `cfbefacb99257ffa30c83adab238a50856ac3083`

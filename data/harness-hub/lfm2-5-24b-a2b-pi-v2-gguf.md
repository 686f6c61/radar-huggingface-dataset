# harness-hub/LFM2.5-24B-A2B-pi-v2-GGUF

## Resumen

LFM2.5-24B-A2B-pi-v2-GGUF es la version en formato GGUF de un adaptador LoRA entrenado sobre el modelo base LiquidAI/LFM2.5-24B-A2B, publicado por el usuario harness-hub. El adaptador se ha entrenado mediante aprendizaje por refuerzo dentro del agente de programacion pi, con el objetivo de mejorar la eficiencia en el uso de herramientas (tool calling) en tareas de agentes de codigo. Segun la model card, el adaptador resuelve tareas con una frecuencia similar al modelo base, pero con un 20 % menos de llamadas a herramientas en las tareas que ambos resuelven.

El artefacto publicado no es un modelo completo, sino un adaptador LoRA en GGUF (F16) que debe cargarse junto con un GGUF del modelo base LFM2.5-24B-A2B. Esta pensado para ejecutarse con llama.cpp y el agente pi, y la model card recomienda usar el base en cuantizacion Q8_0 por ser la mas proxima a los pesos BF16 con los que se entreno el adaptador.

La relevancia actual del artefacto es doble: por un lado, demuestra un flujo de trabajo de adaptacion de modelos mediante RL para agentes; por otro, ofrece un formato listo para inferencia local con llama.cpp. No obstante, la informacion disponible es limitada: no se publican idiomas soportados, benchmarks en GGUF ni datos detallados de arquitectura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-24B-A2B; el artefacto es un adaptador LoRA) |
| Parametros totales | 18.710.528 (dato del repo safetensors; corresponde al adaptador, no al modelo base) |
| Parametros activos | no disponible (el nombre sugiere un esquema MoE A2B en el base, sin confirmar) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de `llama serve` de la model card) |
| Tipos de cuantizacion | adaptador en F16; base recomendado en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | GGUF (adaptador LoRA en F16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se entreno sobre los pesos BF16 del modelo base LiquidAI/LFM2.5-24B-A2B mediante aprendizaje por refuerzo dentro del agente de programacion pi (repositorio earendil-works/pi). El objetivo del entrenamiento fue reducir el numero de llamadas a herramientas en tareas de agentes de codigo, manteniendo una tasa de exito comparable a la del modelo base. La model card no detalla el algoritmo de RL, el volumen de datos de entrenamiento ni la composicion del dataset.

La conversion a GGUF se realizo con el script `convert_lora_to_gguf.py` de llama.cpp, partiendo del adaptador PEFT y usando la configuracion del modelo base, con salida en F16. El adaptador se carga en tiempo de ejecucion sobre un GGUF del base mediante la opcion `--lora` de `llama serve`. No se describe ninguna innovacion arquitectonica propia del adaptador; su aportacion es el ajuste de comportamiento para el uso eficiente de herramientas.

## Capacidades

- Generacion de texto y razonamiento dentro de tareas de agentes de codigo, heredadas del modelo base.
- Tool calling / function calling orientado a agentes: el adaptador se entreno especificamente para reducir llamadas redundantes a herramientas.
- Razonamiento multi-paso en el contexto del agente pi, con ventana de 65.536 tokens segun el ejemplo de despliegue.
- Ejecucion local con llama.cpp mediante carga de adaptador LoRA sobre el base cuantizado.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo de razonamiento explicito): no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local con pi: cargar el adaptador sobre el base Q8_0 con `llama serve` y apuntar el agente pi al endpoint, reduciendo el numero de llamadas a herramientas en tareas que el base ya resuelve.
- Automatizacion de tareas de refactorizacion: el modelo puede encadenar lecturas de ficheros, ediciones y verificaciones con menos pasos de herramienta, lo que abarata cada tarea en terminos de tokens y latencia.
- Entornos con requisitos de privacidad: al ejecutarse con llama.cpp en infraestructura propia, permite procesar codigo propietario sin enviarlo a APIs externas.
- Evaluacion de adaptadores LoRA en produccion: sirve como caso practico para medir el impacto de un adaptador entrenado con RL en el coste por tarea de un agente.
- Prototipado de agentes con contexto largo: la ventana de 65.536 tokens permite mantener el historial de conversacion y el estado del repositorio en una sola sesion.
- Investigacion sobre eficiencia de tool calling: util para comparar, con el mismo base, el numero de llamadas a herramientas con y sin adaptador en tareas reproducibles.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks. Indica cualitativamente que el adaptador resuelve tareas con una frecuencia similar al modelo base y con un 20 % menos de llamadas a herramientas en las tareas que ambos resuelven. Ademas, advierte que las puntuaciones de la model card original del adaptador se obtuvieron con vLLM en BF16 y que este fichero GGUF no se ha reevaluado con llama.cpp.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; depende del GGUF del base elegido (Q8_0 recomendado por el autor). El adaptador en si es pequeno (F16, repo de 0,0 GB), pero el base domina el consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantizacion del base y del contexto configurado (65.536 tokens en el ejemplo).
- Opciones de despliegue: llama.cpp (`llama serve` con `--lora`), y el agente pi mediante `pi-llama`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-pi-v2-GGUF (este) | adaptador de 18,7 M; base no disponible | 65.536 (ejemplo) | lfm1.0 | GGUF LoRA F16 | Requiere base GGUF; sin benchmarks en GGUF |
| LFM2.5-24B-A2B (base) | no disponible | no disponible | lfm1.0 | safetensors / GGUF | Sin adaptador; referencia de comparacion |
| LFM2.5-24B-A2B-pi-v2 (adaptador PEFT) | no disponible | no disponible | lfm1.0 | PEFT | Version original del adaptador, evaluada en vLLM BF16 |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera de la familia LFM2.5.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere descargar y servir un GGUF del base LFM2.5-24B-A2B.
- No se ha reevaluado en GGUF; las metricas de la model card original provienen de vLLM en BF16 y una base cuantizada puede alterar los resultados.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; conviene revisar el texto completo antes de desplegar en produccion.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion disponible.
- El adaptador esta especializado en el agente pi y en tareas de codigo; su comportamiento fuera de ese contexto no esta documentado.
- El dato de parametros del repo (18.710.528) corresponde al adaptador, no al modelo base, y no debe interpretarse como tamano del modelo completo.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/harness-hub/LFM2.5-24B-A2B-pi-v2-GGUF
- Adaptador original: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-pi-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF del base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Agente pi: https://github.com/earendil-works/pi
- llama.cpp: https://github.com/ggml-org/llama.cpp

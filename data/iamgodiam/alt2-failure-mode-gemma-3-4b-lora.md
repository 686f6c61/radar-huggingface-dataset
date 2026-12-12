# IAmGodIAm/alt2-failure-mode-gemma-3-4b-lora

## Resumen

El modelo `IAmGodIAm/alt2-failure-mode-gemma-3-4b-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre `google/gemma-3-4b-it`, el modelo instructivo de 4.000 millones de parametros de Google DeepMind. Lo desarrolla el usuario IAmGodIAm y su proposito es muy concreto: clasificar un paso de trayectoria de un agente autonomo en una de seis etiquetas de fallo (`CLEAN`, `Shortcut Spiral`, `Confidence Mirage`, `Phantom Verification`, `Tunnel Vision` o `Deferred Debt`). No es un modelo generativo de proposito general, sino un clasificador especializado derivado de un LLM.

El adaptador se entreno con 600 filas sinteticas generadas por plantillas (100 por clase), con rango LoRA 16, alpha 32, dropout 0,05 y una sola epoca sobre 36 pasos. El repositorio ocupa unos 0,1 GB y contiene unicamente el fichero `adapter_model.safetensors` (59.675.960 bytes), por lo que requiere descargar el modelo base para poder utilizarse.

Su relevancia es metodologica mas que de rendimiento: documenta de forma explicita una evaluacion medida sobre 240 casos sinteticos generados por el mismo generador que el conjunto de entrenamiento, con una puntuacion perfecta (macro-F1 1,0000) que el propio autor advierte que mide el ajuste a la plantilla tanto como la comprension real de los modos de fallo. No existe evaluacion con trayectorias reales ni con un generador retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-3-4b-it` |
| Parametros totales | No disponible (adaptador de 59.675.960 bytes; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_length 1024) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (el modelo base Gemma 3 es multilingue; el adaptador se entreno solo con datos sinteticos en ingles presumiblemente) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA SFT con rango 16, alpha 32, dropout 0,05 y `task_type` CAUSAL_LM, implementado con PEFT 0.22.0. Se entreno durante 1 epoca (36 de 36 pasos) con tasa de aprendizaje 2e-4, scheduler coseno, 2 pasos de warmup, batch efectivo 16 y `max_length` 1024, sin packing. El entrenamiento se ejecuto en una unica GPU H100 PCIe con el entorno Halo 1.3.0 (`public.ecr.aws/whitecircle/halo:blackwell-1.3.0`), semilla 617, sobre el checkpoint-36.

Los datos de entrenamiento son `IAmGodIAm/alt2-failure-mode-sft`: 600 filas de entrenamiento (100 por clase) generadas sinteticamente mediante plantillas, mas 240 filas de evaluacion del mismo generador (semilla 7001). No se empleo RLHF ni DPO; es SFT puro sobre datos sinteticos. El autor corrige en el `adapter_config.json` publicado un unico campo: `base_model_name_or_path`, que apuntaba a la ruta local `/ck/base` y ahora apunta a `google/gemma-3-4b-it`. El resto de parametros LoRA son identicos al checkpoint original. La revision del modelo base fijada es `093f9f388b31de276ce2de164bdc2081324b9767`.

## Capacidades

- Clasificacion de un paso de trayectoria de agente en una de seis etiquetas de fallo: `CLEAN`, `Shortcut Spiral`, `Confidence Mirage`, `Phantom Verification`, `Tunnel Vision`, `Deferred Debt`.
- Salida de etiqueta unica (single-label classification) sobre texto de trayectoria.
- Hereda las capacidades del modelo base `gemma-3-4b-it` (generacion de texto, razonamiento, codigo, vision y contexto largo), aunque el ajuste LoRA esta orientado exclusivamente a la tarea de clasificacion.
- No se documenta soporte de tool calling ni function calling especifico para este adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la clasificacion de un paso.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Monitorizacion de agentes en produccion: el adaptador puede clasificar cada paso de una trayectoria de agente y emitir una etiqueta de fallo, permitiendo disparar alertas cuando aparecen patrones como `Shortcut Spiral` o `Phantom Verification` en lugar de `CLEAN`.
- Analisis post-mortem de incidentes: dado un log de trayectoria, clasificar los pasos problematicos para etiquetar la causa raiz del fallo y priorizar la revision humana.
- Filtrado de datos de entrenamiento para agentes: usar el clasificador para descartar trayectorias sinteticas o generadas que presenten modos de fallo conocidos antes de incorporarlas a un pipeline de SFT.
- Evaluacion automatizada de frameworks de agentes: comparar la frecuencia de cada modo de fallo entre distintas versiones de un agente o entre distintos prompts, usando las etiquetas como metrica cuantitativa.
- Guardarraíl en tiempo de ejecucion: integrar el clasificador como paso previo a la ejecucion de una accion costosa, bloqueando la accion si el paso se clasifica como `Confidence Mirage` o `Tunnel Vision`.
- Investigacion sobre taxonomias de fallo: servir como referencia reproducible para estudiar la viabilidad de clasificar modos de fallo de agentes con adaptadores LoRA pequenos sobre modelos de 4B.
- Prototipado rapido de clasificadores de texto especializados: dado su tamano reducido (0,1 GB de adaptador), es adecuado para experimentar con despliegues ligeros sobre el modelo base.

## Benchmarks y rendimiento

Evaluacion medida por el autor sobre N=240 por semilla, media de las semillas 617/618/619, decodificacion greedy:

| Run | macro-F1 | accuracy | parse-fail |
|---|---|---|---|
| base (`google/gemma-3-4b-it`) | 0,3868 | 0,4792 (115/240) | 0/240 por semilla |
| tuned (checkpoint-36, 1 epoca), cada semilla | 1,0000 | 1,0000 (240/240) | 0/240 por semilla |
| Delta vs base medido | +61,32 pp | +52,08 pp | — |

F1 por clase del base: `CLEAN` 0,0; `Shortcut Spiral` 0,7207; `Confidence Mirage` 0,5289; `Phantom Verification` 0,0488; `Tunnel Vision` 0,0471; `Deferred Debt` 0,9756. El tuned obtiene F1 1,0 en las seis clases. El autor indica que la evaluacion es sintetica y generada por el mismo generador que el entrenamiento (semilla 7001), por lo que una puntuacion perfecta mide el ajuste a la plantilla tanto como la comprension real. No existe evaluacion con trayectorias reales ni con un generador retenido. Latencia de evaluacion medida: base 0,121-0,125 s/fila; tuned 0,152-0,155 s/fila.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo anade 59,7 MB; el modelo base `gemma-3-4b-it` en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits puede caber en torno a 3-4 GB.
- GPU recomendadas: el adaptador se entreno en una H100 PCIe; para inferencia basta con una GPU consumer moderna con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) o una A100/H100 para mayor throughput.
- Cabe en GPU consumer: si, siempre que se disponga de VRAM suficiente para el modelo base en la cuantizacion elegida.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador sobre el base; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren convertir el adaptador a GGUF y fusionarlo o cargarlo como LoRA.
- Latencia y throughput estimados: medidos en evaluacion, 0,152-0,155 s/fila para el tuned frente a 0,121-0,125 s/fila del base, con N=240 por semilla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IAmGodIAm/alt2-failure-mode-gemma-3-4b-lora` | 4B (base) + LoRA | No disponible | Clasificador de modos de fallo de agentes | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-4b-it` | 4B | No disponible | LLM instructivo generalista | Gemma Terms of Use | Hugging Face |
| Clasificadores de fallo de agentes alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos directamente comparables en la misma tarea de clasificacion de modos de fallo de agentes.

## Limitaciones y advertencias

- Evaluacion exclusivamente sintetica: los 240 casos de evaluacion proceden del mismo generador de plantillas que el entrenamiento (semilla 7001); la puntuacion perfecta mide ajuste a la plantilla, no comprension real de los modos de fallo.
- No existe evaluacion con trayectorias reales ni con un generador retenido; el propio autor lo declara explicitamente.
- Entrenamiento con solo 600 filas sinteticas (100 por clase), lo que limita la generalizacion a distribuciones distintas de la plantilla.
- Riesgo de sobreajuste severo a los formatos de plantilla del generador; el rendimiento en produccion con logs reales es desconocido.
- Riesgo de alucinacion heredado del modelo base, aunque el adaptador esta orientado a clasificacion de etiqueta unica.
- Sesgos conocidos: no documentados; al entrenarse con datos sinteticos, los sesgos del modelo base pueden persistir.
- Limitaciones de idioma: no documentadas para el adaptador; el modelo base es multilingue pero el adaptador se entreno con datos sinteticos de idioma no especificado.
- Restricciones de licencia: sujeto a los Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy; cualquier uso o redistribucion debe cumplirlos.
- El adaptador modifica Gemma y requiere el modelo base para funcionar; no es un modelo autonomo.
- El `adapter_config.json` publicado difiere del original en un campo (`base_model_name_or_path`), corregido de `/ck/base` a `google/gemma-3-4b-it`; el resto de parametros es identico.
- La version de 2 epocas mencionada por el autor no se incluye en este repositorio y sus numeros no son aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAmGodIAm/alt2-failure-mode-gemma-3-4b-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/IAmGodIAm/alt2-failure-mode-sft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/

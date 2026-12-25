# MDBaal/opdracht-5-qwen-lora

## Resumen

`MDBaal/opdracht-5-qwen-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen1.5-0.5B para una tarea de clasificación de intenciones en neerlandés. Lo publica el usuario MDBaal como entrega de una práctica académica ("opdracht 5" significa "tarea 5" en neerlandés) y el repositorio incluye tanto la configuración del adaptador como los resultados de evaluación del modelo base y del modelo ajustado.

El adaptador se distribuye en formato PEFT (safetensors) y no contiene los pesos completos del modelo base: para utilizarlo es necesario cargar primero `Qwen/Qwen1.5-0.5B` y aplicar después la adaptación LoRA. La model card reporta una mejora drástica en la métrica de exactitud sobre un conjunto de 100 ejemplos: el modelo base obtiene un 0,0 % (0/100) y el modelo ajustado un 95,0 % (95/100).

El interés de esta ficha es limitado desde el punto de vista de producción: se trata de un artefacto educativo con cero descargas, sin licencia declarada y con un tamaño de repositorio prácticamente nulo. Resulta útil como referencia para replicar un flujo de fine-tuning LoRA con PEFT sobre un modelo pequeño de Qwen, pero no como modelo listo para uso industrial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen1.5-0.5B |
| Parametros totales | No disponible (solo se publica el adaptador LoRA; el modelo base Qwen1.5-0.5B tiene 0,5 mil millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen1.5-0.5B; no se indica en la model card del adaptador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre `Qwen/Qwen1.5-0.5B`, un modelo transformer decoder-only de 0,5 mil millones de parámetros. La model card no detalla configuración LoRA (rango, alpha, módulos objetivo), hiperparámetros de entrenamiento, número de pasos ni composición del dataset; únicamente se confirma que el repositorio contiene `adapter_config.json` y `adapter_model.safetensors`.

El entrenamiento se orienta a clasificación de intenciones en neerlandés. Según los archivos descritos, la evaluación se realiza sobre 100 ejemplos y se reportan predicciones y puntuaciones en `baseline_results.json` y `finetuned_results.json`, con un script `evaluate_results.py` para recalcular los resultados. No hay información sobre si se empleó RLHF, DPO ni sobre el volumen de tokens de entrenamiento.

## Capacidades

- Clasificación de intenciones en neerlandés mediante generación de texto (pipeline `text-generation`).
- Generación de texto básica heredada del modelo base Qwen1.5-0.5B.
- Soporte de integración vía la librería PEFT, lo que permite combinar el adaptador con el modelo base.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades multimodales.
- No se documentan capacidades multilingües más allá del neerlandés.

## Casos de uso

- Clasificación de intenciones en neerlandés: el adaptador se ha entrenado para esta tarea concreta y alcanza un 95 % de exactitud sobre 100 ejemplos; se podría usar como prototipo para etiquetar consultas de usuarios en neerlandés.
- Enrutado de solicitudes a chatbots: asignar cada mensaje del usuario a una intención predefinida para dirigirlo al flujo o al agente adecuado en un sistema de atención al cliente en neerlandés.
- Triaje de correos o tickets: clasificar mensajes entrantes en categorías de intención para crear colas de soporte o priorización.
- Prototipado académico y docente: sirve como ejemplo reproducible de fine-tuning LoRA con PEFT sobre un modelo pequeño, con scripts de evaluación incluidos.
- Replicación de pipeline de evaluación: los archivos JSON y `evaluate_results.py` permiten reproducir y comparar las métricas del modelo base frente al ajustado.
- Extracción de categorías en formularios: clasificar respuestas cortas de usuarios neerlandeses en categorías fijas, aprovechando que la tarea es de texto corto y no requiere contexto extenso.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---:|---:|
| Baseline (Qwen1.5-0.5B) | Exactitud | 0,0 % (0/100) |
| Fine-tuned (adaptador LoRA) | Exactitud | 95,0 % (95/100) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base Qwen1.5-0.5B, en cuantizaciones típicas de 4 bits y medias (FP16), cabe con holgura en GPU de consumo (gama de RTX 3060, RTX 4060 o superiores) y en Apple Silicon.
- GPU recomendadas para el modelo completo en FP16: cualquier GPU con 2-4 GB de VRAM efectivos para un modelo de 0,5B; se recomienda RTX 3090/4090 para entrenar con mayor throughput.
- Cabe en GPU de consumo: sí, con los requisitos habituales de un modelo de 0,5 mil millones de parámetros.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requieren primero fusionar los pesos del adaptador o aplicar PEFT en tiempo de carga con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| MDBaal/opdracht-5-qwen-lora (sobre Qwen1.5-0.5B) | 0,5B + LoRA | No disponible | 95 % exactitud en 100 ejemplos de clasificación de intenciones en nl | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen1.5-0.5B (modelo base) | 0,5B | No disponible en la información | Base del adaptador; 0 % en el mismo conjunto | Licencia de Qwen, no detallada en esta información | Hugging Face |
| Otros adaptadores LoRA sobre Qwen1.5-0.5B | 0,5B + LoRA | Variable | No disponible | No disponible | Hugging Face |

No se dispone en la información proporcionada de modelos comparables equivalentes con métricas directas.

## Limitaciones y advertencias

- Repositorio de práctica académica con 0 descargas y 0 likes: sin evidencia de validación fuera de un conjunto de evaluación de 100 ejemplos.
- La métrica de 95 % se calcula sobre 100 ejemplos; no se reporta partición de validación independiente ni intervalos de confianza.
- Sin licencia declarada: no queda claro qué uso comercial se permite; conviene revisar los términos del modelo base Qwen1.5-0.5B antes de cualquier despliegue.
- Tarea limitada a clasificación de intenciones en neerlandés; no hay garantías de comportamiento fuera de ese dominio.
- Riesgo de alucinación en generación de texto abierta, propio del modelo base de 0,5 mil millones de parámetros.
- No se documentan sesgos conocidos.
- Requiere el modelo base Qwen1.5-0.5B cargado aparte; el tamaño del repositorio (0,0 GB) indica que no se redistribuyen los pesos completos.
- No se documentan requisitos de contexto ni formato de prompt esperado, lo que complica su integración en producción sin experimentar.

## Enlaces

- Hugging Face: https://huggingface.co/MDBaal/opdracht-5-qwen-lora
- Modelo base: https://huggingface.co/Qwen/Qwen1.5-0.5B
- Librería PEFT: https://github.com/huggingface/peft

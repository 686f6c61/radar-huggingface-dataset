# 1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF

## Resumen

Repositorio espejo de la cuantización GGUF Q4_K_M de Qwen2.5-14B-Instruct, publicada originalmente por Qwen en `Qwen/Qwen2.5-14B-Instruct-GGUF`. El autor, 1bit-MONSTER, re-aloja los mismos bytes sin reconvertir ni recuantizar, con el objetivo de medir y documentar su rendimiento en el motor 1bit sobre hardware Strix Halo. El modelo base es un transformer denso de 14.770.033.664 parámetros (~14,8 B) desarrollado por Alibaba Qwen, orientado a instrucciones y conversación.

La relevancia de este repositorio es acotada: no aporta una nueva cuantización ni un modelo distinto, sino una ficha de medición y una ruta de ejecución concreta (`1bit serve --device hrx`). El propio autor advierte de que la calidad del Q4_K_M queda por debajo de su umbral interno de aceptación (87,7 % de coincidencia top-1 y KLD medio de 0,1416 frente al FP16), y recomienda usar Q8_0 o superior cuando la calidad sea prioritaria.

El repo ocupa 9,0 GB en tres shards y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Qwen2.5-14B-Instruct |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (3 shards); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura interna, el dataset de entrenamiento, el número de tokens vistos ni el proceso de alineación (RLHF/DPO) del modelo base. Lo único documentado es que se trata de un transformer denso de ~14,8 B de parámetros derivado de `Qwen/Qwen2.5-14B-Instruct`, y que la cuantización Q4_K_M fue producida por Qwen, no por el autor de este espejo.

La innovación técnica de este repo no está en el modelo sino en la medición: el autor publica métricas de fidelidad de la cuantización (coincidencia top-1 del 87,7 % y KLD medio de 0,1416 sobre 8 × 512 tokens de wikitext-2, en CPU, con `llama-perplexity --kl-divergence` sobre un fork de llama.cpp, revisión 345dbad3c) y métricas de rendimiento en Strix Halo con backend Vulkan (pp512: 692 tok/s; tg128: 20,3 tok/s). Estas cifras de rendimiento corresponden a 2026-09 y el backend Vulkan ya fue retirado del motor; las mediciones en la ruta HRX están pendientes de repetir.

## Capacidades

- Generación de texto conversacional en modo instruct, con soporte de diálogo multi-turno (tag `conversational`).
- Razonamiento y resolución de problemas de propósito general, heredados del modelo base Qwen2.5-14B-Instruct.
- Generación de código y matemáticas: capacidad esperable del modelo base, aunque no se detalla en la información disponible.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecución en llama.cpp y en el motor 1bit mediante la ruta HRX GPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y modos de razonamiento extendido: no documentados en este repositorio.

## Casos de uso

- Despliegue local en equipos con Strix Halo: el repo incluye el comando exacto (`1bit serve -m qwen2.5-14b-instruct-q4_k_m-00001-of-00003.gguf --device hrx`) y métricas medidas en ese hardware, lo que permite estimar throughput antes de descargar.
- Evaluación comparativa de cuantizaciones: las métricas de KLD y coincidencia top-1 publicadas sirven para decidir entre Q4_K_M y Q8_0 en función del presupuesto de VRAM y del requisito de fidelidad.
- Chat conversacional de propósito general en local: el modelo base está ajustado para instrucciones y el formato GGUF permite ejecutarlo con llama.cpp sin infraestructura de servidor.
- Integración en pipelines compatibles con endpoints: el tag `endpoints_compatible` indica que puede servirse tras una API compatible con el formato estándar de endpoints.
- Prototipado de asistentes sobre hardware de consumo: con 9 GB de pesos en disco, el modelo cabe en GPUs de gama alta consumer y en equipos con memoria unificada, lo que facilita pruebas sin clúster.
- Referencia de reproducibilidad: al re-alojar los bytes originales de Qwen con revisión fijada (`b466e1f8c07172155743e8e1307507d8a4f91fbd`), el repo sirve como fuente estable para comparar resultados de inferencia entre versiones del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización y de velocidad de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs FP16 | 87,7 % | 8 × 512 tokens de wikitext-2, CPU |
| KLD medio vs FP16 | 0,1416 | Mismo conjunto, `llama-perplexity --kl-divergence` |
| Umbral interno del autor | 95 % | Por debajo del cual el autor marca la cuantización como insuficiente |
| pp512 (prefill) | 692 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |
| tg128 (generación) | 20,3 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |

## Requisitos de hardware

- VRAM estimada: ~9 GB para el archivo Q4_K_M completo (tamaño del repo); el autor recomienda Q8_0 o mayor si se prioriza la calidad, lo que elevaría el requisito a aproximadamente el doble.
- GPU recomendadas: el autor documenta ejecución en Strix Halo (memoria unificada) mediante la ruta HRX GPU del motor 1bit. No se publican recomendaciones para A100, H100 ni RTX 4090.
- GPU consumer: con ~9 GB de pesos, el modelo cabe en GPUs consumer de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: llama.cpp (los tres shards se cargan apuntando al primero), motor 1bit (`1bit serve --device hrx`), y cualquier runtime compatible con GGUF. No se documenta vLLM, Ollama ni TGI en este repo.
- Latencia y throughput: 692 tok/s de prefill y 20,3 tok/s de generación en Strix Halo con Vulkan (medición de 2026-09, backend ya retirado del motor). Las cifras en la ruta HRX están pendientes de re-medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF (este) | ~14,8 B | No disponible | GGUF Q4_K_M, 3 shards | Apache 2.0 | Espejo con métricas de fidelidad y velocidad |
| Qwen/Qwen2.5-14B-Instruct-GGUF (origen) | ~14,8 B | No disponible | GGUF (incluye Q4_K_M y otras) | Apache 2.0 | Fuente original de los bytes; referencia FP16 para KLD |
| Qwen/Qwen2.5-14B-Instruct | ~14,8 B | No disponible | Safetensors | Apache 2.0 | Pesos completos sin cuantizar |

No se dispone de datos de benchmarks de tarea para comparar el rendimiento cualitativo frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del propio autor: 87,7 % de coincidencia top-1 y KLD medio de 0,1416 frente al FP16, cuando su criterio de aceptación es del 95 %. Para producción con requisitos de fidelidad, usar Q8_0 o superior.
- El repositorio es un espejo: no añade mejoras, correcciones ni ajustes sobre el modelo original de Qwen.
- Las métricas de rendimiento (692 tok/s prefill, 20,3 tok/s generación) se tomaron con un backend Vulkan que ya no existe en el motor; no deben extrapolarse a la ruta HRX actual.
- Riesgo de alucinación: no documentado en la información disponible, pero es un riesgo inherente a los modelos de lenguaje de 14 B.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada; conviene consultar la model card del modelo base antes de usarlo en escenarios multilingües o de contexto largo.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no hay restricciones adicionales documentadas en este repo.
- Solo se publica la cuantización Q4_K_M; no hay variantes Q5, Q6 ni Q8 en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER

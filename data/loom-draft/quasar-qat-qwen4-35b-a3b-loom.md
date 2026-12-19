# loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom

## Resumen

QUASAR-QAT-Qwen4-35B-A3B-loom es un paquete de ejecución para el runtime AMD Loom (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF Qwen4-35B-A3B en cuantización Q4_K_XL, publicado por el usuario loom-draft. No es un modelo entrenado desde cero, sino una conversión del GGUF base QUASAR-QAT/Qwen4-35B-A3B-GGUF a programas `.loom` y una tarjeta `model.json`, generada automáticamente con la herramienta loom-port (sin intervención de un LLM en el proceso).

El interés de este paquete es que permite ejecutar el modelo Qwen4-35B-A3B (una arquitectura MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, según la nomenclatura A3B) sobre GPUs AMD mediante el runtime Loom, con una API compatible con OpenAI en `/v1/chat/completions`. El paquete está orientado a hardware Strix Halo (gfx1151), como el AMD Ryzen AI Max+ 395.

Es relevante ahora porque representa un paso temprano en la portabilidad de checkpoints GGUF a runtimes alternativos a llama.cpp en el ecosistema AMD, aunque el propio autor advierte de que se trata de un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del checkpoint base; detalles no disponibles) |
| Parametros totales | 35B (según nombre del checkpoint) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El checkpoint utilizado es la variante QAT (quantization-aware training) en cuantización Q4_K_XL, publicada por QUASAR-QAT. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El paquete Loom en sí no modifica los pesos: genera programas `.loom` a partir del GGUF original mediante loom-port (commit `85a695125d`), compilados contra ROCm/hrx-system (`cffb8e5e85`). El runtime expone una API estilo OpenAI, soporta 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida (preset `max_tokens`). La decodificación especulativa no es aplicable en este paquete y la entrada de imagen no está soportada por Loom, aunque el modelo original sí la tiene.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones extensas.
- Tool calling: estado no determinado en la tarjeta del paquete.
- Razonamiento / thinking: estado no determinado.
- Razonamiento con esfuerzo configurable (reasoning effort): estado no determinado.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Entrada de imagen: no soportada por Loom (el modelo subyacente sí la soporta).
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, lo que permite integrarlo en clientes existentes sin cambios de código más allá de la URL base.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir, extraer información o responder preguntas sobre documentos extensos en una sola pasada.
- Prototipado de aplicaciones de IA en hardware AMD: al no requerir CUDA, permite desarrollar y probar flujos de chat sobre APUs AMD Ryzen AI Max+ 395.
- Evaluación comparativa de runtimes: el paquete incluye un conjunto de puertas de corrección (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF.
- Integración en pipelines de desarrollo con Lemonade: el comando `lemonade pull loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom` facilita la descarga y el despliegue en entornos gestionados por Lemonade (sujeto a la disponibilidad del runtime en borrador).
- Investigación sobre cuantización QAT: el checkpoint Q4_K_XL permite estudiar el impacto de la cuantización consciente de cuantización en modelos MoE de 35B sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de corrección tiene evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Un modelo MoE de 35B en Q4_K_XL ocupa aproximadamente 18-20 GB de pesos, pero este dato no está confirmado en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con runtime ROCm/hrx-system.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende del runtime Loom para AMD.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port con Bazel) o Lemonade (`lemonade pull`), aunque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QUASAR-QAT-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 40.960 tokens | MIT | Paquete Loom (runtime en borrador) | Requiere compilar loom-serve desde commit específico |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | MIT (según paquete derivado) | GGUF estándar | Checkpoint base; ejecutable con llama.cpp |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | Pesos originales | Soporta entrada de imagen, no disponible en Loom |

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de corrección: todas las puertas de corrección (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) aparecen como "no se han vuelto a medir".
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Sin soporte de imagen en Loom, aunque el modelo subyacente sí la tiene.
- Tool calling, razonamiento y muestreo con estado no determinado: no se puede asumir su funcionamiento en producción.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Licencia MIT: permisiva para uso comercial, pero el paquete depende de componentes del ecosistema Loom/ROCm cuyas licencias deben verificarse por separado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/QUASAR-QAT-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

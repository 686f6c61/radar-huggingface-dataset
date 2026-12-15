# loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom` es un paquete de despliegue para la plataforma Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3VL-8B-Instruct-Q4_K_M.gguf` del modelo Qwen3-VL-8B-Instruct de Qwen, sin modificar los pesos. No es un modelo nuevo ni un fine-tune: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` generadas automáticamente con la herramienta `loom-port` (sin LLM en el bucle), pensadas para ejecutarse con `loom-serve` sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir el modelo Qwen3-VL-8B-Instruct (multimodal, 8B parámetros, cuantización Q4_K_M) mediante una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD con ROCm, como alternativa a llama.cpp. La tarjeta advierte de que se trata de un runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos sin compilar `loom-serve` desde el mismo commit de loom-port.

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo de visión-lenguaje de 8B parámetros de la familia Qwen3, distribuido bajo licencia MIT. En este paquete, sin embargo, la entrada de imagen no está soportada por Loom (aunque el modelo original sí la tiene), por lo que en la práctica se usa como modelo de texto con ventana de 40.960 tokens por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL, modelo de visión-lenguaje); empaquetado como programas Loom generados desde GGUF |
| Parametros totales | 8B (según el nombre del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa los pesos de esa cuantización |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3VL-8B-Instruct-Q4_K_M.gguf) convertido a programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, de la familia Qwen3-VL de Qwen, un transformer multimodal de 8.000 millones de parámetros. La información proporcionada no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen y no aparecen en este paquete.

El paquete Loom en sí no entrena nada: `loom-port` (commit `40c6eb6cf9`) traduce el GGUF original a programas `.loom` y a `weights.loom`, junto con `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`). La generación se hizo contra ROCm/hrx-system en el commit `4804a0259e` con backports de runtime de loom-port. El checkpoint fuente es `Qwen/Qwen3-VL-8B-Instruct-GGUF` en la revisión `f982a07`. No hay innovaciones de arquitectura propias del paquete; las únicas opciones técnicas destacables son la espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y el pool de memoria fijo (`--pool_backing=fixed`), que la tarjeta usa para sus mediciones de rendimiento.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición.
- Máximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 petición concurrente.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking mode: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original Qwen3-VL sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local sobre GPU AMD: desplegar un endpoint compatible con OpenAI en un equipo con Ryzen AI Max+ 395 (Strix Halo) usando `loom-serve` o Lemonade, útil para prototipos y aplicaciones internas que necesitan un LLM de 8B en hardware AMD sin depender de CUDA.
- Procesamiento de documentos largos en texto: con 40.960 tokens de contexto por petición, el modelo puede resumir, extraer información o responder preguntas sobre documentos extensos (informes, contratos, código) en una sola llamada.
- Asistentes de código en local: al ser un modelo de 8B en Q4_K_M, cabe en memoria unificada de un mini-PC o portátil con GPU AMD, lo que permite autocompletado y explicación de código sin salida a la nube.
- Evaluación comparativa de runtimes: el paquete incluye gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, etc.) diseñados para comparar Loom frente a llama.cpp con el mismo GGUF, por lo que sirve para validar la fidelidad numérica de la implementación.
- Integración en pipelines de CI para verificar portabilidad: los archivos `model.json.lock` con sha256 y `REPORT.md` permiten reproducir el empaquetado y comprobar que los pesos y la configuración no han cambiado.
- Base para desarrollo de herramientas del ecosistema Loom: al ser un paquete "draft" generado por `loom-port`, es un caso de prueba para quien desarrolla `loom-serve`, `loom-fetch` o el soporte de nuevos modelos en el ecosistema.
- Chat de propósito general con contexto medio: conversaciones multi-turno de hasta 40k tokens y respuestas de hasta 4k tokens, adecuado para asistentes de soporte o productividad personal en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de corrección figuran como "not yet re-measured", es decir, sin evidencia registrada en esta versión del paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 8B, lo que típicamente ronda los 5-6 GB de pesos, más overhead de contexto y runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta; el runtime es ROCm/hrx-system, por lo que el soporte se orienta a GPUs AMD.
- GPU NVIDIA: no disponible; el paquete está generado para el backend AMD de Loom.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; el hardware de referencia es un APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `40c6eb6cf9` de loom-port) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom`). La tarjeta advierte de que hrx-loom 0.3.0 y Lemonade publicados aún no pueden servir estos programas.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom | 8B (Q4_K_M) | 40.960 tokens (preset Loom) | MIT | Paquete Loom para AMD (draft) |
| Qwen/Qwen3-VL-8B-Instruct-GGUF (base) | 8B (Q4_K_M) | Según configuración del GGUF | MIT | GGUF estándar, ejecutable con llama.cpp |
| Qwen3-VL-8B-Instruct (original) | 8B | Según model card de Qwen | MIT | Pesos originales en Hugging Face |

La diferencia principal frente al GGUF base no está en el modelo sino en el runtime: el paquete Loom ofrece una API compatible con OpenAI sobre ROCm/AMD, pero con soporte de imagen desactivado y en estado de borrador, mientras que el GGUF base puede ejecutarse con llama.cpp en múltiples plataformas. No hay datos de rendimiento comparativo publicados en esta información.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", por lo que no hay garantía verificada de que la salida coincida con llama.cpp.
- Entrada de imagen no soportada por Loom: se pierde la capacidad multimodal del modelo original Qwen3-VL.
- Tool calling y muestreo sin determinar: no hay confirmación de que funcionen correctamente en este paquete.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Máximo de 4.096 tokens de salida por petición (límite del preset).
- Idiomas soportados no documentados en la información proporcionada.
- Riesgo de alucinación y sesgos: no hay evaluación específica en esta información; son riesgos inherentes a un modelo de 8B.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/ROCm cuyas condiciones propias deben revisarse.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-15, lo que sugiere un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

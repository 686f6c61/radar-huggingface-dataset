# loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. El paquete lo produce `loom-port`, una herramienta que traduce checkpoints GGUF a programas Loom ejecutables sobre el runtime `hrx-loom` (parte de ROCm/hrx-system), orientado a GPUs AMD, en concreto al SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Qwen3.5 de 35.000 millones de parámetros totales con 3.000 millones activos (arquitectura MoE, según la nomenclatura A3B), afinado por HauhauCS para eliminar filtros de contenido ("Uncensored", "Aggressive"). Este repositorio solo empaqueta la variante cuantizada Q4_K_M para servirla mediante `loom-serve` con una API compatible con OpenAI.

Su relevancia es acotada: es un paquete experimental ("draft runtime") con cero descargas y cero likes, cuyas métricas de rendimiento y las puertas de corrección todavía no se han vuelto a medir. Sirve como ejemplo del ecosistema Loom para ejecutar modelos GGUF en hardware AMD, no como una release estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de la familia Qwen3.5; detalles internos no disponibles |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`, `model.json`); checkpoint de origen GGUF |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Decodificación especulativa | No aplicable |
| Entrada/salida de audio | No aplicable |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.5, con 35B parámetros totales y 3B activos por token. El checkpoint original fue afinado por HauhauCS con un enfoque "uncensored" y "aggressive", es decir, con reducción de rechazos y alineamiento menos restrictivo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

El repositorio en sí no entrena nada: `loom-port` (commit `40c6eb6cf9`, construido contra ROCm/hrx-system `4804a0259e`) genera programas `.loom` a partir del GGUF Q4_K_M sin intervención de un LLM en el bucle. El paquete incluye `model.json` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y evidencias de las puertas de corrección. El runtime requiere `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` para reproducir las mediciones de rendimiento de la tarjeta.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado".
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Audio: no aplicable.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Concurrencia: una sola petición simultánea.

## Casos de uso

- Evaluación de la pila Loom en Strix Halo: servir el modelo con `loom-serve` y comparar la salida greedy frente a la referencia de llama.cpp sobre el mismo GGUF, usando las puertas `golden` y `compare` de `loom-benchmark`.
- Pruebas de integración con clientes OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptadores, útil para validar compatibilidad de API en un entorno AMD.
- Experimentación con modelos "uncensored" en local: el afinado de HauhauCS reduce rechazos, lo que resulta útil para investigación sobre comportamiento de modelos sin filtros, siempre con las advertencias de contenido.
- Desarrollo de kernels y runtime: el paquete actúa como caso de prueba para validar kernels generados por `loom-port` frente a implementaciones de referencia (`kernel_tests`) y la fidelidad de probabilidades (`kl`).
- Benchmarking de cuantización Q4_K_M: permite medir el impacto de Q4_K_M en calidad y velocidad sobre hardware AMD integrado, comparándolo con llama.cpp en el mismo checkpoint.
- Reproducción de entornos de investigación: los ficheros fuente están fijados por sha256 en `model.json.lock`, lo que facilita reproducir exactamente el mismo artefacto en otro equipo con `loom-fetch`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Con 35B parámetros en Q4_K_M (aproximadamente 4,5 bits por peso más metadatos), el peso ronda los 20 GB, pero es una estimación y no un dato publicado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponibles; el runtime apunta a AMD con ROCm/hrx-system, no a NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; Strix Halo es un SoC integrado, no una GPU dedicada.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom`). La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con Bazel.
- Latencia y throughput: no disponibles; las mediciones están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 35B totales / 3B activos | 40.960 tokens | MIT | Publicado, 0 descargas | Runtime draft, sin métricas |
| HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B | no disponible | MIT | Checkpoint GGUF upstream | Modelo base del paquete |
| Qwen3.5-35B-A3B (oficial) | 35B / 3B | no disponible | no disponible | No confirmado en la información | Referencia de la familia; sin datos verificados aquí |

No hay datos de rendimiento comparativo en la información disponible, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revisión no publicada de hrx-system; hrx-loom 0.3.0 y Lemonade no los sirven sin recompilar `loom-serve`.
- Sin evidencias de corrección: ninguna puerta de `loom-benchmark` tiene ejecución registrada; no hay garantía de paridad con llama.cpp.
- Sin mediciones de rendimiento: los resultados para Strix Halo no se han vuelto a medir.
- Tool calling y modo thinking sin determinar: no se debe asumir su funcionamiento en producción.
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí la tiene.
- Concurrencia limitada a una petición simultánea.
- El afinado "uncensored/aggressive" reduce los rechazos del modelo; implica riesgo de generar contenido inapropiado y requiere controles adicionales en producción.
- Riesgo de alucinación no evaluado; no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles en la información del repositorio.
- Licencia MIT en el paquete, pero conviene verificar la licencia del checkpoint upstream antes de uso comercial.
- Repositorio sin descargas ni likes: no hay evidencia de uso en comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

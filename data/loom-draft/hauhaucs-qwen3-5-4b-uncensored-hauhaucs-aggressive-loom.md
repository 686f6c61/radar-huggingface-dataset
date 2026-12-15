# loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M de `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`, un fine-tuning sin censura de la familia Qwen3.5 de 4.000 millones de parámetros. El autor del paquete es `loom-draft`, y su objetivo es permitir la ejecución del GGUF original sobre el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151), sin modificar el checkpoint.

La relevancia es acotada y experimental: se trata de un runtime en estado de borrador (`Draft runtime`) generado contra una revisión concreta de `ROCm/hrx-system` y `loom-port`, que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición, 4.096 tokens máximos de salida y una sola petición concurrente.

Al estar construido sobre el GGUF original, hereda las características del modelo base (arquitectura Qwen3.5, probablemente transformer con atención completa y modo razonamiento), aunque el runtime Loom no soporta entrada de imagen y no se han determinado aún el soporte de tool calling ni el modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.5-4B; familia Qwen3.5) |
| Parametros totales | aproximadamente 4.000 millones (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite del runtime Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` / `weights.loom` generados por loom-port |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151) vía Loom |
| Versiones | card schema `loom-card/3`; hrx-loom unknown; card generator `7742274` |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: es un artefacto de compilación generado por `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (commit `4804a0259e`) a partir del GGUF `Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`. El modelo subyacente es un fine-tuning de Qwen3.5-4B realizado por HauhauCS con el objetivo declarado de eliminar la censura del modelo original ("Uncensored", variante "Aggressive"). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación técnica del repositorio no está en el modelo, sino en el runtime: los programas `.loom` y `weights.loom` se generan automáticamente (sin LLM en el bucle) para ejecutar el GGUF sobre Loom, un stack de inferencia para GPUs AMD. El paquete incluye un `model.json` con hashes sha256 de los ficheros fuente verificados por `loom-fetch`, un `info.json` con las mediciones y evidencias de los gates de corrección, y un `REPORT.md` con el detalle de cómo se midieron los valores. El runtime permite activar espera activa de finalizaciones en GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`).

## Capacidades

- Generación de texto por chat con API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos de decenas de miles de tokens.
- Salida máxima de 4.096 tokens por respuesta.
- Hereda del modelo base la naturaleza "uncensored", que reduce los rechazos del modelo original.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el runtime no expone control de esfuerzo de razonamiento ("not applicable").
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no determinado.
- Concurrencia: 1 petición simultánea.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Experimentación con inferencia en GPUs AMD: el paquete está pensado para probar el stack Loom sobre Strix Halo (gfx1151) con un modelo de 4B cuantizado en Q4_K_M, útil para validar la corrección de kernels y la paridad con llama.cpp antes de adoptar el runtime en producción.
- Desarrollo y depuración de tool calling: aunque el soporte está marcado como "no determinado", el paquete incluye gates específicos (`agent`, `agent_think_off`) para evaluar bucles multi-turno con llamadas a herramientas, lo que permite validar el pipeline conversacional con herramientas sobre un modelo pequeño.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre documentos de decenas de miles de tokens en una máquina con Strix Halo, sin depender de la nube.
- Generación de texto sin filtros para investigación: al ser un fine-tuning "uncensored", es adecuado para estudiar comportamiento de modelos sin rechazos en entornos controlados de investigación, siempre que se cumplan las políticas de uso.
- Prototipado de asistentes conversacionales de bajo coste: un modelo de ~4B en Q4_K_M cabe en memoria unificada de dispositivos de consumo y permite desplegar un asistente local con la API de OpenAI como interfaz, facilitando la integración con clientes existentes.
- Validación de cuantización Q4_K_M: el paquete permite comparar la salida del GGUF Q4_K_M ejecutado en Loom frente a la referencia de llama.cpp mediante los gates `golden`, `compare` y `kl`, útil para decidir si la pérdida de calidad de la cuantización es aceptable en un caso concreto.
- Evaluación comparativa de runtimes: sirve para medir throughput y latencia de Loom frente a llama.cpp en el mismo GGUF, con la misma configuración de muestreo y prompts, como paso previo a elegir el motor de inferencia en un proyecto con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay, por tanto, evidencia registrada de paridad con llama.cpp ni cifras de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un modelo de ~4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, pero la model card no publica cifras de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- GPUs recomendadas: no disponible; el paquete está orientado a AMD (ROCm/hrx-system) y no se mencionan otras plataformas.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo NVIDIA o AMD distintas de Strix Halo; la información disponible solo cubre gfx1151.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque requiere compilar desde el commit de loom-port `40c6eb6cf9` porque la versión publicada 0.3.0 no sirve estos programas), o Lemonade (`lemonade pull loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom`).
- Concurrencia: 1 petición simultánea; no hay datos de throughput ni latencia.
- Memoria: se recomienda `--pool_backing=fixed` para reservar el pool por adelantado; `completion_spin_ns=4294967295` activa espera activa en GPU (consume CPU mientras hay trabajo en vuelo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom` | ~4B (Q4_K_M) | 40.960 tokens por petición | MIT | Loom / Lemonade (AMD) | Paquete de borrador; gates sin medir |
| `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive` | ~4B | no disponible | MIT (según este repo) | llama.cpp, GGUF | Modelo base del paquete; soporta imagen según la card del paquete |
| Qwen3.5-4B (modelo original de Qwen) | ~4B | no disponible | no disponible | múltiples | Referencia de la familia; no se dispone de datos de benchmarks en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible: no hay datos de benchmarks ni de rendimiento publicados para este paquete ni para el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de `hrx-system` y `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía, y hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todos los gates de corrección aparecen como "not yet re-measured"; no hay verificación registrada de paridad con llama.cpp ni de calidad de salida.
- Tool calling, modo thinking, audio y muestreo están marcados como "no determinado"; no deben asumirse en producción.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tiene.
- Concurrencia limitada a una petición simultánea, lo que descarta cargas de trabajo con múltiples usuarios concurrentes.
- El modelo es un fine-tuning "uncensored": puede generar contenido que otros modelos rechazarían; requiere políticas de uso y moderación propias si se expone a usuarios finales.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks de MMLU, HumanEval ni GSM8K.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- Hardware restringido: el paquete está orientado a AMD Strix Halo (gfx1151); no se documenta compatibilidad con otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

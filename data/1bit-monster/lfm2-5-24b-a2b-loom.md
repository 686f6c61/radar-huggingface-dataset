# 1bit-MONSTER/lfm2.5-24b-a2b-loom

## Resumen

LFM2.5-24B-A2B-Loom es un paquete de despliegue para AMD Loom (`.loom` y `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF `unsloth/LFM2.5-24B-A2B-GGUF` (variante `UD-Q4_K_XL`), sin modificar los pesos. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de empaquetado y configuración que permite servir el modelo base LFM2.5-24B-A2B en el runtime Loom sobre GPUs AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151, Radeon 8060S).

El modelo subyacente es un mixture-of-experts de 24.000 millones de parámetros totales con 2.000 millones activos, con una ventana de contexto de 131.072 tokens por petición y modo de razonamiento siempre activo. La relevancia de este paquete es de infraestructura: incluye mediciones comparativas frente a llama.cpp ROCm en la misma máquina, mostrando mejoras de entre el 5 % y el 68 % en decodificación y prefill según el escenario.

La ficha describe tanto el paquete Loom como las características del modelo base que expone, indicando explícitamente qué datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) del modelo base LFM2.5-24B-A2B; detalles internos de capas no disponibles |
| Parametros totales | 24B (según denominación del modelo base) |
| Parametros activos | 2B (según denominación "A2B") |
| Longitud de contexto | 131.072 tokens por petición |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (cuantización dinámica de Unsloth); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en metadatos de HF) |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json` para Loom) |
| Modelo base | unsloth/LFM2.5-24B-A2B-GGUF |
| Runtime | AMD Loom (hrx-loom 0.3.0) |
| Concurrencia | 4 peticiones simultáneas |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base: no se indican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí se deduce de la model card es que el modelo base es un mixture-of-experts con 24B parámetros totales y 2B activos, y que el paquete Loom asume que las cuatro secuencias concurrentes enrutan a los mismos expertos para calcular el techo roofline de 4 streams.

La innovación técnica de este artefacto no está en el modelo sino en el runtime: Loom genera kernels para la GPU AMD objetivo y los sirve con espera activa de completions (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete no incluye cabeza MTP en el GGUF ni drafter para este modelo, por lo que la decodificación especulativa no está disponible. Las mediciones se realizaron sobre un Ryzen AI Max+ 395 con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" siempre activo (etiquetas think internas); el "reasoning effort" no aplica en este preset.
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- Conversaciones multi-turno con historial y ventana de 131.072 tokens por petición.
- Concurrencia de hasta 4 peticiones simultáneas en el servidor Loom.
- API compatible con OpenAI en `/v1/chat/completions`.
- Sin entrada de imagen, sin entrada ni salida de audio, sin decodificación especulativa (marcadas como "not applicable" en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo agente multi-paso: la model card incluye una puerta de verificación `agent` para bucles de tool calling, pero el resultado no está evidenciado (ver sección de limitaciones).

## Casos de uso

- Servicio local de chat con API OpenAI en hardware AMD Strix Halo: se levanta con `loom-serve` y se consume desde cualquier cliente compatible con `/v1/chat/completions`, lo que permite integrarlo en herramientas existentes sin adaptadores propios.
- Asistente de código en estación de trabajo: el soporte de tool calling y 131k de contexto permiten alimentar repositorios medianos y encadenar llamadas a herramientas (lectura de ficheros, ejecución de tests) en un bucle agente.
- Procesamiento de documentos largos: el prefill medido a 32k tokens alcanza 2.897 tok/s en Loom, adecuado para resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens en una sola petición.
- Atención al cliente multi-turno: la concurrencia de 4 peticiones y el contexto largo permiten mantener sesiones con historial extenso sin reiniciar el contexto entre turnos.
- Razonamiento con trazas visibles: el modo thinking siempre activo es útil en escenarios de auditoría o depuración donde se quiere inspeccionar el razonamiento intermedio antes de la respuesta final.
- Evaluación comparativa de runtimes en AMD: el paquete incluye la metodología y las cifras frente a llama.cpp ROCm, por lo que sirve como banco de pruebas reproducible para medir mejoras de kernels en gfx1151.
- Despliegue en entornos con memoria unificada: al ser un MoE de 2B activos cuantizado a Q4_K_XL, el modelo cabe en la memoria compartida de un Strix Halo y evita depender de GPUs discretas de datacenter.

## Benchmarks y rendimiento

Las únicas cifras publicadas son las del paquete Loom frente a llama.cpp ROCm en la misma máquina (Ryzen AI Max+ 395, Radeon 8060S, Puppy 26.04, medición del 2026-12-02, mediana de 1 sesión):

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 95,7 | 100,7 | +5 % | 132,2 | 76 % |
| Decode tok/s, contexto 2k | 85,9 | 99,2 | +15 % | 129,2 | 77 % |
| Decode tok/s, contexto 32k | 69,2 | 74,7 | +8 % | 95,8 | 78 % |
| Prefill tok/s, documento 1k | 2.290,6 | 3.015,2 | +32 % | 9.896,2 | 30 % |
| Prefill tok/s, documento 2k | 2.155,7 | 3.284,0 | +52 % | 9.805,4 | 33 % |
| Prefill tok/s, documento 8k | 2.248,0 | 3.406,9 | +52 % | 9.294,1 | 37 % |
| Prefill tok/s, documento 16k | 1.999,9 | 3.277,5 | +64 % | 8.689,9 | 38 % |
| Prefill tok/s, documento 32k | 1.720,5 | 2.897,4 | +68 % | 7.690,0 | 38 % |
| 4 streams, decode agregado tok/s | 157,5 | 216,5 | +37 % | 523,2 | 41 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- VRAM/memoria: el paquete está pensado para memoria unificada de un Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151); el tamaño exacto en memoria del GGUF UD-Q4_K_XL no está indicado en la información proporcionada.
- GPU objetivo: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395; no se documentan otras GPU AMD ni NVIDIA.
- GPU de consumo: sí, en el sentido de que el hardware objetivo es un APU de consumo con memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Despliegue: runtime AMD Loom (`hrx-loom[hf]==0.3.0`, `loom-fetch`, `loom-serve`). El GGUF base también puede servirse con llama.cpp ROCm, que es el término de comparación de las mediciones.
- Latencia y throughput: 100,7 tok/s de decode en prompt corto, 74,7 tok/s a 32k de contexto, 2.897 tok/s de prefill a 32k y 216,5 tok/s agregados con 4 streams, según la tabla anterior.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-Loom (este paquete) | 24B totales / 2B activos | 131.072 | lfm1.0 | Paquete Loom en HF | Runtime Loom sobre AMD Strix Halo |
| unsloth/LFM2.5-24B-A2B-GGUF | 24B totales / 2B activos | 131.072 (según preset) | lfm1.0 | GGUF en HF | Mismo checkpoint sin empaquetar; sirve en llama.cpp |
| LFM2.5-24B-A2B (modelo base LiquidAI) | 24B totales / 2B activos | no disponible | lfm1.0 | Repositorio del autor original | Pesos originales; detalles no disponibles en esta búsqueda |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de otros fabricantes; la comparación disponible es únicamente de runtime (Loom frente a llama.cpp ROCm) y está recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El paquete no modifica los pesos: cualquier limitación del modelo base LFM2.5-24B-A2B se hereda íntegramente.
- Las puertas de corrección de la model card (`kernel_tests`, `golden`, `compare`, `consistency`, `agent`) figuran como "no evidence": no hay evidencia publicada de que los kernels generados coincidan con la referencia de llama.cpp ni de que las peticiones concurrentes produzcan la misma salida que las aisladas.
- La licencia lfm1.0 está marcada como "other" en Hugging Face; no se detallan en la información proporcionada las restricciones concretas para uso comercial, por lo que debe revisarse el texto de la licencia antes de producción.
- El paquete está acoplado a un runtime y una GPU concretos (AMD Loom, gfx1151); no hay evidencia de portabilidad a otras GPU o backends.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en despliegues compartidos puede penalizar otras cargas.
- El límite de salida del preset es de 4.096 tokens, muy inferior a la ventana de contexto de 131.072; las respuestas largas requieren ajustar el preset.
- No hay datos sobre sesgos, tasas de alucinación ni cobertura de idiomas del modelo base en la información disponible.
- La concurrencia está fijada en 4 peticiones; el techo roofline de 4 streams asume que las cuatro rutas van a los mismos expertos, lo que puede no cumplirse en cargas reales.
- Las mediciones son la mediana de una sola sesión y los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad exacta de la comparación.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm2.5-24b-a2b-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/

# loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom

## Resumen

`loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom` es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado por el autor `loom-draft` a partir de un checkpoint GGUF de terceros: `Ma7ee7/Qwen3.8_4B_Distilled_GGUF`, concretamente el fichero `qwen3-4b-thinking-2507.Q4_K_M.gguf` (commit `1b99506`). No es, por tanto, un modelo entrenado por este autor, sino un artefacto de portabilidad: los programas `.loom` se han producido con `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (commit `4804a0259e`) sin ningún LLM en el bucle de generación.

El interés del repositorio es acotado y muy específico: sirve para ejecutar el checkpoint Qwen3 de 4B en cuantización Q4_K_M sobre GPUs AMD mediante el runtime Loom, con una API compatible con OpenAI (`/v1/chat/completions`). La model card declara un contexto de 40.960 tokens por petición, concurrencia de 1 y un máximo de 4.096 tokens de salida definido por el preset. El repositorio se publicó el 15 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes, con un tamaño de repo de 0,0 GB.

La relevancia actual es limitada y de nicho: es un paquete en estado de borrador ("draft runtime") que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir; requiere compilar `loom-serve` desde el mismo commit de `loom-port`. Además, todas las mediciones de rendimiento y las puertas de corrección aparecen como "not yet re-measured" para Strix Halo (gfx1151), por lo que no existe evidencia publicada de funcionamiento en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete no describe la arquitectura del checkpoint base; el nombre del fichero sugiere familia Qwen3 de 4B, sin confirmación en la información proporcionada) |
| Parametros totales | No disponible (la etiqueta del modelo indica 4B, sin desglose confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por petición (según la model card) |
| Tipos de cuantizacion | Q4_K_M (único checkpoint referenciado: `qwen3-4b-thinking-2507.Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT (según metadatos y model card) |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`.loom`, `weights.loom`) más `model.json`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del modelo base ni su proceso de entrenamiento. El paquete Loom es un artefacto de conversión: la model card indica que los programas se generaron con `loom-port` en el commit `40c6eb6cf9`, compilados contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del propio runtime, y que el generador se ejecutó sin ningún LLM en el bucle. El checkpoint de origen es `Ma7ee7/Qwen3.8_4B_Distilled_GGUF` en su versión Q4_K_M.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas del checkpoint. La model card del paquete Loom tampoco documenta detalles de la arquitectura interna (tipo de atención, capas, cabezas) más allá de las capacidades declaradas en la tabla de features.

## Capacidades

- API HTTP compatible con OpenAI: endpoint `/v1/chat/completions`, verificado y marcado como disponible en la model card.
- Contexto de 40.960 tokens por petición, marcado como disponible.
- Concurrencia de 1 petición simultánea.
- Límite de salida de 4.096 tokens impuesto por el preset (`max_tokens`).
- Tool calling: estado "not determined" (sin determinar).
- Razonamiento / thinking: estado "not determined"; el nombre del fichero de origen incluye `thinking-2507`, pero el paquete no confirma el comportamiento.
- Reasoning effort: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de chat local en GPU AMD: el paquete expone `/v1/chat/completions` con formato OpenAI, de modo que un cliente compatible puede apuntar a `http://127.0.0.1:8080` y consumir el modelo sin adaptar el código de integración. Es adecuado para prototipos en hardware AMD donde no se quiera depender de llama.cpp.
- Evaluación de la pila Loom frente a llama.cpp: la model card define puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) que comparan salidas token a token y distribuciones de siguiente palabra contra una referencia de llama.cpp; el paquete sirve como banco de pruebas para validar el runtime en Strix Halo.
- Procesamiento de documentos largos de hasta 40.960 tokens: el contexto declarado permite tareas de resumen o extracción sobre documentos extensos en una sola petición, siempre que se respete el límite de 4.096 tokens de salida.
- Integración en Lemonade: la model card documenta `lemonade pull loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom` como vía de instalación, pensada para entornos de escritorio con backend AMD; útil para usuarios que ya gestionan modelos desde Lemonade.
- Experimentación con cuantización Q4_K_M en GPUs integradas: al ser un checkpoint de 4B en Q4_K_M, el paquete está orientado a equipos con memoria unificada como Ryzen AI Max+ 395 (gfx1151), donde el peso del modelo cabe sin GPU dedicada.
- Pruebas de reproducibilidad de kernels generados: el repositorio incluye `REPORT.md` con el procedimiento de medición y `info.json` con evidencias de puertas, lo que permite auditar cómo se generaron los programas `.loom` y reproducir la compilación desde el commit fijado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de latencia, throughput ni comparación numérica con llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo etiquetado como 4B, pero no se publica el consumo medido.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://` en `loom-serve`.
- GPU recomendadas: no disponible; la model card solo menciona Strix Halo como plataforma de referencia.
- Cabe en GPU de consumo: no confirmado. El perfil de memoria unificada de Strix Halo sugiere que sí, pero no hay medición publicada.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `hrx-loom[hf]==0.3.0` vía `pipx` para `loom-fetch`, y Lemonade mediante `lemonade pull`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Flags relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom` | 4B (etiqueta, sin confirmar) | 40.960 tokens | Loom (`.loom`) | MIT | Borrador; runtime no publicado |
| `Ma7ee7/Qwen3.8_4B_Distilled_GGUF` (origen) | 4B (etiqueta, sin confirmar) | No disponible | GGUF (Q4_K_M) | No disponible en esta ficha | Publicado; usado como fuente |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de los modelos de origen o de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de corrección: todas las puertas de la tabla de correctness figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput frente a llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined", lo que impide asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea, lo que descarta escenarios de servicio con carga concurrente.
- Límite de 4.096 tokens de salida por preset, inferior al contexto de entrada de 40.960 tokens.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información proporcionada.
- Licencia MIT declarada en los metadatos del paquete; la licencia del checkpoint de origen no se detalla en esta ficha, por lo que conviene verificarla antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso comunitario ni mantenimiento.
- La búsqueda web asociada devuelve resultados sobre la herramienta de grabación de vídeo Loom y la marca de ropa Loom, sin relación con este runtime; no aportan información técnica relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom
- Checkpoint de origen: https://huggingface.co/Ma7ee7/Qwen3.8_4B_Distilled_GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

# DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF

## Resumen

Reap-Qwen4-27B-A3B-V1-Censored-GGUF es una conversión a formato GGUF de una poda de expertos del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario DRYGLYPH. La poda aplica la técnica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999, Cerebras) en una sola pasada con ratio 0,25, reduciendo los expertos enrutados de cada capa MoE de 256 a 192 y manteniendo un coste computacional activo de clase A3B (top-8 enrutados más un experto compartido). No es un lanzamiento oficial de Qwen, sino una compresión local mantenida por un tercero.

El modelo base es un transformer de mezcla de expertos (MoE) con 48.116.926.336 parámetros totales según safetensors y una ventana de contexto nativa de 1.048.576 tokens, capada en esta build a 400.000 tokens (Stage-A) y con un valor práctico probado de en torno a 200.000 tokens en la configuración de referencia. La variante "V1 Censored" indica que se conserva literalmente la postura de rechazo del post-entrenamiento del modelo base, sin cirugía de alineamiento adicional.

Su relevancia reside en que permite ejecutar un MoE de clase 27B activos en hardware de consumo mediante GGUF y llama.cpp, con cuantizaciones Q4_K_M (aproximadamente 31 GB), Q8_0 (aproximadamente 51 GB) y BF16 (aproximadamente 96 GB), y con modo de razonamiento activado por defecto. Está pensado para despliegue local y para pipelines que necesiten contexto largo sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con poda REAP; top-8 enrutados + experto compartido |
| Parametros totales | 48.116.926.336 (safetensors); nombre comercial "27B-A3B" |
| Parametros activos | Clase A3B (top-8 enrutados + experto compartido); cifra exacta no disponible |
| Longitud de contexto | 1.048.576 nativa en el base; 400.000 capada en esta build; ~200.000 probados en la configuracion de referencia |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (f16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una poda del MoE Qwen4-35B-A3B: cada capa MoE original tenía 256 expertos enrutados y, tras REAP a ratio 0,25, conserva 192. La poda se realizó en una sola pasada con calibración sobre el dataset theblackcat102/evol-codealpaca-v1 (128 muestras de 2.048 tokens, semilla 42, renorm del router activado). Los pesos MTP (multi-token prediction) se reinyectaron de forma consistente con la poda mediante promediado por saliencia. Todo el proceso se ejecutó en una única RTX 4090 en diciembre de 2026.

La procedencia del base está verificada por SHA-256 contra Qwen/Qwen4-35B-A3B main (7 de diciembre de 2026, auditoría el 9 de diciembre de 2026), con shards de pesos bit-idénticos. Los cambios respecto al base, conforme al aviso de la sección 4(b) de Apache-2.0, son: poda REAP a 0,25, reinyección de MTP, plantilla de chat embebida, cuantización y capado de contexto. El modelo es solo texto: no incluye proyector de visión (tensores `mmproj`). Existe un sidecar MTP de decodificación especulativa de aproximadamente 3,4 GB en BF16 que alimenta los ajustes de draft.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta ~200.000 tokens en la configuración probada).
- Razonamiento con modo thinking activado por defecto; el template embebido fija `reasoning_effort="high"` y `preserve_thinking`. Se puede ajustar vía kwargs a `xhigh`, `high` (por defecto), `low` u `off`; `enable_thinking=False` equivale a off.
- Razonamiento de varios pasos y cadenas de pensamiento preservadas.
- Generación de código y matemáticas (el dataset de calibración es de código, aunque no se publican benchmarks específicos).
- Decodificación especulativa mediante sidecar MTP (draft tokens de 2 a 0, umbral 0,75).
- No soporta visión ni audio (solo texto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código local: el modelo puede generar y revisar código en un entorno llama.cpp sin salida a la nube, útil en equipos con requisitos de confidencialidad; el dataset de calibración de código sugiere buena afinidad con tareas de programación.
- Análisis de documentación extensa: con ~200.000 tokens de contexto probados, permite resumir y consultar repositorios de documentación, expedientes o bases de conocimiento completas en una sola sesión.
- Razonamiento asistido por pasos: el modo thinking por defecto encaja en tareas de depuración lógica, análisis matemático y planificación multi-paso donde la cadena de pensamiento debe conservarse.
- Despliegue en estación de trabajo con GPU de consumo: la cuantización Q4_K_M (~31 GB) permite servir el modelo en una RTX 4090 24 GB combinada con RAM del sistema (la configuración de referencia usa 192 GB), con 23 capas MoE forzadas a CPU.
- Prototipado de agentes conversacionales: la ventana larga y el modo razonamiento permiten mantener estado de conversación y contexto de herramientas a lo largo de sesiones extensas.
- Evaluación de técnicas de compresión: sirve como referencia práctica para estudiar el impacto de REAP sobre un MoE en producción, comparando contra el base sin podar.
- Generación de texto con control de esfuerzo: los ajustes `reasoning_effort` permiten equilibrar latencia y calidad según la tarea (por ejemplo, `low` para respuestas rápidas y `high` para análisis profundo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M en torno a 31 GB de pesos (más caché KV); Q8_0 en torno a 51 GB; BF16 en torno a 96 GB. Con caché K/V en Q8_0 y contexto de 200.000 tokens, el consumo de memoria es considerable y requiere planificación.
- GPU recomendadas: la configuración de referencia probada es una RTX 4090 24 GB más 192 GB de RAM del sistema, con 23 capas MoE forzadas a CPU. Para servir todo en GPU se necesitan aceleradores de mayor memoria (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en Q4_K_M con offload parcial a CPU y RAM abundante; no cabe entero en una única GPU de 24 GB sin offload.
- Opciones de despliegue: llama.cpp (build ≥ b12969, recomendado v1.1.1/b12977), LM Studio (`lms get DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF`), Ollama ≥ v0.40.21 (incluye b12973). La ruta GGUF de vLLM no está soportada upstream (incidencia abierta con el loader `qwen4_moe`).
- Latencia y throughput: no disponible. La decodificación especulativa con sidecar MTP (draft tokens 2, umbral 0,75) puede reducir la latencia en generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Reap-Qwen4-27B-A3B-V1-Censored (este) | ~48,1B totales, clase A3B activos | 400k capado / ~200k probado | Apache-2.0 | GGUF en HF | Poda REAP de terceros, solo texto |
| Qwen/Qwen4-35B-A3B (base) | ~48,1B totales, clase A3B activos | 1.048.576 nativo | Apache-2.0 | safetensors en HF | Sin podar; mayor coste de memoria |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La poda REAP a ratio 0,25 puede degradar la calidad frente al base sin podar; no se publican benchmarks que cuantifiquen la pérdida.
- El modo thinking está activado por defecto y consume tokens adicionales; sin control de `reasoning_effort` puede aumentar latencia y coste.
- La etiqueta "Censored" indica que conserva la postura de rechazo del base; puede negarse a responder ciertos temas.
- Riesgo de alucinación inherente a modelos generativos; no se documentan medidas específicas de mitigación.
- Contexto práctico limitado a ~200.000 tokens en la configuración probada, muy por debajo de los 400.000 anunciados; el propio autor advierte que "las agujas mandan" sobre el papel.
- Requiere builds recientes de llama.cpp (≥ b12969); versiones anteriores fallan con `unknown pre-tokenizer type: 'qwen4'`. vLLM no soporta la ruta GGUF.
- Solo texto: sin visión ni audio.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero es un derivado de terceros no oficial de Qwen; conviene auditar la procedencia antes de producción.
- El sidecar MTP para decodificación especulativa no está incluido en el repo; hay que solicitarlo en Discussions.
- Repo de 178,4 GB; el tier BF16 (~96 GB) exige almacenamiento y RAM considerables.

## Enlaces

- Hugging Face: https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper REAP (Cerebras): https://arxiv.org/abs/2510.13999
- Dataset de calibración: https://huggingface.co/datasets/theblackcat102/evol-codealpaca-v1
- PR de llama.cpp (pre-tokenizer qwen4): https://github.com/ggml-org/llama.cpp/pull/33626

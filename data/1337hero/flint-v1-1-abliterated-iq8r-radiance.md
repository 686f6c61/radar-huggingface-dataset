# 1337Hero/flint-v1.1-abliterated-iq8r-radiance

## Resumen

Flint v1.1 Abliterated IQ8R es una cuantización en formato `.rad` del modelo `orcarouter/Flint-v1.1-abliterated`, un fine-tune "abliterated" (con las direcciones de rechazo eliminadas) del modelo base `RecursiveSI/flint-v1.1` de Recursive. La cuantización la publica el usuario 1337Hero y está empaquetada específicamente para el motor de inferencia radiance, orientado a GPUs AMD con arquitectura RDNA4 y ROCm. No es un modelo nuevo, sino un artefacto de despliegue: los pesos se han convertido a int8 con rotación de Walsh-Hadamard para reducir el uso de memoria manteniendo la fidelidad numérica.

El modelo subyacente es un MoE de 39,8B parámetros con 49 capas, 256 expertos enrutados con top-6 más un experto compartido, y aproximadamente 2,5B parámetros activos por token. Soporta una ventana de contexto de 262.144 tokens, tool calling y modo de razonamiento siempre activo (etiquetas think). La cuantización ocupa 37,93 GiB y está pensada para ejecutarse con tensor parallelism de 2 sobre dos tarjetas de 32 GiB, como las AMD Radeon AI PRO R9700.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de cuantización int8 con rotaciones Hadamard para un MoE grande sobre hardware AMD; por otro, al ser un modelo "abliterated" y sin benchmarks publicados, conviene tratarlo con cautela en entornos de producción. El repositorio no incluye evaluación de calidad frente al BF16 original ni resultados de suites de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (arquitectura `flint`), 49 capas, 256 expertos enrutados top-6 + 1 experto compartido |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (int8 rotado con Walsh-Hadamard, `fwht128`) en tronco y expertos; router, norms, attention sinks y embeddings en bf16; `lm_head` en int8 plano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor del motor radiance); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 49 capas y 256 expertos enrutados con activación top-6, más un experto compartido siempre activo. Con 39,8B parámetros totales y unos 2,5B activos por token, el coste computacional por token es bajo en relación al tamaño del checkpoint, lo que explica el rendimiento reportado en decodificación. El contexto nativo es de 262.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica de esta publicación no está en el entrenamiento sino en el proceso de cuantización. Los pesos del tronco (atención, capas densas y `gate_up` del experto compartido) se almacenan como códigos int8 con una escala u8 por cada fila y 256 columnas, bajo una escala bf16 por fila, y cada bloque de 128 columnas se rota mediante una transformada de Walsh-Hadamard antes del redondeo. Los 256 expertos enrutados de cada capa usan int8 rotado con una escala bf16 por fila y 128 columnas. El redondeo es round-to-nearest con búsqueda de escala y sin datos de calibración. La conversión procesa 36.781 tensores del checkpoint y escribe 24.700 pesos (24.359 cuantizados y 341 conservados en bf16). El error máximo de cuantización por peso reportado es de 7,9e-3 en `blk.0.attn_output`. No se ha medido la divergencia KL frente al modelo BF16.

## Capacidades

- Generación de texto y razonamiento: el modo de razonamiento está siempre activo; el modelo emite tokens de razonamiento (etiquetas think) antes de la respuesta final.
- Generación de código: probado con un prompt de programación que produjo una respuesta de 803 tokens con 770 tokens de razonamiento previos.
- Tool calling: devuelve respuestas estructuradas con `tool_calls` en el endpoint `/v1/chat/completions` con formato compatible con OpenAI.
- Flujos agénticos: la combinación de tool calling, contexto de 262.144 tokens y razonamiento siempre activo lo hace apto para tareas de varios pasos.
- Multilingüismo: no disponible; la model card no documenta los idiomas soportados.
- Sin capacidades multimodales: la model card indica explícitamente "text + tool calling + thinking", sin visión ni audio.
- Sin drafter especulativo: la decodificación especulativa no está habilitada en este contenedor.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en un servidor compatible con la API de OpenAI y resolver tareas de generación y refactorización de código, con tool calling para consultar repositorios o ejecutar tests. Su throughput de 144 tok/s en decodificación de un solo stream lo hace viable para asistentes interactivos.
- Agentes autónomos de varios pasos: con 262.144 tokens de contexto y tool calling estructurado, puede mantener el estado de una tarea larga (búsqueda, lectura de ficheros, ejecución de comandos) sin truncar el historial.
- Despliegue sobre hardware AMD: es uno de los pocos artefactos pensados explícitamente para RDNA4 y ROCm con un motor dedicado, útil en entornos donde no hay GPUs NVIDIA disponibles.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con razonamiento explícito para trazabilidad.
- Investigación sobre cuantización: el contenedor y la receta `flint-iq8r.recipe` sirven como referencia reproducible para estudiar el efecto de las rotaciones Hadamard en la cuantización int8 de MoE.
- Experimentación con modelos sin alineamiento: al ser una variante abliterated, puede usarse en investigación sobre comportamiento de modelos sin rechazo, siempre con las salvaguardas adecuadas y sin exposición directa a usuarios finales.
- Servicio de inferencia multi-tenant: la configuración de referencia admite hasta 8 secuencias concurrentes con KV cache en int8, adecuada para cargas moderadas en dos tarjetas de 32 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de inferencia en hardware concreto:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificación, un solo stream | 144 tok/s | Respuesta de 803 tokens (código), 2× AMD Radeon AI PRO R9700, tp=2, KV i8 |
| Time to first token | 75 ms | Mismas condiciones |
| Comparación llama.cpp Mix-22G GGUF | ~106 tok/s | Una sola tarjeta de la misma máquina |
| Error máximo de cuantización | 7,9e-3 | Peso `blk.0.attn_output` |
| Divergencia KL frente a BF16 | no medida | — |

## Requisitos de hardware

- VRAM: el contenedor ocupa 37,93 GiB, por lo que requiere al menos 2 GPUs de 32 GiB con tensor parallelism 2 (parallelismo de expertos: cada tarjeta aloja 128 expertos completos por capa). No cabe en una sola GPU de consumo.
- GPUs recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GiB) es el hardware validado. Al estar orientado a RDNA4 y ROCm, no se contemplan GPUs NVIDIA en esta publicación.
- GPU de consumo: no es viable; el tamaño del checkpoint y la necesidad de tp=2 lo excluyen de tarjetas de 24 GiB o menos.
- Despliegue: exclusivamente mediante el motor radiance 2.8.0 o superior, con imagen Docker `stilldeadcode/radiance:2.8.0`. No se distribuyen pesos en GGUF ni safetensors en este repositorio, por lo que llama.cpp, vLLM, TGI u Ollama no pueden cargar este artefacto directamente.
- Configuración de referencia: `tp: 2`, `max-model-len: 262144`, `max-num-seqs: 8`, `kv-cache-dtype: i8`, `gpu-headroom-mib: 512`.
- Latencia y throughput: 144 tok/s de decodificación y 75 ms de TTFT en el hardware validado; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Flint v1.1 Abliterated IQ8R (este) | 39,8B MoE (2,5B activos) | 262.144 | `.rad` (radiance) | Apache 2.0 | AMD RDNA4, ROCm, tp=2 |
| StillDeadcode/flint-iq8r | 39,8B MoE (2,5B activos) | 262.144 | `.rad` (radiance) | Apache 2.0 | AMD RDNA4, ROCm |
| orcarouter/Flint-v1.1-abliterated | 39,8B MoE (2,5B activos) | 262.144 | safetensors BF16 | Apache 2.0 | Multi-GPU, mayor VRAM |
| RecursiveSI/flint-v1.1 | 39,8B MoE (2,5B activos) | 262.144 | safetensors BF16 | Apache 2.0 | Multi-GPU, mayor VRAM |

La diferencia principal frente a `StillDeadcode/flint-iq8r` es que este último aplica la misma receta a los pesos originales, mientras que aquí se aplica a la variante abliterated. Frente a las versiones BF16, la ventaja es la reducción de memoria a costa de una pérdida de precisión no cuantificada. No se dispone de benchmarks comparativos de calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado las direcciones de rechazo, por lo que puede generar contenido que el modelo original rechazaría. No es adecuado para exposición directa a usuarios finales sin filtros adicionales.
- Sin evaluación de calidad: no se ha medido la divergencia KL ni ejecutado ninguna suite de benchmarks frente al BF16, así que se desconoce el impacto real de la cuantización en tareas de razonamiento y código.
- Riesgo de alucinación: no documentado por el autor; como en cualquier modelo generativo, debe validarse la salida en contextos críticos.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento aceptable en castellano u otras lenguas distintas del inglés.
- Dependencia de hardware y software: solo funciona con radiance 2.8.0 o superior sobre AMD RDNA4 con ROCm; no hay portabilidad a otros motores ni a GPUs NVIDIA.
- Contexto largo y coste de razonamiento: los tokens de razonamiento cuentan dentro de `max_tokens`; una respuesta corta puede consumir cientos de tokens de pensamiento antes de responder, lo que afecta a la latencia percibida y al coste.
- Licencia: Apache 2.0 permite uso comercial, pero el carácter abliterated traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-12-10): conviene verificar la procedencia y la integridad del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1337Hero/flint-v1.1-abliterated-iq8r-radiance
- Modelo base (abliterated): https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Cuantización de referencia con la misma receta: https://huggingface.co/StillDeadcode/flint-iq8r
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `stilldeadcode/radiance:2.8.0`

# ikatkov/Qwen3.8-27B-OCR-r4-GGUF

## Resumen

Qwen3.8-27B-OCR-r4-GGUF es una cuantización GGUF de un ajuste fino del modelo vision-language Qwen/Qwen3.8-27B, desarrollado por el usuario ikatkov y publicado bajo licencia Apache 2.0. El modelo está especializado en OCR de texto plano de alta precisión sobre documentos técnicos: revistas escaneadas, libros de electrónica, hojas de datos, tablas y esquemas de circuitos, con material de prueba en inglés, ruso y polaco que abarca desde la década de 1920 hasta la de 2020.

El problema que aborda es doble. Por un lado, los modelos vision-language genéricos tienden a inventar listas de componentes falsas (secuencias como R1, R2 hasta R1000) al leer esquemas eléctricos, en lugar de transcribir los designadores reales (R12, C5, U3) y sus valores (4.7k, 100nF). Por otro, sufren bucles de repetición infinitos con líneas de puntos, anuncios clasificados o líneas de rejilla, que agotan el límite de tokens sin producir salida útil. Este ajuste corrige ambos comportamientos y ofrece salida en texto plano limpio, sin Markdown inyectado.

La relevancia actual del modelo reside en su enfoque práctico para digitalización masiva de archivos técnicos: preserva la cabeza de predicción multi-token (MTP) del modelo base, lo que permite decodificación especulativa integrada y duplica la velocidad de generación en hardware de consumo. Con 27.320.697.856 parámetros y un repositorio de 30 GB, está pensado para ejecutarse en LM Studio y llama.cpp en macOS, Windows y Linux, así como en servidores vLLM mediante la variante FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (hereda la de Qwen/Qwen3.8-27B), con cabeza MTP de predicción multi-token preservada |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se documenta el máximo nativo) |
| Tipos de cuantizacion | Q8_0 para el modelo principal; mmproj en BF16 |
| Idiomas soportados | Inglés, ruso y polaco (probados); no se documenta una lista oficial de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo Q8_0 de 29,0 GB + mmproj BF16 de 931 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer vision-language, y se ajusta mediante LoRA de rango 16 y alpha 32 sobre el modelo base. El autor menciona un proceso de fusión del adaptador "shard by shard" que preserva la cabeza `mtp.*` del modelo original, lo que habilita la decodificación especulativa integrada. El adaptador LoRA se distribuye por separado (446 MB) junto con un script `merge_lora.py` para reconstruir el modelo completo en BF16 de 52 GB.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de que el material de prueba cubre revistas, libros de electrónica, hojas de datos, tablas y esquemas de circuitos en inglés, ruso y polaco desde los años veinte hasta los años veinte del siglo XXI. Tampoco se especifica si hubo RLHF o DPO. La innovación técnica destacable es la conservación de la cabeza MTP, que en LM Studio (llama.cpp 2.84+) activa automáticamente `draftMtp: true` con k=2 y una tasa de aceptación de borradores del ~94% en OCR, duplicando la velocidad de generación.

## Capacidades

- OCR de texto plano de alta precisión sobre documentos técnicos escaneados: revistas, libros de electrónica, hojas de datos, tablas y esquemas de circuitos.
- Lectura de esquemas de circuitos y layouts de PCB: captura designadores de componentes (R12, C5, DD1, U3), valores de piezas (4.7k, 100nF) y números de pin de circuitos integrados pequeños sin inventar listas secuenciales falsas.
- Transcripción columna a columna en orden de lectura, con salida en texto plano limpio sin encabezados Markdown, negritas, bloques de código ni subíndices LaTeX rotos.
- Manejo de líneas de puntos, guiones y campos de formulario en blanco, que se colapsan en un único espacio.
- Reducción drástica de bucles de repetición infinitos: 72% de páginas difíciles completadas sin bucle frente al 22% del modelo base.
- Capacidades multilingües limitadas a los idiomas probados (inglés, ruso, polaco), manteniendo el idioma original sin traducir.
- Modo no-thinking y valores greedy por defecto para OCR, configurados mediante `chat_template.jinja`.
- Decodificación especulativa integrada mediante la cabeza MTP.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.

## Casos de uso

- Digitalización masiva de revistas técnicas históricas: el modelo transcribe páginas escaneadas columna a columna en orden de lectura, manteniendo el idioma original y colapsando líneas de puntos, lo que lo hace adecuado para archivos con material de los años veinte a los setenta.
- Extracción de texto de libros de electrónica y manuales de servicio: captura designadores de componentes y valores sin generar listas falsas, lo que permite reconstruir índices de piezas y tablas de componentes de forma fiable.
- Procesamiento de hojas de datos (datasheets) de circuitos integrados: lee números de pin y valores de componentes en esquemas de alta resolución (escaneos de 4200 px), útil para ingeniería inversa y documentación de hardware.
- Automatización de pipelines de OCR en servidores: la variante FP8 alcanza ~2.730 páginas/hora en una H100 con decodificación especulativa MTP k=2, lo que la hace viable para digitalización por lotes a gran escala.
- OCR en estación de trabajo con hardware de consumo: la variante GGUF Q8_0 corre en LM Studio y llama.cpp sobre Apple Silicon, Windows y Linux, con ~23 tok/s en un M1 Max de 64 GB, adecuada para flujos de trabajo individuales de investigadores.
- Procesamiento de anuncios clasificados y tablas de contenidos propensos a bucles: el modelo completa el 72% de estas páginas sin bucle frente al 22% del modelo base, lo que reduce la intervención manual en la revisión de resultados.
- Integración en aplicaciones de escritorio mediante LM Studio Discover: descarga automática del modelo Q8_0 y el adaptador de visión mmproj, con configuración de temperatura 0 y penalización de repetición desactivada para OCR determinista.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron sobre números de revista completamente excluidos del entrenamiento, con una única NVIDIA H100 SXM de 80 GB y 32 peticiones concurrentes.

Precisión (F1 a nivel de palabra):

| Conjunto de prueba | Qwen3.8-27B base | r4 (BF16) | r4-FP8 (Block-FP8) |
|---|---:|---:|---:|
| Páginas de revista limpias y estándar (inglés) | 99,7% | 99,8% | 99,8% |
| Páginas técnicas y esquemáticas escaneadas (inglés, 26 páginas) | 96,2% | 98,5% | 98,5% |
| Páginas técnicas y esquemáticas escaneadas (ruso, 12 páginas) | 96,8% | 98,4% | 98,5% |
| Páginas de revista escaneadas aleatorias (40 páginas) | no disponible | 97,2% | 97,2% |
| Páginas difíciles propensas a bucles (36 anuncios, índices, listas de piezas) | 22% completadas (FP8) | 72% completadas | 69% completadas |

Rendimiento en 1× NVIDIA H100 (80 GB):

| Configuración de servicio | Escaneos estándar 300 DPI (~2550×3300 px) | Escaneos de alta resolución 4200 px | Aceleración vs. BF16 base |
|---|---:|---:|---:|
| Qwen3.8-27B base (BF16) | ~1.100 páginas/hora | ~760 páginas/hora | 1,0× |
| Qwen3.8-27B-FP8 base (propenso a bucles) | ~1.635 páginas/hora | ~1.180 páginas/hora | 1,5× |
| r4 (BF16) | ~1.130 páginas/hora | ~800 páginas/hora | 1,0× |
| r4-FP8 (Block-FP8) | ~1.700 páginas/hora | ~1.180 páginas/hora | 1,5× |
| r4-FP8 + decodificación especulativa MTP k=2 | ~2.730 páginas/hora | ~1.720–1.860 páginas/hora | 2,3×–2,5× |

## Requisitos de hardware

- VRAM/RAM estimada: ~31 GB para la variante GGUF Q8_0 (29,0 GB de pesos + 931 MB de mmproj BF16); ~32 GB para la variante FP8, que encaja en GPU de 48–80 GB; ~30 GB de RAM unificada para la variante MLX 8-bit (Mac de 48–64 GB o más).
- GPU recomendadas: NVIDIA H100 SXM de 80 GB para servidores (benchmarks oficiales); GPU de 48–80 GB para la variante FP8 con vLLM.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamaño de pesos (~30 GB); en Apple Silicon requiere un Mac con 48–64 GB de memoria unificada o más (probado en M1 Max de 64 GB).
- Opciones de despliegue: LM Studio (recomendado para escritorio), llama.cpp / llama-server (Metal, CUDA, Vulkan, ROCm y CPU), vLLM (variante FP8, recomendada para servidor) y mlx-vlm (variante MLX 8-bit en Python para Apple Silicon).
- Latencia y throughput: ~23 tok/s en M1 Max de 64 GB con MTP k=2 (~11,5 tok/s sin MTP); ~2.730 páginas/hora en H100 con r4-FP8 y MTP k=2 para escaneos estándar de 300 DPI; ~1.720–1.860 páginas/hora para escaneos de 4200 px.
- Tasa de aceptación de borradores MTP: ~94% en OCR con k=2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| ikatkov/Qwen3.8-27B-OCR-r4-GGUF | 27,3 B | 32.768 (usado en ejemplo) | Apache 2.0 | GGUF Q8_0 + mmproj BF16 | Especializado en OCR técnico; MTP integrado; ~23 tok/s en M1 Max |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | no disponible | safetensors, FP8, BF16 | Modelo generalista; propenso a bucles en anuncios y tablas (22% de páginas difíciles completadas); F1 de 96,2% en esquemas en inglés |
| ikatkov/Qwen3.8-27B-OCR-r4-FP8 | 27,3 B | no disponible | Apache 2.0 | Block-FP8 | Variante servidor recomendada; 2,2×–2,4× más rápida que BF16 con MTP y sin pérdida de precisión |
| ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit | 27,3 B | no disponible | Apache 2.0 | MLX 8-bit | Variante para Apple Silicon vía mlx-vlm; ~12 tok/s en M1 Max; sin MTP |

No se dispone de datos de benchmarks frente a otros modelos de OCR especializados (por ejemplo, familias dedicadas a document understanding) en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a OCR de texto plano; no se documentan capacidades generales de razonamiento, código o matemáticas más allá de las heredadas del modelo base.
- Los idiomas probados son inglés, ruso y polaco; el rendimiento en otros idiomas no está verificado y la lista oficial de idiomas no está disponible.
- Riesgo de alucinación en esquemas: aunque el ajuste reduce la invención de listas secuenciales falsas, no se garantiza su eliminación total en documentos muy degradados.
- El 28% de las páginas difíciles propensas a bucles no se completan limpiamente en la variante BF16 (31% en FP8), por lo que se requiere revisión manual en esos casos.
- La ventana de contexto máxima nativa no se documenta; el ejemplo de llama-server usa 32.768 tokens, insuficiente para documentos de muchas páginas en una sola pasada.
- El modelo requiere configuración específica (temperatura 0, penalización de repetición desactivada, prompt de OCR concreto) para obtener los resultados publicados; desviarse de ella puede degradar la calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que conviene verificar por separado.
- El repositorio tiene 598 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación independiente.
- El modelo se publicó el 3 de diciembre de 2026 y se actualizó el mismo día; no hay historial de versiones que permita evaluar su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Variante MLX 8-bit: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Adaptador LoRA: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA

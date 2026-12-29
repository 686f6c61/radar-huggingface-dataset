# Hob-forge/Agent-Venus-35BA3B-GGUF

## Resumen
Agent-Venus-35BA3B es un modelo multimodal de tipo imagen-texto a texto basado en una arquitectura MoE (`Qwen4Exp`) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos, desarrollado originalmente por inclusionAI y publicado con licencia Apache-2.0. Este repositorio, `Hob-forge/Agent-Venus-35BA3B-GGUF`, contiene conversiones GGUF completas para `llama.cpp` con optimizaciones específicas: cuantización con precisión protegida de componentes críticos, embeddings por capa (PLE) separados en shards con carga lazy-mmap, cabezal de borrador MTP para decodificación especulativa y proyector de visión.

La relevancia de esta publicación radica en su enfoque práctico para desplegar un modelo MoE multimodal de 35B en GPUs de consumo de 12 GB mediante `--cpu-moe` y carga lazy de embeddings. El autor verifica el funcionamiento en vivo en una RTX 5070 de 12 GB con decodificación especulativa activa y visión integrada, documentando tasas de aceptación del borrador entre el 45,8 % y el 55,8 %.

El modelo hereda del upstream un contexto nativo de 1 millón de tokens, capacidades de tool use, razonamiento con etiquetas think y soporte multimodal de visión. El repositorio ocupa 126,4 GB en total por incluir múltiples cuantizaciones del tronco, dos variantes del shard PLE, el cabezal MTP y el proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`Qwen4Exp`) con Gated DeltaNet, Hyper-Connections, Per-Layer Embeddings y proyector de visión multimodal |
| Parametros totales | aproximadamente 35B (20.480.458.752 según metadatos del Hub para los pesos del tronco) |
| Parametros activos | aproximadamente 3B (denominación A3B) |
| Longitud de contexto | 1M nativo (24.000 pensado para 32K en la verificación de 12 GB; 65.536 en configuración de 24 GB+) |
| Tipos de cuantizacion | Tronco: Q4_K_M, Q6_K, Q8_0 (precisión protegida); PLE: IQ4_NL, Q8_0; MTP: Q8_0; mmproj: BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base upstream) |

## Arquitectura y entrenamiento
El modelo upstream combina tres innovaciones arquitectónicas destacables. En primer lugar, una mezcla de expertos de tipo `Qwen4Exp` con aproximadamente 35B parámetros totales y unos 3B activos, lo que permite una inferencia muy inferior en cómputo a un modelo denso de tamaño comparable. En segundo lugar, capas recurrentes Gated DeltaNet (state-space) combinadas con atención completa convencional, una arquitectura híbrida que reduce el coste del contexto largo. En tercer lugar, Hyper-Connections y Per-Layer Embeddings (PLE): el tensor `per_layer_token_embd.weight` concentra unos 20B parámetros y se ha separado en este repositorio en shards independientes para habilitar carga lazy-mmap.

La conversión de Hob-forge aplica "precisión protegida": las proyecciones recurrentes Gated DeltaNet (`ssm_*`) y los puentes PLE (`ple_*`) se mantienen en F16, las proyecciones del indexador (`indexer.*`) en BF16, y Hyper-Connections, atención completa, expertos compartidos y embeddings de entrada/salida en Q8_0. Los detalles de entrenamiento upstream (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento, con modo de pensamiento mediante etiquetas think.
- Generación de código, verificado en la model card con una implementación de caché LRU+TTL en Python.
- Capacidades multimodales de visión: comprensión de imágenes (identificación de formas, colores y orden espacial verificado en vivo).
- Tool calling y function calling nativos, verificado con llamadas paralelas válidas a `run_shell`.
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo nativo de hasta 1 millón de tokens en el modelo base.
- Decodificación especulativa mediante cabezal MTP dedicado (borrador Q8_0, aceptación del 45,8 %–55,8 %).
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso
- Asistente de programación en local: el modelo cabe parcialmente en 12 GB con `--cpu-moe` y genera código Python tipado; la verificación en vivo demuestra implementaciones limpias de estructuras de datos.
- Automatización de agentes con tool calling: el soporte nativo de `run_shell` y llamadas paralelas permite construir agentes que ejecutan comandos y encadenan herramientas en flujos de trabajo técnicos.
- Análisis de documentos con imágenes: el proyector de visión (`mmproj`, 861 MiB en BF16) permite procesar capturas de pantalla, gráficos y diagramas junto con texto, útil para revisión de documentación técnica.
- Atención al cliente con contexto extenso: el contexto nativo de 1M tokens del modelo base permite conservar historiales multi-turno muy largos, aunque en 12 GB la ventana práctica se reduce a 32K.
- Procesamiento de repositorios completos: combinado con tool calling y contexto largo, el modelo puede analizar múltiples archivos fuente en una sola pasada (65K en GPUs de 24 GB+).
- Prototipado en estaciones de trabajo con poca VRAM: la carga lazy de PLE y los shards separados permiten probar un MoE de 35B en tarjetas de 12 GB, algo inviable con cuantizaciones clásicas sin offload.
- Despliegue con decodificación especulativa: el cabezal MTP incluido acelera la generación en GPUs con offload completo (sin `--cpu-moe`), reduciendo el coste por token en serving local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se documentan mediciones de inferencia en vivo en la model card:

| Configuracion | VRAM | Tarea | Velocidad | Aceptacion MTP | Resultado |
|---|---|---|---|---|---|
| Tronco + PLE (base) | 4.703 MiB | Caché LRU+TTL en Python | 7,73 tok/s | — | Código limpio |
| Tronco + PLE + MTP + mmproj | 7.405 MiB | Caché LRU+TTL en Python | 7,42 tok/s | 45,8 % (media 2,37) | Código limpio |
| Tronco + PLE + MTP + mmproj | 7.405 MiB | Tool call `run_shell` | 8,31 tok/s | 55,8 % (media 2,67) | Llamadas paralelas válidas |
| Tronco + PLE + MTP + mmproj | 7.405 MiB | Visión (formas y colores) | 7,25 tok/s | 53,0 % (media 2,59) | Identificación correcta |

Nota del autor: con `--cpu-moe` en 12 GB la sobrecarga de verificación en CPU compensa parcialmente la ganancia de MTP; en GPUs con offload completo (`-ngl 99` sin `--cpu-moe`) se captura la ganancia completa. No se han verificado perplejidad por corpus ni divergencia KL frente a BF16 en ninguna de las cuantizaciones.

## Requisitos de hardware
- VRAM estimada: 4,7 GB en configuración base (tronco Q4_K_M + PLE IQ4_NL + CPU MoE), 7,4 GB añadiendo MTP y mmproj; con `prot-Q8_0` + `ple-Q8_0` el tronco y el shard suman unos 55 GB mayores que requieren offload o más VRAM.
- GPUs recomendadas: RTX 5070 de 12 GB (verificada en vivo por el autor con CUDA); configuraciones de 24–32 GB permiten offload completo de expertos MoE y capturar la aceleración completa de MTP.
- Cabe en GPU de consumo: sí, en 12 GB con `--cpu-moe`, `--lazy-mode auto` y cuantización `prot-Q4_K_M` + `ple-IQ4_NL`.
- Opciones de despliegue: `llama-server` / `llama.cpp` (requiere build compatible con `qwen4exp`, `--ple`, `--lazy-mode` y `--spec-type draft-mtp`); endpoints compatibles con la API de OpenAI según los tags.
- Latencia y throughput: 7,25–8,31 tok/s medidos en RTX 5070 de 12 GB con offload parcial; se espera mayor throughput con offload completo, no cuantificado en la información disponible.
- Consejo del autor para WSL2 con unidades 9p: añadir `--load-mode none` para arranque secuencial rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (este, GGUF) | ~35B MoE (~3B activos) | 1M nativo | Visión + texto | Apache-2.0 | GGUF en HF |
| inclusionAI/Agent-Venus-35BA3B | ~35B MoE (~3B activos) | 1M nativo | Visión + texto | Apache-2.0 | Modelo base en HF (safetensors) |
| Qwen consimilares MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base upstream y de esta conversión GGUF; no hay información sobre modelos comparables en la documentación analizada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; asumir los sesgos habituales de modelos entrenados con datos web.
- Riesgo de alucinación: no cuantificado en la model card; el modelo incorpora modo de pensamiento que puede ayudar pero no elimina el riesgo.
- Idiomas soportados: no disponibles; no hay evidencia de calidad en castellano específicamente.
- La cuantización `prot-Q4_K_M` y demás variantes no han sido evaluadas con perplejidad ni KL frente al BF16 original, lo que impide cuantificar la pérdida de calidad.
- Con `--cpu-moe` en 12 GB, el MTP no acelera de forma apreciable (7,42–8,31 tok/s frente a 7,73 tok/s base); la ganancia real solo se obtiene con offload completo.
- Requiere una compilación específica de `llama.cpp` con soporte de `qwen4exp`, `--ple`, `--lazy-mode` y `--spec-type draft-mtp`; las builds estándar no pueden cargar estos archivos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar restricciones heredadas del modelo base upstream.
- Repositorio creado y actualizado el 28-12-2026, con 0 descargas y 0 likes: código reciente y poca validación comunitaria.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Hob-forge/Agent-Venus-35BA3B-GGUF
- Modelo base upstream: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Manifiesto de integridad: https://huggingface.co/Hob-forge/Agent-Venus-35BA3B-GGUF/blob/main/SHA256SUMS.txt

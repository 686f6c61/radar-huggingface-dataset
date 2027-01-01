# AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom

## Resumen
Muse-Glimmer-1.5-30B-GGUF-loom es un paquete de despliegue para el modelo multimodal (image-text-to-text) Muse-Glimmer-1.5-30B en formato GGUF, empaquetado como programa `.loom` con una tarjeta `model.json` para el runtime Loom sobre GPUs AMD (ROCm). Lo publica AdamAlgaert, tomando como modelo base `meta-models/Muse-Glimmer-1.5-30B-GGUF` (checkpoint `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, cuantización Q4_K) sin modificar. El autor generó el paquete con el flujo `loom-skills` en una AMD Radeon AI PRO R9700.

Su relevancia está en la ingeniería de inferencia que aplica: cache KV compacta (rings F16 en capas sliding y paged INT4 asimétrico en capas globales), decodificación especulativa con borrador DFlash2 a profundidad 15 (7 en modo adaptativo) y presets que sirven hasta 1.048.576 tokens de contexto nativo. Resuelve el problema de ejecutar un modelo multimodal de 30.000 millones de parámetros con ventanas de contexto extremas sobre hardware AMD de una sola GPU dentro de un presupuesto de memoria de 34 GB.

La licencia es MIT y el paquete está orientado a servir el modelo vía `loom-serve` o Lemonade, no a un uso en PyTorch/llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (transformer con capas sliding y globales; 39 capas sliding de objetivo, 13 capas globales, 5 capas DFlash2 de borrador; vision/ATEM15) |
| Parametros totales | 30B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens nativos en el preset `full`; 262.144 en `text` y `vision`; 196.608 en `draft` |
| Tipos de cuantizacion | Q4_K (INT4-Q4_K.gguf); KV cache ring F16 y paged INT4 asimétrico grupo-32; prefijo F16 exacto de 2.048 posiciones globales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como binarios `.loom` + `model.json`) |

## Arquitectura y entrenamiento
Treinta mil millones de parámetros con un patrón híbrido de atención: 39 capas sliding-window (anillo F16 de 3.071 slots = ventana 2.048 + escritura máxima 1.024 − 1), 13 capas de atención global completa y 5 capas de borrador DFlash2. Las capas globales usan KV paginado asimétrico INT4 con grupo 32 (K/V por grupo, FP16 para `d` y `m`, 16 bytes de código por 32 valores, 4.160 B por posición repartidos en 26 planos) y mantienen las 2.048 primeras posiciones globales en prefijo F16 exacto. El estado recurrente ocupa 212.800.512 B (202,9 MiB) por ranura; 8 ranuras cargan 1,70 GB del presupuesto elástico de 34 GB.

El paquete no entrena nada: es un artefacto de despliegue generado desde `loom-skills` (rama main, commit `115655e4`) con el ejemplo de Muse-Glimmer, adaptado para manejo específico de visión/ATEM15 y kernels de KV compacta. Incluye decodificación especulativa DFlash2 (profundidad compilada 15, profundidad superficial adaptativa 7, propuestas en árbol con troceo de 256 posiciones en contexto largo), kernels de atención en árbol con split/dsplit, commit de árbol compacto sobre anillo, prefijo y planos Q4, y prefill f16n Q4_K m256 con almacenamiento/swiglu/cat, barrido L2 (`GEMM_M256_SWZ=4`), fusión triple de proyección (`GEMM_CATN=3`) y flash2 prefill trims. La selección mid-GEMM segura (`SPEC_MM_FROM=9`, `SPEC_MM_SAFE_POS=2048`) desvía las filas de medios y los contextos Q4 largos a la ruta shallow matvec para mantener la equivalencia del objetivo en imagen y contexto largo.

Los datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada: esta ficha describe el paquete Loom, no una model card de entrenamiento.

## Capacidades
- Generación de texto y conversación multi-turno con hasta 1.048.576 tokens de contexto en el preset `full`.
- Razón u otro parámetro `reasoning_effort` (ejemplo en la tarjeta: `"low"`), con razonamiento configurable.
- Capacidades de visión: pipeline image-text-to-text, interpretación de imágenes junto con texto; las filas de medios tienen gating propio en el mote.
- Decodificación especulativa con borrador DFlash2 (árbol, profundidad adaptativa) con tasa de aceptación del 43% sobre 15.328 propuestas en las pruebas de gate.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) en `loom-serve` y distribución vía Lemonade (`lemonade pull ...`).
- Presets seleccionables para equilibrar contexto y modalidad: `full`, `text`, `draft` y `vision`.
- Rendimiento optimizado para GPUs gfx12 (AMD Radeon AI PRO R9700).

## Casos de uso
- Documentos muy extensos (informes, expedientes legales): con 1.048.576 tokens nativos se puede ingerir un corpus íntegro en una única sesión sin técnicas de chunking ni RAG, lo que simplifica pipelines de extracción y resumen.
- Análisis de imágenes con contexto largo: el preset `vision` (262.144 tokens) permite adjuntar imágenes (capturas de pantalla, planos, diagramas) y mantener el histórico completo de interacciones en un mismo hilo.
- Atención al cliente automatizada: conversaciones multi-turno con memoria de hasta 262.144 tokens en `text` y API OpenAI-compatible, lo que permite integrar el paquete en backends existentes sin cambiar el contrato de la API.
- Inferencia de código y razonamiento en servidor: el parámetro `reasoning_effort` y el borrador DFlash2 permiten ajustar el coste de cálculo por petición en función de la tarea.
- Despliegue on-premise con hardware AMD: al ejecutar sobre ROCm/`loom-serve` en una R9700 con presupuesto de 34 GB, encaja en entornos donde no hay GPUs NVIDIA o donde el presupuesto de VRAM es restrictivo.
- Alta concurrencia moderada: el estado recurrente (202,9 MiB por ranura) y las 8 ranuras que consumen 1,70 GB permiten multiplexar sesiones sin disparar el uso de memoria.
- Evaluación y benchmarking de kernels de KV compacta: las puertas de validación descritas (98/98 tests, 741/741 en los programas `text`/`draft`/`vision`) sirven como referencia para reproducir el comportamiento en otras GPUs.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Sí hay resultados de validación del paquete, no comparables a benchmarks públicos: las pruebas de kernel del preset `full` pasan 98/98 (`context-configs/r5-best2-nox2-ktest.log`), la suite combinada previa mantenida en `text`/`draft`/`vision` suma 741/741, los gates del preset `full` pasan en 2.023 s con admisión de contexto 1.048.369/1.048.576 y `pkg_hash ee57fab4fcac`, y el gate especulativo reporta 15.328 propuestas con aceptación del 43%, 8/23 completions idénticas y 15 casi empates, más 7 respuestas de contexto largo. Las mediciones locales en R9700 a 300 W son evidencia de desarrollo: el autor indica explícitamente que no son valores de tarjeta.

## Requisitos de hardware
- VRAM: el preset `full` usa `--memory_bytes=34000000000` (34 GB) con `--pool_backing=elastic`; la tarjeta base Q4_K de 30B no se puede ejecutar en una GPU de 24 GB con el contexto completo.
- GPU de referencia: AMD Radeon AI PRO R9700 (gfx12), única GPU con la que se generaron y midieron los artefactos.
- GPUs NVIDIA: no disponibles; el paquete está orientado a ROCm/AMD (etiqueta `radeon-r9700`) y el servicio usa `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), flujo `loom-fetch` + `loom-serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Consumo de memoria por ranura: 202,9 MiB de estado recurrente; 8 ranuras = 1,70 GB del presupuesto elástico.
- Latencia y throughput: no se aportan valores concretos en la información proporcionada. El rendimiento depende de `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y del límite de potencia por defecto de 300 W.
- Nota de compatibilidad: los ficheros del paquete son los mismos en cualquier GPU; solo cambia el preset y el presupuesto de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom | 30B | 1.048.576 (preset `full`) | MIT | Hugging Face, 534 descargas | Paquete específico para Loom/ROCm y AMD R9700; multimodal |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | no disponible | Hugging Face (base) | Checkpoint GGUF original; el paquete Loom lo toma sin modificar |
| Alternativas de 30B Q4_K en llama.cpp/Ollama | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada para una comparación cuantitativa |

No se dispone de comparaciones de rendimiento con otros modelos: la información proporcionada no incluye benchmarks ni datos de terceros.

## Limitaciones y advertencias
- El prefill de contexto largo es cuadrático en las 13 capas globales de atención completa: el coste crece de forma acentuada al acercarse a 1M tokens.
- Los rings solo admiten decodificación secuencial y rollback especulativo superficial dentro de `max_write`; el rewind profundo o el branching con caché de prefijo exige checkpoints (KV global más instantánea del ring) o volver a procesar los últimos ≤2.048 tokens.
- El paquete es específico del ecosistema Loom (`.loom`, `model.json`, `loom-serve`); no es un GGUF directamente utilizable en llama.cpp, Ollama o vLLM sin adaptación.
- El rendimiento medido corresponde a una única combinación de hardware (R9700) y configuración (300 W, espera activa, sesiones limpias); no hay garantía de los mismos valores en otras GPUs, ni siquiera AMD de otra generación.
- Riesgo de alucinación y sesgos: no hay información en la tarjeta del paquete sobre el comportamiento del modelo base en estos aspectos; las etiquetas de idioma son "no disponibles", por lo que se desconoce el soporte multilingüe real.
- Los números de aceptación especulativa (43%) proceden de una prueba de gate concreta; en contextos cortos o con prompts distintos puede variar.
- La licencia MIT del paquete cubre los artefactos de AdamAlgaert; no se detalla la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B-GGUF`, por lo que conviene verificarla antes de un uso comercial.
- Uso de CPU durante la generación: con `completion_spin_ns=4294967295` se consume CPU de forma activa mientras la GPU trabaja.

## Enlaces
- Hugging Face (paquete): https://huggingface.co/AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

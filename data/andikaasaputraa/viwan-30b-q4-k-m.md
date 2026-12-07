# Andikaasaputraa/viwan-30b-q4-k-m

## Resumen

VIWAN 1 - 30B es un modelo de lenguaje desarrollado por el usuario Andikaasaputraa y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de arquitectura híbrida que combina bloques Mamba-2, capas de mezcla de expertos (MoE) y bloques de atención intercalados, con 32.913.266.240 parámetros totales y aproximadamente 3.000 millones activos por token. Esta configuración busca un equilibrio entre capacidad y eficiencia computacional, permitiendo respuestas rápidas con un coste de inferencia reducido en comparación con modelos densos del mismo tamaño.

El modelo está orientado a conversación, programación, resolución de problemas técnicos, análisis y redacción, con soporte declarado para indonesio e inglés. Incorpora un modo de razonamiento paso a paso (thinking mode), capacidad de llamada a herramientas (tool calling) y una ventana de contexto declarada de 1 millón de tokens. El repositorio distribuido contiene exclusivamente una cuantización GGUF Q4_K_M de 25,4 GB, lo que lo hace desplegable en GPUs de consumo de gama alta y en configuraciones CPU con suficiente RAM.

La relevancia de este modelo radica en su arquitectura híbrida Mamba-2 + MoE, poco común en modelos de este tamaño, y en su ventana de contexto extremadamente larga combinada con un número reducido de parámetros activos. No obstante, la información pública disponible es limitada: no se detallan los datos de entrenamiento, el proceso de alineación ni los idiomas exactos soportados más allá de la mención a indonesio e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 + MoE + atención, con bloques intercalados (identificador `viwan`) |
| Parámetros totales | 32.913.266.240 (32,9 mil millones) |
| Parámetros activos | ~3 mil millones por token |
| Longitud de contexto | 1.000.000 tokens (declarado) |
| Tipos de cuantización | Q4_K_M (por defecto), Q8_0, BF16, NVFP4 (según benchmarks) |
| Idiomas soportados | Indonesio e inglés (declarados); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); BF16 y NVFP4 mencionados en benchmarks |
| Expertos | 128 expertos, 6 activos por token + 1 experto compartido |
| Capas (texto) | 53 |
| Tamaño oculto | 2.688 |
| Tamaño intermedio MoE (por experto) | 1.856 |
| Tamaño intermedio (experto compartido) | 3.712 |
| Cabezas de atención | 32 query / 2 KV (GQA), head_dim 128 |
| Configuración Mamba | 64 cabezas, head_dim 64, estado 128, expand 2 |
| Cabecera MTP (draft) | 1 capa |
| Vocabulario | 131.072 tokens |
| Visión | No (solo texto) |
| Fecha de publicación | 11 de agosto de 2026 |
| Requisito de Ollama | v0.32.9+ |

## Arquitectura y entrenamiento

La arquitectura de VIWAN 1 - 30B es una mezcla híbrida de tres tipos de bloque: Mamba-2 (modelo de espacio de estados), capas MoE y capas de atención, intercaladas a lo largo de 53 capas. La componente MoE emplea 128 expertos con 6 activos por token más un experto compartido, lo que reduce el cómputo por token a unos 3.000 millones de parámetros activos. Las capas de atención usan GQA con 32 cabezas de consulta y solo 2 de clave-valor, con dimensión de cabeza 128. La componente Mamba-2 emplea 64 cabezas con dimensión 64, estado 128 y factor de expansión 2. El modelo incluye además una cabecera MTP (multi-token prediction) de una capa, que puede habilitar decodificación especulativa.

No se dispone de información pública sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detalla la estrategia de entrenamiento de la ventana de 1 millón de tokens ni el proceso de ajuste para tool calling y modo thinking. La model card no incluye información sobre el corpus multilingüe ni sobre la proporción de datos en indonesio frente a inglés.

## Capacidades

- Generación de texto conversacional con respuestas estructuradas y concisas.
- Razonamiento paso a paso mediante modo thinking para preguntas complejas.
- Programación y resolución de problemas técnicos (el ejemplo de la model card muestra generación de funciones en Python).
- Llamada a herramientas (tool calling / function calling).
- Análisis y redacción técnica.
- Conversación multi-turno con contexto muy largo (hasta 1 millón de tokens declarados).
- Capacidad declarada de señalar supuestos erróneos o información incompleta y admitir desconocimiento.
- Multilingüe limitado a indonesio e inglés según la model card.
- Sin soporte de visión ni audio.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1 millón de tokens permite mantener historiales de conversación extensos y recuperar contexto de interacciones previas sin truncamiento, adecuado para sistemas de soporte con múltiples sesiones por usuario.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para generar parches, ejecutar tests y consultar documentación mediante funciones externas.
- Análisis de documentación técnica extensa: con contexto de 1M tokens puede procesar manuales, especificaciones o bases de código completas en una sola pasada, algo inviable en modelos con ventanas de 8K-128K.
- Asistente de razonamiento técnico: el modo thinking permite abordar problemas de depuración o diseño de sistemas que requieren descomposición en pasos.
- Agentes autónomos multi-paso: la combinación de tool calling y contexto largo facilita tareas de investigación o automatización que requieren múltiples llamadas a herramientas manteniendo el estado.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M de 25 GB, puede ejecutarse con Ollama en GPUs de consumo de 32 GB o en configuraciones CPU con ~29 GB de RAM.
- Procesamiento de texto en indonesio e inglés: útil para empresas con operaciones en Indonesia que necesiten un modelo con soporte nativo de ese idioma.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los pesos completos (no sobre la cuantización Q4_K_M del repo). Columnas BF16 y NVFP4:

| Benchmark | BF16 | NVFP4 |
|---|---|---|
| PinchBench | 85,37 | 83,43 |
| MMLU Pro | 81,94 | 81,62 |
| GPQA Diamond (sin herramientas) | 75,44 | 75,57 |
| IFBench (loose) | 71,88 | 72,88 |
| AA-LCR (contexto largo) | 52,00 | 49,19 |
| SWE-bench Verified | 51,56 | 52,80 |
| SWE-bench Multilingual | 39,33 | 36,47 |
| BrowseComp | 36,97 | 36,81 |
| SciCode | 32,60 | 31,38 |
| Terminal-Bench 2.1 | 24,58 | 23,46 |
| AA-Omniscience | 17,50 | 16,63 |
| HLE (solo texto, sin herramientas) | 11,72 | 10,47 |
| τ³-bench (Banking) | 9,28 | 9,48 |
| GDPval-AA-V2 | 832 | 865 |

Nota: GDPval-AA-V2 es una puntuación bruta, no un porcentaje. Las mediciones propias del autor (identidad, multilingüe, GSM8K, MATH, AIME, velocidad) figuran como "coming soon" y no están disponibles.

## Requisitos de hardware

- VRAM mínima estimada para contexto corto (~4K): aproximadamente 27 GB, lo que en la práctica requiere una GPU de 32 GB.
- RAM para inferencia solo en CPU con contexto corto: aproximadamente 29 GB.
- GPUs recomendadas: para Q4_K_M (25 GB) una RTX 5090 (32 GB) o A100 40 GB; para BF16 (66 GB) se necesita una A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en GPUs con 32 GB o más (RTX 5090); en GPUs de 24 GB no cabe la cuantización Q4_K_M completa.
- Opciones de despliegue: Ollama (etiqueta `NJIR/viwan:1.0-30b`, requiere v0.32.9+); llama.cpp para GGUF; los formatos BF16 y NVFP4 sugieren soporte en otros runners, pero no se detalla en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que las mediciones de velocidad están pendientes.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La combinación de arquitectura híbrida Mamba-2 + MoE con 32,9B totales y ~3B activos y contexto de 1M tokens no tiene una referencia directa documentada en la información disponible, por lo que no es posible establecer una comparativa rigurosa con alternativas concretas sin inventar datos.

## Limitaciones y advertencias

- La información sobre datos de entrenamiento, alineación (RLHF/DPO) y composición del corpus no está publicada, lo que impide evaluar sesgos de forma rigurosa.
- Riesgo de alucinación inherente a los modelos generativos; el autor declara que el modelo admite desconocimiento, pero no hay evaluación independiente que lo respalde.
- Soporte idiomático declarado limitado a indonesio e inglés; el rendimiento en castellano no está documentado.
- Los benchmarks publicados proceden del propio autor y no han sido verificados de forma independiente; además, se midieron sobre BF16/NVFP4, no sobre la cuantización Q4_K_M distribuida en el repo, por lo que el rendimiento real de esta última puede diferir.
- La ventana de 1M tokens está declarada pero no se aportan mediciones específicas de degradación en contextos muy largos (AA-LCR de 52,00 sugiere margen de mejora en tareas de contexto largo).
- El repositorio solo contiene GGUF Q4_K_M; no se distribuyen pesos BF16 ni safetensors en el repo, lo que limita el fine-tuning directo.
- Licencia Apache 2.0 permite uso comercial, pero al no haber información sobre la procedencia de los datos de entrenamiento, persiste incertidumbre sobre posibles reclamaciones de terceros.
- El modelo tiene pocas descargas (158) y cero likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- Requiere Ollama v0.32.9 o superior; versiones anteriores pueden no soportar la arquitectura `viwan`.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-30b-q4-k-m
- Ollama: `NJIR/viwan:1.0-30b` (referencia en la model card; no se proporciona URL directa)

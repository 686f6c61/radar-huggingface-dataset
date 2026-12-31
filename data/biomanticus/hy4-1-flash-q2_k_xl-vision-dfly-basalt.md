# Biomanticus/Hy4.1-flash-Q2_K_XL-Vision-DFly-Basalt

## Resumen

Hy4.1-flash Q2_K_XL Vision DFly Basalt es un paquete cuantizado y convertido del modelo multimodal tencent/Hy4.1-flash, un transformer de mezcla de expertos (MoE) con 220.000 millones de parámetros totales y 12.000 millones activos. Lo publica el usuario Biomanticus en Hugging Face y deriva del GGUF Q2_K_XL de Serveurperso, al que añade el proyector visual oficial de Tencent, un módulo Engram convertido de BF16 a E4M3 y un drafter DFly2.1 para decodificación especulativa dentro del motor Basalt.

El modelo resuelve tareas de razonamiento multimodal imagen-texto en inglés y chino, con soporte de modo de razonamiento, llamadas a herramientas y sesiones de agente. Su relevancia radica en que comprime un modelo de 220.000 millones de parámetros en un formato Q2_K_XL que separa los pesos (VRAM/RAM) de la tabla Engram (RAM/SSD), lo que permite ejecutarlo en hardware de servidor sin GPU de 80 GB múltiples.

Al ser una cuantización de terceros, la calidad debe interpretarse a la luz de las métricas del GGUF original: la variante Q2_K_XL no aparece en la tabla de calidad publicada, por lo que no hay datos verificados de divergencia KL para este nivel de cuantización. El repositorio ocupa 126,9 GB y requiere el motor Basalt v0.12.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con proyector visual y módulo Engram |
| Parámetros totales | 220.000 millones (220B) |
| Parámetros activos | 12.000 millones (12B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K_XL (pesos), Engram en E4M3, proyector visual en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | tencent-hy-license (licencia propietaria de Tencent, categoría "other") |
| Formato de pesos | Basalt (.basalt), derivado de GGUF; proyector visual en GGUF BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 220B de parámetros totales y 12B activos por token, lo que reduce el coste de inferencia por paso a la fracción activa. Incluye un módulo Engram, inicialmente en BF16 y convertido aquí a E4M3, que se almacena de forma separada de los pesos principales y puede residir en RAM o SSD. El modelo incorpora además un proyector visual oficial de Tencent (archivo mmproj-Hy4.1-flash-BF16.gguf) que habilita la modalidad imagen-texto.

El GGUF de origen se generó con una matriz de importancia y se refinó con la herramienta gguf-refine; sobre esa base, esta conversión aplica el Engram en BF16, el proyector visual oficial y el drafter DFly2.1, que actúa como modelo borrador para decodificación especulativa. No hay datos publicados sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo alto (high reasoning effort), según la referencia de Agent Arena del modelo original.
- Comprensión imagen-texto mediante el proyector visual oficial de Tencent.
- Llamadas a herramientas y funciones, con soporte de sesiones de agente y razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante el drafter DFly2.1 incluido en el paquete.
- Calidad verificada en el GGUF de origen sobre código (C++, Python), comandos de shell, matemáticas y plantillas de chat con llamadas a herramientas.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo gestiona conversaciones multi-turno con llamadas a herramientas para consultar pedidos o bases de conocimiento; el tamaño de contexto no está publicado, por lo que conviene validar la ventana antes de producción.
- Agent Arena y evaluación de agentes: reproduce el rendimiento de Hy4.1-flash en tareas de agente con un coste estimado de 0,06 USD por tarea frente a 0,57 USD del modelo mediano (cifras del original, no de esta cuantización).
- Análisis de documentos con imágenes: extracción y resumen de información de capturas, diagramas o facturas mediante el proyector visual, en flujos donde el texto y la imagen se combinan.
- Generación y revisión de código con contexto de repositorio: el GGUF de origen se evaluó sobre C++ y Python; el modelo puede integrarse en pipelines de CI/CD para revisión de cambios siempre que se valide la pérdida de calidad de Q2_K_XL.
- Despliegue en servidores sin GPU de gran memoria: la separación entre pesos (VRAM/RAM) y tabla Engram (RAM/SSD) permite ejecutar un modelo de 220B en máquinas con memoria moderada y disco rápido, a costa de mayor latencia.
- Investigación sobre cuantización extrema: el paquete sirve para estudiar el compromiso entre tamaño (Q2_K_XL) y capacidad de razonamiento multimodal frente a datos de KL del GGUF de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este paquete Basalt. La model card indica explícitamente que las tablas de calidad describen las versiones GGUF de Serveurperso y no constituyen una evaluación nueva de esta conversión. Los datos disponibles del GGUF de origen son:

| Cuantización | Tamaño | Pesos (VRAM/RAM) | Engram | KLD medio (docs) | Top token (docs) | KLD medio (chat) | Top token (chat) |
|---|---|---|---|---|---|---|---|
| Q8_0 | 232,8 GB | 165,5 GB | 67,3 GB (Q8_0) | 0,190 | 92,3% | 0,271 | 90,0% |
| Q6_K_XL | 209,2 GB | 141,9 GB | 67,3 GB (Q8_0) | 0,180 | 92,3% | 0,284 | 89,8% |
| Q5_K_XL | 184,1 GB | 116,7 GB | 67,3 GB (Q8_0) | 0,206 | 91,8% | 0,298 | 89,5% |
| Q4_K_XL | 165,1 GB | 97,8 GB | 67,3 GB (Q8_0) | 0,240 | 90,9% | 0,342 | 88,6% |
| Q3_K_XL | 143,8 GB | 76,5 GB | 67,3 GB (Q8_0) | 0,351 | 87,9% | 0,477 | 85,5% |
| Q2_K_XL | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

En Agent Arena, el modelo original con razonamiento alto se sitúa junto a Gemini 3.8 Flash, Claude Haiku 5.5 y Grok 4.7 (datos del 23 de diciembre de 2026).

## Requisitos de hardware

- VRAM/RAM para pesos: el paquete Basalt ocupa 126,9 GB; el GGUF Q2_K_XL de origen no detalla pesos y Engram por separado, pero la tendencia de la tabla sugiere pesos en torno a 60-70 GB y un Engram de decenas de GB en RAM o SSD.
- El Engram puede residir en SSD, lo que reduce la RAM necesaria pero incrementa la latencia de acceso.
- GPU recomendadas: no disponible de forma específica; por el tamaño, se requiere hardware de servidor con varios aceleradores de memoria amplia (A100/H100 de 80 GB en número variable según el reparto de capas) o configuración híbrida con offload a RAM.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) ni en configuraciones de escritorio convencionales.
- Motor de despliegue: exclusivamente Basalt v0.12.0 según la recomendación del autor; admite activación de visión y el parámetro --spec 0 para desactivar la especulación.
- Latencia y throughput: no disponibles; la model card solo indica que el paquete se cargó y probó localmente con visión activada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash (original, Tencent) | 220B totales / 12B activos | No disponible | tencent-hy-license | Hugging Face | BF16, referencia de calidad; coste 0,06 USD/tarea en Agent Arena |
| Serveurperso Hy4.1-flash GGUF Q2_K_XL | 220B / 12B | No disponible | tencent-hy-license | Hugging Face | Mismo cuantizado en GGUF, sin proyector visual ni drafter Basalt |
| Serveurperso Hy4.1-flash GGUF Q8_0 | 220B / 12B | No disponible | tencent-hy-license | Hugging Face | 232,8 GB, KLD 0,190 en docs y 0,271 en chat |
| Este paquete Basalt Q2_K_XL | 220B / 12B | No disponible | tencent-hy-license | Hugging Face | 126,9 GB, visión y DFly2.1, sin benchmarks propios |

## Limitaciones y advertencias

- No hay ningún benchmark publicado de este paquete Basalt; todas las métricas de calidad proceden del GGUF de origen y la fila Q2_K_XL no está disponible en la tabla.
- El cuantizado Q2_K_XL es el nivel más agresivo de la escala publicada; por la tendencia de KLD y coincidencia de token, la degradación respecto a Q8_0 es presumiblemente notable.
- La licencia tencent-hy-license es propietaria y de categoría "other"; hay que revisar el texto enlazado antes de cualquier uso comercial.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- Longitud de contexto no publicada, lo que impide garantizar ventanas largas en producción.
- Dependencia exclusiva del motor Basalt v0.12.0; no hay confirmación de compatibilidad con llama.cpp, vLLM u Ollama.
- Uso de visión y especulación configurables; el autor probó con --spec 0, lo que sugiere posibles problemas de estabilidad con la decodificación especulativa activa.
- Como todo modelo multimodal, existe riesgo de alucinación en la descripción de imágenes, especialmente con cuantizaciones extremas.
- Ara el conjunto Engram en SSD y requiere almacenamiento de alta velocidad para evitar cuellos de botella.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Biomanticus/Hy4.1-flash-Q2_K_XL-Vision-DFly-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- GGUF de origen: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF
- Datos de evaluación KLD: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/tree/main/kld_data
- Herramienta gguf-refine: https://github.com/AesSedai/gguf-refine
- Agent Arena: https://arena.ai/leaderboard/agent/models/hy4.1-flash-high-pi5c

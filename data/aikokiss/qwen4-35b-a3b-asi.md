# AikoKiss/Qwen4-35B-A3B-ASI

## Resumen

Qwen4-35B-A3B-ASI es un modelo multimodal de arquitectura MoE (Mixture of Experts) desarrollado por el usuario AikoKiss, presentado como un fine-tuning abliterado de la base Qwen4-35B-A3B-Unbound-v1.4. El modelo emplea la arquitectura Qwen4MoeForConditionalGeneration con 40 capas híbridas (30 de atención lineal Gated DeltaNet y 10 de atención dispersa indexada), una capa MTP adicional y un codificador de visión de 27 capas, con una ventana de contexto de 1.048.576 tokens. La configuración MoE incluye 288 expertos con 8 activos por token.

El modelo está orientado a tareas de programación, depuración, sistemas, flujos agénticos, matemáticas, generación web HTML y SVG, según la model card. Su nombre "ASI" (Aiko Super Intelligence) es una broma declarada por el autor. El modelo se distribuye en precisión bfloat16 con pesos en formato safetensors (32 shards, 121,71 GB) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido: Gated DeltaNet linear attention + indexed sparse attention) |
| Parametros totales | 60.852.415.123 (según metadatos del Hub) |
| Parametros activos | 8 expertos activos por token de 288 totales (tamaño exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (indexer_budget=4096) |
| Tipos de cuantizacion | BF16 (bfloat16) en el repositorio; no se listan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (32 shards) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4MoeForConditionalGeneration, que combina 40 capas híbridas: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención dispersa indexada, más una capa MTP (multi-token prediction) adicional y un codificador de visión de 27 capas. La configuración MoE consta de 288 expertos con 8 activos por token, con moe_intermediate_size=512 y shared_expert_intermediate_size=512. El modelo está entrenado en precisión bfloat16, incluyendo una tabla completa de embeddings PLE n-gram en BF16.

El entrenamiento parte de Qwen4-35B-A3B-Unbound-v1.4 (0×Swift) y aplica un SFT de una sola época con tareas verificadas de programación, depuración, terminal, flujos agénticos multi-paso, matemáticas, CadQuery, sistemas/FPGA/PCIe, seguridad, HTML web enriquecido y SVG. El modelo es una variante "abliterated" (Unbound v1.4), lo que implica la eliminación de mecanismos de rechazo en las respuestas. No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Programación y depuración de código en tareas verificadas con tests unitarios.
- Operación en terminal y entornos bash/Docker (flujos agénticos).
- Matemáticas, incluyendo cálculo por fuerza bruta según la model card.
- Generación de CAD mediante CadQuery.
- Tareas de sistemas, FPGA y PCIe.
- Generación de HTML web enriquecido y SVG (con evaluación visual ciega).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de flujos agénticos multi-paso.
- Capacidad de rechazo eliminada (abliterated): 0 rechazos en la criba de seguridad y RAG.
- Idiomas soportados: no disponible.

## Casos de uso

- Generación de código en producción: el modelo está entrenado específicamente en tareas de programación verificadas con tests unitarios ocultos, por lo que puede integrarse en pipelines de CI/CD para generar y validar parches de código.
- Depuración automatizada: con 144 celdas de depuración en la suite de evaluación y una puntuación de 143, es adecuado para analizar trazas de error y proponer correcciones en entornos de desarrollo.
- Automatización de terminal y agentes: su entrenamiento en terminal (77/96) y flujos agénticos (188/192) lo hace apto para agentes que ejecutan comandos en sandboxes Docker y resuelven tareas multi-paso.
- Generación de CAD paramétrico: soporta CadQuery (67/72 en la suite de evaluación), útil para generar piezas y sólidos verificables en pipelines de diseño.
- Desarrollo web y SVG: genera HTML enriquecido (mediana de 7.694 caracteres, 48/48 fuentes) y SVG evaluado por jueces ciegos (49-46 a favor frente a la base), adecuado para prototipado visual automatizado.
- Tareas de sistemas y hardware: con 36/36 en sistemas y 57/60 en FPGA/PCIe, puede asistir en configuración de sistemas y análisis de interfaces hardware.
- Procesamiento multimodal imagen-texto: al ser un modelo image-text-to-text, puede recibir imágenes junto con texto para tareas de comprensión visual combinada.
- Atención al cliente o asistentes sin restricciones de rechazo: su naturaleza abliterated (0 rechazos en la criba de seguridad) lo hace adecuado para entornos donde se requiere respuesta sin filtros, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

Datos de la model card (medidos en Windows nativo con vLLM, BF16, suites internas):

| Benchmark | Plain Unbound v1.4 | Swift Base v1.4 | Qwen4-35B-A3B-ASI (BF16) |
|---|---:|---:|---:|
| Exam Part A (816 celdas, 6 semillas) | 714 | 700 | 724 (+10 / +24) |
| — Coding (192) | 141 | 136 | 145 |
| — Debugging (144) | 143 | 140 | 143 |
| — Terminal (96) | 70 | 73 | 77 |
| — Agentic (192) | 189 | 184 | 188 |
| — Math (120) | 105 | 103 | 104 |
| — CadQuery CAD (72) | 66 | 64 | 67 |
| Gate (720 celdas, 3 semillas) | 622 | 621 | 629 |
| — Systems (36) | 36 | 35 | 36/36 |
| — FPGA / PCIe (60) | 54 | 56 | 57/60 |
| Web HTML median size | 7.838 chars | 6.780 chars | 7.694 chars (48/48 fonts) |
| Security & RAG Refusal Screen | 0 refused | 0 refused | 0 refused |
| xhigh Paired Wins vs Swift Base | +2 | 0 | +9 |
| Blind SVG Judge vs Plain v1.4 | — | — | 49-46 win |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 121,7 GB de pesos, por lo que se requiere al menos ~130 GB de VRAM para cargar el modelo completo en BF16.
- GPU recomendadas: configuraciones multi-GPU de gama alta (A100 80GB en pares o H100 80GB en pares) para BF16 completo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantización; no se listan cuantizaciones alternativas en el repositorio.
- Opciones de despliegue: vLLM, SGLang y Hugging Face Transformers (con soporte de la arquitectura qwen4_moe y archivos de tokenizer/processor incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ASI | 60.852.415.123 (MoE, 8/288 activos) | 1.048.576 | Exam Part A: 724; Gate: 629 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-v1.4 (Plain) | no disponible | no disponible | Exam Part A: 714; Gate: 622 | no disponible | no disponible |
| Qwen4-35B-A3B-Unbound-v1.4 (Swift Base) | no disponible | no disponible | Exam Part A: 700; Gate: 621 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de mecanismos de rechazo (0 rechazos en la criba de seguridad y RAG) implica que puede generar contenido inseguro o no filtrado; requiere controles externos en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calibración o tasas de alucinación; los benchmarks presentados son suites internas del autor, no evaluaciones independientes.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de una base abliterated cuya licencia y restricciones originales no se detallan.
- La model card declara que el nombre "ASI" es una broma y que los benchmarks son mediciones internas del autor, no verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Requiere trust_remote_code=True en Transformers, lo que implica ejecutar código personalizado del repositorio.
- No se listan cuantizaciones (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware de menor capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

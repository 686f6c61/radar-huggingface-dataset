# ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF es la versión cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, un merge de 16 dominios construido sobre la línea de Qwen3.5-2B. Lo publica el usuario ggufvault y está pensado para inferencia local en llama.cpp, Ollama, LM Studio y Open WebUI, con archivos IQ4_NL e IQ4_XS generados mediante cuantización ponderada con iMatrix y un módulo `mmproj` para la parte de visión.

El modelo original tiene 2.27 mil millones de parámetros (1.942.653.248 pesos completos según los metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration, con soporte de entrada imagen-texto y conversación multi-turno. La propuesta de valor está en las ganancias del merge frente al modelo base en benchmarks que mezclan razonamiento general y visión: por ejemplo, GSM8K pasa de 20.70 a 80.97 y MMLU de 33.47 a 65.33, según las cifras publicadas por el autor del modelo base.

Es relevante ahora porque empaqueta un modelo multimodal de 2B en un formato ejecutable en equipos de consumo, con una plantilla Jinja2 incrustada lista para `--jinja` en llama.cpp y compatibilidad declarada con endpoints. La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal condicional, transformer) |
| Parámetros totales | 2.27 B (1.942.653.248 pesos según metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL e IQ4_XS (iMatrix GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano static K-quants |
| Idiomas soportados | en, zh y multilingüe (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF + mmproj (para la torre de visión); pesos originales en safetensors no incluidos en este repo |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, una variante condicional de la familia Qwen3.5 con soporte de imagen-texto: la parte de texto és un transformer estándar de 2.27 B y la entrada de visión se procesa mediante un módulo `mmproj` del que este repositorio incluye una versión cuantizada. El modelo base, inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, procede de un merge por dominios de 16 expertos/source models sobre Qwen/Qwen3.5-2B, de ahí el sufijo "DomainMix-16in1".

El proceso de cuantización utiliza la técnica iMatrix de llama.cpp con pesos ponderados y un perfil de protección de tensores denominado `vlm_mmproj_sota`, calibrado con el corpus `vlm_multimodal` (que agrega probes de VLM OCR/GUI/Chart, Bartowski v5 y teknium/OpenHermes-2.5). El objetivo declarado es preservar la calidad en tareas de OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. No hay información sobre método de alineación (RLHF, DPO) ni sobre volumen de tokens de entrenamiento en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo normal y con etiquetas think (el chat template se distribuye listo para pensamiento).
- Procesamiento de imagen a texto: pipeline `image-text-to-text`, con capacidad de OCR, análisis de gráficos y grounding espacial.
- Conversación multi-turno con plantilla ChatML de Qwen y tokens de control `<|im_start|>` y `<|im_end|>`.
- Tool calling / function calling en formato `<tool_call>` JSON según el chat template incluido.
- Razonamiento multi-paso y matemáticas (destaca la mejora en GSM8K y MATH-500 respecto al base).
- Multilingüe: inglés, chino y otros idiomas, con impacto documentado en benchmarks de OCR en tailandés y turco.
- Compatible con endpoints y despliegue local vía llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Procesado local de documentos con OCR y extracción estructurada: el modelo puede recibir una imagen de una página y devolver texto más campos estructurados; para entornos con privacidad de datos es desplegable en una estación con GPU consumer.
- Análisis de gráficos y capturas de dashboards: los benchmarks MMBench-EN y MMStar sobre versión pre-cuantizada indican calidad suficiente para tareas de QA sobre imágenes técnicas.
- Asistente de soporte con GUI understanding: con el corpus de calibración `vlm_multimodal` orientado a GUI y el resultado de ScreenSpot-Pro, se puede usar en tareas de grounding y asistencia sobre interfaces de usuario, aunque con margen de mejora.
- Evaluación de modelos mediante tool calling y agentes multi-paso: el formato `<tool_call>` y la plantilla ChatML permiten integrarlo en pipelines que necesiten decidir llamadas a herramientas.
- Prototipado rápido en portátiles con 8-16 GB de VRAM: las cuantías IQ4_NL/IQ4_XS permiten cargar el modelo íntegro en Ollama/LM Studio y validar flujos multimodales antes de pasar a modelos mayores.
- Educación e investigación: el modelo sirve para experimentar con merges de dominios y con cuantización iMatrix en tareas comparativas sobre OCR y VQA.
- Filtrado y moderación con contexto multimodal en backend de bajo coste: procesamiento de screenshots y clasificación textual en la misma pasada.

## Benchmarks y rendimiento

Las cifras proceden del modelo base (pre-cuantización) tal como las publica su model card; el repositorio GGUF no aporta mediciones propias de los archivos IQ4_NL/IQ4_XS.

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMMU | 36.00 | 43.44 | +7.44 |
| BBH | 37.78 | 42.67 | +4.89 |
| C-Eval | 54.09 | 57.73 | +3.64 |
| MMBench-EN | 82.30 | 84.90 | +2.60 |
| MMStar | 59.73 | 62.27 | +2.54 |
| ARC-Challenge | 80.46 | 81.14 | +0.68 |
| HallusionBench | 68.03 | 68.66 | +0.63 |
| GSM8K | 20.70 | 80.97 | +60.27 |
| MMLU | 33.47 | 65.33 | +31.86 |
| MedMCQA | 47.80 | 51.50 | +3.70 |
| ThaiOCRBench | 28.33 | 42.46 | +14.13 |
| olmOCR-Bench | 46.96 | 49.56 | +2.60 |
| TurkishOCR-Bench | 79.37 | 81.20 | +1.83 |
| ScreenSpot-Pro | 24.48 | 24.60 | +0.12 |
| VQA-RAD | 49.67 | 56.32 | +6.65 |
| PathVQA | 32.50 | 39.00 | +6.50 |
| Chinese-EcomQA | 69.36 | 73.41 | +4.05 |
| EmbSpatial | 64.70 | 68.50 | +3.80 |
| MATH-500 | 12.00 | 57.80 | +45.80 |
| GPQA-Diamond | 4.55 | 21.21 | +16.66 |
| LiveCodeBench | 1.71 | 13.71 | +12.00 |
| Common-8 Average (7 benchmarks) | 59.77 | 62.97 | +3.20 |
| Specialist Average (14 benchmarks) | 36.83 | 51.83 | +15.00 |

## Requisitos de hardware

- VRAM estimada: alrededor de 1,2-1,5 GB para pesos en IQ4_XS/IQ4_NL (más el módulo `mmproj` y la caché KV).
- Tamaño del repositorio: 2,8 GB, que incluye los distintos archivos GGUF y el mmproj.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; A100, H100 y RTX 4090 quedan sobredimensionadas para este tamaño, aunque pueden utilizarse para servir en paralelo.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs Apple Silicon con memoria unificada de 8 GB o superior.
- Opciones de despliegue: llama.cpp (preferente con `--jinja` y mmproj), Ollama, LM Studio, Jan, Open WebUI; posibles integraciones con endpoints compatibles.
- Latencia y throughput: no disponibles (no se publican mediciones para esta cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Comentarios |
|---|---|---:|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF (este) | 2.27 B | no disponible | Sí (imagen-texto) | apache-2.0 | Cuantización GGUF IQ4 con mmproj; orientado a OCR/GUI y razonamiento |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2.27 B | no disponible | Sí | apache-2.0 | Modelo base pre-cuantizado |
| Qwen/Qwen3.5-2B | no disponible en la información | no disponible | no disponible | no disponible en la información | Origen de la línea base usada en el merge |
| ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF | 2.27 B | no disponible | Sí | apache-2.0 | Variante static K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos ni evaluaciones de robustez; el modelo hereda los del base Qwen3.5-2B y del proceso de merge sobre 16 dominios.
- Alucinación: razonable en un 2B multimodal, especialmente en OCR de documentos complejos y preguntas abiertas; conviene evaluar por caso antes de producción.
- Contexto: la longitud máxima de contexto no está declarada en la documentación disponible; no asumir ventanas superiores a las del base Qwen3.5-2B sin verificar.
- Idiomas: los benchmarks de OCR multilingüe (tailandés, turco) muestran valores relativamente bajos pese a la mejora; el castellano no está listado explícitamente como idioma soportado.
- Cuantización: IQ4_NL/IQ4_XS pierden precisión frente a los pesos originales; el repositorio no publica métricas específicas de degradación.
- Licencia: Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y notas de licencia.
- Advertencia de producción: el número de descargas y likes es 0 en el momento de la consulta y no hay historial de releases que permita verificar reproducibilidad; considerar como prototipo listo para validación, no como modelo consolidado.
- Chat template: la etiqueta `<|im_start|>` y `<|im_end|>` deben respetarse estrictamente como tokens de parada y control; usar `--jinja` en llama.cpp para reproduzir el formato.
- Sistema: el chat template declara explícitamente que los mensajes de sistema no pueden contener imágenes; conviene validar entradas antes de llamar al modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante static K-quants: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Perfil del publicador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

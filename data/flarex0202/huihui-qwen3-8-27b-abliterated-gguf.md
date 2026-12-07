# flarex0202/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen3.8-27B de Alibaba, publicada por el usuario flarex0202 en Hugging Face. La abliteración es una técnica que elimina la dirección de activación asociada a los rechazos en el espacio latente del transformer, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría. El autor original de la técnica aplicada es huihui-ai, y esta publicación redistribuye y amplía el trabajo con múltiples variantes cuantizadas en formato GGUF.

El modelo base Qwen3.8-27B es un transformer multimodal (image-text-to-text) de 27.320.697.856 parámetros, con atención híbrida y una longitud de contexto nativa de 262.144 tokens que puede extenderse hasta 1.048.576 mediante RoPE scaling de tipo YaRN. La ficha incluye variantes derivadas de otros repositorios (Unsloth, ISTA-DASLab, PrismML, ConwayResearch, ukisai) que han sido parcial o totalmente abliteradas.

La relevancia de esta publicación radica en que ofrece un modelo de 27B sin censura con soporte multimodal, contexto ultralargo y un abanico amplio de cuantizaciones (desde 2-bit ternario hasta BF16), pensado para despliegue local en GPU de consumo y en entornos on-device. No obstante, se trata de una prueba de concepto con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention), multimodal image-text-to-text; incluye MTP (multi-token prediction) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1.048.576 con RoPE scaling YaRN |
| Tipos de cuantización | BF16, Q8_0, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, ternario (PTQ1 convertido a Q2_K/Q3_K), GSQ-RCO, IQ2-mix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atención híbrida, que combina mecanismos de atención lineal con atención completa para reducir el coste computacional en contextos largos. Incluye componentes de predicción multi-token (MTP) y un módulo visual para el procesamiento de imágenes, ya que la pipeline declarada es image-text-to-text. El contexto nativo es de 262.144 tokens y el autor documenta una extensión a 1.048.576 tokens mediante YaRN con factor de escala 4.

Sobre el entrenamiento original no se proporcionan datos en la información disponible (número de tokens, composición del dataset, fases de RLHF/DPO). La modificación principal de esta publicación es la abliteración: se identifican y eliminan las direcciones de activación responsables de los rechazos. En las variantes más recientes solo se abliteran las capas 17 a 52 (indexación 0-based) o 22 a 52, dejando las primeras capas intactas para preservar el rendimiento original; el módulo MTP y el componente visual no se modifican. Las variantes "Underdog-Saluki" y "Swift" se obtienen mezclando pesos GGUF de otros repositorios (ConwayResearch y ukisai) al no disponer de fichero imatrix. Las variantes ternarias requieren el fork PrismML-Eng/llama.cpp, ya que llama.cpp estándar no ejecuta esos ficheros.

## Capacidades

- Generación de texto conversacional multi-turno con contexto ultralargo (hasta 1M tokens con YaRN).
- Procesamiento de imágenes y texto (pipeline image-text-to-text), con módulo visual preservado tras la abliteración.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen3 incorpora modo thinking con etiquetas think).
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.8-27B).
- Soporte de tool calling y function calling a través de plantilla Jinja (`--jinja` en llama-server).
- Despliegue on-device y en GPU de consumo gracias a las cuantizaciones de 2 y 3 bits.
- Ejecución en CUDA y Metal (etiquetas del repo).
- Predicción multi-token (MTP) para acelerar la decodificación.
- Sin rechazos por abliteración: responde a peticiones que el modelo original declinaría.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo abliterated con las del Qwen3.8-27B original para estudiar qué comportamientos se eliminan y qué capacidades se degradan, usando las variantes con abliteración parcial (capas 17-52) como control.
- Despliegue local en estación de trabajo con dos RTX 6000 Pro: el autor documenta una configuración BF16 con contexto de 1.048.576 tokens y `-ngl 99`, adecuada para procesar documentos extensos o vídeo largo en local.
- Procesamiento de documentos escaneados con OCR y comprensión: al ser image-text-to-text, puede extraer y razonar sobre texto en imágenes, útil en digitalización de archivos y facturas.
- Generación de código en pipelines internos: el soporte de tool calling vía plantilla Jinja permite integrarlo en agentes que invocan APIs y ejecutan tareas de CI/CD en entornos controlados.
- Evaluación de cuantizaciones extremas: las variantes Q2_K_L, UD-IQ1_S y ternarias permiten medir la pérdida de calidad al bajar de 3 bits, con la advertencia de que las ternarias exigen el fork PrismML.
- Prototipado de asistentes sin filtros en entornos de investigación cerrados, donde el equipo asume la responsabilidad del contenido generado y aplica sus propias capas de moderación externas.
- Fine-tuning sobre las variantes GGUF mediante patch-unsloth: el parche de 27 pesos permite aplicar la abliteración a cualquier cuantización de unsloth/Qwen3.8-27B-GGUF sin re-descargar el modelo completo, ahorrando almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 55 GB solo para pesos, más caché KV; con contexto de 1M tokens la caché KV en BF16 es muy voluminosa y exige múltiples GPU. Q8_0 ronda los 29 GB; Q4_K_L en torno a 16-17 GB; Q2_K_L y UD-IQ1_S por debajo de 10 GB.
- GPU recomendadas: el autor valida BF16 y contexto de 1M en 2× RTX 6000 Pro. Para cuantizaciones Q4-Q8 es viable una RTX 4090 (24 GB) o A100 40 GB; para Q2 y ternario cabe en GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q2_K_L, Q3_K_L, Q4_K_L y UD-IQ1_S (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor con `--jinja`, `-fa on`, `--rope-scaling yarn`), Ollama (para GGUF estándar), vLLM (solo con pesos safetensors del modelo base, no con las variantes GGUF). Las variantes ternarias requieren el fork PrismML-Eng/llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated (esta ficha) | 27,3B | 262K nativo / 1M con YaRN | Sí | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B | 262K nativo | Sí | Apache 2.0 | safetensors |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | 262K nativo | Sí | Apache 2.0 | GGUF |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27,3B | 262K nativo | Sí | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración es una prueba de concepto "cruda": puede degradar capacidades del modelo original y aumentar la probabilidad de respuestas incoherentes o dañinas.
- Las variantes con abliteración parcial (capas 17-52 o 22-52) dejan intactas las primeras capas, por lo que el comportamiento sin rechazos no es homogéneo.
- Riesgo elevado de alucinación y de contenido no filtrado: el modelo no incorpora salvaguardas, por lo que requiere moderación externa en producción.
- Las cuantizaciones Q2_K_L y UD-IQ1_S pueden ser mayores que Q3_K o Q4_K debido a la conversión selectiva a Q8_0 de los pesos abliterados; no es una cuantización estándar.
- Las variantes ternarias no funcionan en llama.cpp estándar: exigen el fork PrismML-Eng/llama.cpp.
- El contexto de 1M tokens solo se alcanza con YaRN y configuraciones específicas; el rendimiento en esa longitud no está validado con benchmarks.
- Idiomas soportados no documentados; el modelo base Qwen3 es multilingüe, pero no hay confirmación para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal para el desplegador.
- Repositorio con cero descargas y cero likes: sin validación comunitaria ni informes de calidad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/flarex0202/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de la técnica: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Ternario Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp para ternario: https://github.com/PrismML-Eng/llama.cpp
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF

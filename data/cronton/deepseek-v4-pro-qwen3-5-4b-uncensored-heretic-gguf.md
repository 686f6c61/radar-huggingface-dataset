# cronton/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es un modelo de lenguaje de aproximadamente 4.326 millones de parámetros (4,3B) publicado por el usuario cronton en Hugging Face, distribuido exclusivamente en formato GGUF. Se trata de una cuantización estática del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, generada por la herramienta de mradermacher (según los metadatos de la model card). El modelo combina etiquetas que sugieren una destilación de razonamiento sobre una base de la familia Qwen 3.5, con un proceso de "abliteration" o decensurado (tags heretic, uncensored, decensored, abliterated) que elimina las capas de rechazo del modelo original.

El modelo está pensado para generación de texto conversacional y razonamiento, con soporte declarado de seis idiomas (inglés, chino, coreano, japonés, español y ruso) y licencia Apache 2.0. Su interés radica en ofrecer un modelo pequeño (4,3B) con capacidades de razonamiento y matemáticas (tags reasoning, math, stem) en un formato GGUF listo para ejecución local, incluyendo un complemento multimodal (mmproj) que sugiere capacidades de visión.

La información disponible es limitada: la model card es fundamentalmente una ficha de cuantizaciones generada automáticamente, sin datos sobre arquitectura interna, contexto, dataset de entrenamiento ni benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 11 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tags sugieren transformer de la familia Qwen 3.5 con destilación de razonamiento) |
| Parámetros totales | 4.326.350.848 (4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, text-generation-inference en tags) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Los tags del modelo (qwen3_5, reasoning, distillation, deepseek, sft, mtp, math, stem) sugieren que se trata de un transformer de la familia Qwen 3.5 de 4,3B parámetros, sometido a un proceso de destilación de razonamiento (posiblemente desde un modelo DeepSeek de mayor tamaño) y a un ajuste supervisado (SFT). El tag mtp podría referirse a multi-token prediction, aunque no se confirma en la documentación.

El aspecto más destacable es el proceso de "abliteration" o decensurado (tags heretic, uncensored, decensored, abliterated), una técnica que modifica los pesos del modelo para eliminar o reducir los comportamientos de rechazo aprendidos durante el alineamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card no aporta detalles técnicos adicionales más allá de la lista de cuantizaciones disponibles.

## Capacidades

- Generación de texto conversacional multi-turno (tag conversational).
- Razonamiento explícito, presumiblemente con etiquetas think, según el tag reasoning.
- Matemáticas y disciplinas STEM (tags math, stem).
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Posible soporte multimodal (visión) por la presencia de ficheros mmproj, aunque no se detalla en la documentación.
- Comportamiento decensurado: el proceso de abliteration elimina total o parcialmente los rechazos del modelo base.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el tag reasoning lo sugiere.

## Casos de uso

- Razonamiento matemático local: el modelo puede resolver problemas de matemáticas y STEM en entornos sin conexión, ejecutándose con llama.cpp u Ollama gracias a su tamaño de 4,3B y a las cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB), adecuadas para portátiles con GPU modesta.
- Asistente conversacional multilingüe: con soporte declarado de seis idiomas, puede gestionar conversaciones multi-turno en español, inglés, chino, japonés, coreano y ruso, útil para prototipos de atención al cliente en mercados internacionales.
- Investigación sobre alineamiento y seguridad: al ser un modelo "abliterated", sirve como caso de estudio para analizar cómo el decensurado afecta a la calidad del razonamiento y a la tasa de respuestas dañinas, comparándolo con el modelo base sin modificar.
- Generación de contenido creativo sin restricciones: para aplicaciones de escritura creativa, guiones o narrativa donde los filtros de rechazo del modelo original resultan limitantes, siempre que el despliegue cumpla con la legalidad aplicable.
- Prototipado rápido en hardware de consumo: con cuantizaciones desde 2,1 GB (Q2_K), puede ejecutarse en GPUs de 4-6 GB de VRAM, lo que permite experimentar con un modelo de razonamiento en equipos domésticos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización más dos ficheros mmproj, lo que permite medir el impacto de la cuantización en tareas de razonamiento y matemáticas sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q4_K_M: ~2,9 GB
  - Q5_K_M: ~3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4070); para Q8_0 o f16 se recomienda 8-12 GB (RTX 4070 Ti, RTX 4080). En entornos profesionales, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 6 GB o más para cuantizaciones Q4_K_M y superiores; incluso en iGPU o CPU con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (tag), transformers (formato original del modelo base). vLLM no se menciona explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4,3B | no disponible | Apache 2.0 | GGUF | Decensurado, multilingüe, razonamiento |
| Modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4,3B | no disponible | Apache 2.0 | safetensors | Versión sin cuantizar del mismo modelo |
| Qwen 3.5 4B (familia de referencia) | ~4B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original sin decensurar; contexto y benchmarks no verificados en esta ficha |
| Otros modelos pequeños de razonamiento (p. ej. Qwen3-4B, Llama-3.2-3B) | 3-4B | 32K-128K típicamente | Apache 2.0 / Llama | safetensors, GGUF | Alternativas de tamaño similar; datos concretos no disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo verificables en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de la calidad del modelo en MMLU, GSM8K, HumanEval ni otras pruebas, por lo que su rendimiento real es desconocido.
- Riesgo elevado de alucinación: al ser un modelo de 4,3B con decensurado, la supresión de rechazos puede aumentar la generación de contenido falso presentado con confianza.
- El proceso de abliteration puede degradar capacidades: la eliminación de capas de rechazo suele afectar negativamente a la coherencia y al razonamiento; no se documenta el método exacto ni el impacto medido.
- Contenido sin filtros: el modelo puede generar contenido ofensivo, ilegal o dañino; su uso en producción requiere moderación externa y cumplimiento normativo (por ejemplo, el Reglamento Europeo de IA).
- Idiomas: aunque se declaran seis idiomas, no hay datos sobre la calidad relativa en cada uno; el español podría estar infrarrepresentado en el entrenamiento.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar aplicaciones con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; el modelo base podría tener restricciones adicionales no reflejadas.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de creación, sin evidencia de validación por la comunidad.
- Ficheros mmproj presentes pero sin documentación: la capacidad multimodal no está confirmada ni descrita.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/cronton/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix del mismo modelo: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests

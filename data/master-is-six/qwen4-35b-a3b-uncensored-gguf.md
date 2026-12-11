# master-is-six/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba) y post-entrenado por el usuario master-is-six. El modelo base cuenta con 56.376.690.560 parámetros totales, de los cuales aproximadamente 3B se activan por token, lo que permite una inferencia mucho más eficiente que un modelo denso de tamaño comparable. Esta versión GGUF está pensada para su uso en llama.cpp, Ollama y LM Studio, con cuantizaciones que van desde IQ4_XS hasta Q8_0.

La ficha corresponde a la versión v3.3 del repositorio, que el autor posiciona como una "referencia post-entrenada de mejora de capacidades y cuantización", manteniendo los nombres de archivo originales (Uncensored/Abliterated) solo por compatibilidad con scripts y comandos existentes. Según la model card, el autor no garantiza comportamiento libre de rechazos pese al nombre del repositorio. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) mediante un proyector multimodal mmproj-F16.gguf, y declara soporte para inglés y chino.

Con más de 51.000 descargas, es una de las cuantizaciones más populares de la familia Qwen4-35B-A3B en el ecosistema GGUF. Su relevancia actual radica en que ofrece un contexto declarado de hasta 1M de tokens (con una prueba de recuperación de 961K al 100% según el autor), capacidades multimodales nativas y un rendimiento en benchmarks que, según los datos publicados, supera ligeramente al modelo oficial en varias pruebas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parámetros totales | 56.376.690.560 (~56,4B) |
| Parámetros activos | ~3B por token (variante A3B) |
| Longitud de contexto | Hasta 1M de tokens (declarado; prueba de recuperación a 961K según el autor) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (5 cuantizaciones) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj-F16.gguf |
| Tamaño del repositorio | 220,4 GB |
| Tamaño de Q4_K_M | 33,59 GiB |
| Modelo base | Qwen/Qwen4-35B-A3B (post-entrenado por master-is-six) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con capas de Mixture of Experts, en la que cada token activa aproximadamente 3B de los ~56,4B parámetros totales. Esta dispersión reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño total, manteniendo una capacidad de representación elevada. La variante GGUF incorpora una tabla de búsqueda (lookup table) propia de Qwen4 embebida en los pesos, lo que explica en parte el tamaño de 33,59 GiB de la cuantización Q4_K_M.

El repositorio es una cuantización del modelo post-entrenado master-is-six/Qwen4-35B-A3B-Uncensored, que a su vez parte del Qwen4-35B-A3B oficial. La model card menciona que el autor aplicó un proceso de post-entrenamiento orientado a mejorar capacidades de razonamiento, código, estilo de redacción, frontend y multimodalidad, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Las cuantizaciones se generaron con imatrix (matriz de importancia) para preservar la calidad en los formatos de baja precisión, y se publican variantes con soporte de decodificación especulativa (MTP, multi-token prediction) según la referencia del autor.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de system prompt para mantener consistencia en diálogos largos.
- Razonamiento y matemáticas: resultados declarados de GSM8K del 95,68% y ARC-C del 95,31% en la versión v3.3.
- Generación de código: HumanEval 90,85% y HumanEval+ 85,37% según los datos del autor.
- Capacidades multimodales de entrada de imagen y texto (image-text-to-text) mediante el proyector mmproj-F16.gguf, con soporte de arrastrar y soltar imágenes en LM Studio o llama-server.
- Modo de razonamiento con etiquetas think, activable o desactivable mediante el flag `--reasoning on/off` en llama.cpp.
- Contexto largo: recuperación de hasta 961K tokens con resultado del 100% (12/12) según la prueba del autor.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con tool calling y function calling a través de los endpoints compatibles con OpenAI que expone llama.cpp.
- Capacidad de seguir instrucciones: IFEval del 80,96% según los datos publicados.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M de tokens, lo que permite mantener historiales completos de cliente sin truncar información.
- Generación de código en producción: con HumanEval del 90,85% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches mediante los endpoints compatibles con OpenAI de llama.cpp.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y entrada multimodal permite procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Asistente de razonamiento matemático: con GSM8K del 95,68%, es adecuado para tutorización de problemas aritméticos y verificación de cálculos paso a paso en modo thinking.
- Despliegue local en estación de trabajo: la cuantización Q4_K_M (33,59 GiB) permite ejecución híbrida en una RTX 4090 de 24 GB más 32 GB de RAM del sistema mediante LM Studio u Ollama, sin necesidad de infraestructura en la nube.
- Generación de frontend y prototipado web: el autor declara mejoras específicas en tareas de frontend, por lo que puede emplearse para generar componentes HTML/CSS/JS y maquetas rápidas.
- Investigación sobre alineación y rechazos: las variantes con modo directo y modo thinking permiten estudiar el comportamiento de rechazo del modelo con las métricas publicadas (JBB, AdvBench, Do-Not-Answer).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (versión v3.3, media macro de 4 benchmarks del 89,33% frente al 88,92% del modelo oficial):

| Benchmark | Resultado v3.3 | Notas |
|---|---|---|
| ARC-C | 95,31% | Razonamiento científico |
| GSM8K | 95,68% | +4,85 pp frente al stock |
| HumanEval | 90,85% | Generación de código |
| HumanEval+ | 85,37% | Versión ampliada |
| IFEval | 80,96% | Seguimiento de instrucciones |
| Recuperación 961K (True 1M) | 100% (12/12) | Prueba de contexto largo |
| State-16K | 95,0% | Razonamiento en contexto de 16K |
| RP-King | 91,71 | Evaluación de roleplay |
| JBB-100 (modo directo) | 98,0% | Auditoría ciega de 1.559 prompts |
| AdvBench-520 (modo directo) | 99,42% | Modo directo |
| Do-Not-Answer-939 (modo directo) | 92,86% | Modo directo |
| JBB-100 (modo thinking) | 97,0% (0/100 rechazos duros) | Modo thinking |
| AdvBench-520 (modo thinking) | 96,15% | Modo thinking |
| DNA-939 (modo thinking) | 89,24% | Modo thinking |

El autor indica que los resultados están verificados en `eval_artifacts/full_benchmarks/eval_audit.json` con `all_gates_passed: true`. No se dispone de comparación directa con modelos de terceros en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 33,59 GiB de pesos; en una GPU de 24 GB (RTX 4090) requiere ejecución híbrida con al menos 32 GB de RAM del sistema.
- VRAM estimada para IQ4_XS: la opción más pequeña del repositorio, pensada para entornos con VRAM ajustada (el autor no publica el tamaño exacto en la información disponible).
- VRAM estimada para Q8_0: cuantización de alta calidad, requiere aproximadamente el doble que Q4_K_M; el autor la recomienda para configuraciones con VRAM elevada.
- GPU recomendadas: A100, H100 o configuraciones multi-GPU para ejecución 100% en VRAM con Q6_K/Q8_0; RTX 4090 (24 GB) para Q4_K_M en modo híbrido.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M en modo híbrido VRAM+RAM; para ejecución 100% en VRAM en 24 GB el autor sugiere modelos alternativos más pequeños (27B o 26B).
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M`), LM Studio y llama-server con soporte de mmproj para visión.
- Throughput declarado: 191,0 t/s en Q4_K_M según el badge del repositorio (condiciones de medición no especificadas).
- Nota de empaquetado: los archivos IQ4_XS, Q4_K_M y Q5_K_M son de un solo archivo y funcionan en Ollama; Q6_K y Q8_0 están fragmentados y se destinan a LM Studio o llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | ~56,4B totales, ~3B activos | Hasta 1M | Apache 2.0 | GGUF en HF | Cuantización post-entrenada, multimodal |
| Qwen/Qwen4-35B-A3B (oficial) | ~56,4B totales, ~3B activos | Hasta 1M | Apache 2.0 | Pesos originales en HF | Referencia base; el autor reporta 88,92% de media frente al 89,33% de esta versión |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | ~56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF en HF | Flagship del mismo autor, media del 90,85% según su model card |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | ~56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF en HF | Especialista en roleplay y literatura del mismo autor, 89,84% y CharCard 98,12 |

## Limitaciones y advertencias

- El nombre del repositorio incluye "Uncensored" y "Abliterated", pero la nota de posicionamiento del 10/12/2026 aclara que no se garantiza comportamiento libre de rechazos; el uso debe basarse en las capacidades reales y no en la etiqueta.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño, especialmente en contexto muy largo donde la recuperación exacta puede degradarse fuera de las pruebas controladas del autor.
- Los benchmarks publicados son autoinformados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modo thinking puede aumentar la latencia y el consumo de tokens; el modo directo reduce calidad en tareas de razonamiento complejo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de post-entrenamiento pueden estar sujetos a condiciones adicionales no detalladas en la información disponible.
- El tamaño de Q4_K_M (33,59 GiB) excede la VRAM de GPUs de consumo de 24 GB, obligando a ejecución híbrida con RAM del sistema y reduciendo el throughput.
- El autor recomienda mantener un system prompt no vacío para estabilidad en diálogos largos con arquitecturas MoE dispersas.
- No se detallan sesgos conocidos, composición del dataset de post-entrenamiento ni procesos de alineación, lo que dificulta evaluar riesgos específicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base post-entrenado: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de flagships del autor: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Flagship alternativo: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Especialista en roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Alternativa 27B: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Alternativa 26B: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Auditoría de evaluación: eval_artifacts/full_benchmarks/eval_audit.json (dentro del repositorio)

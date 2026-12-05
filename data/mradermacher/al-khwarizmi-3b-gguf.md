# mradermacher/Al-Khwarizmi-3B-GGUF

## Resumen

Al-Khwarizmi-3B-GGUF es la versión cuantizada en formato GGUF del modelo Al-Khwarizmi-3B, un ajuste fino (fine-tuning) del modelo base SmolLM3 de 3.075 millones de parámetros, orientado a razonamiento matemático y conversación multilingüe. El modelo original fue desarrollado por el usuario mzoelfakar y esta versión GGUF ha sido generada por mradermacher, un conocido cuantizador de la comunidad de Hugging Face, para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo parte de SmolLM3, una arquitectura transformer densa de la familia SmolLM, y ha sido ajustado mediante LoRA y DPO (Direct Preference Optimization) sobre datasets de matemáticas como GSM8K y Mini-GSM8K-Multilingual-Alignment. El resultado es un modelo de 3B parámetros especializado en resolución de problemas matemáticos y conversación, con soporte declarado para nueve idiomas: inglés, árabe, francés, español, alemán, italiano, portugués, chino y ruso.

La relevancia de esta ficha radica en que ofrece una alternativa compacta y de licencia Apache 2.0 para tareas de razonamiento matemático en múltiples idiomas, empaquetada en cuantizaciones que van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), lo que permite su ejecución en GPUs de consumo e incluso en CPU. El repositorio acumula 152 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de SmolLM3) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar, fr, es, de, it, pt, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en SmolLM3, un transformer denso de 3.075 millones de parámetros. Sobre esta base, el autor original aplicó un ajuste fino con LoRA y posteriormente DPO (Direct Preference Optimization), según indican las etiquetas del repositorio. El entrenamiento se apoyó en los datasets openai/gsm8k y mzoelfakar/Mini-GSM8K-Multilingual-Alignment, lo que sugiere un enfoque en razonamiento matemático y alineación multilingüe en problemas de aritmética y razonamiento de varios pasos.

Esta versión concreta del repositorio no contiene los pesos originales en safetensors, sino únicamente conversiones a GGUF realizadas con la herramienta de cuantización de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre la innovación técnica del ajuste. Tampoco se documenta la longitud de contexto del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en nueve idiomas (inglés, árabe, francés, español, alemán, italiano, portugués, chino y ruso).
- Razonamiento matemático y resolución de problemas aritméticos, reforzado mediante ajuste fino sobre GSM8K y un dataset multilingüe de alineación.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, gracias al ajuste con DPO.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el entrenamiento en GSM8K implica razonamiento de varios pasos.
- Capacidades multilingües declaradas para los nueve idiomas listados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Tutoría matemática multilingüe: el modelo puede resolver y explicar problemas aritméticos paso a paso en español, árabe o francés, aprovechando su ajuste sobre GSM8K y su alineación multilingüe.
- Asistente conversacional ligero en dispositivos de borde: con cuantizaciones de 1,4 a 2,0 GB, puede desplegarse en portátiles o mini-PC para tareas de chat sin conexión.
- Generación de ejercicios y soluciones matemáticos: útil para plataformas educativas que necesiten producir problemas resueltos en varios idiomas.
- Prototipado rápido de aplicaciones de razonamiento: al ser un modelo de 3B con licencia Apache 2.0, sirve para validar pipelines de razonamiento antes de escalar a modelos mayores.
- Atención al cliente en varios idiomas: su soporte para nueve lenguas permite gestionar consultas básicas en mercados internacionales con un coste de inferencia bajo.
- Investigación en ajuste fino y cuantización: el repositorio ofrece múltiples cuantizaciones para estudiar el impacto de la compresión en tareas matemáticas.
- Despliegue en CPU: las cuantizaciones Q4_K_S y Q4_K_M (1,9 y 2,0 GB) permiten ejecución en CPU con llama.cpp para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para Q2_K, 2,0-2,5 GB para Q4_K_M, 3,5-4 GB para Q8_0 y 6,5-7 GB para f16 (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base también es compatible con transformers y text-generation-inference.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Al-Khwarizmi-3B-GGUF | 3,075B | no disponible | Apache 2.0 | GGUF | Ajuste matemático multilingüe sobre SmolLM3 |
| SmolLM3 (base) | 3B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste matemático específico |
| Qwen2.5-3B-Instruct | 3,09B | 32K (según documentación pública) | Apache 2.0 | safetensors, GGUF | Alternativa generalista multilingüe |
| Llama-3.2-3B-Instruct | 3,21B | 128K (según documentación pública) | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista con licencia restrictiva |

## Limitaciones y advertencias

- El modelo es un ajuste fino de 3B parámetros; su capacidad de razonamiento complejo es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K, especialmente en operaciones con muchos pasos o notación avanzada.
- No se documenta la longitud de contexto efectiva, lo que limita su uso en tareas que requieran ventanas largas.
- Los sesgos del modelo base SmolLM3 y de los datasets de ajuste pueden propagarse; no se han publicado evaluaciones de sesgo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base SmolLM3 y de los datasets utilizados para uso comercial.
- El repositorio solo contiene pesos GGUF; para entrenamiento o ajuste adicional es necesario acudir al modelo base mzoelfakar/Al-Khwarizmi-3B.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad en tareas matemáticas; se recomienda Q4_K_M o superior para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Al-Khwarizmi-3B-GGUF
- Modelo base: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Al-Khwarizmi-3B-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Al-Khwarizmi-3B-GGUF
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de alineación multilingüe: https://huggingface.co/datasets/mzoelfakar/Mini-GSM8K-Multilingual-Alignment
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

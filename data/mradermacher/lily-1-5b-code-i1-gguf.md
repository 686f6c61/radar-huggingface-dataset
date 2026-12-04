# mradermacher/Lily-1.5B-Code-i1-GGUF

## Resumen

Lily-1.5B-Code es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) especializado en generación de código, análisis de datos, tool calling y razonamiento multi-turno orientado a agentes. El modelo original fue desarrollado por el usuario abhinav0231 y esta ficha describe la versión cuantizada publicada por mradermacher bajo el identificador mradermacher/Lily-1.5B-Code-i1-GGUF.

La relevancia de esta publicación reside en que ofrece el modelo en formato GGUF con cuantizaciones de tipo imatrix (i1), lo que permite ejecutar un modelo de 1,5B parámetros en hardware de consumo con un peso de entre 0,5 GB y 1,4 GB según el nivel de compresión elegido. El modelo base está construido sobre la arquitectura Qwen2 y ha sido afinado mediante SFT, GRPO y RLVR, técnicas de aprendizaje por refuerzo que buscan mejorar el razonamiento y el seguimiento de instrucciones en tareas de código y uso de herramientas.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y está etiquetado para inglés. Su tamaño compacto y su enfoque en tool calling y agentes lo convierten en una opción interesante para entornos con recursos limitados donde se requiera integración con funciones externas y flujos de varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en formato i1/imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Lily-1.5B-Code emplea la arquitectura Qwen2, un transformer decoder-only con mecanismos de atención estándar y normalización RMSNorm, del que no se detallan en la información disponible el número de capas, dimensiones ocultas ni cabezas de atención. El proceso de entrenamiento documentado en las etiquetas incluye SFT (supervised fine-tuning), GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), técnicas de ajuste por refuerzo que buscan mejorar la calidad del razonamiento y la corrección de las respuestas en tareas verificables como código y matemáticas.

Los datasets utilizados para el ajuste son FineEnvs/SmolDataEnvs-sft y FineEnvs/SmolDataEnvs, orientados a entornos de agentes y ejecución de herramientas. La información disponible no especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases adicionales de alineación como DPO. La versión aquí descrita es una cuantización imatrix (i1) realizada por mradermacher, que aplica una matriz de importancia para preservar mejor la calidad en niveles de compresión bajos.

## Capacidades

- Generación de texto y código en inglés, con especial énfasis en tareas de programación.
- Análisis de datos, según las etiquetas del modelo (data-analysis).
- Tool calling y function calling, orientado a la integración con herramientas externas.
- Razonamiento multi-turno y soporte para agentes (agent, multi-turn).
- Entrenamiento mediante SFT y refuerzo (GRPO, RLVR), lo que sugiere capacidades de razonamiento paso a paso.
- Compatibilidad con endpoints (endpoints_compatible) y despliegue mediante vLLM según las etiquetas.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar fragmentos de código en inglés dentro de editores o IDE, ejecutándose en una GPU de consumo gracias a sus cuantizaciones de 0,5 a 1,4 GB.
- Automatización de análisis de datos: puede interpretar instrucciones y producir scripts de análisis, adecuado para pipelines ligeros donde no se dispone de infraestructura de gran escala.
- Agentes con tool calling: su entrenamiento en entornos de agentes permite integrarlo en flujos que invocan APIs o funciones externas de forma multi-turno.
- Prototipado rápido de asistentes conversacionales: al ser un modelo pequeño y con licencia Apache 2.0, sirve para validar ideas de producto antes de escalar a modelos mayores.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones IQ2 e IQ3 permiten ejecución en CPU o GPUs con poca VRAM, útil para demos y entornos embebidos.
- Educación y experimentación: su tamaño facilita el estudio de técnicas de ajuste por refuerzo (GRPO, RLVR) y de cuantización imatrix en entornos académicos.
- Generación de código en CI/CD: puede integrarse en pipelines de revisión o generación de pruebas automatizadas, siempre con supervisión humana dada su escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,4 GB (Q6_K) para los pesos cuantizados, más el overhead de contexto y de la propia librería de inferencia.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; también es viable en CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas las de mayor calidad (Q6_K, aproximadamente 1,4 GB).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM para el modelo base en safetensors; transformers para el modelo original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lily-1.5B-Code (este) | 1,5B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en código, tool calling y agentes; entrenado con SFT, GRPO y RLVR |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo de código de referencia de Alibaba, ampliamente cuantizado |
| DeepSeek-Coder-1.3B | 1,3B | 16K (según documentación pública) | DeepSeek License | safetensors, GGUF | Enfocado en código, sin entrenamiento declarado en agentes |

La comparación se basa en características públicas de modelos de tamaño similar; no se dispone de datos de benchmarks de Lily-1.5B-Code para contrastar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un modelo de 1,5B parámetros, su capacidad de razonamiento y su precisión en tareas complejas es limitada en comparación con modelos de mayor escala; riesgo elevado de alucinación en dominios especializados.
- No se han publicado benchmarks ni evaluaciones independientes en la información disponible, lo que impide verificar su calidad real frente a alternativas.
- La longitud de contexto no está documentada; conviene verificarla empíricamente antes de usarla en conversaciones multi-turno largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, deben revisarse las condiciones de los datasets de entrenamiento (FineEnvs/SmolDataEnvs) por si impusieran restricciones adicionales.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El modelo está etiquetado como pipeline de reinforcement-learning; su comportamiento puede diferir del de un modelo puramente instructivo y requerir prompts específicos.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Lily-1.5B-Code-i1-GGUF
- Modelo base: https://huggingface.co/abhinav0231/Lily-1.5B-Code
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/Lily-1.5B-Code-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Lily-1.5B-Code-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Dataset de SFT: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-sft
- Dataset de entornos: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs

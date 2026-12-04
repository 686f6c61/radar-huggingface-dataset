# mradermacher/Signet-9B-GGUF

## Resumen

Signet-9B es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por Laplace-AI-Research, especializado en revisión de creencias y resistencia a la sicofancia. El modelo se distribuye en formato GGUF a través del repositorio de mradermacher, un conocido cuantizador de la comunidad, y está construido sobre el modelo base Laplace-AI-Research/Signet-9B mediante técnicas de GRPO (Group Relative Policy Optimization) y LoRA. Su foco técnico es el entrenamiento contra la sicofancia (la tendencia de los LLM a ceder ante la presión del usuario aunque el modelo tenga razón) y la capacidad de mantener posiciones fundamentadas ante contraargumentos.

El modelo se entrena con el dataset ConvictionBench, también de Laplace-AI-Research, orientado a evaluar y mejorar la revisión de creencias y la trazabilidad de procedencia (provenance) en las respuestas. Esto lo hace relevante para aplicaciones donde la consistencia epistémica importa: asistentes de investigación, verificación de hechos, sistemas de debate o agentes que deben sostener una postura ante intentos de manipulación conversacional.

La ficha describe la versión GGUF cuantizada del modelo base, que permite ejecución local en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está licenciado bajo Apache 2.0 y soporta únicamente inglés según la información disponible. No se han publicado en la información proporcionada datos sobre arquitectura interna, longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laplace-AI-Research/Signet-9B; ajuste mediante GRPO + LoRA) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; versiones imatrix en repositorio i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensión oculta, mecanismo de atención). El repositorio indica que el modelo se ha ajustado mediante GRPO (Group Relative Policy Optimization) combinado con LoRA, técnicas habituales para alineamiento y refinamiento de comportamiento sin reentrenar todos los pesos. El dataset de entrenamiento es ConvictionBench, de Laplace-AI-Research, orientado a medir y mejorar la revisión de creencias y la resistencia a la sicofancia.

Las etiquetas del repositorio destacan tres ejes de entrenamiento: sicofancia, revisión de creencias y provenance (trazabilidad de la procedencia de las afirmaciones). Esto sugiere un entrenamiento orientado a que el modelo mantenga posiciones fundamentadas ante presión del usuario y sea capaz de citar o rastrear el origen de sus afirmaciones. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO mencionado.

## Capacidades

- Generación de texto conversacional en inglés con foco en consistencia epistémica.
- Resistencia a la sicofancia: mantiene posiciones fundamentadas ante contraargumentos del usuario.
- Revisión de creencias: capacidad de actualizar posturas cuando se aportan pruebas válidas.
- Trazabilidad de procedencia (provenance): orientado a rastrear el origen de las afirmaciones.
- Ajuste fino mediante GRPO y LoRA sobre el modelo base Signet-9B.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la librería transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el modelo se declara solo de texto en inglés.

## Casos de uso

- Asistentes de investigación y verificación de hechos: el modelo está entrenado para resistir la presión del usuario y mantener afirmaciones fundamentadas, lo que reduce el riesgo de que ceda ante preguntas capciosas o insistencia injustificada.
- Sistemas de debate y argumentación: su entrenamiento en revisión de creencias permite usarlo como contraparte que defiende una postura y solo la modifica ante argumentos válidos.
- Moderación de discusiones y detección de manipulación conversacional: puede emplearse para identificar intentos de persuasión falaz en flujos de diálogo.
- Evaluación de calidad epistémica de otros modelos: útil como juez o referencia en pipelines que midan sicofancia y consistencia de respuestas.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (5,5 GB) y Q4_K_M (5,8 GB) permiten ejecución en GPUs con 8 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado rápido en entornos sin GPU: la cuantización Q2_K (4,0 GB) permite ejecución en CPU con requisitos moderados de memoria.
- Integración en pipelines de transformadores: el tag endpoints_compatible y la librería transformers permiten servirlo con TGI o vLLM cuando se disponga de los pesos en safetensors del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M, GPUs de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070). Para Q6_K y Q8_0, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090). Para f16, GPUs de 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_S, Q4_K_M, IQ4_XS y Q5_K_S en GPUs de 8 GB; Q6_K y Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para los pesos safetensors del modelo base, transformers, TGI o vLLM.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Tamaño del repositorio completo: 81,8 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de contexto que permitan una comparativa cuantitativa fiable con modelos de la misma categoría. Como referencia estructural, el modelo se sitúa en la franja de 9B parámetros con licencia Apache 2.0, lo que lo hace comparable en tamaño y permisividad de licencia a modelos abiertos de esa escala, pero no se han publicado benchmarks que permitan contrastar calidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Signet-9B (este) | ~9B | no disponible | Apache 2.0 | GGUF, safetensors | Foco en sicofancia y revisión de creencias |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | Sin datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo soporta inglés según la información disponible; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se han publicado benchmarks que permitan evaluar su calidad objetiva frente a alternativas; el rendimiento real en tareas generales es desconocido.
- El foco específico en sicofancia y revisión de creencias puede implicar un comportamiento menos complaciente que el de modelos alineados convencionalmente, lo que puede percibirse como rigidez en aplicaciones conversacionales.
- Riesgo de alucinación: no se dispone de datos específicos, pero es un riesgo inherente a los modelos de esta escala sin benchmarks publicados.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Laplace-AI-Research/Signet-9B y del dataset ConvictionBench.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de forma notable; se recomienda Q4_K_M o superior para producción.
- El repositorio es una cuantización de terceros (mradermacher); la responsabilidad sobre el modelo original recae en Laplace-AI-Research.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Signet-9B-GGUF
- Modelo base: https://huggingface.co/Laplace-AI-Research/Signet-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Signet-9B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Signet-9B-GGUF
- Dataset ConvictionBench: https://huggingface.co/datasets/Laplace-AI-Research/ConvictionBench
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests

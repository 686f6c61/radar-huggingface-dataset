# Mazonakis/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-i1-GGUF

## Resumen

LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-i1-GGUF es una cuantización en formato GGUF del modelo DuoNeural/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3, un modelo de lenguaje basado en la arquitectura LFM2.5 (Liquid Foundation Model) de 8,47 mil millones de parámetros totales con un diseño de mezcla de expertos (MoE), orientado a tareas de agentes, generación de código y llamada a funciones. La cuantización ha sido realizada por mradermacher mediante el método i1 (imatrix) y está publicada por el usuario Mazonakis en un repositorio que ocupa 95,6 GB y aloja más de 20 variantes de cuantización, desde 1,9 GB (IQ1_S) hasta aproximadamente 6,5 GB en los formatos de mayor precisión.

El modelo es una variante "abliterada" (con una modificación que reduce los rechazos del modelo ante ciertas peticiones) afinada con el dataset y el método Hermes para mejorar el comportamiento agéntico y de codificación. Resuelve la necesidad de desplegar un modelo MoE de código y agentes en hardware de consumo o entornos de inferencia local mediante la cuantización GGUF, con soporte para razonamiento en modo "system2" y etiquetas think. Por su naturaleza de cuantización de un modelo derivado comunitario, no se dispone de información detallada sobre la arquitectura interna, la longitud de contexto, los idiomas ni los resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia LFM2.5, Liquid Foundation Model) |
| Parametros totales | 8.467.856.832 (aproximadamente 8,47 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix) en múltiples variantes: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S y sucesivas hasta Q6_K; también disponible el archivo imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | liquid-foundation-model-community-license (licencia "other" con enlace a liquid.ai/community-license) |
| Formato de pesos | GGUF (cuantizado); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia LFM2.5 de Liquid AI, una arquitectura de mezcla de expertos (MoE) con 8,47 mil millones de parámetros totales. Al tratarse de una cuantización publicada por un tercero (mradermacher) a partir del modelo de DuoNeural, no se dispone de información sobre el número de parámetros activos, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas como RLHF o DPO.

La variante base combina el ajuste Hermes con un proceso de "abliteration" para reducir los rechazos y con orientación a tareas de agentes y programación (etiquetas agentic, coding, hermes, function-calling, evalplus). Incluye rasgos de razonamiento "system2" y soporte de etiquetas think para modo de pensamiento. La cuantización i1 utiliza un archivo imatrix para ponderar la cuantización, lo que en la práctica mejora la calidad de los formatos de baja precisión respecto a las cuantizaciones estándar.

## Capacidades

- Generación de texto general en inglés con foco en razonamiento y programación.
- Generación de código y evaluación orientada a pruebas (etiqueta evalplus).
- Llamada a funciones y herramientas (function-calling), base para comportamiento agéntico.
- Comportamiento de agente y razonamiento multi-paso gracias al ajuste Hermes.
- Modo de razonamiento "system2" con soporte de etiquetas think.
- Conversación multi-turno.
- Capacidades multilingües: limitadas a inglés según los metadatos del modelo.
- Variante "abliterated" que reduce los rechazos del modelo.

## Casos de uso

- **Generación de código en producción**: el modelo permite autocompletar funciones, generar pruebas y refactorizar código en pipelines de CI/CD, apoyándose en su ajuste específico para programación y su capacidad de llamada a funciones.
- **Agentes de desarrollo automatizados**: puede actuar como agente multi-paso que invoca herramientas, ejecuta pruebas y corrige errores de forma iterativa, gracias al ajuste Hermes y al modo de razonamiento system2.
- **Asistentes de línea de comandos**: incorporado en un CLI local mediante llama.cpp u Ollama, el modelo GGUF de 4-5 GB puede ofrecer asistencia de código sin conexión en estaciones de trabajo.
- **Pipelines de revisión de código**: integrado detrás de una API de inferencia, analiza diffs, sugiere mejoras y detecta errores de lógica en inglés.
- **Prototipado rápido con cuantizaciones ligeras**: las variantes IQ2 o Q3 (2,4-4,5 GB) permiten experimentar con el modelo en portátiles y máquinas sin GPU dedicada.
- **Llamada a funciones en servidores locales**: el soporte de function-calling permite conectar el modelo a APIs internas y bases de datos en entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2-3 GB para las cuantizaciones IQ1/IQ2, 4-5 GB para Q4_K_M y 6-7 GB para Q6_K, sumando margen para la ventana de contexto y el KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de servidor como A10, L40S, A100 y H100 para despliegues en producción con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM usando cuantizaciones Q4 o inferiores; las variantes IQ3 (3,4-4,5 GB) caben incluso en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; puede servirse mediante un backend tipo llama.cpp que exponga API compatible con OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-i1-GGUF (este modelo) | 8,47 B totales | no disponible | liquid-foundation-model-community-license | GGUF en Hugging Face (cuantizados i1 y estáticos) |
| DuoNeural/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3 (modelo base) | 8,47 B totales | no disponible | liquid-foundation-model-community-license | Hugging Face en formato transformers |
| mradermacher/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-GGUF (cuantizados estáticos) | 8,47 B totales | no disponible | liquid-foundation-model-community-license | GGUF en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La variante "abliterated" puede aumentar el riesgo de generar contenido no deseado o de respuesta ante peticiones sensibles, por lo que requiere filtros de salida en producción.
- Riesgo de alucinación estándar en modelos de 8 B, agravado por el ajuste orientado a agentes que puede incentivar llamadas a herramientas.
- La licencia liquid-foundation-model-community-license impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en producción; no es una licencia permisiva tipo Apache 2.0.
- Al ser una cuantización GGUF de un modelo derivado, la calidad puede degradarse en las variantes de menor tamaño (IQ1, IQ2, Q2_K); se recomienda Q4_K_M o superior para uso serio.
- No se dispone de información sobre la longitud de contexto real del modelo; hay que verificar la configuración en el runtime (llama.cpp, Ollama) para no exceder la ventana admitida.
- El repositorio ocupa 95,6 GB y contiene muchas variantes; conviene descargar únicamente el archivo GGUF deseado y no clonar el repositorio completo.

## Enlaces

- [Hugging Face: Mazonakis/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-i1-GGUF](https://huggingface.co/Mazonakis/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-i1-GGUF)
- [Modelo base: DuoNeural/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3](https://huggingface.co/DuoNeural/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3)
- [Cuantizaciones estáticas de mradermacher](https://huggingface.co/mradermacher/LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-GGUF)
- [Página de descarga de cuantizados i1 en hf.tst.eu](https://hf.tst.eu/model#LFM2.5-8B-A1B-Hermes-Agentic-Coder-Abliterated-v3-i1-GGUF)
- [Licencia de la comunidad de Liquid AI](https://www.liquid.ai/community-license)
- [Guía de uso de GGUF de TheBloke](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)

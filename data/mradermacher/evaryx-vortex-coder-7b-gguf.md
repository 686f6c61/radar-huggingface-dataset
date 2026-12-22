# mradermacher/Evaryx-Vortex-Coder-7B-GGUF

## Resumen

Evaryx-Vortex-Coder-7B es un modelo de lenguaje orientado a programación y automatización de agentes, desarrollado por Evaryx Technologies y derivado de Qwen2.5-Coder. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que ofrece múltiples niveles de compresión (desde Q2_K hasta f16) para facilitar su despliegue en equipos con recursos limitados.

El modelo cuenta con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y está especializado en tareas de ingeniería de software, function calling, uso de herramientas y flujos de agentes. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia de esta versión GGUF radica en que permite ejecutar un modelo de código de 7B en GPU de consumo y en CPU mediante llama.cpp u Ollama, manteniendo las capacidades de tool use y razonamiento multi-paso del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen2.5-Coder) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos indican que deriva de Qwen2.5-Coder, lo que sugiere una arquitectura transformer decoder-only con atención estándar, aunque no se confirma explícitamente. El modelo base fue entrenado por Evaryx Technologies y posteriormente cuantizado por mradermacher mediante herramientas de conversión a GGUF.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "unsloth" en los metadatos sugiere que el ajuste fino pudo realizarse con las herramientas de Unsloth, pero no se especifica el proceso. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en múltiples lenguajes y frameworks (full-stack).
- Razonamiento y resolución de problemas de programación.
- Soporte de function calling y tool use.
- Capacidades de agentes y razonamiento multi-paso.
- Integración con herramientas como Cline y Ollama.
- Conversación multi-turno (etiqueta "conversational").
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Asistente de programación en IDE: el modelo puede integrarse en extensiones como Cline para autocompletar código, generar funciones y explicar fragmentos existentes, aprovechando su especialización en ingeniería de software.
- Automatización de agentes de desarrollo: gracias al soporte de function calling y tool use, puede orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en flujos de trabajo de CI/CD.
- Generación de código full-stack: adecuado para crear componentes de frontend y backend a partir de especificaciones en lenguaje natural, con soporte para múltiples frameworks.
- Revisión y refactorización de código: puede analizar fragmentos, detectar problemas y proponer mejoras en conversaciones multi-turno.
- Chatbot técnico de soporte: su capacidad conversacional y de razonamiento permite gestionar consultas técnicas de desarrolladores con contexto de conversación.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF, puede ejecutarse con Ollama o llama.cpp en equipos sin GPU dedicada, facilitando prototipos y pruebas offline.
- Generación de documentación técnica: puede redactar comentarios, READMEs y documentación de API a partir del código fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB (tamaños de archivo, la VRAM real puede ser ligeramente superior por el contexto y los buffers).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4_K_M y Q5_K_M; RTX 4090 o A100/H100 para f16 y contextos largos.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M y superiores en GPUs con 6-8 GB de VRAM; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base también puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B (GGUF) | 7,6B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder-7B | 7,6B | 128K (según documentación pública del modelo base) | Apache 2.0 | Hugging Face |
| CodeLlama-7B | 7B | 16K | Llama 2 | Hugging Face |
| DeepSeek-Coder-6.7B | 6,7B | 16K | DeepSeek License | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen2.5-Coder, puede heredar sesgos del dataset de entrenamiento original.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; especialmente relevante en generación de código y APIs inexistentes.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto no está documentada en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución; no obstante, conviene revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso en producción. El repositorio ocupa 68,1 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Evaryx-Vortex-Coder-7B-GGUF
- FAQ de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests

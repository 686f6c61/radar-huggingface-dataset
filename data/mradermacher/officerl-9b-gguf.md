# mradermacher/OfficeRL-9B-GGUF

## Resumen

OfficeRL-9B-GGUF es la versión cuantizada en formato GGUF del modelo OfficeRL-9B, desarrollado originalmente por Baidu Frontier Research y distribuido en este formato por mradermacher. Se trata de un modelo de 8.953.803.264 parámetros (aproximadamente 9B) orientado a tareas de agente de oficina y ajustado mediante aprendizaje por refuerzo (reinforcement learning), según indican sus etiquetas. La arquitectura de referencia es qwen3_5, lo que lo sitúa en la familia Qwen 3.5.

El modelo resuelve el problema de automatizar flujos de trabajo administrativos y ofimáticos mediante un agente capaz de razonar en varios pasos, algo que las etiquetas "office-agent" y "reinforcement-learning" sugieren de forma explícita. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para integraciones en producción.

Esta ficha se centra en la distribución GGUF de mradermacher, que ofrece 11 cuantizaciones estáticas (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) más dos ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que indica soporte de entrada multimodal. El repositorio ocupa 83,5 GB en total y acumula 1129 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según etiqueta del autor) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna más allá de la etiqueta qwen3_5, que remite a la familia Qwen 3.5 de Alibaba. El dato de parámetros totales (8.953.803.264) procede de los safetensors del modelo base. No se especifica si emplea atención lineal, decodificación especulativa ni otros mecanismos de eficiencia.

En cuanto al entrenamiento, las etiquetas indican "reinforcement-learning" y "office-agent", lo que sugiere un ajuste mediante RL orientado a tareas de oficina, presumiblemente con recompensas basadas en la ejecución correcta de acciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso orientado a tareas de agente de oficina (etiqueta office-agent).
- Ajuste por refuerzo para mejorar la ejecución de tareas (etiqueta reinforcement-learning).
- Entrada multimodal: la presencia de ficheros mmproj en el repositorio GGUF indica soporte de visión o entrada multimodal.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue como servicio.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de código, matemáticas o thinking mode: no disponibles en la documentación.

## Casos de uso

- Automatización de tareas administrativas: el modelo, etiquetado como office-agent, puede gestionar flujos como clasificación de correos, extracción de datos de documentos o generación de respuestas plantilla, aprovechando su ajuste por refuerzo para tareas de oficina.
- Agente conversacional multi-turno: su naturaleza conversacional y el ajuste RL lo hacen adecuado para asistentes que mantienen contexto a lo largo de una sesión, aunque la longitud de contexto no está documentada.
- Procesamiento de documentos con entrada multimodal: los ficheros mmproj permiten alimentar imágenes (capturas, escaneos) junto con texto, útil para digitalizar formularios o extraer información de facturas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPUs de consumo, lo que facilita prototipos locales de agentes de oficina.
- Integración en pipelines de automatización con endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede servirse mediante APIs estándar (por ejemplo, OpenAI-compatible) para conectarlo a herramientas de RPA.
- Asistencia bilingüe inglés-chino en entornos corporativos: al soportar ambos idiomas, puede emplearse en atención al cliente o traducción interna en empresas con operaciones en China y mercados angloparlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4,0 GB (Q2_K) hasta ~18,0 GB (f16); las cuantizaciones recomendadas Q4_K_M y Q5_K_M requieren ~5,8 GB y ~6,6 GB respectivamente.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB; para Q8_0 (9,6 GB) se recomienda RTX 4070 Ti Super o RTX 4090; para f16 (18,0 GB) se necesita RTX 4090 (24 GB) o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de 12 GB o más; f16 requiere 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OfficeRL-9B-GGUF (este) | ~9B | no disponible | Apache 2.0 | GGUF | Ajuste RL para agentes de oficina, bilingüe en/zh, multimodal |
| Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, 3B activos) | no disponible | no disponible | GGUF | Alternativa de mayor tamaño de la misma familia Qwen, cuantizada por el mismo autor |
| Qwen3.8-9B-Distill-uncensored-heretic | ~9B | no disponible | no disponible | GGUF | Modelo de tamaño similar cuantizado por mradermacher, orientado a uso sin censura |

La comparativa se limita a modelos del mismo distribuidor presentes en la búsqueda; no se dispone de datos de rendimiento para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datos en inglés y chino, puede reflejar sesgos culturales de esas fuentes.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este modelo.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no se especifica la ventana de contexto, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (baidu-frontier-research/OfficeRL-9B) por si impone condiciones adicionales.
- Caveat para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para tareas de agente con razonamiento multi-paso se recomienda Q5_K_M o superior.
- El repositorio no incluye una model card propia más allá de la información de cuantización; la documentación sobre capacidades y límites es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OfficeRL-9B-GGUF
- Modelo base: https://huggingface.co/baidu-frontier-research/OfficeRL-9B
- Página de descargas del autor: https://hf.tst.eu/model#OfficeRL-9B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del autor: https://github.com/mradermacher

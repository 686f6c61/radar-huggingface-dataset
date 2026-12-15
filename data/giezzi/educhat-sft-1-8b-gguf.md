# giezzi/educhat-sft-1.8b-GGUF

## Resumen

`giezzi/educhat-sft-1.8b-GGUF` es una conversión al formato GGUF, realizada con llama.cpp, del modelo `ecnu-icalk/educhat-sft-002-1.8b-qwen1.5`, un modelo de lenguaje conversacional de 1.836.828.672 parámetros (aproximadamente 1,8 mil millones) orientado al dominio educativo y afinado mediante supervisión (SFT) sobre una base Qwen 1.5. El artefacto lo publica el usuario `giezzi` en Hugging Face y su propósito es facilitar la ejecución local del modelo mediante Ollama o llama.cpp sin necesidad de infraestructura de GPU de gran tamaño.

La relevancia de esta ficha radica en que empaqueta un modelo pequeño y especializado en un formato de cuantización de 4 bits (`Q4_K_M`), lo que reduce el peso del repositorio a 1,2 GB y permite desplegarlo en equipos de consumo. El modelo base está etiquetado con la familia `qwen3` en los tags del repositorio, aunque el identificador del modelo base apunta a Qwen 1.5; esta discrepancia debe tenerse en cuenta al evaluar la arquitectura real.

La información pública disponible es muy limitada: no se declara licencia, idiomas soportados ni pipeline, y la model card solo documenta el proceso de conversión y el comando de ejecución en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen, segun el modelo base `qwen1.5`; los tags indican `qwen3`, dato no confirmado) |
| Parametros totales | 1.836.828.672 (aproximadamente 1,8 B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,2 GB |
| Modelo base | ecnu-icalk/educhat-sft-002-1.8b-qwen1.5 |
| Herramienta de conversion | llama.cpp |
| Compatibilidad de endpoints | endpoints_compatible (segun tags del Hub) |

## Arquitectura y entrenamiento

El modelo es una conversión GGUF del checkpoint `ecnu-icalk/educhat-sft-002-1.8b-qwen1.5`, desarrollado por el grupo ECNU-ICALK. Por el identificador del modelo base, la arquitectura subyacente corresponde a la familia Qwen 1.5 de 1,8 mil millones de parámetros, un transformer decoder-only con atención causal estándar. El sufijo `sft-002` del nombre sugiere un ajuste supervisado (supervised fine-tuning) en una segunda iteración sobre el modelo preentrenado, orientado a tareas educativas y conversacionales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La única transformación documentada es la cuantización a `Q4_K_M` mediante llama.cpp, que reduce la precisión de los pesos a 4 bits con un esquema de mezcla de cuantización (parte de los tensores en Q4 y otros en Q6/Q8 segun el estándar K-quants).

## Capacidades

- Generación de texto conversacional en formato de chat (etiqueta `conversational` en el Hub).
- Ajuste supervisado orientado al dominio educativo, segun el nombre del modelo base (`educhat-sft`).
- Ejecución local mediante Ollama y llama.cpp gracias al formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite servirlo a través de infraestructura compatible con la API de Hugging Face.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Tutoría educativa local: el modelo puede desplegarse en un portátil u ordenador de sobremesa mediante Ollama (`ollama run hf.co/giezzi/educhat-sft-1.8b-GGUF:Q4_K_M`) para ofrecer respuestas conversacionales en un contexto de apoyo al estudio, sin depender de servicios en la nube.
- Prototipado rápido de asistentes conversacionales: al ocupar 1,2 GB en disco y requerir poca memoria, permite iterar sobre prompts y flujos de diálogo en entornos de desarrollo con recursos limitados.
- Evaluación de modelos educativos en investigación: sirve como punto de partida para comparar el comportamiento de un modelo SFT de 1,8 B frente a modelos mayores en tareas de pregunta-respuesta académica.
- Integración en aplicaciones de escritorio o edge: el formato GGUF y la cuantización Q4_K_M facilitan la inclusión del modelo en aplicaciones offline que no pueden enviar datos a servidores externos.
- Servicio de chat ligero autoalojado: mediante llama.cpp o un servidor compatible con la API de Ollama, puede exponerse un endpoint conversacional para uso interno con bajo coste de infraestructura.
- Filtrado y generación de contenido educativo a pequeña escala: generación de explicaciones, resúmenes o preguntas de práctica en pipelines batch donde el throughput no es crítico y prima el coste cero de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB con la cuantización Q4_K_M publicada (el archivo pesa 1,2 GB y hay que sumar el contexto KV cache, que depende de la longitud de contexto no documentada).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650 (4 GB), RTX 3050, RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp, y cualquier runtime compatible con GGUF (por ejemplo, servidores compatibles con la API de Ollama). No se documenta soporte para vLLM ni TGI, que normalmente requieren pesos en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giezzi/educhat-sft-1.8b-GGUF | 1,8 B | No disponible | GGUF (Q4_K_M) | No disponible | Hugging Face, Ollama |
| ecnu-icalk/educhat-sft-002-1.8b-qwen1.5 | 1,8 B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Qwen1.5-1.8B (familia base) | 1,8 B | No disponible en esta ficha | Safetensors, GGUF (comunidad) | No disponible en esta ficha | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen 1.5 de tamaño equivalente, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. No se han identificado otros modelos educativos de 1,8 B comparables en la documentación disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgos.
- Riesgo de alucinación: propio de un modelo de 1,8 B afinado por SFT; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en castellano o en conversaciones largas.
- Restricciones de licencia para uso comercial: la licencia no está declarada en el repositorio, por lo que no puede asumirse su uso comercial sin consultar la licencia del modelo base `ecnu-icalk/educhat-sft-002-1.8b-qwen1.5`.
- Discrepancia de arquitectura: los tags indican `qwen3` mientras que el modelo base es `qwen1.5`; conviene verificar la arquitectura real antes de integrarlo en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de validación por parte de la comunidad.
- Unica cuantizacion disponible: solo se publica Q4_K_M, lo que limita el ajuste de precisión frente a otras cuantizaciones (Q5, Q8, etc.).
- Fecha de creación del repositorio: 2026-12-15, dato que debe contrastarse con la fecha real de consulta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/giezzi/educhat-sft-1.8b-GGUF
- Modelo base: https://huggingface.co/ecnu-icalk/educhat-sft-002-1.8b-qwen1.5
- Ejecución en Ollama: `ollama run hf.co/giezzi/educhat-sft-1.8b-GGUF:Q4_K_M`
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.

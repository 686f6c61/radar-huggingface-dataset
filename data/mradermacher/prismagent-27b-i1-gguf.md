# mradermacher/PrismAgent-27B-i1-GGUF

## Resumen

PrismAgent-27B-i1-GGUF es la versión cuantizada en formato GGUF del modelo PrismAgent-27B, desarrollado originalmente por el usuario flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27.320 millones de parámetros (27,3B), derivado de la familia Qwen 3.5 (según la etiqueta `qwen3_5` de la model card), especializado en tareas de agente: function calling, tool use, salida estructurada con JSON Schema y text-to-SQL. El modelo está pensado para integrarse en pipelines de agentes autónomos que necesitan invocar herramientas externas de forma fiable.

La relevancia de esta ficha radica en que el repositorio original publica únicamente pesos en formato transformers, mientras que esta variante ofrece cuantizaciones GGUF de tipo imatrix (i1) que van desde Q2_K hasta Q6_K, con tamaños de archivo entre 11,3 GB y 22,5 GB. Esto permite ejecutar un modelo de 27B en hardware de consumo con suficiente VRAM, algo inviable con los pesos completos en bf16 (que ocuparían aproximadamente 54,6 GB). El modelo se entrenó con RLVR y GRPO sobre el dataset PrismAgent-RLVR-Dataset, lo que sugiere un enfoque de refuerzo con recompensas verificables orientado a la corrección de llamadas a herramientas.

La licencia es Apache 2.0, lo que facilita su uso comercial, y declara soporte para inglés, chino, coreano, español, francés, alemán y japonés, además de una etiqueta genérica multilingüe. El repositorio acumula 4.491 descargas y 1 like en el momento de la consulta, con fecha de creación del 30 de noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen 3.5, según etiqueta `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también se incluye el archivo imatrix |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5`, que indica que el modelo base pertenece a la familia Qwen 3.5. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones. El tamaño de 27,3B parámetros es coherente con un transformer denso de escala media-alta.

El entrenamiento se realizó sobre el dataset `flintglass/PrismAgent-RLVR-Dataset` y las etiquetas `rlvr` y `grpo` indican el uso de Reinforcement Learning with Verifiable Rewards y Group Relative Policy Optimization. Este enfoque suele aplicarse para mejorar la precisión en tareas con respuesta verificable, como la generación de llamadas a funciones con esquemas JSON válidos o consultas SQL correctas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Function calling y tool use: el modelo está etiquetado explícitamente para invocar herramientas externas.
- Salida estructurada con JSON Schema, útil para integraciones con APIs que exigen respuestas validadas.
- Text-to-SQL: generación de consultas SQL a partir de lenguaje natural.
- Generación de código en general (etiqueta `code`).
- Soporte de agentes y razonamiento multi-paso (etiquetas `agent`, `endpoints_compatible`).
- Capacidades multilingües declaradas para inglés, chino, coreano, español, francés, alemán y japonés.
- La model card indica que el modelo base es un modelo de visión ("This is a vision model"), aunque los archivos mmproj, si existen, se alojan en el repositorio estático, no en este de cuantizaciones i1.

## Casos de uso

- Agentes de atención al cliente con invocación de herramientas: el modelo puede gestionar conversaciones multi-turno y llamar a funciones internas (consultar pedidos, abrir tickets) gracias a su soporte de function calling y salida JSON validada por esquema.
- Automatización de consultas a bases de datos: con su capacidad text-to-SQL, se puede integrar en asistentes internos que traduzcan preguntas de negocio a consultas SQL ejecutables, reduciendo la dependencia de analistas para consultas rutinarias.
- Orquestación de pipelines CI/CD: el modelo puede generar y validar llamadas a herramientas de build, despliegue o testing dentro de un agente que actúe sobre APIs de integración continua.
- Asistentes de desarrollo con salida estructurada: al soportar JSON Schema, encaja en flujos donde el modelo debe devolver parches, configuraciones o comandos en un formato consumible por otras herramientas sin post-procesado frágil.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, habilitando asistentes de agente privados sin enviar datos a la nube.
- Prototipado de agentes multilingües: con soporte declarado para siete idiomas, sirve para construir asistentes que atiendan usuarios en español, inglés, francés o alemán dentro de la misma aplicación.
- Evaluación de políticas de refuerzo: investigadores pueden usar el modelo y su dataset RLVR asociado para estudiar el comportamiento de modelos entrenados con GRPO en tareas de tool use verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el overhead de contexto. Para i1-Q4_K_M (17,1 GB) se necesitan en torno a 18-20 GB de VRAM con contexto moderado; para i1-Q6_K (22,5 GB) se requieren unos 24 GB o más.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K con contexto largo; GPUs con 16 GB solo admiten cuantizaciones Q2_K o IQ3_S con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB (RTX 4060 Ti, 4070 Ti Super) solo con cuantizaciones de 2-3 bits y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o LM Studio. El repositorio incluye el archivo imatrix para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismAgent-27B-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF (i1) | Especializado en agentes, tool use y text-to-SQL; cuantizaciones imatrix |
| Qwen 3.5 (modelo base de la familia) | no disponible | no disponible | no disponible | no disponible | Familia de origen según la etiqueta `qwen3_5`; no se dispone de datos concretos de la variante |
| PrismAgent-27B (original) | 27,3B | no disponible | Apache 2.0 | transformers/safetensors | Pesos completos sin cuantizar; requiere ~54,6 GB en bf16 |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- El modelo es una cuantización: las versiones de 2-3 bits (Q2_K, IQ3_S) degradan la calidad frente a los pesos originales, especialmente en tareas de salida estructurada donde la precisión del formato es crítica.
- No se han publicado benchmarks, por lo que el rendimiento real en function calling y text-to-SQL no está verificado de forma independiente.
- El modelo base está entrenado con RLVR/GRPO sobre un dataset específico; puede presentar sesgos hacia los formatos y dominios cubiertos en ese dataset y generalizar peor fuera de ellos.
- Riesgo de alucinación en la generación de llamadas a herramientas: un JSON válido por esquema no garantiza que los argumentos sean correctos; se recomienda validación en servidor.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas sin pruebas empíricas.
- Aunque se declaran siete idiomas, no hay evaluación publicada de calidad por idioma; el español está listado pero sin métricas.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el modelo base; conviene revisar la licencia del modelo original flintglass/PrismAgent-27B.
- La model card menciona que es un modelo de visión, pero los archivos mmproj no están en este repositorio i1; para uso multimodal hay que acudir al repositorio estático.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/PrismAgent-27B-i1-GGUF
- Modelo base original: https://huggingface.co/flintglass/PrismAgent-27B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/PrismAgent-27B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#PrismAgent-27B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests

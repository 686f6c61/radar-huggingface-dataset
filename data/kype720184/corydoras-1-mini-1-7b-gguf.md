# Kype720184/Corydoras-1-Mini-1.7B-GGUF

## Resumen
Corydoras-1-Mini-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Corydoras 1, un ajuste fino de 1,7B de parametros sobre la base SmolLM 2 1.7B. Lo desarrolla Yukmo AI, un equipo autodeclarado de dos personas en Dorset (Reino Unido), con Kype720184 como responsable del ajuste fino. El modelo se publica como GGUF para su ejecucion con llama.cpp y llama-cpp-python, lo que permite inferencia local en hardware modesto sin necesidad de GPU o con VRAM limitada.

El problema que resuelve es el de disponer de un modelo conversacional pequeno, ejecutable en CPU o en GPUs de gama media-baja, con un unico archivo de pesos en cuantizaciones GGUF. La relevancia actual es limitada: se trata de un lanzamiento con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, sin validacion externa y con una model card muy escueta que no documenta datos de entrenamiento ni capacidades especificas.

Los metadatos del Hub indican 1.711.378.432 parametros totales, una arquitectura de tipo transformer heredada de SmolLM 2, y un repositorio de 7,2 GB, lo que sugiere la inclusion de multiples archivos de cuantizacion GGUF para distintos niveles de precision. No se proporciona informacion sobre longitud de contexto, idiomas o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de SmolLM 2 1.7B (detalles tecnicos no disponibles) |
| Parametros totales | 1.711.378.432 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion proporcionada) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (repo de 7,2 GB, presumiblemente con varias cuantizaciones) |
| Pipeline | no disponible |
| Etiquetas del Hub | gguf, llama, llama.cpp, llama-cpp, unsloth, conversational |

## Arquitectura y entrenamiento
El modelo parte de SmolLM 2 1.7B, un transformer decoder-only de aproximadamente 1,7B de parametros, del que se desprenden los 1.711.378.432 parametros totales registrados en el Hub. La model card indica explicitamente que "es una version ajustada" del modelo original y menciona la etiqueta "unsloth" en las tags, lo que apunta a que el ajuste fino se realizo con Unsloth, aunque no se documenta ni el dataset, ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO.

No hay informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa, atencion linear ni cambios estructurales. El repo contiene pesos en GGUF, no los pesos originales en safetensors, por lo que la cuantizacion se ejecutara con llama.cpp.

## Capacidades
- Generacion de texto conversacional, segun la tag "conversational" del Hub; no se documentan tareas concretas.
- Razonamiento, codigo, matematicas y capacidades multilingues: no documentadas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o multi-step reasoning: no disponible.
- Capacidades especiales (modo pensamiento con etiquetas think, vision, audio): no disponibles.
- Capacidad de ejecucion local sin GPU mediante llama.cpp: implica compatibilidad con el formato GGUF.

## Casos de uso
- Pruebas de prototipado conversacional en local: el modelo puede cargarse con llama.cpp o llama-cpp-python en una CPU o GPU modesta, util para validar pipelines antes de pasar a modelos mayores.
- Evaluacion de cuantizaciones GGUF: el repositorio de 7,2 GB sugiere varios archivos con distintos niveles de cuantizacion; se puede comparar calidad frente a latencia para entender el impacto de la cuantizacion en modelos de 1,7B.
- Integracion en aplicaciones embebidas o de escritorio con presupuesto de recursos muy bajo: al ser un modelo de 1,7B en GGUF, puede ejecutarse en entornos sin GPU y con pocos GB de RAM.
- Experimentos academicos o de aprendizaje sobre ajuste fino: al estar basado en SmolLM 2 de codigo abierto, sirve como punto de partida reproducible para cursos o talleres de ajuste fino.
- Investigacion de comportamiento de modelos conversacionales pequenos: analisis de deriva, sesgos o alucinacion en modelos de baja escala sin depender de infraestructura externa.
- Despliegue en entornos de demostracion con requisitos legales de software libre: la licencia AGPL-3.0 permite su uso en productos siempre que se cumplan las condiciones de copyleft; adecuado para proyectos que ya adoptan AGPL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: para 1,7B en GGUF, una cuantizacion Q4_K_M ronda los 1,2-1,4 GB de weights; Q8_0 supera los 1,8 GB; FP16 en BF16/FP16 estaria alrededor de 3,4 GB. Estimaciones orientativas, no confirmadas por el autor.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, GTX 1650) puede ejecutar cuantizaciones Q4/Q5; para Q8 o FP16 se recomienda 6-8 GB (RTX 3060, RTX 2070).
- Cabe en GPU de consumo: si, en tarjetas de gama de entrada con 4 GB o mas para cuantizaciones bajas; tambien en CPU pura.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama, LM Studio, KoboldCpp y, en general, cualquier runtime compatible con GGUF. La etiqueta "endpoints_compatible" indica compatibilidad con endpoints de tipo OpenAI del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corydoras-1-Mini-1.7B-GGUF | 1,7B | no disponible | no disponibles | AGPL-3.0 | Hugging Face, 0 descargas |
| SmolLM 2 1.7B | 1,7B | no disponible en la informacion proporcionada | no disponibles en esta consulta | no disponible en esta consulta | disponible en Hugging Face |
| Alternativas GGUF de ~1,7B | no disponible | no disponible | no disponibles | dependiente del modelo | no disponible |

El comparativo mas directo es con el modelo base SmolLM 2 1.7B, del que hereda arquitectura y tamano; Corydoras 1 aporta un ajuste conversacional pero no publica validacion frente a la base. No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias
- Sin benchmarks ni evaluaciones publicas: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas similares.
- Model card muy escueta: no detalla dataset, numero de tokens de entrenamiento, idiomas ni capacidades.
- Sesgos conocidos: no disponibles; por el contexto de entrenamiento (proyecto reducido) pueden existir sesgos del dataset base no documentados.
- Riesgo de alucinacion: no evaluado; los modelos de 1,7B tienden a alucinar en tareas de razonamiento y conocimiento factual.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la longitud de ventana efectiva y los idiomas cubiertos.
- Licencia AGPL-3.0: obligaciones de copyleft fuertes; cualquier uso en red exige liberar el codigo fuente derivado, lo que puede impedir su uso en productos SaaS propietarios.
- Reputacion y validacion: 0 descargas, 0 likes, autor sin historial verificable; no apto como componente unico en produccion sin auditoria propia.
- Proyecto declarado por autores menores de edad (13 anos) en la model card: considera un riesgo de mantenimiento y soporte a medio plazo.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/Kype720184/Corydoras-1-Mini-1.7B-GGUF
- Repositorio Hugging Face (modelo original): https://huggingface.co/Kype720184/Corydoras-1-Mini-1.7B
- Sitio del autor: https://www.yukmo.com

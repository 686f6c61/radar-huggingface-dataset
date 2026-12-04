# craze-sheep/Qwen2.5-Coder-3B-Spider-Continue-SFT

## Resumen

Qwen2.5-Coder-3B-Spider-Continue-SFT es un ajuste fino (fine-tuning) del modelo craze-sheep/Qwen2.5-Coder-3B-Spider-SFT, que a su vez deriva de la familia Qwen2.5-Coder de Alibaba. El objetivo concreto es la generacion de SQL a partir de lenguaje natural (text-to-SQL) sobre el benchmark Spider, con un entrenamiento adicional de tipo "continue-SFT" sobre un pool de 945 problemas de SQL. Lo publica el usuario craze-sheep en Hugging Face bajo licencia Apache 2.0, con un total de 3.085.938.688 parametros (aproximadamente 3B) y un repositorio de 6,2 GB.

El modelo resuelve el problema de traducir preguntas en ingles a consultas SQL ejecutables para esquemas de bases de datos relacionales. Es relevante como ejemplo de especializacion barata: partiendo de un modelo de codigo de 3B, se aplica LoRA (r=16, alpha=32) durante 319.122 tokens para obtener una mejora medible en Spider Dev (0,746 de exactitud de ejecucion), a costa de un rendimiento muy bajo en BIRD (0,2373 en Dev, 0,1167 en Holdout).

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para experimentacion e investigacion en text-to-SQL mas que para produccion general. Su interes practico esta en el bajo coste de inferencia (3B parametros) y en la posibilidad de desplegarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors FP16 es convertible a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado del checkpoint Qwen2.5-Coder-3B a traves de dos etapas de ajuste: primero un SFT sobre Spider (craze-sheep/Qwen2.5-Coder-3B-Spider-SFT) y despues un "continue-SFT" sobre un pool de 945 problemas de SQL de tipo algoritmico. El entrenamiento se realizo con LoRA de rango 16 y alpha 32, en precision FP16, consumiendo 319.122 tokens en total. La decodificacion empleada durante el entrenamiento y la evaluacion es greedy.

No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens totales del preentrenamiento original, ni si hubo etapas de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El unico detalle de evaluacion reseñable es que las metricas de BIRD se calcularon con un ejecutor SQLite en subproceso con timeout de 30 segundos por consulta.

## Capacidades

- Generacion de SQL a partir de descripciones en lenguaje natural y un esquema de base de datos proporcionado en el prompt.
- Soporte de text-to-SQL orientado a SQLite, segun el ejemplo de uso de la model card (claves primarias y foraneas incluidas en el prompt).
- Generacion de codigo en general, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre esquemas relacionales (tablas, columnas, tipos, PK/FK) dentro del contexto del prompt.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma declarada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de consultas SQLite en herramientas internas de analisis: el modelo recibe el esquema y una pregunta en ingles y devuelve una consulta ejecutable, adecuado por su tamano reducido para integrarse en un servicio ligero.
- Prototipado rapido de asistentes de datos para equipos de analitica: con 3B parametros se puede desplegar en una sola GPU de consumo y validar flujos text-to-SQL antes de invertir en modelos mayores.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de enunciados, util para materiales docentes y ejercicios autocorregidos.
- Investigacion en text-to-SQL: sirve como linea base reproducible sobre Spider Dev (0,746 de exactitud de ejecucion) para comparar variantes de SFT y LoRA.
- Preprocesado de pipelines de datos: conversion de preguntas de negocio en borradores de consultas que un revisor humano valida antes de ejecutar contra produccion.
- Experimentacion con cuantizacion y despliegue en hardware modesto: al ser un modelo de 3B en safetensors, permite probar llama.cpp, Ollama o vLLM en entornos con poca VRAM.
- Generacion de codigo auxiliar en editores o notebooks, aprovechando la herencia de Qwen2.5-Coder para tareas de programacion general mas alla de SQL.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| Spider Dev (1.034 preguntas) | Exactitud de ejecucion | 0,746 |
| Spider Dev (1.034 preguntas) | Exact Match | 0,674 |
| BIRD Dev (1.020 preguntas) | Exactitud de ejecucion | 0,2373 |
| BIRD Holdout (514 preguntas) | Exactitud de ejecucion | 0,1167 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en el resto de benchmarks habituales.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para lotes grandes y baja latencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev (EX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Spider-Continue-SFT | ~3B | no disponible | 0,746 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B (base) | ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| craze-sheep/Qwen2.5-Coder-3B-Spider-SFT (etapa previa) | ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al resultado de Spider Dev del modelo evaluado.

## Limitaciones y advertencias

- Rendimiento muy bajo en BIRD (0,2373 en Dev y 0,1167 en Holdout), lo que indica poca generalizacion a esquemas y dominios fuera de Spider.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El ajuste se realizo sobre un pool pequeno (945 problemas, 319.122 tokens), lo que aumenta el riesgo de sobreajuste a los patrones de Spider.
- Riesgo de alucinacion en nombres de tablas y columnas cuando el esquema del prompt es grande o ambiguo; conviene validar la consulta generada contra el esquema antes de ejecutarla.
- No se documenta la longitud de contexto soportada, lo que complica el uso con esquemas de bases de datos extensos.
- Modelo con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados reportados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye tal cual.
- El ejecutor de BIRD usa un timeout de 30 segundos por consulta, lo que puede afectar a la comparabilidad con otras evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/craze-sheep/Qwen2.5-Coder-3B-Spider-Continue-SFT
- Modelo base de la etapa anterior: https://huggingface.co/craze-sheep/Qwen2.5-Coder-3B-Spider-SFT
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.

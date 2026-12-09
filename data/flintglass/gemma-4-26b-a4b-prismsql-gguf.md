# flintglass/Gemma-4-26B-A4B-PrismSQL-GGUF

## Resumen

Gemma-4-26B-A4B-PrismSQL es un modelo especializado en text-to-SQL desarrollado por el usuario flintglass, construido sobre una arquitectura Gemma 4 de tipo Mixture of Experts (MoE) con 25.233 millones de parámetros totales y aproximadamente 4.000 millones de parámetros activos por token. Su propósito es convertir preguntas en lenguaje natural en consultas SQL, particularmente para SQLite, alcanzando según el autor un 91,77% en el benchmark OOD PrismSQL-Hard y un 82,40% en SQLite-1000.

Esta ficha documenta la versión GGUF del modelo, que ofrece cuantizaciones verificadas con llama.cpp para su uso en entornos locales. El repositorio incluye variantes Q4_K_M (~16 GB) y Q5_K_M (~18 GB), pensadas para ejecutarse en GPU de 24 GB de VRAM o en Apple Silicon, lo que facilita el despliegue en estaciones de trabajo sin infraestructura de servidor dedicada.

El modelo es relevante porque combina una arquitectura MoE de bajo coste computacional (4B activos) con un rendimiento declarado alto en tareas de generación de SQL, un caso de uso crítico en analítica de datos y automatización de consultas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Gemma 4 |
| Parámetros totales | 25.233.142.046 (≈25,2B) |
| Parámetros activos | ≈4B (según nomenclatura A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 en configuración MoE, con 25,2B parámetros totales y aproximadamente 4B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. El nombre "A4B" indica la variante de 4B activos. El modelo base es flintglass/Gemma-4-26B-A4B-PrismSQL, un ajuste fino orientado a text-to-SQL sobre SQLite.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor menciona benchmarks propios (PrismSQL-Hard, SQLite-1000, suite macro de dos conjuntos) que sugieren un entrenamiento específico sobre esquemas y consultas SQL, pero la model card no documenta el proceso de entrenamiento. Esta versión GGUF es una cuantización del modelo base, verificada con llama-cli según el autor.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural, con especialización en dialecto SQLite.
- Producción de SQL "en bruto" (raw SQL) sin envoltorios, según el autor, con un 100% de salida en formato SQL directo.
- Razonamiento sobre esquemas de bases de datos proporcionados en el prompt (CREATE TABLE, columnas, tipos).
- Ejecución local mediante llama.cpp y Ollama.
- Capacidades conversacionales básicas (tag conversational en el repo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma documentada.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Analítica de datos autoservicio: un analista escribe una pregunta en inglés ("Top 3 regions by total sales") y el modelo genera la consulta SQLite correspondiente, eliminando la necesidad de conocer el esquema o el dialecto SQL.
- Generación de consultas en pipelines de BI: integración del modelo en herramientas de business intelligence para traducir preguntas de usuarios no técnicos a consultas ejecutables contra bases de datos SQLite embebidas.
- Asistentes de consulta para aplicaciones de escritorio: aplicaciones que almacenan datos en SQLite pueden incorporar el modelo cuantizado Q4_K_M (~16 GB) en una estación de trabajo con GPU de 24 GB para ofrecer búsqueda en lenguaje natural sobre datos locales.
- Automatización de informes: generación de consultas de agregación (sumas, agrupaciones, ordenaciones) para la construcción automática de informes periódicos a partir de esquemas conocidos.
- Prototipado de agentes de datos: uso del modelo como componente de generación de SQL dentro de un agente mayor que valide y ejecute las consultas, aprovechando su especialización y su bajo coste de inferencia (4B activos).
- Educación y formación en SQL: el modelo puede servir como generador de ejemplos de consultas a partir de descripciones, útil en entornos de aprendizaje con bases de datos SQLite de práctica.
- Despliegue en Apple Silicon: la cuantización Q4_K_M permite ejecutar el modelo en Mac con memoria unificada suficiente, útil para desarrolladores que trabajan en local sin GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| PrismSQL-Hard (OOD) | 91,77% |
| SQLite-1000 (original) | 82,40% |
| Macro de dos suites | 87,08% |
| Salida SQL en bruto | 100% |

No se han publicado resultados comparativos con otros modelos en la información disponible, ni desglose por categorías (el autor remite al modelo base para el desglose de 6 categorías).

## Requisitos de hardware

- VRAM estimada: ~16 GB para Q4_K_M, ~18 GB para Q5_K_M (tamaños de archivo declarados por el autor).
- GPU recomendadas: GPU con 24 GB de VRAM (por ejemplo, RTX 4090, A10G, L4 con memoria suficiente) para Q4_K_M; Apple Silicon con memoria unificada equivalente.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM (RTX 4090, RTX 3090) usando Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama; el repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles; el autor describe el rendimiento como "blazing" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSQL (GGUF) | 25,2B totales / ~4B activos | no disponible | Text-to-SQL (SQLite) | Apache 2.0 | Hugging Face (GGUF) |
| Modelo base Gemma-4-26B-A4B-PrismSQL | 25,2B totales / ~4B activos | no disponible | Text-to-SQL (SQLite) | Apache 2.0 | Hugging Face (safetensors) |
| Alternativas genéricas de text-to-SQL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para text-to-SQL sobre SQLite; su rendimiento en otros dialectos (PostgreSQL, MySQL) no está documentado.
- Idioma: solo soporta inglés según la model card; las preguntas en castellano pueden degradar la calidad de la consulta generada.
- Contexto: la longitud de contexto no está disponible, lo que impide evaluar su comportamiento con esquemas de bases de datos extensos.
- Riesgo de alucinación: como todo modelo generativo, puede producir consultas sintácticamente válidas pero semánticamente incorrectas o referenciar columnas inexistentes; se recomienda validación y ejecución controlada.
- Sesgos: no documentados; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Gemma 4 por posibles condiciones adicionales del proveedor original.
- Producción: la cuantización GGUF puede introducir pequeñas pérdidas de precisión frente al modelo en safetensors; los benchmarks reportados corresponden al modelo base, no necesariamente a las versiones cuantizadas.
- Datos de benchmark: los resultados son declarados por el autor y no han sido verificados de forma independiente en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL

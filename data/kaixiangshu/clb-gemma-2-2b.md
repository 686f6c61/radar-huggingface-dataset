# Kaixiangshu/clb-gemma-2-2b

## Resumen

Kaixiangshu/clb-gemma-2-2b no es un modelo de lenguaje generativo, sino un paquete de interpretabilidad mecanística publicado junto al artículo "Words as Coordinates: Replacing Sparse Autoencoders with Counterfactual Lexical Bases" (arXiv:2612.09835). Se construye sobre google/gemma-2-2b: cada descarga contiene dos tablas de direcciones indexadas por palabras y un backbone lineal ajustado, que sustituyen a los autoencoders dispersos (SAE) clásicos como método de descomposición de representaciones internas.

El repositorio expone un catálogo de configuraciones (preset, capa y referencia) con presets como `paper-8x` y `low-data-8192`, capas 2, 8, 16 y 24 (numeración uno-based, tras el bloque y antes de la normalización final), y referencias `adjacent` o `input`. Cada capa se puede cargar de forma independiente mediante la librería `counterfactual-lexical-basis`. El tamaño total del repositorio es de 5,9 GB.

Su relevancia actual es metodológica: propone reemplazar los SAE por bases léxicas contrafactuales (CLB), es decir, direcciones del espacio de activaciones asociadas a palabras concretas mediante intervenciones contrafactuales, lo que permite analizar y editar el comportamiento de Gemma-2-2B a nivel de neurona/dirección con un coste de entrenamiento menor (`low-data-8192` usa 8192 ejemplos frente al preset `paper-8x`). El repositorio está orientado a investigadores de interpretabilidad y no a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLB sobre transformer decoder de google/gemma-2-2b (tablas de direcciones léxicas + backbone lineal) |
| Parametros totales | No disponible (el modelo base Gemma-2-2B tiene 2,6 mil millones; el paquete CLB añade dos tablas de direcciones y un backbone lineal por capa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base google/gemma-2-2b) |
| Tipos de cuantizacion | No disponible; las tablas de direcciones conservan FP32 y el backbone FP64 archivados |
| Idiomas soportados | No disponibles |
| Licencia | clb-with-gemma-terms: Apache 2.0 para las direcciones y el backbone CLB, más Gemma Terms of Use y Prohibited Use Policy para el material cubierto por Google |
| Formato de pesos | safetensors; archivo de tensor por capa, más catálogo, config y vocabulario; shards opcionales en `reproduction/` |

## Arquitectura y entrenamiento

El paquete implementa el método CLB (Counterfactual Lexical Basis) descrito en el artículo arXiv:2612.09835. Para cada capa seleccionada se almacenan dos tablas indexadas por palabras con direcciones en el espacio de activaciones y una estimación lineal ajustada que reconstruye aproximaciones de esas direcciones ("backbone"). El catálogo cubre capas 2, 8, 16 y 24 del transformer de Gemma-2-2B, con referencias contrafactuales `adjacent` (contexto vecino) o `input` para la capa 24, y 16 donantes propios y 16 de contexto por configuración (`16 / 16`).

El entrenamiento se realizó sobre pasajes muestreados y tokenizados de HuggingFaceFW/fineweb-edu (crawl `CC-MAIN-2013-20`). El preset `paper-8x` corresponde a la configuración experimental del artículo, mientras que `low-data-8192` refleja un régimen de bajos datos con 8192 ejemplos de entrenamiento. Los shards de `reproduction/` incluyen las muestras congeladas de entrenamiento para reconstruir los diccionarios. No se han publicado detalles sobre número total de tokens, fases de alineación (RLHF/DPO) ni innovaciones de decodificación.

## Capacidades

- Análisis de interpretabilidad mecanística: descomposición de activaciones de Gemma-2-2B en direcciones léxicas por palabra y capa.
- Intervención sobre activaciones: sustitución de estados internos usando direcciones de la tabla (análogo a feature steering con SAE, pero con palabras como coordenadas).
- Reconstrucción lineal de direcciones mediante el backbone ajustado.
- Selección por capa: carga independiente de capas 2, 8, 16 o 24 con diferentes presets y referencias.
- Reproducibilidad: shards con las muestras congeladas para recomputar los diccionarios.
- No genera texto por sí mismo: no incluye un modelo generativo; debe combinarse con google/gemma-2-2b.

## Casos de uso

- Investigación en interpretabilidad mecanística: cargar la capa 16 (preset `paper-8x`, referencia `adjacent`) y analizar cómo representaciones internas se alinean con palabras concretas para validar la metodología CLB frente a SAE en Gemma-2-2B.
- Edición controlada de activaciones: intervenir en la capa 24 (referencia `input`) para modular comportamiento específico del modelo base Gemma-2-2B en tareas de generación o clasificación, útil en estudios de steering.
- Reproducción de resultados del artículo: ejecutar el código del repositorio github.com/k-Jayus/CLB contra el preset `paper-8x` y verificar las métricas del paper.
- Experimentos de bajos datos: usar `low-data-8192` para comparar coste y fidelidad del ajuste frente al preset completo, útil en laboratorios con presupuesto computacional limitado.
- Auditoría de representaciones multilingües o léxicas: consultar los diccionarios por palabra sobre el vocabulario de Gemma-2-2B para detectar correlaciones semánticas y composición de features.
- Penalización o refuerzo de tokens concretos en pipelines de evaluación: combinar el modelo base con las direcciones de una capa concreta para medir sensibilidad del modelo a palabras específicas en benchmarks de seguridad o sesgo.
- Docencia y divulgación: explicar la descomposición de un LLM usando tablas de direcciones indexadas por palabra como material pedagógico en asignaturas de interpretabilidad, aprovechando que cada capa se descarga de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta métricas estándar (MMLU, HumanEval, GSM8K); el artículo asociado (arXiv:2612.09835) debería consultarse para las comparativas con SAE.

## Requisitos de hardware

- VRAM para el paquete CLB: no disponible; el repositorio pesa 5,9 GB y la carga por capa descarga solo catálogo, config, vocabulario y tensor correspondiente, por lo que la inferencia del CLB en CPU es viable en la mayoría de los portátiles.
- Para combinar con Gemma-2-2B en FP16: aproximadamente 5-6 GB de VRAM para el modelo base; en bf16 igual.
- GPU recomendadas para el modelo base: NVIDIA A100, H100 (estudios a gran escala), RTX 4090, RTX 3090, L4 (producción de bajo coste); en cuantización de 4 bits (GGUF Q4) el modelo base cabe en GPU consumer con 4-6 GB (RTX 3060, RTX 4060).
- Opciones de despliegue del modelo base: llama.cpp, Ollama, vLLM y TGI para Gemma-2-2B; el CLB no dispone de integración en esos motores y se usa mediante la librería Python `counterfactual-lexical-basis`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Kaixiangshu/clb-gemma-2-2b | SAE de Gemma-2-2B (p. ej. Gemma Scope) | MLP/attention probing |
|---|---|---|---|
| Base | google/gemma-2-2b | google/gemma-2-2b | google/gemma-2-2b |
| Método | Bases léxicas contrafactuales + backbone lineal | Autoencoders dispersos entrenados sobre residuos/MLP | Clasificadores lineales por capa |
| Escalabilidad de identificabilidad | Direcciones indexadas por palabra | Features aprendidas sin etiqueta léxica directa | Requiere etiquetas externas |
| Licencia | Apache 2.0 + Gemma Terms | Gemma Terms | Variable según autor |
| Disponibilidad | Repositorio único, 0 descargas, sin benchmarks comparativos | Ampliamente difundido en la comunidad de interpretabilidad | Implementaciones ad hoc |

No se dispone de más datos comparativos porque el artículo y la ficha del repositorio no publican métricas cruzadas.

## Limitaciones y advertencias

- El autor no ha publicado idiomas soportados, benchmarks ni métricas de fidelidad en la información disponible; cualquier evaluación de calidad exige reproducir el paper.
- No es un modelo generativo: su uso sin google/gemma-2-2b carece de sentido; por tanto, hereda todos los sesgos y riesgos de alucinación del modelo base.
- Los diccionarios CLB se construyen sobre FineWeb-Edu (crawl `CC-MAIN-2013-20`): la cobertura léxica está sesgada hacia inglés educativo de esa ventana temporal y dominio, con menor cobertura para lenguas fuera del inglés y dominios técnicos/coloquiales.
- El repositorio declara 0 descargas y 0 likes; no existe validación externa independiente en el momento de la ficha.
- La licencia combina Apache 2.0 (CLB) y Gemma Terms / Prohibited Use Policy: para cualquier uso comercial hay que respetar ambas, y el material de Gemma (modelo base y derivados) está sujeto a restricciones de Google.
- El material de `reproduction/` (>1 GB aprox.) contiene pasajes de FineWeb-Edu bajo ODC-By 1.0 con atribución requerida a Common Crawl y FineWeb-Edu; las páginas originales pueden tener términos adicionales.
- Las tablas conservan FP32 y el backbone FP64; cuantificarlas de forma adicional introduce cambios no garantizados respecto de los resultados del paper.
- La nomenclatura de capas es uno-based y posterior al bloque anterior a la normalización final: confundirla con indices cero-based del código de Hugging Face puede sesgar los experimentos.
- El repositorio está orientado a investigación y no dispone de SLA, mantenimiento garantizado ni soporte en plataformas de despliegue estándar (vLLM, TGI, Ollama).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaixiangshu/clb-gemma-2-2b
- Modelo base Gemma-2-2B (revisión pinneada): https://huggingface.co/google/gemma-2-2b/tree/c5ebcd40d208330abc697524c919956e692655cf
- Modelo base, referencia principal: https://huggingface.co/google/gemma-2-2b
- Artículo: https://huggingface.co/papers/2612.09835 (arXiv:2612.09835)
- Código: https://github.com/k-Jayus/CLB
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Data card de FineWeb-Edu (revisión pinneada): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.html
- Licencia ODC-By 1.0 (FineWeb-Edu): https://opendatacommons.org/licenses/by/1-0/
- Términos de Common Crawl: https://commoncrawl.org/terms-of-use
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

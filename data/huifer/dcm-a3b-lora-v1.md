# huifer/DCM-A3B-LoRA-v1

## Resumen

DCM-A3B-LoRA-v1 es un adaptador LoRA de dominio desarrollado por 醒鹿 / Deerway dentro de su pipeline ContentForge, orientado a flujos de trabajo de SEO (Search Engine Optimization) y GEO (Generative Engine Optimization) con enfoque en evidencia verificable. No es un modelo independiente, sino un adaptador que se ejecuta sobre el modelo base congelado Qwen4-35B-A3B en formato MLX 4-bit, y se distribuye como adaptador MLX-LM con una conversión compatible con PEFT para otras herramientas.

El adaptador resuelve un problema concreto: estructurar y revisar afirmaciones técnicas de SEO/GEO apoyándose en fuentes suministradas (extractos, URLs, instantáneas de SERP), separando hechos documentados de recomendaciones, hipótesis y desconocidos. Su principio operativo es "evidencia antes que afirmación", con instrucciones explícitas para no inventar volúmenes de búsqueda, rankings, tráfico, citas ni métricas.

Es relevante ahora como primer lanzamiento público del pipeline LoRA de ContentForge y porque demuestra un caso de especialización por adaptador sobre un modelo MoE de 35B con 3B activos en el ecosistema MLX de Apple Silicon, con soporte bilingual inglés/chino. El repositorio es de tamaño 0.0 GB (solo metadatos de adaptador), por lo que el modelo base debe descargarse por separado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Qwen4-35B-A3B (MoE, inferido por el nombre y la nomenclatura MLX); detalles internos no disponibles |
| Parametros totales | 35B en el modelo base (adaptador LoRA: no disponible) |
| Parametros activos | A3B sugiere 3B activos en el base; confirmación no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4-bit (MLX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | deerway-research-preview-1.0 (licencia "other" personalizada) |
| Formato de pesos | Safetensors (adaptador MLX-LM con conversión nominada PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen4-35B-A3B MLX 4-bit en su revisión `a273992c21ffb7ce7fdfd67c360a6497d5bb364f`, modelo base congelado. Al tratarse de una LoRA, los pesos del base no se modifican y el adaptador aporta la especialización en SEO/GEO. La librería declarada es MLX, orientada a ejecución en Apple Silicon. No se han publicado en la model card datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas del adaptador.

El comportamiento inducido por el adaptador se centra en contratos de salida estructurados, veredictos de verificación de afirmaciones (Supported, Partially supported, Mismatch, Unsupported, Unverifiable, Scope or date conflict), selección de fuentes de cita y análisis de intención de búsqueda a partir de instantáneas de SERP. La salida por defecto es primero en inglés y después en chino.

## Capacidades

- Generación de texto estructurado para análisis técnico de SEO/GEO.
- Auditoría de afirmaciones contra fuentes suministradas con veredicto y pasaje de soporte o conflicto.
- Selección y comparación de fuentes de cita según directness, authority, recency, evidence fit y verification status.
- Interpretación de instantáneas de SERP: intención dominante y secundaria, formatos recurrentes, huecos de evidencia y briefs de contenido.
- Explicación de conceptos técnicos de SEO: URLs canónicas, hreflang, directivas robots, sitemaps XML, datos estructurados, políticas de crawlers de IA y señales de entidad.
- Capacidad bilingüe inglés/chino con término técnico en inglés entre paréntesis cuando mejora la precisión.
- No se documentan en la model card capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de thinking. No disponibles.

## Casos de uso

- Auditoría previa a publicación de contenido: se suministra la afirmación, el extracto de la fuente y la fecha, y el adaptador devuelve veredicto, pasaje de evidencia, problemas de alcance o fecha y una reescritura segura de publicación. Adecuado porque su contrato de salida está diseñado explícitamente para evitar afirmaciones no respaldadas.
- Selección de fuentes para citas: en un artículo con candidatos A–E, el adaptador compara directness, autoridad, actualidad y verificabilidad, y marca explícitamente las fuentes inaccesibles como no verificadas.
- Análisis de intención de búsqueda a partir de SERP: se pega una instantánea de resultados y el adaptador devuelve intención dominante y secundaria, formatos de página recurrentes, huecos de evidencia y un brief cauteloso.
- Formación y QA técnico para equipos de SEO: preguntas sobre URLs canónicas, hreflang, sitemaps o directivas robots con salida en cinco secciones (definición, por qué importa, ejemplo de implementación, errores comunes, pasos de verificación).
- Flujos locales en Apple Silicon: despliegue MLX en Mac con el modelo base Qwen4-35B-A3B 4-bit y el adaptador LoRA, útil para equipos que no quieren enviar datos de SERP o contenido a servicios en la nube.
- Material de revisión bilingüe para equipos de marketing en inglés y chino, con salida en inglés primero y chino después.
- Separación de hechos, observaciones, hipótesis y desconocidos en informes analíticos de SEO, útil para investigadores que requieren trazabilidad de evidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí es pequeño (repositorio de 0.0 GB, solo metadatos), pero requiere cargar el modelo base Qwen4-35B-A3B en MLX 4-bit.
- VRAM/unified memory estimada para el base 4-bit: no disponible en la información proporcionada; el nombre del base indica 4-bit y 35B/A3B.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para un modelo MoE 4-bit; GPU NVIDIA (A100, H100, RTX 4090) no confirmadas porque la librería declarada es MLX.
- Opciones de despliegue: MLX-LM como librería de referencia; conversión PEFT incluida para herramientas compatibles. vLLM, llama.cpp, Ollama y TGI no confirmados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con alternativas equivalentes en la información proporcionada. Se indica "no disponible" para modelos comparables de adaptadores SEO/GEO sobre bases MoE.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DCM-A3B-LoRA-v1 | Adaptador LoRA sobre base 35B/A3B | No disponible | deerway-research-preview-1.0 | Hugging Face (huifer/DCM-A3B-LoRA-v1) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia beerway-research-preview-1.0 (licencia "other"): debe revisarse el archivo LICENSE antes de cualquier uso comercial; es una licencia de preview de investigación.
- El adaptador no es un modelo autónomo: requiere el modelo base Qwen4-35B-A3B MLX 4-bit en la revisión indicada, y la ausencia de pesos en el repo (0.0 GB) obliga a descargar el base aparte.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación mitigado por diseño (principio de evidencia antes que afirmación), pero la model card advierte explícitamente contra inventar volúmenes de búsqueda, rankings, tráfico, citas o métricas, lo que implica que el modelo puede hacerlo si no se le proporciona evidencia.
- Dependencia de evidencia suministrada: si el prompt no incluye extractos, fechas o condiciones de medición, la calidad del análisis cae y debe marcarse como no verificable.
- Licencia de preview de investigación y versión v1: sin garantías de estabilidad en producción; recomendación de revisión humana de las salidas.
- Sin datos de benchmarks ni de latencia: no se puede estimar rendimiento empírico antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/huifer/DCM-A3B-LoRA-v1
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Versión en chino del README: README.zh-CN.md (enlazada desde la model card, sin URL absoluta en la información)
- Repositorio ContentForge: https://github.com/ (enlace genérico en la model card, sin ruta específica)

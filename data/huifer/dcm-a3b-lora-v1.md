# huifer/DCM-A3B-LoRA-v1

## Resumen

DCM-A3B-LoRA-v1 es un adaptador LoRA de dominio desarrollado por 醒鹿 / Deerway dentro de su pipeline ContentForge, orientado a flujos de trabajo de SEO (Search Engine Optimization) y GEO (Generative Engine Optimization) que exigen un enfoque basado en evidencia. No es un modelo independiente: funciona sobre el modelo base congelado mlx-community/Qwen4-35B-A3B-4bit-text, una variante cuantizada a 4 bits en formato MLX pensada para ejecutarse en Apple Silicon. El adaptador se distribuye como LoRA para MLX-LM e incluye una conversión con nomenclatura PEFT para herramientas compatibles.

El problema que aborda es el de estructurar y verificar evidencia en tareas de posicionamiento: interpretar intención de búsqueda, auditar afirmaciones contra fuentes suministradas, comparar candidatos a cita y redactar briefs técnicos revisables. Su principio operativo, "evidence before assertion", obliga a separar observaciones medidas de recomendaciones y suposiciones, y a señalar qué falta por verificar. Resulta relevante para equipos bilingües inglés-chino que necesitan un flujo local de SEO/GEO sobre hardware Apple, aunque su licencia de investigación y su estado de primera publicación pública limitan su uso en producción.

Se trata de la primera release pública del pipeline pure LoRA de ContentForge. Los parámetros exactos del adaptador no están disponibles en la información proporcionada, y el tamaño del repositorio aparece como 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Qwen4-35B-A3B, cuantizado a 4 bits) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen4-35B-A3B tiene 35B en total) |
| Parámetros activos | No disponible (el modelo base indica A3B, aproximadamente 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Modelo base en 4 bits (MLX); el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh |
| Licencia | deerway-research-preview-1.0 (archivo LICENSE en el repo) |
| Formato de pesos | safetensors (LoRA MLX-LM con conversión de nomenclatura PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre mlx-community/Qwen4-35B-A3B-4bit-text en una revisión concreta del modelo base (a273992c21ffb7ce7fdfd67c360a6497d5bb364f), que permanece congelado. El modelo base responde a la nomenclatura Qwen4-35B-A3B, lo que sugiere una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, cuantizada a 4 bits para ejecución local en Apple Silicon mediante la librería MLX. El adaptador en sí es un LoRA (Low-Rank Adaptation) que ajusta el comportamiento del modelo base hacia tareas de SEO y GEO sin modificar los pesos originales.

No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni sobre si se emplearon técnicas de RLHF o DPO. El autor describe el trabajo como parte de un pipeline "pure LoRA" de ContentForge. La innovación técnica destacable no está en la arquitectura del adaptador, sino en el contrato de salida que impone: estructura las respuestas en torno a evidencia suministrada, con veredictos explícitos (Supported, Partially supported, Mismatch, Unsupported, Unverifiable, Scope or date conflict) y separación entre hechos documentados y recomendaciones prácticas.

## Capacidades

- Generación de texto en inglés y chino, con convención de respuesta bilingüe: inglés primero y chino después, manteniendo términos técnicos en inglés entre paréntesis cuando aporta precisión.
- Organización y análisis de evidencia SEO/GEO: explicar URLs canónicas, hreflang, directivas robots, sitemaps XML, datos estructurados, políticas de crawlers de IA, señales de entidad, intención de búsqueda y preparación para citas.
- Verificación de afirmaciones contra fuentes suministradas, con veredicto estructurado, pasaje de apoyo o conflicto, problemas de alcance/fecha/definición y evidencia faltante.
- Selección de fuentes candidatas a cita, evaluando directness, autoridad, recencia, ajuste de evidencia y estado de verificación.
- Interpretación de instantáneas SERP: intención dominante y secundaria, formatos de página recurrentes, brechas de evidencia y preguntas probables del usuario.
- Redacción de briefs de contenido técnicos revisables y reescrituras seguras para publicación.
- Restricción explícita contra la invención de volumen de búsqueda, posiciones de ranking, tráfico, citas, requisitos de política o métricas de empresa.
- No se mencionan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Auditoría de afirmaciones antes de publicación: el adaptador compara una afirmación factual con un extracto de fuente suministrado y devuelve un veredicto (Supported, Mismatch, Unverifiable, etc.) junto con el pasaje de apoyo y una reescritura segura. Es adecuado porque su principio "evidence before assertion" evita reescribir con confianza basándose en la memoria del modelo.
- Control de calidad técnica de SEO: explicar el mecanismo de URLs canónicas o hreflang con definición, ejemplo de implementación HTML, errores comunes y pasos de verificación, separando hechos documentados de recomendaciones prácticas.
- Selección de fuentes para citas en GEO: dado un conjunto de fuentes A–E y una consulta, el adaptador elige el candidato más directo y explica autoridad, recencia, ajuste de evidencia y estado de verificación, sin tratar fuentes inaccesibles como verificadas.
- Interpretación de SERP para planificación de contenido: analizar una instantánea SERP concreta (query, ubicación, dispositivo y fecha) para identificar intención dominante, formatos recurrentes y brechas de evidencia antes de redactar un brief.
- Documentación bilingüe para equipos de marketing: preparar materiales de revisión en inglés y chino con el contrato de salida bilingüe del adaptador, útil para equipos distribuidos.
- Flujo local en Apple Silicon: ejecutar el pipeline SEO/GEO íntegramente en un Mac con MLX, sin depender de APIs externas, lo que permite trabajar con material de cliente sensible.
- Investigación y análisis estructurado: separar hechos, observaciones, hipótesis y desconocidos en informes técnicos, tarea para la que el adaptador está explícitamente diseñado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador se ejecuta sobre el modelo base Qwen4-35B-A3B en cuantización 4 bits MLX, por lo que el requisito real de memoria lo determina el modelo base, no el LoRA.
- VRAM/memoria unificada estimada: no disponible de forma explícita; un modelo MoE de 35B totales en 4 bits requiere del orden de 18–20 GB de pesos, pero esta cifra es una estimación general y no procede de la información proporcionada.
- Hardware objetivo: Apple Silicon (MLX), dado que la librería declarada es mlx y el modelo base es una variante MLX 4-bit.
- No cabe en GPUs consumer NVIDIA con menos de 24 GB salvo cuantizaciones adicionales; la información disponible no confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: MLX-LM (biblioteca declarada); existe una conversión con nomenclatura PEFT para herramientas compatibles, aunque no se detallan las opciones concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCM-A3B-LoRA-v1 | LoRA sobre Qwen4 MoE | Adaptador (base 35B/A3B) | No disponible | deerway-research-preview-1.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-4bit-text (base) | Modelo completo MoE cuantizado | 35B totales / ~3B activos | No disponible | No disponible | mlx-community en Hugging Face |
| Otros LoRA de SEO/GEO | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables específicos de SEO/GEO con adaptadores LoRA sobre Qwen4. La única referencia directa es el propio modelo base, sobre el que este adaptador añade especialización en dominio sin cambiar el tamaño.

## Limitaciones y advertencias

- Licencia deerway-research-preview-1.0: por su nombre y categoría ("research preview"), no debe asumirse uso comercial sin revisar el archivo LICENSE del repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación por la comunidad.
- El adaptador solo cubre inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación mitigado por diseño (el adaptador está entrenado para no inventar métricas), pero no eliminado: las respuestas deben revisarse contra las fuentes suministradas.
- Dependencia estricta del modelo base y de su revisión concreta (a273992c21ffb7ce7fdfd67c360a6497d5bb364f); usar otra revisión o cuantización puede degradar el comportamiento.
- Requiere hardware Apple Silicon con MLX; no hay constancia de soporte en ecosistemas CUDA.
- La información disponible no detalla el dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura.
- El tamaño del repositorio aparece como 0.0 GB, lo que puede indicar que los pesos del adaptador no están materializados o que el cálculo no se ha actualizado; conviene verificar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/huifer/DCM-A3B-LoRA-v1
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- README en chino: README.zh-CN.md (enlazado desde la model card)
- Repositorio ContentForge: enlace genérico https://github.com/ incluido en la model card, sin ruta específica
- Licencia: archivo LICENSE en el repositorio de Hugging Face

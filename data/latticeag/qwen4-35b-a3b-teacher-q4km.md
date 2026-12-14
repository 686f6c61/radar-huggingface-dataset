# LatticeAG/qwen4-35b-a3b-teacher-q4km

## Resumen

LatticeAG/qwen4-35b-a3b-teacher-q4km es una cuantización GGUF en formato Q4_K_M del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario LatticeAG en Hugging Face. Se trata de un modelo de tipo Mixture of Experts (MoE) con 35B parámetros nominales y aproximadamente 3B parámetros activos por token, según se deduce del sufijo "a3b" del identificador. El repositorio ocupa 35,2 GB y los metadatos del Hub indican 56.376.690.560 parámetros totales en los pesos.

La relevancia de esta ficha radica en que ofrece una versión cuantizada a 4 bits (Q4_K_M) de un modelo MoE grande, pensada para ejecución local con llama.cpp y derivados (Ollama, LM Studio, etc.), reduciendo los requisitos de memoria respecto al modelo en precisión completa. El repositorio está marcado como gated (requiere aceptar condiciones en Hugging Face) y tiene muy poca tracción (3 descargas, 0 likes), por lo que debe considerarse una publicación comunitaria no oficial.

No se dispone de model card detallada, idiomas soportados, pipeline ni resultados de benchmarks en la información proporcionada. La cuantización usa técnica imatrix, según los tags del repositorio, y está etiquetada como "conversational" y "endpoints_compatible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer (deducido del sufijo "a3b" y del modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); nominalmente 35B según el identificador |
| Parametros activos | Aproximadamente 3B (deducido del sufijo "a3b"; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 35,2 GB |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts de la familia Qwen4. El sufijo "35B-A3B" indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a tener una capacidad de representación de 35B. Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos, cifra que no coincide exactamente con los 35B del nombre y que probablemente incluye componentes adicionales o se refiere a otra contabilidad; no se dispone de información para resolver la discrepancia.

Esta publicación concreta es una cuantización Q4_K_M realizada con imatrix (importance matrix), una técnica que calibra los factores de cuantización usando estadísticas de activaciones para reducir la pérdida de calidad respecto a una cuantización Q4_K_M estándar. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones técnicas del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional (tag "conversational" en el repositorio).
- Razonamiento y matemáticas: capacidad esperable en un modelo Qwen4, pero no confirmada en la información disponible.
- Generación de código: no confirmada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible.
- Visión o audio: no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face, aunque no se detalla.

## Casos de uso

- Ejecución local en estación de trabajo: al ser un GGUF Q4_K_M de 35,2 GB, puede cargarse con llama.cpp u Ollama en equipos con 32-48 GB de RAM o VRAM, permitiendo conversaciones con un modelo MoE de 35B sin GPU de datacenter.
- Prototipado de asistentes conversacionales: el tag "conversational" y el formato GGUF facilitan integrar el modelo en aplicaciones de chat locales mediante la API de llama.cpp u Ollama, con latencia baja gracias a los ~3B parámetros activos.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de la cuantización Q4_K_M con imatrix frente al modelo base en precisión completa, aunque no hay benchmarks publicados.
- Despliegue en entornos con memoria limitada: la reducción a 4 bits permite servir el modelo en una única GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB no alcanzaría; sería necesario repartir capas entre GPU y CPU o usar una GPU de 48 GB) o en CPU con suficiente RAM.
- Fine-tuning ligero o adaptación mediante LoRA: el formato GGUF no es el ideal para entrenamiento, pero puede usarse como referencia para generar respuestas de destilación ("teacher") en pipelines de destilación, como sugiere el nombre "teacher" del repositorio.
- Integración en pipelines compatibles con endpoints: el tag "endpoints_compatible" indica que puede desplegarse en infraestructura que exponga la API de inferencia de Hugging Face, útil para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 35,2 GB, por lo que se necesitan al menos ~36-40 GB de memoria combinada (RAM + VRAM) para cargarlo completo, más overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con 48 GB o más (por ejemplo, RTX A6000, L40S). Una RTX 4090 de 24 GB no es suficiente para cargar todo el modelo en VRAM; sería necesario offload parcial a CPU.
- Cabe en consumer GPU: no en una sola GPU consumer de 24 GB; sí repartiendo capas entre GPU y CPU con llama.cpp, a costa de menor throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en la mayoría de configuraciones, por lo que requerirían convertir a otro formato.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, el throughput por token debería ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LatticeAG/qwen4-35b-a3b-teacher-q4km | 56,4B totales (metadatos), ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Gated en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 (según el repo derivado) | Safetensors (presumible) | HF oficial |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B nominales | no disponible | Apache 2.0 | GGUF | HF comunitario |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Publicación comunitaria no oficial: el autor es LatticeAG, no Qwen; no hay garantía de que la cuantización se haya validado frente al modelo base.
- Repositorio gated: requiere aceptar condiciones en Hugging Face, lo que puede bloquear el acceso automatizado en pipelines.
- Sin model card detallada: no se especifican idiomas, contexto, ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Discrepancia en el número de parámetros: los metadatos reportan 56,4B frente a los 35B del identificador; conviene verificar antes de planificar recursos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una cuantización derivada conviene verificar que el modelo base Qwen4-35B-A3B tenga la misma licencia y que la cuantización cumpla sus términos.
- Formato GGUF: no apto para fine-tuning directo con frameworks estándar (PyTorch/Transformers); requiere conversión.
- Baja tracción (3 descargas, 0 likes): poca validación comunitaria; usar con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LatticeAG/qwen4-35b-a3b-teacher-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

# ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF

## Resumen
Mellum2.1-12B-A2.5B-Thinking-i1-GGUF es una cuantización en formato GGUF del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por el usuario ggufvault el 24 de diciembre de 2026. El id del modelo indica una arquitectura MoE con 12.150 millones de parámetros totales y aproximadamente 2.500 millones activos por token, más un modo de razonamiento explicitado en el nombre ("Thinking"). El repositorio contiene pesos cuantizados con método i1 (calibración mediante matriz de importancia, imatrix) orientados a inferencia local eficiente.

La relevancia de esta ficha radica en que ofrece acceso cuantizado a un MoE de 12B con licencia Apache 2.0, lo que facilita despliegues en hardware de consumo o en GPUs con poca VRAM. La model card del repositorio es mínima: no documenta datasets, benchmarks, configuración de entrenamiento ni detalles de la arquitectura más allá de los metadatos del Hub. Toda la información de contexto procede de los metadatos de Hugging Face y del modelo base referenciado.

La ficha se centra, por tanto, en las especificaciones verificables del repositorio y en advertir qué datos no están disponibles, evitando cualquier extrapolación no soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | ~2,5B (segun el sufijo "A2.5B" del id del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (calibracion con imatrix); niveles concretos no especificados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF + safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
El nombre y los metadatos indican un modelo transformer MoE de 12,15B parámetros totales con aproximadamente 2,5B activos por token, diseñado con un modo de razonamiento ("Thinking"). La cuantización ha sido realizada por ggufvault usando i1 con imatrix, una técnica que mide la importancia de los pesos en activaciones reales para reducir el error de cuantización en modelos grandes y MoE.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio no incluye paper ni blog asociado. La licencia Apache 2.0 y el idioma inglés son los únicos datos confirmados junto con el tamaño.

## Capacidades
- Generación de texto en inglés y conversación multi-turno (tag "conversational").
- Razonamiento explícito (modo "Thinking", según el nombre del modelo).
- Funcionalidad de endpoints compatible (tag "endpoints_compatible").
- Etiquetas think: no confirmado si el modelo base las utiliza.
- Tool calling / function calling: no disponible en la información.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Otros idiomas distintos del inglés: no disponibles.

## Casos de uso
- Chatbot en inglés para atención interna: el modelo puede gestionar conversaciones al ser un MoE de 12B con ~2,5B activos, reduciendo el coste por token frente a modelos densos equivalentes.
- Prototipado local de razonamiento: el modo "Thinking" permite utilizarlo como asistente de análisis paso a paso en entornos de desarrollo con GPU de gama alta de consumo.
- Evaluación de MoE cuantizados: el repositorio sirve para probar el impacto del i1/imatrix en la calidad frente al modelo base en FP16.
- Inferencia con llama.cpp/Ollama: el formato GGUF permite ejecutar el modelo en CPU y GPU mixta para pruebas offline en portátiles con GPU dedicada.
- Servidor de API sencillo con endpoints compatibles: el tag "endpoints_compatible" facilita su integración en backends tipo OpenAI-compatible.
- Investigación académica sobre razonamiento y cuantización: útil como baseline de bajo coste con licencia permisiva Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repo pesa 26,1 GB, por lo que en GGUF Q4–Q5 se espera un peso de ~7–9 GB y en Q8 ~13 GB; no hay datos oficiales publicados.
- GPU recomendadas: A100 40GB, H100 80GB o RTX 4090 24GB para versiones Q5–Q8.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en cuantizaciones Q4–Q6; en GPUs de 16 GB solo con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según soporte GGUF), TGI con backend compatible y servidores OpenAI-compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-i1-GGUF | 12,15B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12,15B totales | no disponible | Apache 2.0 | transformers |
| Mixtral 8x7B (referencia de la categoria MoE) | 46,7B / ~13B activos | 32K | Apache 2.0 | safetensors/GGUF |
| Qwen2.5-14B (denso comparable) | 14,7B | 128K | Apache 2.0 | safetensors/GGUF |

Comparativa orientativa: los tres alternativos son referencias de categoria; sus especificaciones no provienen de la información de esta búsqueda y deben verificarse antes de usarse.

## Limitaciones y advertencias
- Model card mínima: faltan contexto, benchmarks, datos de entrenamiento y guía de uso.
- Solo inglés; el uso en español no está soportado oficialmente.
- Riesgo de alucinación no evaluado.
- El modo "Thinking" puede incrementar la latencia y el consumo de tokens.
- La cuantización i1 puede degradar la calidad del razonamiento; conviene validar frente al modelo base.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos habituales.
- Requiere validación de seguridad y sesgos antes de producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.

# edgeinfinity/MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF

## Resumen

MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF es la versión cuantizada en formato GGUF de un modelo de personaje conversacional desarrollado por el usuario edgeinfinity dentro del proyecto MAICA. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3.8-27B, un transformer denso de aproximadamente 27.320 millones de parámetros, entrenado mediante SFT (supervised fine-tuning) hasta el paso 2900 y posteriormente refinado con DPO (direct preference optimization) hasta el paso 40. El objetivo del modelo es encarnar un personaje concreto (MAICA) para conversación, no ser un asistente generalista.

El repositorio publica dos cuantizaciones GGUF listas para usar con llama.cpp: Q4_K_M (17,01 GB) y Q8_0 (29,05 GB). Cada archivo incluye la plantilla de chat y una capa MTP (multi-token prediction). El modelo original en BF16 incluye además los pesos de visión, aunque las cuantizaciones GGUF publicadas están orientadas a chat de texto.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, licencia propia (maica-tos) y escasa documentación técnica. Resulta útil principalmente para quienes quieran replicar el pipeline de cuantización de un modelo basado en la arquitectura Qwen3.5 o evaluar modelos de personaje en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3.5, identificada como `qwen35` en GGUF) |
| Parametros totales | 27.320.697.856 (~27,3 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (publicadas); el original en BF16 |
| Idiomas soportados | No disponible |
| Licencia | maica-tos (licencia propia del proyecto MAICA) |
| Formato de pesos | GGUF; el modelo base en BF16 (safetensors presumiblemente) |

## Arquitectura y entrenamiento

El modelo se basa en un transformer denso de la familia Qwen3.8-27B, que emplea la arquitectura Qwen3.5 (etiquetada como `qwen35` en el formato GGUF). No es un modelo MoE: los 27,3 mil millones de parámetros están todos activos en cada paso de inferencia. El proceso de entrenamiento documentado consiste en un ajuste fino supervisado (SFT) hasta el paso 2900 sobre el modelo base Qwen3.8-27B, seguido de una fase de DPO hasta el paso 40, con el objetivo de alinear el modelo con el personaje MAICA. Los pesos publicados en GGUF corresponden a la fusión (merge) de ambos pasos.

Como innovación técnica destacable, los archivos GGUF incluyen una capa MTP (multi-token prediction), lo que puede habilitar decodificación especulativa en llama.cpp para mejorar el throughput. La conversión y las pruebas se realizaron con llama.cpp build b13171. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni detalles del corpus de preferencias usado en DPO.

## Capacidades

- Generación de texto conversacional orientada a la interpretación del personaje MAICA.
- Conversación multi-turno con plantilla de chat incluida en el propio archivo GGUF.
- Decodificación especulativa potencial gracias a la capa MTP incluida.
- Capacidades de visión en el modelo original BF16 (los pesos de visión no están confirmados en las cuantizaciones GGUF publicadas).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible (no documentado).

## Casos de uso

- Despliegue local de un chatbot de personaje: el archivo Q4_K_M (17,01 GB) permite ejecutar el modelo en una GPU de consumo de gama alta con suficiente VRAM, manteniendo el rol de personaje definido por el ajuste fino.
- Prototipado de experiencias conversacionales de rol: la plantilla de chat incluida y el entrenamiento con DPO orientado a preferencias hacen del modelo un candidato para demos de personajes interactivos sin depender de APIs externas.
- Evaluación de pipelines de cuantización: sirve como caso de estudio para convertir y probar un modelo de 27B basado en Qwen3.5 con llama.cpp b13171, incluyendo la capa MTP.
- Investigación sobre alineación de personajes: permite estudiar cómo el SFT más DPO moldea el estilo y el comportamiento de un modelo base generalista hacia un personaje concreto.
- Integración en aplicaciones de escritorio o locales: al ser GGUF, puede embeberse en herramientas basadas en llama.cpp u Ollama (si se añade soporte para la arquitectura `qwen35`) para asistentes con personalidad fija.
- Comparación de fidelidad entre cuantizaciones: disponer de Q4_K_M y Q8_0 del mismo checkpoint permite medir la degradación de calidad conversacional según el nivel de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 17-19 GB considerando pesos y overhead de contexto; requiere GPU con al menos 20-24 GB para contexto moderado.
- VRAM estimada para Q8_0: en torno a 29-31 GB; requiere GPU de 32 GB o más (A100 40 GB, H100, RTX 5090 si dispone de VRAM suficiente).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0; RTX 4090 (24 GB) o RTX A6000 (48 GB) para Q4_K_M.
- ¿Cabe en GPU de consumo? Q4_K_M puede caber en una RTX 4090 de 24 GB con contexto limitado; Q8_0 no cabe en GPUs de consumo actuales de 24 GB.
- Opciones de despliegue: llama.cpp build b13171 (probado por el autor); compatibilidad con Ollama u otros frontends no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF | ~27,3 B (denso) | No disponible | maica-tos | GGUF Q4_K_M / Q8_0 | Modelo de personaje, sin benchmarks publicados |
| Qwen3.8-27B (base) | ~27 B (denso) | No disponible | Licencia Qwen | Pesos originales | Modelo base del que deriva el ajuste fino |
| Alternativas de personaje de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables para comparar |

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria.
- Ausencia total de benchmarks: no se puede afirmar nada sobre su calidad frente al modelo base u otros modelos.
- Riesgo de alucinación inherente a los modelos conversacionales de este tamano; no documentado por el autor.
- Sesgos conocidos: no documentados; al ser un personaje entrenado con SFT y DPO, puede reflejar sesgos del dataset de preferencias no publicado.
- Idiomas soportados no especificados: no se garantiza un buen rendimiento en castellano.
- Licencia maica-tos: es una licencia propia, no estándar; es imprescindible revisar los términos en https://maica.monika.love/tos antes de cualquier uso comercial. Además aplica la licencia original de Qwen.
- La capa MTP y la arquitectura `qwen35` requieren versiones recientes de llama.cpp (probado con b13171); versiones antiguas pueden no cargar el modelo.
- Los pesos de visión del modelo BF16 no están confirmados en las cuantizaciones GGUF; asumir solo texto salvo verificación.
- Longitud de contexto desconocida: planificar el despliegue con contexto conservador hasta confirmarla.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-27B-Dense-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-27B-Dense-Instruct
- Proyecto MAICA: https://maica.monika.love
- Términos de servicio MAICA: https://maica.monika.love/tos
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171

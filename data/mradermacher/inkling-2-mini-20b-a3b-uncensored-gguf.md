# mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-GGUF

## Resumen

Inkling-2-Mini-20B-A3B-Uncensored-GGUF es una distribucion en formato GGUF del modelo Inkling-2-Mini-20B-A3B-Uncensored, publicado por el usuario mradermacher a partir de los pesos originales de Nitral-AI. Se trata de una variante "uncensored" (sin los filtros de rechazo habituales) de un modelo de lenguaje conversacional con arquitectura de mezcla de expertos (MoE), con aproximadamente 19.950 millones de parametros totales y, segun el sufijo "A3B" del nombre, unos 3.000 millones de parametros activos por token.

El interes de esta publicacion es practico: mradermacher ofrece una bateria de cuantizaciones estaticas (desde Q2_K hasta F16, incluyendo IQ4_XS y Q4_K_M) que permiten ejecutar un modelo de ~20B parametros MoE en hardware de consumo, algo inviable con los pesos originales en precision completa. El repositorio ocupa 13,3 GB y fue creado el 9 de diciembre de 2026.

La informacion disponible es limitada: no se especifican licencia, idiomas soportados, pipeline ni resultados de benchmarks, por lo que muchos campos de esta ficha se marcan como "no disponible". El modelo esta etiquetado como conversacional y compatible con endpoints, lo que sugiere uso en despliegues de chat via APIs tipo llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida del sufijo A3B y del nombre; detalles no disponibles |
| Parametros totales | 19.953.319.680 (~20B) |
| Parametros activos | ~3B (inferido del sufijo "A3B"; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con convert_type hf) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini-20B-A3B-Uncensored de Nitral-AI. El nombre indica una arquitectura de mezcla de expertos con aproximadamente 20.000 millones de parametros totales y unos 3.000 millones activos por token, un patron habitual en modelos MoE eficientes en inferencia (similar en espiritu a disenos como Qwen MoE o Mixtral, aunque no se confirma la familia). Los metadatos de cuantizacion indican que la conversion se realizo desde pesos en formato Hugging Face (convert_type: hf) con quantize_version 2 y cuantizacion de tensores de salida activada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO o similar) ni innovaciones tecnicas especificas del modelo original. El calificativo "Uncensored" sugiere que el autor original aplico un proceso de fine-tuning o ablacion para reducir los comportamientos de rechazo, pero los detalles de ese procedimiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta "conversational" en el repositorio).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de ~20B MoE, aunque no confirmadas con benchmarks.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante infraestructura de inferencia estandar (llama.cpp, servidores compatibles con GGUF).
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, orientado a usos sin filtros de contenido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue de chat local en hardware de consumo: gracias a las cuantizaciones Q4_K_M e IQ4_XS, el modelo puede ejecutarse en GPU con 12-16 GB de VRAM o en CPU con llama.cpp, permitiendo un asistente conversacional privado sin conexion.
- Prototipado de aplicaciones conversacionales: al ser compatible con endpoints, se puede integrar en un backend tipo llama.cpp server y consumir via API OpenAI-compatible para pruebas de producto.
- Investigacion sobre alineacion y filtros de contenido: la variante "uncensored" permite estudiar el comportamiento del modelo ante peticiones que los modelos alineados rechazan, util en estudios de seguridad y evaluacion de sesgos.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa que requiera tono libre, aprovechando la ausencia de filtros de rechazo.
- Fine-tuning posterior sobre dominio especifico: los pesos GGUF no son ideales para entrenamiento, pero el modelo original de Nitral-AI puede servir de base para adaptaciones con LoRA en formato HF.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir la degradacion de calidad entre Q2_K y F16 en tareas concretas.
- Experimentacion con arquitecturas MoE eficientes: con ~3B parametros activos, sirve para estudiar el equilibrio calidad/latencia en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ~20B parametros totales):
  - Q2_K: ~7-8 GB.
  - Q3_K_M: ~9-10 GB.
  - Q4_K_M: ~12-13 GB.
  - Q5_K_M: ~14-15 GB.
  - Q6_K: ~16-17 GB.
  - Q8_0: ~21-22 GB.
  - F16: ~40 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4-Q6 con holgura; RTX 3060/4060 Ti (12-16 GB) para Q4_K_M o IQ4_XS; A100/H100 para F16 o servicio concurrente.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas usando cuantizaciones Q2-Q4; en 8 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con endpoints (llama.cpp server, LM Studio), y potencialmente vLLM si se convierte a otro formato.
- Latencia y throughput: no disponibles; al tener ~3B parametros activos, se espera una velocidad de decodificacion notablemente superior a un modelo denso de 20B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A3B-Uncensored (esta ficha) | ~20B | ~3B (inferido) | no disponible | no disponible | GGUF |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14,3B | ~2,7B | 32k | Apache 2.0 | safetensors, GGUF |

La comparativa con estos modelos es orientativa: no hay benchmarks que permitan situar a Inkling-2-Mini frente a ellos en calidad.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor original (Nitral-AI) antes de usarlo en produccion.
- Modelo "uncensored": puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa si se expone a usuarios finales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no se puede acotar su fiabilidad.
- Idiomas y contexto desconocidos: no se puede garantizar un rendimiento multilingue ni planificar aplicaciones con ventanas largas.
- Procedencia del fine-tuning no documentada: se desconoce que datos se usaron para eliminar los filtros, lo que complica la evaluacion de sesgos.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; usar con cautela y verificar la integridad de los archivos.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-GGUF
- Modelo original: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored

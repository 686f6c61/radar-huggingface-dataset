# ken-jo/QEV-2B-compact

## Resumen

QEV-1.3B (publicado originalmente como QEV-2B-compact) es un modelo de decisión multimodal desarrollado por ken-jo. A diferencia de un LLM generativo convencional, recibe evidencia (texto y hasta cuatro imágenes) junto con un conjunto de opciones candidatas y devuelve, en un único forward pass y sin generar tokens, una probabilidad calibrada por opción, una respuesta tipada y un flag de abstención independiente. Está construido sobre Qwen3.5 y deriva de QEV-2B v3 mediante poda de capas y recorte de vocabulario.

El modelo conserva el codificador visual y el proyector del QEV-2B v3 (encoder Qwen3.5 congelado) y recorta el modelo de lenguaje tras el bloque 16 de 24, además de reducir el vocabulario de entrada de 248.320 a 32.768 filas. El resultado es un checkpoint de 1.314.036.608 parámetros (59% del modelo padre) que mantiene prácticamente el mismo rendimiento en la suite de decisión visual pública, con una diferencia de −0,12 puntos respecto a su predecesor.

Es relevante porque propone un paradigma distinto al de los LLM generativos: la decisión como clasificación calibrada con abstención, lo que permite latencias bajas (mediana de 99 ms en una RTX 4060 Ti) y un consumo de memoria reducido (2,76 GiB en bf16), adecuado para pipelines de decisión automatizada donde la generación de texto no es necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder visual Qwen3.5 congelado + LM podado a bloques 1-16 de 24 + cabeza de lectura de decisión) |
| Parametros totales | 1.314.036.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada; hasta 4 imágenes de 1.638.400 píxeles cada una |
| Tipos de cuantizacion | no disponible (solo se documenta bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato bundled-backbone, `format_version` 3, layout root con `manifest.json` y `head.safetensors`) |

## Arquitectura y entrenamiento

QEV-1.3B es un modelo de decisión, no un generador de texto. Su arquitectura combina un encoder visual Qwen3.5 congelado (sin cambios respecto a QEV-2B v3), un proyector multimodal y un modelo de lenguaje podado: se conservan los bloques 1 a 16 de 24 más la normalización final, eliminando los bloques 17 a 24 tras una sonda de profundidad que determinó que la decisión se completa en el bloque 16. El vocabulario de entrada se recorta a 32.768 filas de las 248.320 originales, manteniendo todos los tokens producidos en entrenamiento y desarrollo, los tokens especiales y de byte, y los merges necesarios, con un tokenizador de byte-fallback reescrito y un `vocab-map.json`.

La cabeza de lectura (readout) del bloque 16 consta de cuatro slots de razonamiento, una vista de decisión y una cabeza de binding condicionada de rango 64, destilada desde la cabeza de profundidad completa sobre las preguntas de entrenamiento y seleccionada únicamente con datos de desarrollo. Las temperaturas y umbrales de abstención se reajustaron sobre el conjunto Calibration DEV de 3.000 filas, con un procedimiento de mitades disjuntas por grupo: la temperatura minimiza la NLL en una mitad y el umbral de abstención en la otra toma la mayor cobertura con un error empírico máximo del 15% y al menos 20 ejemplos aceptados. No se usaron filas de la suite pública ni del holdout. El modelo solo ofrece modo `accurate` (hasta 1.638.400 píxeles por imagen, 8.192 tokens de entrada, máximo 4 imágenes); el modo `fast` no está disponible.

## Capacidades

- Clasificación zero-shot con probabilidades calibradas: devuelve una probabilidad por cada opción candidata en un solo forward pass, sin generar tokens.
- Decisiones tipadas: produce una respuesta tipada junto con un flag de abstención separado.
- Multimodal: acepta texto y hasta cuatro imágenes por petición (hasta 1.638.400 píxeles por imagen en modo `accurate`).
- Abstención calibrada: umbrales por tipo de decisión (choice, score, noul) con cobertura y ECE documentados.
- Sin tool calling ni function calling: no documentado en la model card.
- Sin soporte de agentes ni razonamiento multi-paso generativo: el modelo no genera texto.
- Multilingüe: solo inglés (`en`).
- Sin modo thinking ni etiquetas think: el modelo no genera tokens.

## Casos de uso

- Moderación de contenido visual: clasificar memes o imágenes con texto como aptos o no aptos, aprovechando la calibración por opción y el flag de abstención para derivar casos dudosos a revisión humana.
- Extracción de información de documentos (KIE): dado un formulario o recibo escaneado y un conjunto de campos candidatos, obtener la probabilidad de cada campo; el rendimiento en CORD+FUNSD (92,3) lo respalda.
- Enrutamiento de tickets de soporte: clasificar una consulta de texto más captura de pantalla en una categoría de cola, con abstención cuando la confianza es baja (cobertura del 100% en tipo choice con 89,5% de precisión).
- Verificación de coherencia imagen-texto: comprobar si una imagen y una descripción concuerdan (Winoground, 66,0) para filtrado de datasets o control de calidad de catálogos.
- Automatización de agentes web: decidir la siguiente acción sobre una captura de pantalla de una interfaz (Mind2Web, 81,8) seleccionando entre opciones predefinidas sin generación de texto.
- Puntuación de relevancia en búsqueda multimodal: asignar una puntuación calibrada a pares consulta-imagen para reordenar resultados, con abstención en casos ambiguos.
- Control de calidad en infografías: responder preguntas de opción múltiple sobre gráficos e infografías (InfographicVQA, 80,9) en pipelines de verificación documental.

## Benchmarks y rendimiento

Resultados en la mitad pública de la suite JEV Decision Index vision (12.210 filas, 11 benchmarks), ejecuciones propias del autor con el kit público y el motor `qev_decision_index:QEVEngine` fijado a un commit. La mitad privada del board la ejecutan los mantenedores, por lo que la puntuación completa del board no se conoce aún.

| Modelo | Parámetros | Índice vision público | Intervalo bootstrap 95% |
|---|---:|---:|---|
| QEV-1.3B | 1,31B | 62,15 | 60,7 a 63,5 |
| QEV-2B v3 (mismo kit y motor, ejecución propia) | 2,21B | 62,27 | no disponible |

Diferencia respecto al padre: −0,12 puntos (bootstrap emparejado por ítem, intervalo 95% de −0,90 a +0,70).

| Benchmark | QEV-1.3B | QEV-2B |
|---|---:|---:|
| CV-Bench (peso 1) | 71,1 | 71,8 |
| BLINK (peso 1) | 48,1 | 48,0 |
| RealWorldQA (peso 1) | 56,2 | 55,3 |
| CharXiv (peso 1) | 65,2 | 65,7 |
| InfographicVQA (peso 1) | 80,9 | 81,4 |
| Mind2Web (peso 1) | 81,8 | 83,6 |
| Winoground (peso 1) | 66,0 | 65,5 |
| KIE, CORD+FUNSD (peso 1) | 92,3 | 92,6 |
| Moderation, Hateful Memes (peso 1) | 31,4 | 31,6 |
| R-Bench-M (peso 0,5) | 19,5 | 15,4 |
| MMMU-Pro vision (peso 0,25) | 13,2 | 16,0 |

Calibración y abstención (conjunto Calibration DEV de 3.000 filas):

| Tipo | Temperatura | Abstención por debajo de | Precisión (mitad de política) | ECE | Cobertura |
|---|---:|---:|---:|---:|---:|
| choice | 1,029 | 0,301 | 89,5% | 0,019 | 100% |
| score | 0,579 | 0,454 | 88,6% | 0,077 | 100% |
| noul | 1,223 | 0,674 | 71,3% | 0,070 | 61,3% |

## Requisitos de hardware

- VRAM estimada: 2,76 GiB de pico en GPU con bf16, batch 1 (medido en RTX 4060 Ti 8 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 4060 Ti, RTX 4070, RTX 4090); también A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: sí, desde 8 GB de VRAM en bf16.
- Opciones de despliegue: `QEVEngine` del paquete `qev` (instalación desde GitHub en el commit `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c`) o `qev_runtime.option_model.OptionModel.load(path, device="cuda")` sobre un snapshot descargado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p95 en el peor caso de 630,4 ms y mediana p50 de 99,0 ms en RTX 4060 Ti 8 GB, bf16, batch 1, 47 perfiles de petición de hasta 16 opciones a resolución completa (1,6 MP por imagen), 3 ejecuciones de calentamiento y 30 cronometradas por perfil. El modelo padre QEV-2B v3 en modo accurate registra 736,4 ms p95 y 122,9 ms p50 con 4,44 GiB de pico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice vision público | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| QEV-1.3B | 1,31B | 8.192 tokens, 4 imágenes | 62,15 | apache-2.0 | Hugging Face (ken-jo/QEV-1.3B) |
| QEV-2B v3 | 2,21B | no disponible | 62,27 | no disponible en la información | Hugging Face (ken-jo/QEV-2B) |
| QEV-0.8B | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (ken-jo/QEV-0.8B) |

No se dispone de datos de benchmarks de modelos comparables de otras familias en la información proporcionada; la comparación se limita a la propia familia QEV.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas según la model card.
- No genera texto: no es adecuado para tareas generativas, resumen, traducción ni diálogo abierto.
- Riesgo de alucinación: al devolver probabilidades calibradas sobre opciones, la salida refleja la confianza del modelo, pero la calibración se refitó sobre datos de desarrollo propios y no se garantiza en datos externos sin reajuste.
- El objetivo de error del 15% es una tasa observada en datos de desarrollo, no una garantía, y no se traslada a otros datos sin reajustar umbrales.
- Cuando el modelo se abstiene, sigue devolviendo una respuesta; el consumidor debe comprobar el flag de abstención.
- El vocabulario recortado a 32.768 filas implica que texto fuera de esos dominios puede ocupar más tokens; las peticiones que exceden el presupuesto se rechazan, nunca se truncan.
- Solo modo `accurate`: no hay modo `fast`, lo que limita el ajuste de latencia.
- La puntuación completa del board privado no se conoce; los resultados publicados son ejecuciones propias del autor.
- Cambios de layout: revisiones hasta `e5cb6917b8421ca9b44a5a9f721d6229148217c1` mantienen el backbone en `backbone/`; versiones de qev anteriores a `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c` solo leen ese layout y requieren pasar `revision` explícita.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y el estado de la licencia del modelo base Qwen3.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ken-jo/QEV-1.3B
- Modelo base: https://huggingface.co/ken-jo/QEV-2B
- Repositorio de código: https://github.com/ken-jo/qev
- Dataset de resultados: https://huggingface.co/datasets/ken-jo/decision-index-results

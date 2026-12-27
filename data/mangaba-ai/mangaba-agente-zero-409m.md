# mangaba-ai/Mangaba-Agente-Zero-409M

## Resumen
Mangaba-Agente-Zero-409M es un modelo de generación de texto de 409 millones de parámetros especializado en llamada a herramientas (function calling) en portugués e inglés, desarrollado por Mangaba AI. Destaca por haberse entrenado desde cero —sin partir de un modelo base de terceros— y por haber crecido desde su versión previa de 125M mediante una técnica de clonación de anchura («hypercloning») que preserva la función del modelo antes de continuar el entrenamiento. Usa una arquitectura de decodificador estilo Qwen3 con 30 capas y una ventana de contexto de 2.048 tokens.

El modelo es relevante porque demuestra que un tamaño muy reducido puede alcanzar tasas altas de detección de intención de llamada (97,4%) y de generación de JSON válido (94,9%) sobre 1.855 ejemplos separados, con un coste de infraestructura mínimo (una única NVIDIA L40S de 48 GB). Su tokenizer BPE propio de 32.768 tokens reserva tokens únicos para las etiquetas `tool_call`, `tool_response` y `tools`, lo que favorece la robustez del formato de llamada.

Se publica bajo licencia Apache 2.0 y con pesos en safetensors, disponible para inferencia con `transformers` y compatible con text-generation-inference y endpoints.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Qwen3 (30 capas, dimensión 1.152, 18 cabezas con 6 de clave/valor de 64 cada una, FFN 2.560) |
| Parametros totales | 409.411.968 (37,7 M en el embedding, compartido con la salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se distribuyen en safetensors; el ejemplo de uso emplea bf16) |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de transformer decodificador de tipo Qwen3 con 30 capas, dimensión oculta de 1.152, 18 cabezas de atención (6 de clave/valor de dimensión 64) y una FFN de 2.560 unidades. Los embeddings de entrada están compartidos con la proyección de salida y suman 37,7 M de parámetros. El tokenizer es un BPE a nivel de bytes propio, con 32.768 tokens, que incluye las etiquetas `tool_call`, `tool_response` y `tools` como tokens únicos.

El entrenamiento se realizó desde cero. La versión de 125M se preentrenó con 1,13 mil millones de tokens en 5 h 10 min, y después se agrandó a 409M mediante clonación 2× de la anchura (estilo HyperCloning: duplicación de residuales y embeddings, copia de cabezas por bloques y ruido en las mitades que se cancela, con una diferencia máxima de 9e-5 en los logits antes de entrenar). El 409M recibió 0,29 mil millones de tokens adicionales en 2 h 52 min con la misma mezcla: 45% portugués (GigaVerbo-v2, porción educativa), 25% inglés (FineWeb-Edu), 15% código (CodeParrot) y 15% conversaciones con herramientas. El ajuste supervisado se realizó con 283.597 conversaciones (xLAM/APIGen, Glaive, Hermes y las versiones en portugués de function-calling-pt-pt), con 0,17 mil millones de tokens en unas 2 épocas y pérdida calculada solo sobre los turnos del asistente. Se usó el optimizador Muon en las matrices y AdamW en el resto, con un cronograma WSD y decaimiento 1−√, todo en una única NVIDIA L40S de 48 GB en bf16.

## Capacidades
- Llamada a funciones y herramientas (`tool calling`) con salida entre las etiquetas `tool_call` y `tool_response`, aceptando esquemas en formato OpenAI.
- Generación de JSON válido para argumentos de herramientas (94,9% de validez en la evaluación del autor).
- Decisión de cuándo llamar a una herramienta y cuándo responder en texto (97,4% de acierto en el conjunto de evaluación).
- Razonamiento conversacional de varios turnos, con soporte de mensajes `role: tool` para realimentar resultados.
- Capacidades multilingües limitadas a portugués e inglés, con calidad superior en portugués según la mezcla de entrenamiento.
- Generación de código (15% del preentrenamiento procede de CodeParrot).
- Modo de razonamiento: no disponible (no se menciona un modo think en la información proporcionada).
- Visión y audio: no disponibles.

## Casos de uso
- Asistentes conversacionales con herramientas: el modelo gestiona conversaciones de varios turnos y selecciona entre una función o una respuesta de texto directa, lo que encaja en bots de atención al cliente que necesitan consultar bases de datos o APIs pequeñas.
- Enrutamiento de intenciones en pipelines de agentes: con un 100% de acierto en el conjunto When2Call, sirve como capa de decisión para saber si una consulta debe resolverse con una herramienta o con texto.
- Integración de funciones en portugués: para productos brasileños o portugueses que necesitan un modelo local pequeño con function calling en su idioma, evitando depender de APIs externas.
- Automatización de procesos sencillos en el borde (edge): con 409M de parámetros y 2.048 tokens de contexto, puede ejecutarse en una sola GPU de consumo para tareas como consultar el tiempo, crear recordatorios o registrar eventos.
- Prototipado y pruebas de agentes: su tamaño permite iterar rápidamente en pipelines de tool calling antes de pasar a modelos grandes.
- Generación de código en tareas cortas: por su 15% de datos de código en el preentrenamiento, puede asistir en snippets pequeños y en la construcción de argumentos JSON dentro de pipelines de CI.
- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar técnicas de crecimiento de modelos (HyperCloning) y el optimizador Muon.

## Benchmarks y rendimiento
Evaluación sobre 1.855 ejemplos separados antes del entrenamiento (nunca vistos), primer turno del asistente y generación gulosa. Una llamada solo cuenta como correcta si el nombre y los argumentos coinciden exactamente con la referencia. Los datos proceden del model-index declarado por el autor del modelo y no están verificados.

| Base de test | Ejemplos | JSON válido | Decisión correcta | Nombre correcto | Llamada idéntica |
|---|---:|---:|---:|---:|---:|
| xLAM (inglés) | 325 | 99,7% | 99,7% | 96,9% | 73,5% |
| xLAM traducido (portugués) | 321 | 99,4% | 99,7% | 95,3% | 73,8% |
| Glaive | 175 | 100% | 93,7% | 94,6% | 89,2% |
| ToolACE (inglés) | 201 | 88,2% | 92,5% | 65,7% | 43,0% |
| ToolACE (portugués) | 201 | 87,1% | 91,5% | 62,8% | 39,5% |
| When2Call (saber cuando no llamar), EN y PT | 568 | — | 100% | — | — |
| **General** | **1.855** | **94,9%** | **97,4%** | **84,0%** | **62,0%** |

Frente al 125M en los mismos ejemplos: decisión +0,4 punto, nombre +1,0 y llamada idéntica +1,4; JSON válido −0,2 punto. La pérdida de validación disminuyó en todas las fuentes (portugués 2,854 → 2,806; ajuste agéntico 0,677 → 0,598). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: en bf16, los 409M de parámetros ocupan aproximadamente 0,8 GB; con cuantización a 8 bits rondaría 0,4–0,5 GB y a 4 bits 0,2–0,3 GB (estimación por tamaño, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o más es suficiente; el autor entrenó en una NVIDIA L40S de 48 GB.
- GPU de consumo: cabe con holgura en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, incluso en bf16.
- Opciones de despliegue: `transformers`, text-generation-inference (el modelo declara soporte) y endpoints compatibles; no se menciona soporte directo en llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Función principal |
|---|---:|---:|---|---|
| Mangaba-Agente-Zero-409M | 409 M | 2.048 | Apache 2.0 | Llamada a herramientas en pt/en |
| Mangaba-Agente-Zero-125M (mismo autor) | 125 M | No disponible | Apache 2.0 (según la colección del autor) | Llamada a herramientas en pt/en |
| Qwen3 (modelos base de referencia para la arquitectura) | No disponible para la comparación | No disponible | No disponible | Generación de texto e instrucciones |

No se dispone de datos comparativos verificados frente a modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Modelo pequeño (409M): la precisión en argumentos exactos en ToolACE es baja (39,5%–43,0%), por lo que no es adecuado para llamadas complejas con muchos parámetros.
- Ventana de contexto limitada a 2.048 tokens: el historial largo de conversación o las descripciones largas de herramientas pueden truncarse.
- Cobertura de idiomas restringida a portugués e inglés.
- Riesgo de alucinación en nombres de herramientas y argumentos no presentes en el esquema, especialmente fuera de los conjuntos de entrenamiento.
- Los benchmarks presentados no están verificados y proceden del propio autor.
- La model card llama explícitamente la atención sobre la sección de límites, que aparece incompleta en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, debe mantener el aviso de licencia y las atribuciones correspondientes.
- El modelo se ha entrenado sobre bases públicas; sesgos inherentes a esos datasets (GigaVerbo-v2, FineWeb-Edu, CodeParrot) pueden reflejarse en las respuestas.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-409M
- Artículo del autor: https://www.mangaba.ia.br/artigos/agente-409m-crescido-em-uma-noite
- Artículo de la versión 125M: https://www.mangaba.ia.br/artigos/agente-do-zero-em-uma-noite
- Versión previa: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-125M
- Colección del autor: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471

# macotoKCC/LFM2.5-1.2B-Instruct-MC-FT-GGUF

## Resumen

LFM2.5-1.2B-Instruct-MC-FT-GGUF es una versión ajustada del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario macotoKCC en Hugging Face. El ajuste consiste en un adaptador LoRA de rango 16 (escala 10) aplicado sobre todas las capas lineales de las 16 capas del modelo original y fusionado posteriormente en los pesos, de modo que la arquitectura, el tokenizador y la plantilla de chat permanecen idénticos al modelo base.

El objetivo del ajuste es especializar el modelo en responder preguntas de opción múltiple devolviendo únicamente la letra de la respuesta correcta. Para ello se entrenó durante una época sobre las particiones de entrenamiento de HellaSwag, ARC-Easy y ARC-Challenge (11.056 ejemplos en total), con la función de pérdida calculada exclusivamente sobre el token de la letra de respuesta.

La relevancia de esta ficha es acotada: se trata de un modelo de 1.170.340.608 parámetros (aproximadamente 1,2 mil millones) distribuido en formato GGUF con cuantización Q8_0, pensado para evaluación de opción múltiple y no como modelo conversacional general. El autor advierte explícitamente de que el comportamiento de chat e instrucciones no fue entrenado y puede diferir del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2, según modelo base; detalles de capas no disponibles) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (convertido con convert_hf_to_gguf.py de llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, del que hereda arquitectura, tokenizador y plantilla de chat. Sobre esa base se entrenó un adaptador LoRA de rango 16 y escala 10 aplicado a todas las capas lineales de las 16 capas del modelo, que después se fusionó en los pesos originales. No se introdujo ningún otro cambio estructural.

El entrenamiento utilizó exclusivamente las particiones de entrenamiento de HellaSwag, ARC-Easy y ARC-Challenge: 11.056 elementos durante una época, sin emplear datos de validación ni de test. La función de pérdida se aplica solo sobre la letra de respuesta: cada ejemplo se construye con la plantilla de chat, la pregunta con opciones etiquetadas y el prefijo de asistente "Answer:", siendo el único objetivo el siguiente token (de " A" a " E"). Como resultado, en 300 elementos reservados de la partición de entrenamiento la precisión de letra pasó del 58,7 % al 84,3 %. No se documenta uso de RLHF ni DPO.

## Capacidades

- Respuesta a preguntas de opción múltiple devolviendo una única letra de respuesta (A a E).
- Clasificación de opciones en formato de chat con pregunta y alternativas etiquetadas.
- Evaluación sobre dominios de sentido común (HellaSwag) y razonamiento científico básico (ARC-Easy, ARC-Challenge).
- Generación de texto e instrucciones generales: no entrenada en este ajuste, puede diferir del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación automática de benchmarks de opción múltiple: el modelo devuelve directamente la letra, lo que simplifica el parseo de respuestas en pipelines de evaluación tipo lm-evaluation-harness.
- Clasificación de preguntas de sentido común: útil para etiquetar conjuntos de datos con respuestas de opción múltiple en tareas de HellaSwag.
- Filtrado de razonamiento científico elemental: puede emplearse para preetiquetar preguntas de nivel ARC en procesos de anotación asistida.
- Generación de datos sintéticos de opción múltiple: sirve como componente de un pipeline que necesita seleccionar una alternativa entre varias de forma determinista.
- Pruebas de robustez de modelos pequeños: al ser un ajuste acotado sobre una base de 1,2B, resulta útil para comparar el efecto de un LoRA específico frente al modelo original.
- Despliegue ligero en local: en formato GGUF Q8_0 (1,2 GB) puede ejecutarse con llama.cpp u Ollama en equipos con recursos modestos para tareas de selección de letra.
- Prototipado de sistemas de respuesta cerrada: integrable en formularios o cuestionarios donde la salida esperada es una única opción.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Precisión de letra en 300 elementos reservados de la partición de entrenamiento | 58,7 % | 84,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB con Q8_0 (tamaño del archivo: 1.246.253.440 bytes), más overhead de contexto y de la librería de inferencia.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también funciona en CPU.
- Cabe en GPU consumer: sí, con holgura en modelos de gama media y alta.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| macotoKCC/LFM2.5-1.2B-Instruct-MC-FT-GGUF | 1,17B | no disponible | GGUF Q8_0 | LFM Open License v1.0 | Opción múltiple (letra) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17B | no disponible | safetensors y otros | LFM Open License v1.0 | Chat e instrucciones generales |
| Alternativas de ~1B para opción múltiple | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en devolver una letra de respuesta; su comportamiento conversacional e de seguimiento de instrucciones no fue entrenado y puede degradarse respecto al modelo base.
- Riesgo de alucinación en contextos fuera del formato de opción múltiple: al forzar la salida hacia letras, puede producir respuestas incoherentes en preguntas abiertas.
- Los datos de entrenamiento se limitan a HellaSwag, ARC-Easy y ARC-Challenge, por lo que la generalización a otros dominios de opción múltiple no está validada.
- Sesgos conocidos: no documentados en la información disponible; al heredar del modelo base, podría reproducir sesgos de este.
- Idiomas soportados: no disponibles; el ajuste se realizó sobre datasets en inglés, lo que sugiere un rendimiento limitado en castellano.
- Longitud de contexto: no disponible; no se documenta el comportamiento con entradas largas.
- Restricciones de licencia: LFM Open License v1.0; es necesario revisar el archivo LICENSE para conocer las condiciones de uso comercial.
- Solo se publica un archivo Q8_0; no hay versiones de menor precisión (Q4, Q5) para entornos con menos memoria.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/macotoKCC/LFM2.5-1.2B-Instruct-MC-FT-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia LFM Open License v1.0: incluida en el archivo LICENSE del repositorio
- llama.cpp (conversión GGUF): no disponible en la información proporcionada
- Papers, blogs y demos adicionales: no disponibles

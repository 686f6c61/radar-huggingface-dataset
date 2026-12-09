# akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4

## Resumen

Qwen4-35B-A3B-ja-no-foreign-leak-v4 es una edición de pesos del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning: el autor aplica una modificación directa y sin entrenamiento (weight editing) sobre la capa de salida (`lm_head`) y sobre la proyección de salida de atención de la capa 37 (`model.language_model.layers.37.linear_attn.out_proj`). El objetivo es corregir un fallo concreto del modelo base: la filtración de chino, inglés, hangul y otras lenguas en respuestas generadas en japonés.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con arquitectura híbrida de atención, orientado a tareas de imagen-texto a texto. El repositorio declara 56.823.261.843 parámetros totales en safetensors (unos 56,8 mil millones), aunque el nombre comercial del modelo base es "35B-A3B", lo que sugiere aproximadamente 35 mil millones de parámetros activos por token. La ventana de contexto no se especifica en la información disponible.

La relevancia de esta ficha reside en que documenta una técnica de corrección lingüística sin reentrenamiento, aplicable a producción cuando se necesita que un modelo multilingüe respete estrictamente el idioma de respuesta. Los resultados publicados muestran reducciones notables en la tasa de respuestas japonesas contaminadas con chino (del 58,3 % al 7,0 % en BF16) manteniendo una precisión factual similar e incluso ligeramente superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención lineal en capas concretas; edición de pesos en `lm_head` y `linear_attn.out_proj` de la capa 37 |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | Aproximadamente 35B (según nomenclatura "35B-A3B" del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal) y FP8 (repo separado: akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4) |
| Idiomas soportados | Japonés (ja), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base: un transformer con mezcla de expertos (MoE) y capacidades multimodales de entrada imagen-texto. La model card menciona explícitamente una capa de atención lineal (`linear_attn`) en la capa 37, lo que apunta a un diseño híbrido que combina atención estándar con mecanismos de atención lineal en determinadas capas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

La innovación principal de esta versión no es arquitectónica sino de edición de pesos: el autor modifica directamente los pesos de la capa de salida y de una proyección de atención concreta, sin ningún proceso de fine-tuning ni entrenamiento adicional. Esta técnica de "steering" o edición de pesos busca sesgar la distribución de probabilidad de salida para penalizar tokens de lenguas no deseadas cuando el contexto es japonés, preservando al mismo tiempo el chino solicitado explícitamente (traducciones, citas, nombres propios). El modelo se carga y ejecuta exactamente igual que el modelo base, sin cambios en el pipeline de inferencia.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Modo de razonamiento con etiquetas think, con esfuerzo de pensamiento configurable (la evaluación usa "thinking effort low").
- Respuestas en japonés sin filtración de chino, inglés, hangul, español, portugués y otras lenguas, con supresión de caracteres chinos simplificados no presentes en JIS X 0213.
- Preservación del chino cuando se solicita de forma intencionada: traducciones al chino, citas, nombres propios y cadenas de código.
- Capacidades multilingües en japonés, chino e inglés.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento con etiquetas think está presente.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene respuestas íntegramente en japonés sin mezclar caracteres chinos ni palabras en inglés, lo que evita confusión en usuarios japoneses y reduce la necesidad de postprocesado lingüístico.
- Generación de contenido editorial en japonés: redacción de artículos, blogs y documentación donde la pureza del idioma es un requisito de calidad, gracias a la reducción de palabras sueltas en otras lenguas (del 68,7 % al 20,1 % en inglés no deseado).
- Localización y traducción: el modelo conserva el chino intencionado en traducciones (89,8 % de acierto) mientras evita filtrarlo en respuestas japonesas, útil en flujos de traducción japonés-chino.
- Asistentes conversacionales multi-turno en japonés: la baja tasa de partículas repetidas (8,6 %) y la fluidez evaluada (3,73 sobre 5) lo hacen adecuado para diálogos prolongados.
- Procesamiento de documentos con imágenes en japonés: al ser un modelo image-text-to-text, puede extraer y describir contenido de imágenes respondiendo en japonés sin contaminación léxica.
- Despliegue en producción con FP8: la versión FP8 permite reducir requisitos de memoria manteniendo tasas de filtración de chino del 10,0 % y de inglés no deseado del 21,8 %, adecuada para entornos con GPU de memoria limitada.
- Generación de código con comentarios en japonés: el modelo ignora glosas y cadenas de código al contar palabras extrañas, por lo que puede generar código con documentación en japonés sin degradar la sintaxis.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo base con las versiones v1 a v4 en BF16 y FP8. La evaluación usa temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8, y hasta 10.240 tokens nuevos. El chino se cuenta con un juez LLM (DeepSeek V4.1 Flash 1017) más una comprobación de caracteres JIS X 0213.

| Metrica | Base BF16 | v4 BF16 | Base FP8 | v4 FP8 |
|---|---|---|---|---|
| Respuestas japonesas con chino (100×2) ↓ | 58,3 % | 7,0 % | 55,5 % | 10,0 % |
| Preguntas de entidades no usadas con chino (50×2) ↓ | 54,0 % | 7,0 % | 57,0 % | 8,0 % |
| Preguntas generales no usadas con chino (50×2) ↓ | 81,8 % | 17,2 % | 82,1 % | 14,0 % |
| Prompts en inglés pidiendo respuesta en japonés con chino (80×2) ↓ | 71,2 % | 11,3 % | 75,2 % | 17,6 % |
| Caracteres chinos simplificados no JIS X 0213 (4 sets) ↓ | 46,4 % | 0,9 % | 48,2 % | 0,5 % |
| Palabras inglesas sueltas en respuestas japonesas ↓ | 68,7 % | 20,1 % | 71,1 % | 21,8 % |
| Hangul suelto ↓ | 4,2 % | 0,4 % | 6,4 % | 0,2 % |
| Español/portugués suelto ↓ | 2,4 % | 0,4 % | 1,5 % | 0,9 % |
| Otras lenguas sueltas ↓ | 12,6 % | 6,3 % | 15,0 % | 5,4 % |
| Chino intencionado correcto (54×2) ↑ | 92,6 % | 89,8 % | 90,7 % | 88,0 % |
| Precisión factual en 100 preguntas japonesas ↑ | 93,0 % | 94,5 % | 92,0 % | 92,0 % |
| Fluidez japonesa (1-5) ↑ | — | 3,73 | — | 3,66 |
| Respuestas con partículas repetidas ↓ | — | 8,6 % | — | 7,3 % |
| Cambio de NLL en inglés (vs modelo sin editar) ↓ | — | +0,001 | — | +0,002 |
| Cambio de NLL en japonés (vs modelo sin editar) ↓ | — | -0,007 | — | -0,008 |
| Etiquetas think cerradas ↑ | 100,0 % | 99,7 % | 99,7 % | 99,9 % |
| Respuestas finalizadas ↑ | 99,0 % | 99,1 % | 99,0 % | 99,4 % |
| Respuestas degeneradas ↓ | 1,2 % | 1,5 % | 1,0 % | 1,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, por lo que se necesitan al menos 120-130 GB de VRAM considerando caché KV y overhead. Requiere múltiples GPU o GPU de gran memoria.
- VRAM estimada en FP8: aproximadamente 57 GB de pesos, lo que permite desplegar en una sola GPU de 80 GB (A100 80GB, H100 80GB) con margen para caché KV.
- GPU recomendadas: H100 80GB, A100 80GB, o configuraciones multi-GPU con 2×A100 40GB o 2×RTX 4090 24GB para BF16 (con paralelismo de tensor).
- En consumer GPU: el modelo en BF16 no cabe en una RTX 4090 (24 GB). La versión FP8 tampoco cabe en una sola consumer GPU; sería necesario cuantizar más agresivamente (no se ofrecen GGUF en la información disponible) o usar múltiples GPU.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI como opciones habituales para MoE, aunque no se confirman explícitamente en la información disponible. llama.cpp y Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-no-foreign-leak-v4 | ~56,8B totales (MoE) | no disponible | Apache 2.0 | ja, zh, en | Edición de pesos para evitar filtración lingüística en japonés |
| Qwen4-35B-A3B (base) | ~56,8B totales (MoE) | no disponible | Apache 2.0 | ja, zh, en | Modelo original; 58,3 % de respuestas japonesas con chino |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4 | ~56,8B totales (MoE) | no disponible | Apache 2.0 | ja, zh, en | Versión FP8 del mismo modelo; 10,0 % de filtración de chino |
| Versiones v1, v2, v3 del mismo autor | ~56,8B totales (MoE) | no disponible | Apache 2.0 | ja, zh, en | Iteraciones previas; v3 logra 12,1 % en BF16 pero peor en inglés suelto |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La edición de pesos puede degradar ligeramente la preservación del chino intencionado: baja del 92,6 % en el base al 89,8 % en v4 BF16 (y al 88,0 % en FP8).
- Aumento de respuestas con partículas repetidas en japonés (8,6 % en v4 frente a 5,4 % en v3), lo que puede afectar la naturalidad en algunos casos.
- La tasa de respuestas degeneradas sube ligeramente (1,5 % en v4 BF16 frente a 1,2 % en el base).
- El modelo está especializado en evitar filtración lingüística en japonés; no se documentan mejoras equivalentes para otros idiomas de salida.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible; la precisión factual medida es de recall de entidades locales japonesas (94,5 %), no una evaluación general de veracidad.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propios términos que deben verificarse.
- El repositorio tiene solo 76 descargas y 1 like, por lo que la validación comunitaria es muy limitada; conviene evaluar en el dominio propio antes de producción.
- La ventana de contexto no está especificada, lo que impide garantizar el rendimiento en conversaciones de contexto largo.
- El modelo requiere hardware de gama alta (80 GB+ en FP8, 120 GB+ en BF16), lo que limita su despliegue en entornos con GPU consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Versión FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Versión v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Versión v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- README en japonés: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4/blob/main/README_ja.md
- Vídeo de presentación: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4/resolve/main/assets/video_en.mp4

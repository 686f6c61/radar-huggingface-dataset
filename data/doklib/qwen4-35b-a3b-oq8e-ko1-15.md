# doklib/Qwen4-35B-A3B-oQ8e-ko1.15

## Resumen

Qwen4-35B-A3B-oQ8e-ko1.15 es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario doklib. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y 3.000 millones activos por token, orientado a tareas multimodales de imagen y texto. Esta variante concreta no modifica los pesos del modelo salvo en la capa de salida: aplica un factor de escala de 1,15 al logit de 7.059 tokens relacionados con el hangul, con el objetivo de reducir la contaminación de caracteres chinos, kana, cirílico y otros alfabetos en las respuestas en coreano.

El problema que aborda es específico y bien delimitado: el modelo base, cuando responde en coreano, intercala con frecuencia caracteres hanja (chino), kana japonés o palabras en otros alfabetos. Según las mediciones del autor, el 68% de las respuestas en coreano del modelo original contenían algún carácter extranjero; tras el ajuste, esa cifra baja al 9%. La intervención es quirúrgica: solo se modifican dos tensores (`language_model.lm_head.scales` y `.biases`) de los 889 del checkpoint, multiplicándolos por 1,15 para que los tokens hangul reciban una puntuación un 14,84% mayor.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de ajuste de sesgo de salida (output-layer scaling) que puede replicarse en otros formatos como GGUF mediante el script incluido. Por otro lado, advierte de un compromiso claro: la mejora en coreano degrada el rendimiento en japonés, donde la contaminación de coreano sube del 17% al 71%. Es, por tanto, un modelo especializado que no debe usarse como sustituto general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con soporte multimodal image-text-to-text y MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | 3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e, esquema de cuantización MLX con scales y biases); el script adjunto soporta BF16 safetensors, MLX y GGUF |
| Idiomas soportados | Coreano (declarado); el modelo base es multilingüe, pero esta variante está optimizada y validada solo para coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 13 archivos, 62,1 GB); el script permite generar GGUF escalado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros nominales y 3.000 millones activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. Incluye capacidad multimodal de entrada imagen-texto y una cabeza de predicción multi-token (MTP), que acelera la decodificación especulativa. La cuantización oQ8e de MLX reduce los pesos a 8 bits manteniendo escalas y sesgos por grupo, lo que explica que el checkpoint ocupe 62,1 GB pese a los 56.800 millones de parámetros reales del archivo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la información proporcionada. La innovación técnica de esta variante es el escalado de la capa de salida: se identifican 7.059 tokens (6.807 tokens completos de hangul más 252 tokens de bytes incompletos que solo forman sílabas coreanas) y se multiplican sus `scales` y `biases` de cuantización por 1,15. Al ser un escalado multiplicativo sobre los logits y no un sesgo aditivo, los candidatos coreanos ya probables se refuerzan proporcionalmente más, lo que corrige la competición entre, por ejemplo, `먹` y `吃` en contextos donde debería ganar el primero. El resto del checkpoint es idéntico byte a byte al original `mlx-community/Qwen4-35B-A3B-oQ8e-mtp` (commit 29cb2483).

## Capacidades

- Generación de texto en coreano con reducción drástica de contaminación por caracteres extranjeros (del 68% al 9% de respuestas afectadas en la muestra del autor).
- Razonamiento y respuesta a preguntas en coreano, con una caída de KMMLU de solo 0,5 puntos (62,4% a 61,9%, diferencia no significativa, p ≈ 0,58).
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (pipeline image-text-to-text).
- Soporte de tool calling y ejecución de agentes: validado en tareas de modificación de código Rust con hasta 440.000 tokens de entrada, con resultados idénticos al modelo BF16 en las pruebas ocultas (9/9, 17/17 y fusión de tres vías).
- Generación de código y términos técnicos en inglés sin degradación: 100% de acierto en las 30 pruebas de código, terminología, tablas, traducción al inglés y formato numérico.
- Modo thinking con etiquetas think, con parámetros de muestreo recomendados distintos según esté activado o desactivado.
- Predicción multi-token (MTP) para decodificación especulativa, con velocidad de generación de aproximadamente 188 tok/s en Apple M5 Ultra.
- Escritura intencionada de hanja y otros alfabetos cuando se solicita explícitamente: 94% de acierto frente al 97% del original.

## Casos de uso

- Atención al cliente en coreano: el modelo mantiene conversaciones multi-turno en coreano sin intercalar hanja ni kana, lo que evita respuestas incoherentes para usuarios finales. Es adecuado porque el escalado de la capa de salida actúa en todas las generaciones sin configuración adicional del motor de inferencia.
- Generación de documentación técnica en coreano: informes, manuales y guías donde la mezcla de caracteres chinos rompería la legibilidad. Las pruebas del autor muestran que el 100% de los casos de código, tablas y formato numérico se mantienen intactos.
- Agentes de modificación de código en producción: el modelo soporta tool calling y razonamiento multi-paso con contextos de hasta 440.000 tokens, validado en tareas de refactorización de Rust con resultados equivalentes al modelo BF16. Se integraría en pipelines de CI/CD o en harnesses de agentes que requieran salida en coreano.
- Traducción y localización al coreano: traducción de contenidos donde el modelo base tiende a dejar términos en chino. El escalado reduce la fuga de caracteres extranjeros, aunque el autor advierte de que aún aparece inglés ocasional y de que no debe usarse para traducir al japonés.
- Asistencia educativa en coreano: explicaciones para estudiantes (por ejemplo, el ciclo del agua) sin términos hanja inesperados. El modelo base introducía caracteres como 科学 o 蒸發 en explicaciones sencillas; esta variante los elimina en la mayoría de casos.
- Procesamiento de imágenes con salida en coreano: al heredar la pipeline image-text-to-text, puede describir imágenes o responder preguntas sobre ellas en coreano limpio, útil en aplicaciones de accesibilidad o catalogación.
- Despliegue local en hardware Apple Silicon: al estar en formato MLX y cuantizado a 8 bits, se ejecuta en entornos con oMLX 0.8.5 o superior sobre chips M-series, con velocidades de aproximadamente 188 tok/s en un M5 Ultra.

## Benchmarks y rendimiento

| Benchmark | Modelo original | Este modelo |
|---|---:|---:|
| Respuestas en coreano con caracteres extranjeros (192 respuestas) | 68% (131) | 9% (18) |
| Escritura correcta de hanja y alfabetos solicitados (66 casos) | 97% (64) | 94% (62) |
| Código, términos ingleses, tablas y formato numérico (30 casos) | 100% | 100% |
| KMMLU (900 preguntas estratificadas, thinking off, temperatura 0) | 62,4% (562) | 61,9% (557) |
| Respuestas en japonés con contaminación de coreano (24 casos) | 17% (4) | 71% (17) |
| Respuestas en chino con contaminación de coreano (24 casos) | 0% | 0% |
| Velocidad de generación (pregunta corta, mediana) | ~188 tok/s | igual |

Las mediciones se realizaron en MLX con oMLX 0.8.5 sobre Apple M5 Ultra, con MTP activado y la misma semilla. El autor advierte de que son muestras pequeñas de una sola ejecución, por lo que algunas diferencias pueden estar dentro del margen de error. En KMMLU, 28 preguntas las acertó solo el original y 23 solo esta variante (McNemar p ≈ 0,58). En las tareas de código con agentes, los resultados de las pruebas ocultas fueron idénticos al modelo BF16 en los tres casos.

## Requisitos de hardware

- VRAM estimada: el checkpoint en 8 bits ocupa 62,1 GB, por lo que la inferencia requiere al menos 64 GB de memoria unificada o VRAM. No se dispone de estimaciones para cuantizaciones menores en esta variante.
- GPU recomendadas: el formato es MLX, por lo que está pensado para Apple Silicon (M-series con memoria unificada de 64 GB o más; el autor validó en M5 Ultra). Para GPU NVIDIA sería necesario convertir a otro formato, no disponible en el repo.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o menos. Requiere equipos con 64 GB o más de memoria unificada, como Mac Studio o MacBook Pro de gama alta.
- Opciones de despliegue: oMLX 0.8.5 o superior (motor MLX con soporte para qwen4_moe). Es necesario activar Trust Remote Code porque el tokenizador y la plantilla de chat usan código Python del repositorio (idéntico en hash al del modelo base). El script adjunto permite aplicar el mismo escalado a checkpoints GGUF para su uso en llama.cpp u otros motores compatibles.
- Latencia y throughput: aproximadamente 188 tok/s en Apple M5 Ultra con MTP activado para preguntas cortas, según la medición del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| doklib/Qwen4-35B-A3B-oQ8e-ko1.15 | 56,8B totales, 3B activos | no disponible | Apache 2.0 | safetensors MLX 8 bits | Escalado de salida para coreano; degrada japonés |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original; 68% de contaminación en coreano |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B nominales, 3B activos | no disponible | Apache 2.0 | safetensors MLX 8 bits | Cuantización MLX sin ajuste de salida; base directa de esta variante |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal con especialización en coreano) en la documentación proporcionada.

## Limitaciones y advertencias

- No es adecuado para uso en japonés: la contaminación de coreano en respuestas japonesas sube del 17% al 71%, con ejemplos como «ご迷惑をおかけして誠に» o «ハードが 자동으로行う». El escalado de hangul se aplica siempre, sin posibilidad de desactivarlo por idioma.
- El escalado está siempre activo en todas las conversaciones. Para desactivarlo es necesario usar el modelo original.
- La contaminación por caracteres extranjeros no desaparece por completo: persiste en el 9% de las respuestas en coreano.
- Pueden aparecer palabras coreanas extrañas en contextos donde debería haber un término extranjero; el autor no ha medido la frecuencia de este fenómeno.
- El modo thinking, mayoritariamente en inglés, incrementa la proporción de coreano del 15-20% al 31-32%, lo que puede afectar a la coherencia del razonamiento.
- En una de 900 preguntas de opción múltiple, el modelo ignoró la instrucción de responder solo con la letra y añadió una explicación en coreano.
- Al pedir «escribe solo en hanja», puede añadir hangul, como «평화 → 平和».
- No validado en conversaciones multi-turno con humanos, en entradas con múltiples imágenes ni en tool calling fuera del ámbito de código.
- El script de escalado modifica los archivos in situ: debe aplicarse siempre sobre una copia. No funciona con modelos que comparten pesos entre la capa de salida y los embeddings de entrada (tied) ni con formatos de cuantización no soportados.
- Para lenguas con alfabeto latino (vietnamita, español, etc.) el escalado no es adecuado, porque no puede distinguir esos caracteres del inglés y el factor se aplica siempre.
- Es necesario activar Trust Remote Code en el motor de inferencia, lo que implica ejecutar código Python del repositorio; el autor indica que los archivos son idénticos en hash a los del modelo base oficial.
- En la configuración de muestreo, top_k = 0 (sin límite) puede producir respuestas corruptas; se recomienda top_k = 20.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doklib/Qwen4-35B-A3B-oQ8e-ko1.15
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización MLX de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Script de escalado: https://huggingface.co/doklib/Qwen4-35B-A3B-oQ8e-ko1.15/blob/main/ko_scale/script_scale.py
- Lista de tokens objetivo: https://huggingface.co/doklib/Qwen4-35B-A3B-oQ8e-ko1.15/blob/main/ko_scale.json

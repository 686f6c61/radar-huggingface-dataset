# Convergent-ch/Quasar-Spark3.8

## Resumen

Quasar-Spark3.8 es un modelo de lenguaje conversacional en inglés de 51,39 millones de parámetros desarrollado por Convergent y entrenado desde cero. Es el primer modelo de la línea Spark, diseñada para funcionar en portátiles, equipos antiguos y dispositivos con recursos limitados, y reutiliza el tokenizador y el formato de chat de Quasar 3.2 Max (800M).

El modelo emplea una arquitectura decoder de estilo Llama con 11 capas, tamaño oculto de 512, 8 cabezas de atención (4 cabezas KV), SwiGLU de 1536 y RoPE, con una ventana de contexto de 2.048 tokens y un vocabulario de 32.768 tokens. Se publica bajo licencia Apache 2.0 en formatos safetensors (bf16) y GGUF (Q8_0, 55,8 MB), lo que facilita su despliegue en entornos de baja capacidad mediante Ollama o llama.cpp.

Su relevancia radica en que demuestra que un modelo de apenas 51M de parámetros puede superar en algunas tareas de chat y problemas verbales a modelos más grandes de la misma familia (Quasar 3.2-100M), con menos bucles de repetición. No obstante, el propio autor recomienda una versión posterior, Quasar-Spark3.8-Improved, que corrige problemas de identidad y bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (11 capas, hidden size 512, 8 cabezas / 4 KV heads, SwiGLU 1536, RoPE) |
| Parametros totales | 51.392.000 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF, 55,8 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo Llama con 11 capas, dimensión oculta de 512, 8 cabezas de atención con 4 cabezas KV (GQA), capa feed-forward SwiGLU de 1536 y embeddings posicionales rotatorios (RoPE). Los embeddings de entrada y salida están compartidos, lo que reduce el recuento total a 51.392.000 parámetros. El vocabulario es de 32.768 tokens, idéntico al de Quasar 3.2 Max.

El entrenamiento se dividió en dos fases. La primera, de preentrenamiento desde cero, duró 12.207 pasos sobre aproximadamente 1.600 millones de tokens en secuencias de 2.048 tokens, usando el optimizador Muon para las matrices de pesos ocultas. La mezcla de datos incluyó texto web educativo (FineWeb-Edu), Wikipedia en inglés simple, matemáticas paso a paso (OpenMathInstruct-2), código (OpenCodeInstruct) y conversaciones (SmolTalk, UltraChat), con una pérdida de validación final de 2,786 (web 3,378; Wikipedia 2,521; matemáticas 0,826; código 0,430; chat 1,704). La segunda fase fue un ajuste fino conversacional con destilación: 1.357 pasos, 1,2 épocas sobre la mezcla de chat de Quasar 3.2 (36.164 conversaciones, unos 60 millones de tokens), combinando pérdida sobre respuestas de referencia con destilación de la distribución de siguiente token de Quasar 3.2 Max (top 64 tokens, peso 0,5). La pérdida de validación pasó de 1,596 (paso 200) a 1,485.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat compatible con plantillas de transformers.
- Razonamiento básico y resolución de problemas verbales sencillos (9/24 en la prueba del autor).
- Conocimiento factual limitado (9/36 en la prueba del autor).
- Instrucciones con restricciones verificables (6/30) y edición de texto (11/15).
- Capacidad de mantener conversaciones multi-turno dentro de una ventana de 2.048 tokens.
- No dispone de capacidades de visión, audio, tool calling ni agentes multi-paso documentadas.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Asistente conversacional ligero en portátiles y equipos antiguos: el modelo ocupa 55,8 MB en GGUF Q8_0 y puede ejecutarse en CPU, lo que permite integrarlo en aplicaciones de escritorio con recursos muy limitados para respuestas de chat cotidianas.
- Generación de respuestas en entornos sin GPU: al caber en memoria RAM convencional, es adecuado para prototipos de chatbots en dispositivos embebidos o Raspberry Pi donde no hay aceleración hardware.
- Edición y reescritura de textos breves: su rendimiento relativo en edición (11/15) lo hace útil para tareas de corrección de estilo o reformulación de párrafos cortos en inglés.
- Educación básica y práctica de inglés: puede generar explicaciones sencillas y problemas verbales elementales, útil en aplicaciones de apoyo al aprendizaje con supervisión humana.
- Filtrado y clasificación de conversaciones: su tamaño reducido permite ejecutarlo en pipelines de procesamiento masivo de texto para etiquetado preliminar o generación de resúmenes cortos.
- Investigación en eficiencia de modelos: sirve como referencia reproducible para estudiar técnicas de destilación y preentrenamiento desde cero en modelos sub-100M con presupuesto computacional reducido.
- Base para ajuste fino específico: al ser Apache 2.0 y tener un tokenizador compartido con la familia Quasar, puede usarse como punto de partida para fine-tuning en dominios concretos en inglés.

## Benchmarks y rendimiento

Resultados de la prueba de chat propia de Convergent (60 prompts escritos a mano, 111 comprobaciones automáticas, 3 semillas por prompt, temperatura 0,3, top_p 0,9, repetition penalty 1,15):

| Metrica | Quasar 3.2-20M | Quasar-Spark3.8 (51M) | Quasar 3.2-100M |
|---|---:|---:|---:|
| Comprobaciones superadas (de 111) | 35 | 41 | 45 |
| Respuestas con bucles (de 180) | 39 | 16 | 18 |
| Conocimiento | 8/36 | 9/36 | 16/36 |
| Problemas verbales | 9/24 | 9/24 | 5/24 |
| Instrucciones | 3/30 | 6/30 | 6/30 |
| Edición | 9/15 | 11/15 | 12/15 |
| Identidad | 6/6 | 6/6 | 6/6 |
| Media de palabras por respuesta | 106 | 133 | 136 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bf16 (51,39M de parámetros, aproximadamente 103 MB de pesos) y unos 56 MB en GGUF Q8_0.
- GPU recomendadas: cualquier GPU consumer, incluidas GTX 1050, RTX 3060 o superiores; también funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos con RAM convencional.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp (formato GGUF), transformers (safetensors) y text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prueba de chat (de 111) | Bucles (de 180) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Quasar 3.2-20M | 20M | no disponible | 35 | 39 | no disponible | Hugging Face |
| Quasar-Spark3.8 | 51M | 2.048 | 41 | 16 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Quasar 3.2-100M | 100M | no disponible | 45 | 18 | no disponible | Hugging Face |
| Quasar-Spark3.8-Improved | no disponible | no disponible | 44 | 0 | no disponible | Hugging Face |

El autor recomienda Quasar-Spark3.8-Improved sobre este modelo por corregir el problema de identidad y eliminar los bucles en la prueba.

## Limitaciones y advertencias

- Conocimiento factual muy limitado (9/36) e invención frecuente de hechos, nombres y números; es necesario verificar cualquier dato importante.
- Tendencia a ignorar restricciones de cantidad: si se piden tres consejos, suele ofrecer cinco o más.
- Bucles de repetición en 16 de 180 respuestas de la prueba.
- Problema de identidad: el modelo suele llamarse "Quasar 3.0" en lugar de Quasar-Spark3.8, nombre heredado de su profesor de destilación.
- Matemáticas limitadas a problemas verbales sencillos (9/24).
- Solo inglés; no debe usarse para decisiones médicas, legales, financieras o de seguridad.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de fuentes con sus propias licencias (FineWeb-Edu, Simple English Wikipedia, OpenMathInstruct-2, OpenCodeInstruct, SmolTalk, UltraChat y la mezcla de chat de Quasar 3.2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Spark3.8
- Versión mejorada: https://huggingface.co/Convergent-ch/Quasar-Spark3.8-Improved
- Quasar 3.2 Max (tokenizador y formato de chat): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M

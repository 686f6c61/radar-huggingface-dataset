# David3u/helloslop-v0.1

## Resumen

HelloSlop v0.1 es un clasificador de texto en inglés que puntúa si un fragmento ha sido escrito por una inteligencia artificial. Lo desarrolla David3u y se publica bajo licencia Apache-2.0. El modelo parte de Qwen/Qwen2.5-1.5B, al que se le aplica un ajuste fino con LoRA (rango 16, fusionado en los pesos publicados) y se le añade una cabeza lineal de una sola salida sobre el promedio de los embeddings de los tokens.

La relevancia del modelo está en su enfoque de calibración: en lugar de un umbral global, fija umbrales por población de escritores humanos (12 grupos, 10.973 textos de validación) y usa el más conservador, de modo que declara una tasa de falsos positivos del 1 % y del 0,1 % en el peor grupo. Según la model card, detecta el 94,7 % del texto generado por Claude Opus 5.6 y Sonnet 5.6 en solicitudes reales de usuario.

Es un modelo pequeño (1.543.714.304 parámetros, 3,1 GB en el repositorio) y de solo lectura de los primeros 512 tokens, pensado para ejecutarse en local como una señal más dentro de un flujo de moderación o revisión, no como prueba única de autoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (Qwen2Model) con LoRA rango 16 fusionado y cabeza lineal de 1.536 entradas y 1 salida sobre mean pooling |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (solo se leen los primeros 512 tokens, unos 380 palabras en inglés) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors para el backbone y head.safetensors para la cabeza lineal) |

## Arquitectura y entrenamiento

El backbone es un Qwen2Model estándar en bf16, derivado de Qwen/Qwen2.5-1.5B. Sobre él se aplicó un ajuste fino con LoRA de rango 16 que se fusionó en los pesos finales. La inferencia hace mean pooling sobre los embeddings de los tokens de los primeros 512 tokens y pasa el vector resultante (1.536 dimensiones) por una cabeza lineal de una sola salida. La puntuación es un logit: cuanto más alto, más probable es que el texto sea de IA. El script `helloslop.py` aplica la misma normalización usada en entrenamiento: elimina caracteres de ancho cero y mapea letras cirílicas y griegas visualmente similares a latinas.

El conjunto de entrenamiento mezcla escritura humana (ensayos de estudiantes y aprendices, prosa profesional, reseñas, publicaciones sociales, texto de GitHub y web anterior a 2022) con texto de IA de más de 30 modelos abiertos y comerciales. La mayor parte del texto de IA se generó para imitar el prompt o la apertura de un texto humano concreto, de modo que el modelo aprende autoría y no tema. También incluye salidas de humanizadores y pares de parafraseo, además de erratas y ruido de puntuación aplicados por igual a textos humanos y de IA. Los benchmarks y los textos de calibración se excluyeron del entrenamiento por escritor, sitio y solapamiento de 8 palabras.

## Capacidades

- Clasificación binaria de autoría (humano frente a IA) en inglés, devolviendo un logit continuo y un veredicto discreto.
- Tres veredictos: `ai_strict` (logit superior a 4,87, línea de 0,1 % de falsos positivos), `ai` (logit superior a 1,70, línea de 1 %) y `human` (1,70 o inferior).
- API de Python mediante la clase `HelloSlop`, con métodos `score()` y `verdict()`, y uso por línea de comandos con `helloslop.py archivo.txt`.
- Umbrales calibrados por población y almacenados en `thresholds.json`, calculados con los pesos bf16 fusionados exactos.
- Robustez parcial frente a trucos de caracteres gracias a la normalización de entrada (eliminación de caracteres de ancho cero y homoglifos cirílicos y griegos).
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación de plataformas educativas: puntuar entregas y ensayos para marcar candidatos a revisión humana. El modelo está calibrado con ensayos de estudiantes (PERSUADE, ASAP2, ELLIPSE) y declara 0,0 % de falsos positivos en ese grupo al umbral del 1 %, lo que reduce las alertas injustificadas.
- Revisión editorial y de contenidos: detectar artículos o reseñas generados automáticamente antes de publicarlos, usando el veredicto `ai_strict` como señal de alta confianza y el `ai` como aviso para revisión manual.
- Análisis de reseñas y publicaciones sociales: procesar lotes de reseñas o posts en inglés con la API `score()`, aprovechando que el modelo está calibrado con poblaciones de reseñas y redes sociales y que su inferencia es ligera (1,5 B de parámetros).
- Filtrado de spam y contenido sintético en foros técnicos: clasificar texto de issues, comentarios o documentación generada, con la advertencia de que el código no está evaluado y solo cuentan los primeros 512 tokens.
- Detección de trabajos académicos y abstracts: el modelo reporta 2,3 % de falsos positivos en abstracts científicos al 1 % y 0,0 % al 0,1 %, lo que lo hace utilizable como primera pasada en revisiones de conferencias o revistas.
- Auditoría de contenido en pipelines de publicación: integrar el script `helloslop.py` como paso previo a la publicación para marcar documentos sospechosos, puntuando secciones por separado cuando el documento supere los 512 tokens.
- Evaluación de humanizadores y parafraseadores: medir la tasa de evasión de herramientas comerciales (la model card reporta entre el 63 % y el 94 % de detección al 1 % en un conjunto de 1.466 textos de humanizadores).

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el umbral del 1 % salvo indicación contraria. Se midieron con el checkpoint LoRA sin fusionar y sus propios umbrales (1,77 y 4,66); la fusión del adaptador en bf16 mueve las puntuaciones 0,05 de media y mantiene el mismo veredicto al 1 % en 2.996 de 3.000 textos de prueba.

Texto humano marcado erróneamente (conjuntos de validación):

| Conjunto | Textos | Marcados al 1 % | Marcados al 0,1 % |
|---|---|---|---|
| Ensayos TOEFL (Liang et al.) | 90 | 3,3 % | 2,2 % |
| Ensayos universitarios (Liang et al.) | 70 | 2,9 % | 1,4 % |
| Abstracts científicos | 301 | 2,3 % | 0,0 % |
| Features de revista Russell | 150 | 2,0 % | 0,7 % |
| MELD | 7.804 | 1,4 % | 0,2 % |
| Grid | 5.121 | 0,7 % | no disponible |
| Ensayos de aprendices PELIC | 2.493 | 0,4 % | no disponible |
| Ensayos PERSUADE, ASAP2, ELLIPSE | 7.415 | 0,0 % | no disponible |

Texto de IA detectado:

| Conjunto | Textos | Detectados al 1 % | Detectados al 0,1 % |
|---|---|---|---|
| Claude Opus 5.6 y Sonnet 5.6, solicitudes reales de usuario | 289 | 98,3 % | 93,4 % |
| Claude Opus 5.6 y Sonnet 5.6, imitando artículos dados | 199 | 89,4 % | 85,9 % |
| DetectionAI standard | 7.962 | 99,1 % | 97,7 % |
| Grid, GPT-3.5 | 1.368 | 99,5 % | 95,8 % |
| Benchmark académico mixto (RAID, MAGE, DAIGT, tuits, ataques de parafraseo) | 25.316 | 81,6 % | 74,1 % |
| Humanizadores de validación (Humbot, Walter Writes, Rephrasy, WriteHuman, Phrasly) | 1.466 | 63 a 94 % | 50 a 88 % |

En el benchmark mixto, el texto de modelos de chat se detecta entre el 96 % y el 99 % de las veces; el promedio del 81,6 % se ve arrastrado por texto de modelos base muestreados a temperatura completa, modelos de Cohere de 2022 y tuits de IA de menos de 20 palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,1 GB en bf16 para los pesos del backbone y la cabeza; en cuantizaciones de 8 bits o 4 bits bajaría a unos 1,6 GB y 0,8 GB respectivamente, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bf16; funcionaría en RTX 3060, RTX 4060, RTX 4090, A100 o H100. En CPU es viable para lotes pequeños por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM en bf16.
- Opciones de despliegue: transformers con el script `helloslop.py`, Text Embeddings Inference (el repo está marcado como `text-embeddings-inference` y `endpoints_compatible`) y, en general, cualquier runtime que cargue el Qwen2Model y permita aplicar la cabeza lineal y el mean pooling. No se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HelloSlop v0.1 | 1,54 B | 512 tokens | Clasificador de autoría IA/humano en inglés, calibrado por población | Apache-2.0 | Hugging Face (David3u/helloslop-v0.1) |
| GPTZero | no disponible | no disponible | Detector comercial de texto de IA | propietaria | Servicio web y API comercial |
| Pangram | no disponible | no disponible | Detector comercial de texto de IA | propietaria | Servicio web y API comercial |
| Detectores basados en modelos grandes (p. ej. clasificadores sobre RoBERTa o DeBERTa) | no disponible | habitualmente 512 tokens | Clasificación supervisada de texto de IA | variable según el modelo | Hugging Face y repositorios académicos |

La model card indica que no se han ejecutado GPTZero ni Pangram sobre estos textos, por lo que no hay comparación directa publicada. HelloSlop destaca por su licencia Apache-2.0, su tamaño reducido y su calibración por población, frente a los detectores comerciales cerrados.

## Limitaciones y advertencias

- Texto corto: solo se detecta el 51 % de los textos de IA de menos de 50 palabras.
- Humanizadores comerciales: siguen evadiendo la detección entre el 6 % y el 37 % de las veces al umbral del 1 %.
- Texto de IA que imita un artículo humano concreto se detecta menos (89 %) que la salida de chat ordinaria.
- Solo cuentan los primeros 512 tokens: un documento con introducción humana y cuerpo de IA suele leerse como humano. Hay que puntuar secciones por separado.
- Solo inglés. El código, la poesía y el texto traducido no están evaluados.
- Texto humano parafraseado o pulido por un chatbot suele marcarse como IA; si eso constituye un falso positivo depende de la política de uso.
- Algunos conjuntos de prueba humanos son pequeños: 3 de 90 ensayos TOEFL supone un intervalo de confianza del 95 % de aproximadamente 1 % a 9 %.
- Sesgos conocidos: no se documentan sesgos específicos más allá de las diferencias de tasa de falsos positivos entre poblaciones de escritores (ensayos TOEFL y universitarios por encima del 1 %).
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero una puntuación aislada no debe usarse como única evidencia de que una persona haya hecho trampa o mentido.
- Restricciones de licencia: Apache-2.0 permite uso comercial, igual que el modelo base Qwen/Qwen2.5-1.5B.
- Caveat para producción: el propio autor recomienda usar la puntuación como una señal más entre varias; se necesita el script `helloslop.py` para la normalización de entrada, ya que sin él los trucos de caracteres alteran la puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/David3u/helloslop-v0.1
- Script de inferencia: https://huggingface.co/David3u/helloslop-v0.1/resolve/main/helloslop.py
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Referencia a los conjuntos de ensayos de Liang et al.: mencionados en la model card sin URL directa; no disponible el enlace exacto en la información proporcionada.

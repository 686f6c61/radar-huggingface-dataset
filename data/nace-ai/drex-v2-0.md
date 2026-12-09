# nace-ai/drex-v2.0

## Resumen

Drex v2.0 es un modelo de decisión desarrollado por Nace.AI que responde preguntas tipadas sobre un contexto dado. A diferencia de un modelo generativo convencional, recibe un `state` (el contexto) junto con una o varias preguntas con nombre y devuelve, en un único forward pass, una probabilidad calibrada para cada opción. No genera texto: puntúa alternativas. Esto lo convierte en una pieza orientada a sistemas de clasificación, enrutamiento y recomendación con probabilidades interpretables.

El modelo se construye sobre Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, al que se le añade una cabeza de puntero denominada Kev que transforma las representaciones internas en distribuciones de probabilidad sobre las opciones. Solo se emplea la torre de lenguaje del modelo base; la torre de visión se descarta en la carga. La ventana de contexto por defecto es de 16 384 tokens, ampliable hasta 131 072.

Su relevancia actual radica en que encabeza el Decision Index público 0.3.1 con 61,25 puntos, 3,3 por delante de Jev 1.13.0 y 3,2 por delante de su predecesor Drex v1.5. Se distribuye con licencia Nace.AI Open RAIL-M y puede ejecutarse en hardware propio mediante Python, llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3_5MoeForConditionalGeneration`) con cabeza de puntero Kev; solo se usa la torre de lenguaje |
| Parámetros totales | 35 107 181 936 (~35B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 16 384 tokens por defecto, ampliable a 131 072 |
| Tipos de cuantización | bf16 (pesos originales), Q8_0 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (`license: other`) |
| Formato de pesos | safetensors (repo de 70,2 GB), GGUF Q8_0 (~37 GB), `head.pt` para la cabeza de puntero |

## Arquitectura y entrenamiento

El backbone es un transformer con mezcla de expertos de 40 capas, 256 expertos y 8 activos por token, heredado de Qwen3.6-35B-A3B. Sobre él se monta una cabeza de puntero Kev (`head.pt`) que convierte la salida del modelo en probabilidades sobre las opciones de cada pregunta. Cada pregunta se evalúa en un forward pass independiente sobre el estado más esa pregunta; el resultado es una distribución de probabilidad por opción. Al no haber generación, los parámetros de muestreo de `generation_config.json` no aplican.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La información disponible tampoco especifica innovaciones de decodificación especulativa ni mecanismos de atención lineal. El modelo se describe como un "system-one" con decisiones tipadas y probabilidades calibradas, evaluado mediante DecisionBench y el Decision Index.

## Capacidades

- Respuesta a preguntas tipadas sobre un contexto: opción múltiple, sí/no y escalas ordinales, devolviendo probabilidad por opción.
- Clasificación zero-shot y few-shot (según el protocolo del benchmark DecideBench).
- Probabilidades calibradas, útiles para umbrales operativos y ranking.
- Evaluación de múltiples preguntas con nombre en una sola petición.
- Clasificación de correo electrónico con AUC de 0,984 en direcciones no vistas.
- Toma de decisiones en juegos de tablero (arena de ocho juegos de OpenSpiel frente a Jev).
- Despliegue local mediante Python, llama.cpp u Ollama.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso generativo; su función es puntuar decisiones.

## Casos de uso

- Moderación y triaje de correo: el modelo clasifica mensajes con AUC de 0,984 y detecta el 89,4 % de los casos positivos a una tasa de falsos positivos del 5 %, adecuado para filtros de spam o phishing.
- Enrutamiento de tickets de soporte: dada la descripción del ticket como `state`, se pregunta por categoría y prioridad en una sola petición con probabilidades por opción, lo que permite umbrales configurables.
- Recomendación con probabilidades: puntuar cada candidato de un catálogo frente al contexto del usuario y ordenar por probabilidad calibrada.
- Clasificación zero-shot de documentos: sin ejemplos etiquetados, definir las opciones como preguntas tipadas y obtener distribuciones utilizables en pipelines de etiquetado.
- Agentes de juego y simulación: la arena de OpenSpiel muestra un 60,9 % de puntuación frente a Jev en ocho juegos, útil para políticas de decisión en entornos discretos.
- Control de calidad y verificación: preguntas sí/no sobre un contexto largo (hasta 131 072 tokens) para validar consistencia o cumplimiento de políticas.
- Investigación en modelos de decisión: base para experimentos de calibración y comparación con Jev y otros modelos del Decision Index.

## Benchmarks y rendimiento

Decision Index 0.3.1 (solo suite pública, 37 benchmarks en cinco áreas):

| Modelo | Índice público | Raw | Conocimiento y razonamiento | Lenguaje | Recuperación | Herramientas | Artes |
|---|---|---|---|---|---|---|---|
| Drex v2.0 (35B) | 61,25 | 70,55 | 47,9 | 65,3 | 63,0 | 76,5 | 53,9 |
| Drex v1.5 (9B) | 58,08 | 68,08 | 44,6 | 60,4 | 61,7 | 75,0 | 48,8 |
| Jev 1.13.0 | 57,96 | 68,55 | 53,9 | 59,2 | 55,4 | 75,1 | 39,1 |
| Bespoke Nimble 9B v3 | 57,19 | 68,38 | 41,0 | 60,7 | 55,5 | 84,2 | 44,0 |
| Cloudflare clef-flash | 56,15 | 66,53 | 53,0 | 47,2 | 52,2 | 81,9 | 48,4 |
| ezjev 4B s2 | 50,82 | 63,16 | 31,0 | 60,5 | 56,3 | 69,9 | 31,1 |

JevBench (231 ítems públicos):

| Modelo | Exactitud | Fácil | Estándar | Difícil |
|---|---|---|---|---|
| Jev 1.13.0 | 86,6 % (200/231) | 100,0 % | 98,6 % | 73,0 % |
| Drex v2.0 | 85,7 % (198/231) | 100,0 % | 95,8 % | 73,0 % |

DecideBench v1.1 (400 decisiones contrastivas, solo modelos de decisión publicados):

| Entrada | Exactitud | Exactitud por pares |
|---|---|---|
| Jev (AI Space) | 98,0 % | 96,0 % |
| Drex v2.0 (few-shot) | 96,5 % | 93,5 % |
| Drex v2.0 (zero-shot) | 96,3 % | 92,5 % |
| Drex v1.5 | 90,0 % | 80,5 % |

Clasificación de correo (direcciones reservadas, AUC):

| Métrica | Drex v2.0 | Jev 1.13.0 | Drex v1.5 |
|---|---|---|---|
| AUC | 0,984 | 0,981 | 0,972 |
| Caught @ 5 % FP | 89,4 % | 86,4 % | 80,3 % |

Arena de juegos frente a Jev (ocho juegos OpenSpiel, 32 partidas cada uno):

| Enfrentamiento | V – E – D | Puntuación |
|---|---|---|
| Drex v2.0 vs Jev | 132 – 48 – 76 | 60,9 % |
| Drex v1.5 vs Jev | 122 – 47 – 87 | 56,8 % |

## Requisitos de hardware

- Pesos bf16: ~70 GB; GGUF Q8_0: ~37 GB.
- La inferencia en Python requiere GPU CUDA; el uso de memoria crece con la longitud del documento.
- GPU recomendadas: para bf16, A100 80 GB o H100 80 GB; para Q8_0, una GPU de 48 GB o varias de 24 GB.
- En GPU de consumo: Q8_0 (~37 GB) no cabe en una RTX 4090 de 24 GB en una sola tarjeta; requeriría reparto entre varias GPU o cuantizaciones adicionales no documentadas.
- Despliegue: script `inference.py` y servidor `serve.py` (endpoint `POST /v1/systemone`), forks de llama.cpp y Ollama en la rama `drex-v2.0`, y GGUF Q8_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex v2.0 | ~35B (MoE, ~3B activos) | 16 384 / 131 072 | 61,25 | Nace.AI Open RAIL-M | Hugging Face, llama.cpp, Ollama |
| Jev 1.13.0 | no disponible | no disponible | 57,96 | no disponible | Leaderboard |
| Drex v1.5 | ~9B | no disponible | 58,08 | Nace.AI Open RAIL-M | Hugging Face |
| Bespoke Nimble 9B v3 | ~9B | no disponible | 57,19 | no disponible | Leaderboard |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento libre; solo devuelve probabilidades sobre opciones predefinidas.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento; las probabilidades deben validarse en el dominio de producción.
- La ventana por defecto es de 16 384 tokens; ampliarla a 131 072 puede incrementar el consumo de memoria.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Licencia Open RAIL-M con restricciones de uso; revisar el archivo `LICENSE` antes de un despliegue comercial.
- Requiere GPU CUDA para la ruta Python; el soporte en CPU depende de los forks de llama.cpp y Ollama.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El rendimiento en la arena de juegos varía mucho por juego (34,4 % en Four in a Row frente a 82,8 % en Lines of Action).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v2.0
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- GGUF Q8_0: https://huggingface.co/nace-ai/drex-v2.0-Q8_0
- Drex v1.5: https://huggingface.co/nace-ai/drex-v1.5
- Fork de llama.cpp (rama `drex-v2.0`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-v2.0`): https://github.com/nace-ai/ollama
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Leaderboard del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Web de Nace.AI: https://www.nace.ai/
- Kev: https://github.com/jaredpalmer/kev

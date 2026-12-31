# eyed-labs/cogent-nano

## Resumen

Cogent-Nano es el modelo más pequeño de la familia Cogent, desarrollada por eyed-labs, orientada a la toma de decisiones tipadas y multi-pregunta sobre un estado textual o JSON. En lugar de generar texto libre, el modelo recibe un estado y una lista de preguntas tipadas (`choice`, `score` o `noul`) y devuelve, para cada pregunta, una distribución de probabilidad sobre sus opciones. El estado se codifica una sola vez y se comparte entre todas las preguntas del request.

Arquitectura de tipo encoder ModernBERT (10 capas, dimensión oculta 384, 6 cabezas de atención) con una cabeza lectora pequeña que agrupa los tokens de cada opción y aplica dos capas de cross-attention sobre el estado agrupado. Tiene 32,6 millones de parámetros (31,9M en el backbone y menos de 1M en la cabeza lectora) y está diseñado para ejecutarse en CPU.

Su relevancia actual radica en que ofrece decisiones estructuradas y deterministas por construcción, con independencia entre opciones garantizada por la máscara de atención en árbol, en un formato lo suficientemente ligero (63,8 MB en bf16) como para desplegarse en entornos sin GPU. Se publica bajo licencia GPL-3.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo ModernBERT con máscara de atención en árbol y cabeza lectora con cross-attention |
| Parametros totales | 32,6M (backbone 31,9M; cabeza lectora <1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (incluyendo `[CLS]` y `[SEP]`); pregunta: 512 tokens; opción: 128 tokens. Requests de más de 1.024 tokens se dividen en varias secuencias |
| Tipos de cuantizacion | No disponible (se distribuye en bf16 y fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (bf16 por defecto; copia fp32 en `fp32/`) |

## Arquitectura y entrenamiento

Cogent-Nano es un encoder ModernBERT de 10 capas, dimensión oculta 384 y 6 cabezas de atención, ejecutado bajo una máscara de atención en árbol. El backbone desciende del encoder reranker público `cross-encoder/ettin-reranker-32m-v1`; el método de entrenamiento se describe en el paper de la familia Cogent (preprint de noviembre de 2026). Un request se serializa como una única secuencia de tokens: primero el estado y después cada pregunta seguida de sus opciones. El estado solo se atiende a sí mismo, por lo que se codifica una vez y se comparte entre todas las preguntas. Cada pregunta atiende al estado y a sí misma, y cada opción atiende al estado, a su propia pregunta y a sí misma, nunca a otras opciones ni a otras preguntas.

La cabeza lectora agrupa los tokens de cada opción en un vector, lo hace leer el estado agrupado mediante dos capas de cross-attention y emite un logit por opción; un softmax sobre las opciones de cada pregunta produce las probabilidades. La independencia entre opciones es una propiedad arquitectónica, no de los pesos: en aritmética exacta una pregunta formulada sola obtiene la misma respuesta que formulada junto a otras, en cualquier orden. En fp32 la mayor distancia de variación total medida en la familia es de 2,5e-6. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación de texto con salida probabilística: devuelve una probabilidad por cada opción de cada pregunta.
- Tres tipos de pregunta: `choice` (elegir entre opciones con ids arbitrarios), `score` (escala ordenada de niveles) y `noul` (afirmación sí/no con opciones `["false", "true"]`).
- Decisión multi-pregunta en un solo request: sin límite en el número de preguntas ni de opciones.
- Entrada de estado en texto libre o JSON (cualquier valor JSON se serializa a texto).
- Descripciones opcionales por opción, que el modelo lee junto con el id.
- Independencia entre opciones por construcción: el orden y la presencia de otras preguntas no alteran la respuesta.
- Ejecución en CPU como objetivo principal, con soporte de bf16 nativo en CPUs con `avx512_bf16`.
- No soporta tool calling, ni generación de texto libre, ni agentes multi-paso, ni visión, ni audio.
- Idiomas: únicamente inglés.

## Casos de uso

- Enrutamiento de trazas de agentes: el modelo evalúa un estado JSON con la tarea y la última acción ejecutada y decide si la traza continúa, pasa a revisión humana o se detiene, devolviendo probabilidades calibradas por opción para aplicar umbrales.
- Moderación y clasificación de contenido: enviar el texto como estado y una pregunta `choice` con las categorías de política; el softmax permite fijar umbrales de confianza y marcar casos dudosos para revisión.
- Etiquetado masivo en pipelines de datos: al ser un encoder de 32,6M ejecutable en CPU y con estado compartido entre preguntas, permite anotar grandes volúmenes con múltiples criterios por documento en una sola pasada, reduciendo coste frente a modelos generativos.
- Encuestas y puntuación con escalas ordenadas: el tipo `score` devuelve una distribución sobre los niveles de una escala, útil para evaluar satisfacción, calidad o severidad sin generar texto.
- Verificación de afirmaciones y control de calidad: preguntas `noul` sobre un estado (por ejemplo, "¿este contenido requiere revisión humana?") que devuelven probabilidad de verdadero y falso, integrables en pipelines de QA.
- Guardarraíles en flujos automatizados: comprobar con preguntas binarias o de elección si una acción cumple políticas antes de permitir que un sistema continúe, aprovechando la independencia entre preguntas para auditar varios criterios a la vez.
- Sistemas de bajo recurso o embebidos: despliegue en servidores sin GPU o en entornos con restricciones de memoria, con 63,8 MB en bf16 y 127,5 MB en fp32 de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Es un modelo de 32,6M de parámetros pensado para CPU. Tamaño de pesos: 63,8 MB en bf16 y 127,5 MB en fp32 (más la cabeza lectora, siempre en float32).
- No requiere GPU; puede ejecutarse en CPU exclusivamente. En GPUs consumer (por ejemplo, RTX 4090) cabría con holgura, pero no es el objetivo de diseño.
- El formato bf16 requiere una CPU con `avx512_bf16`; en otras CPU el resultado difiere ligeramente y la ejecución es lenta, por lo que debe usarse la carpeta `fp32/` (con `dtype="auto"` se carga automáticamente esa copia con un aviso).
- Requisitos de software: Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`, más el paquete de inferencia `cogent` (el modelo no funciona con `transformers` por sí solo).
- Opciones de despliegue: paquete `cogent` desde https://github.com/eyed-labs/cogent-infer, que incluye una interfaz de línea de comandos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Nano | 32,6M | Estado 2.048 tokens; pregunta 512; opción 128 | Decisiones tipadas multi-pregunta con salida probabilística | GPL-3.0 | Hugging Face + paquete `cogent` |
| cross-encoder/ettin-reranker-32m-v1 | ~32M (modelo base) | No disponible | Reranking de pasajes | Apache-2.0 (según la model card de Cogent-Nano) | Hugging Face |
| cogent-small, cogent-base, cogent-large | No disponibles | No disponibles | Misma tarea que Cogent-Nano | GPL-3.0 | Hugging Face |

Los tres tamaños superiores de la familia Cogent comparten tarea y licencia, pero no se dispone de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- No genera texto libre: únicamente devuelve distribuciones de probabilidad sobre opciones predefinidas.
- Las entradas se truncan por la derecha: estado a 2.048 tokens, pregunta a 512 y opción a 128; los requests de más de 1.024 tokens se dividen en varias secuencias, cada una con el estado completo.
- El modelo no funciona con `transformers` de forma aislada; requiere el paquete `cogent` y sus dependencias (`transformers>=5.22`, Python 3.10 o superior).
- El bf16 es el formato por defecto, pero exige CPU con `avx512_bf16`; en otras CPU hay que usar fp32 para evitar diferencias de resultado y lentitud.
- La licencia GPL-3.0 es copyleft: impone obligaciones de licencia para uso comercial y distribución que deben evaluarse antes de integrarlo en productos propietarios. El backbone deriva de un encoder Apache-2.0.
- No hay información sobre sesgos, alucinación (limitada al formato de opciones fijas) ni datos de entrenamiento; la calibración de las probabilidades debe validarse en el dominio de aplicación.
- El modelo tiene muy poca adopción publicada (21 descargas, 0 likes en el momento de la consulta), por lo que la madurez operativa en producción no está demostrada.
- El recuento de parámetros en la plataforma de Hugging Face no está verificado; los datos citados provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyed-labs/cogent-nano
- Repositorio de inferencia: https://github.com/eyed-labs/cogent-infer
- Paper (preprint, noviembre de 2026): https://doi.org/10.17613/vq50q-4kz38
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1
- Otros tamaños de la familia: https://huggingface.co/eyed-labs/cogent-small, https://huggingface.co/eyed-labs/cogent-base, https://huggingface.co/eyed-labs/cogent-large

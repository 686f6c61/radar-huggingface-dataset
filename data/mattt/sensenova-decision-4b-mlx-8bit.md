# mattt/SenseNova-Decision-4B-MLX-8bit

## Resumen

SenseNova-Decision-4B-MLX-8bit es la conversión a MLX y cuantización a 8 bits del modelo SenseNova Decision 4B de SenseNova, publicada por el desarrollador mattt. El modelo original está diseñado para responder preguntas tipificadas sobre un texto o un estado JSON: elegir entre un conjunto de opciones, estimar la probabilidad de que una afirmación sea cierta o asignar una puntuación en una escala ordinal. La conversión, de la que existen menos de un día registrado, conserva únicamente las capas de texto y un clasificador de 255 filas.

El problema que resuelve es el de convertir un modelo generativo de 4.000 millones de parámetros en un motor de decisión estructurado que devuelve respuestas tipadas (enumeraciones, probabilidades, puntuaciones) en lugar de texto libre, lo que simplifica su integración en aplicaciones. Es relevante para desarrolladores que quieren ejecutar decisiones sobre Apple silicon desde Swift mediante la librería AnyDecisionModel, sin depender de Python.

La conversión elimina el codificador de visión y las cabezas de detección de cajas, tiempos de evento y sus confidencias, de modo que esta variante solo procesa texto (en inglés y chino). El checkpoint usa `model_type` propio (`sensenova_decision`), por lo que mlx-lm y mlx-swift-lm no pueden cargarlo de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto con clasificador de 255 filas (modelo de decisión tipificada; el codificador de visión y las cabezas de cajas/eventos se han eliminado) |
| Parametros totales | 4B (según el nombre del modelo base; el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (se han probado indicaciones de hasta 1.849 tokens) |
| Tipos de cuantizacion | 8 bits en grupos de 64 (capas de texto); clasificador en float32; existe una versión de 4 bits de 2,4 GB |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La variante publicada es una conversión del modelo SenseNova Decision 4B (revisión `e45a98aeb216903eb96e8f0b446b93a2e1d4a454`) realizada con el script `convert-sensenova-decision.py`. El `model.safetensors` resultante contiene solo las capas de texto y un clasificador de 255 filas. Las capas de texto están cuantizadas a 8 bits en grupos de 64, mientras que el clasificador se mantiene en float32. Los pesos de normalización RMS que el original almacena como desplazamientos respecto a 1 incluyen ya el 1 en float32.

La conversión adapta los nombres de los tensores a los que usa mlx-swift-lm, reordena el eje de canales al final en los pesos `conv1d`, y añade a `config.json` el número de clases, el ID de token del código de opción para cada fila del clasificador y el ID del token en el que se lee la respuesta. También incorpora a `tokenizer.json` siete tokens añadidos (como `<tts_pad>`) que el original solo listaba en `tokenizer_config.json`. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, el uso de RLHF/DPO ni otras innovaciones del modelo original en la información proporcionada.

## Capacidades

- Respuesta a preguntas tipificadas sobre un texto o un estado JSON.
- Selección de una opción entre un conjunto finito (por ejemplo, una enumeración de departamentos).
- Estimación de probabilidades de verdad para una afirmación.
- Asignación de puntuaciones en escalas ordinales.
- Clasificación de texto (pipeline `text-classification`).
- Integración con Swift en Apple silicon a través de AnyDecisionModel (`MLXDecisionModel`, `DecisionSession`).
- Soporte multilingüe limitado a inglés y chino.
- No incluye, en esta conversión, capacidad de visión, detección de cajas ni localización de eventos.

## Casos de uso

- Clasificación de tickets de soporte: el modelo responde a preguntas tipificadas como "¿qué departamento?" con una opción de una enumeración `Department` (billing, technical, sales), devolviendo de forma determinista la categoría sin parsear texto generado.
- Priorización en triaje: el modelo estima la probabilidad de que un texto transmita urgencia (`probability(of:)`), lo que permite ordenar colas de atención al cliente o alertas internas.
- Enrutado de consultas en aplicaciones móviles: al ejecutarse en Apple silicon mediante MLX y exponerse a Swift, puede integrarse directamente en apps de iOS o macOS como capa de decisión entre el usuario y un modelo generativo.
- Clasificación de correos o mensajes: con puntuaciones ordinales, se puede asignar una severidad o urgencia a comentarios de usuarios, reseñas o correos, usando una única llamada tipada.
- Validación de estados JSON: al aceptar un estado JSON, el modelo puede responder preguntas sobre campos concretos (por ejemplo, si una transacción es sospechosa), útil en pipelines de datos estructurados.
- Detección de intención en asistentes conversacionales: elegir entre opciones predefinidas para decidir la siguiente acción de un agente antes de invocar una herramienta o modelo mayor.
- Moderación o revisión semiautomática: consultar la probabilidad de que un texto contenga una propiedad concreta (por ejemplo, "¿expresa queja sobre facturación?") antes de pasar a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta, en su prueba con 108 preguntas, que la cuantización a 8 bits cambió la respuesta principal en 2 de ellas (ambas cercanas al 50 %), con un desplazamiento máximo de probabilidad de 0,10.

## Requisitos de hardware

- Memoria observada: responder preguntas de hasta 1.849 tokens consumió hasta 7,0 GB de memoria; indicaciones más largas usan más.
- Dispositivos de unos 8 GB de memoria pueden no ser capaces de cargar el modelo; se recomienda equipo con más memoria.
- Probado únicamente en un Mac con M4 Max, y solo con preguntas en inglés; no se ha probado en iPhone ni iPad.
- Formato y runtime: MLX (Apple silicon), vía AnyDecisionModel con el trait `MLX` (versión posterior a 1.0.1, o rama `main` mientras no se publique).
- No es compatible con mlx-lm ni mlx-swift-lm directamente por su `model_type` propio (`sensenova_decision`).
- Existe una versión de 4 bits de 2,4 GB generada con el mismo script de conversión.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Decision-4B-MLX-8bit (esta ficha) | 4B (sin verificar) | No disponible | en, zh | Apache 2.0 | MLX toolchain Swift; repo HF |
| SenseNova-Decision-4B (original) | 4B (sin verificar) | No disponible | en, zh | Apache 2.0 | Repositorio HF del autor original; incluye visión, cajas y eventos |
| Conversión 4-bit de esta ficha | 4B (sin verificar) | No disponible | en, zh | Apache 2.0 | Generada con el mismo script; 2,4 GB |

No se dispone en la información proporcionada de otros modelos comparables de decisión tipificada de tamaño similar.

## Limitaciones y advertencias

- Esta conversión solo lee texto; el original también procesa imágenes y vídeo y localiza cajas y eventos.
- Se ha probado únicamente en un Mac con M4 Max y con preguntas en inglés; no hay pruebas en iPhone ni iPad.
- La cuantización puede alterar respuestas ajustadas: en 108 preguntas de prueba cambió la respuesta principal de 2 (ambas cerca del 50 %) y movió las probabilidades como máximo 0,10. Conviene verificar el modelo con preguntas propias antes de confiar en él.
- El consumo de memoria llega a 7,0 GB con indicaciones de hasta 1.849 tokens; dispositivos con unos 8 GB podrían no cargarlo.
- El checkpoint tiene `model_type` propio y no se carga con mlx-lm ni mlx-swift-lm sin adaptación.
- Sin datos publicados sobre sesgos, riesgo de alucinación ni evaluaciones formales de rendimiento en la información disponible.
- Restricción de licencia: Apache 2.0, con uso comercial permitido en principio, pero deben revisarse `LICENSE`, `NOTICE` y `licenses/` del repositorio.
- El modelo base es de terceros (SenseNova); el repositorio no incluye el código Python del publicador original.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mattt/SenseNova-Decision-4B-MLX-8bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Librería cliente (Swift): https://github.com/mattt/AnyDecisionModel
- Script de conversión: https://github.com/mattt/AnyDecisionModel/blob/main/scripts/convert-sensenova-decision.py

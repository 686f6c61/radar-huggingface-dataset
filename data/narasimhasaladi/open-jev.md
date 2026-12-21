# NarasimhaSaladi/open-jev

## Resumen

open-jev es un adaptador LoRA junto con una cabeza de puntuación de opciones, construido sobre el modelo base Qwen3-0.6B, que responde preguntas de opción múltiple, sí/no y valoración en escala de 1 a 5 sobre un texto dado. Lo desarrolla NarasimhaSaladi y se publica bajo licencia MIT, con el código de entrenamiento e inferencia en un repositorio de GitHub independiente. El checkpoint contiene solo los pesos entrenados (unos 33 MB) y requiere descargar Qwen3-0.6B, del que únicamente se cargan las primeras 20 de sus 28 capas.

Su rasgo técnico más distintivo es que puntúa todas las opciones en una única pasada hacia delante y de forma invariante a la permutación: todas las opciones comparten los mismos position ids y una máscara de atención personalizada impide que cada opción vea a las demás. Esto resuelve el problema clásico de los modelos de lenguaje al evaluar opciones múltiples, donde el orden de presentación sesga la puntuación. Es relevante ahora porque demuestra que es posible entrenar un clasificador de decisiones calibrado (ECE de 0,043) en una GPU de portátil con 4 GB de VRAM en unos 37 minutos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-0.6B (transformer) más cabeza de puntuación de opciones |
| Parámetros totales | No disponible (checkpoint de ~33 MB; el backbone Qwen3-0.6B tiene 0,6 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens de entrada (se conservan inicio y final, se recorta el centro); opciones recortadas a 48 tokens |
| Tipos de cuantización | No disponible (el backbone se carga en bf16) |
| Idiomas soportados | Inglés únicamente |
| Licencia | MIT (adaptador y cabeza); modelo base Qwen3-0.6B bajo Apache 2.0 |
| Formato de pesos | Pesos PEFT/LoRA (librería `peft`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B congelado, cargando solo las primeras 20 de las 28 capas en bf16. Sobre las últimas 4 capas se aplica un adaptador LoRA con r=8 y alpha=16 en las proyecciones q/k/v/o. Cada opción se representa mediante su último token concatenado con la media de sus tokens; a continuación, un pequeño transformer sin codificación posicional (ancho 512, 2 capas, 8 cabezas) mezcla las opciones, un token de tarea y un slot de respuesta, y el slot de respuesta puntúa cada opción mediante un producto escalar. Todas las opciones comparten position ids y una máscara de atención personalizada garantiza que cada opción solo vea el contexto y a sí misma, nunca a otras opciones, lo que produce la invarianza a la permutación.

El entrenamiento se realizó sobre 20.000 preguntas de entrenamiento (aproximadamente el 8% del split de train) del dataset bev-decision-150K, durante 1 época y 313 pasos de optimizador con batch efectivo de 64 (8 × 8 de acumulación); el checkpoint publicado corresponde al paso 300. Se usó AdamW con LR 2e-4 para el LoRA y 5e-4 para la cabeza, con schedule coseno y 5% de warmup. La función de pérdida combina entropía cruzada sobre las opciones reales, una penalización ordinal para las preguntas de valoración y label smoothing de 0,05. Todo el entrenamiento se ejecutó en una RTX 3050 Laptop de 4 GB en unos 37 minutos, con un pico de memoria de 2,7 GB.

## Capacidades

- Clasificación de texto en formato de decisión: opción múltiple, sí/no y valoración en escala de 1 a 5.
- Puntuación de todas las opciones en una sola pasada hacia delante, con invarianza al orden de las opciones.
- Salida calibrada: devuelve probabilidades por opción y una puntuación esperada (ECE de 0,043 en el conjunto de test).
- Preguntas de valoración con penalización ordinal, lo que mejora la coherencia entre niveles adyacentes (77,8% dentro de ±1 nivel).
- No genera texto libre: elige entre las opciones proporcionadas.
- No dispone de tool calling, function calling ni capacidades de agente.
- Solo inglés.

## Casos de uso

- Moderación y clasificación de contenido: dado un texto y un conjunto de etiquetas (por ejemplo, "aceptable", "revisar", "bloquear"), el modelo puntúa cada opción en una pasada y devuelve probabilidades calibradas, lo que permite fijar umbrales de decisión con un ECE bajo.
- Análisis de sentimiento con escala ordinal: las preguntas de valoración de 1 a 5 con penalización ordinal encajan con reseñas de producto o comentarios de usuarios, donde interesa más la distancia entre niveles que el acierto exacto.
- Enrutado de tickets de soporte: clasificar cada ticket entre un conjunto fijo de categorías, aprovechando que la puntuación es invariante al orden de las categorías y que el modelo cabe en hardware modesto.
- Evaluación de respuestas en pipelines de anotación: filtrar o priorizar ítems de un dataset con preguntas sí/no (70,7% de acierto y ROC-AUC de 0,714), usando las probabilidades como señal de confianza.
- Clasificación en entornos con recursos limitados: al cargar solo 20 capas de un modelo de 0,6B más un adaptador de 33 MB, puede desplegarse en portátiles o GPUs de gama de entrada para tareas de etiquetado por lotes.
- Investigación sobre calibración y evaluación de opciones múltiples: el diseño de opciones aisladas con position ids compartidos sirve como referencia reproducible para estudiar sesgos de orden en modelos de lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 2.000 preguntas de test reservadas del dataset bev-decision-150K (no verificados):

| Métrica | open-jev | Azar | Etiqueta mayoritaria |
|---|---|---|---|
| Accuracy (todas las tareas) | 61,6% | 34,7% | – |
| Accuracy en opción múltiple | 61,3% | 26,3% | – |
| Accuracy en sí/no | 70,7% | 50,0% | 66,3% |
| ROC-AUC en sí/no | 0,714 | 0,5 | 0,5 |
| Accuracy en valoración (5 niveles) | 46,4% | 23,0% | 21,7% |
| Valoración dentro de ±1 nivel | 77,8% | – | – |
| MAE en valoración | 0,88 | – | – |
| Error de calibración esperado (ECE) | 0,043 | – | – |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,7 GB en pico durante el entrenamiento en bf16 con las 20 primeras capas de Qwen3-0.6B; en inferencia el consumo es inferior.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó en una RTX 3050 Laptop de 4 GB.
- Cabe en GPU de consumo: sí, en RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: el repositorio de GitHub proporciona el motor `open_jev` (clase `Predictor` y CLI `python -m open_jev predict`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a alternativas en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen3-0.6B (Apache 2.0, 0,6 mil millones de parámetros) y comparte la idea de opciones aisladas con position ids compartidos con el proyecto avbiswas/bev-train, del que también procede el dataset.

## Limitaciones y advertencias

- Los resultados provienen de una única semilla y de un presupuesto de entrenamiento reducido (20.000 preguntas, ~8% del split de train); entrenar con el split completo debería mejorar las cifras.
- Es exclusivamente en inglés y se entrenó solo con bev-decision-150K, por lo que su precisión sobre otros tipos de texto es desconocida.
- No genera texto: únicamente elige entre las opciones que se le proporcionan.
- Las entradas de más de 384 tokens pierden el fragmento central; las opciones se recortan a 48 tokens, lo que puede eliminar información relevante en opciones largas.
- El adaptador y la cabeza se publican bajo MIT, pero el modelo base Qwen3-0.6B se distribuye bajo Apache 2.0, cuyos términos deben respetarse al redistribuir.
- El repo de Hugging Face figura con 0 descargas y 0 likes, y los benchmarks están marcados como no verificados: conviene validar el comportamiento en el dominio propio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NarasimhaSaladi/open-jev
- Repositorio de código: https://github.com/NarasimhaSaladi/open-jev
- Configuración de entrenamiento: https://github.com/NarasimhaSaladi/open-jev/blob/main/configs/laptop.yaml
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/avbiswas/bev-decision-150K
- Proyecto de referencia: https://github.com/avbiswas/bev-train

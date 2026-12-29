# chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA

## Resumen

Inkling-2-Mini Typed Answer LoRA es un adaptador LoRA de investigación publicado por el usuario chris-lee-mc sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su propósito es inducir un comportamiento de "Sistema 1": el modelo responde de forma inmediata, sin texto de razonamiento previo, extrayendo la respuesta directamente de las probabilidades del siguiente token. Soporta tres tipos de pregunta: sí/no (denominada `noul` en el formato de petición), elección entre 2 y 10 opciones (`choice`) y puntuación sobre una escala ordenada de 2 a 10 niveles (`score`).

El adaptador continúa el entrenamiento de un adaptador anterior, One-Pass Answer LoRA, y está orientado a investigación sobre calibración de probabilidades, comparación entre respuestas rápidas y razonamiento escrito, y enrutamiento en cascada de respuestas dudosas hacia una pasada de razonamiento más lenta. El autor advierte explícitamente que no está pensado para decisiones críticas de seguridad, moderación o evaluación de personas sin revisión humana, ni para agentes o despliegue general.

El repositorio es de tipo PEFT (formato safetensors) con licencia Apache 2.0, sin afiliación con Thinking Machines Lab. No se dispone de información sobre el número de parámetros del adaptador ni sobre el tamaño del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB según la información disponible) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona un tamaño de descarga de 19.5 GB en MLX para el modelo cargado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre `thinkingmachines/Inkling-2-Mini`, manteniendo los pesos base congelados y añadiendo adaptadores entrenados. Las herramientas del autor (`merge_mlx.py`) gestionan 96 pesos de atención que se intercambian entre la versión base y la adaptada, lo que permite mantener un único modelo en memoria y activar o desactivar el adaptador según la necesidad. La inferencia se realiza en MLX (Apple Silicon) según el script `typed_answers.py` proporcionado.

Los datos de entrenamiento/calibración citados en la model card incluyen `google/civil_comments`, `nvidia/HelpSteer2`, `ybisk/piqa`, `allenai/social_i_qa`, `allenai/cosmos_qa` y `allenai/qasc`. El adaptador incorpora archivos de calibración (`calibration.json` por defecto y `calibration_preregistered.json`), lo que indica una etapa de calibración post-entrenamiento sobre las probabilidades emitidas. El autor referencia también el artículo arXiv 2406.073 en los tags. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Respuesta inmediata de tipo "Sistema 1" sin texto de razonamiento previo, leyendo la respuesta directamente de las probabilidades del siguiente token.
- Preguntas de sí/no (`noul`): devuelve la probabilidad de "sí".
- Preguntas de elección (`choice`): selecciona entre 2 y 10 opciones, devolviendo probabilidad por opción.
- Preguntas de puntuación (`score`): sitúa un elemento en una escala ordenada de 2 a 10 niveles, devolviendo el nivel esperado (contado desde 0) y probabilidad por nivel.
- Lectura de dos pasadas con las opciones en orden invertido para promediar log-probabilidades y mitigar la sensibilidad al orden.
- Calibración opcional de probabilidades mediante archivos JSON (por defecto calibra `choice` y `score`; la calibración pre-registrada calibra los tres tipos).
- Modo de comparación con el comportamiento base sin adaptador en un mismo modelo cargado (activación/desactivación del adaptador en caliente en MLX).
- Adecuado para investigación sobre calibración, sensibilidad al orden de opciones y enrutamiento en cascada hacia un pase de razonamiento lento.

## Casos de uso

- Investigación en calibración de probabilidades: el adaptador expone probabilidades por opción y por nivel que, tras aplicar `calibration.json`, permiten estudiar el error de calibración frente a datos etiquetados. El autor mide errores de calibración de 0.010 en elección general frente a 0.029 sin calibrar.
- Enrutamiento en cascada ("confident-first"): usar las probabilidades del adaptador para mantener respuestas con alta confianza y enviar las de baja confianza a una pasada de razonamiento más lenta del modelo base, reduciendo coste computacional en consultas fáciles.
- Clasificación rápida de textos: sobre `google/civil_comments` o preguntas de sí/no y elección, el adaptador permite etiquetar en una sola pasada sin cadena de razonamiento, útil para pipelines de triaje a gran escala donde la latencia importa.
- Evaluación de calidad de respuestas (scoring): usar el tipo `score` para asignar niveles en escalas 2-10 sobre `nvidia/HelpSteer2`, obteniendo una puntuación esperada y distribución por nivel para rankear respuestas candidatas.
- Investigación de sensibilidad al orden y al enunciado: ejecutar la misma pregunta con opciones en ambos órdenes (lecturas `reads=2`) y comparar diferencias, útil para estudiar sesgos posicionales y robustez de prompts.
- Preguntas de comprensión lectora con opciones: sobre PIQA, CosmosQA, QASC o Social IQa, el adaptador permite obtener probabilidades por opción como señal diagnóstica frente a la generación con razonamiento escrito del modelo base.

## Benchmarks y rendimiento

La model card no reporta tablas de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos de evaluación empírica que menciona el autor son:

| Dato reportado | Valor |
|---|---|
| Error medio en 100 preguntas sí/no con probabilidades conocidas | 11 puntos porcentuales; 18% de respuestas con error >20 puntos |
| Respuestas "sí" en 1,200 preguntas de negocio con plantillas (50% sí / 50% no) | 42.5% |
| Acierto en preguntas de negocio por tipo (alert odds / date rules / juicio de corrección) | 75.5% / 75.0% / 72.0% frente a ≥97.0% en los tres tipos más simples |
| Error de scoring frente a ratings humanos medios de HelpSteer2 | 0.193 (base: 0.195) |
| Error de calibración en elección general (con calibración de `choice`) | 0.010 (frente a 0.029 sin calibrar) |
| Error de calibración en HellaSwag (con calibración de `choice`) | 0.065 (frente a 0.025 sin calibrar) |
| Precisión sí/no en 1,200 preguntas de negocio con calibración personalizada desactivada / activada | 86.2% / 78.3% (diferencia +7.9 puntos; IC95% +5.9 a +10.0, con advertencia de que las preguntas comparten plantillas) |

## Requisitos de hardware

- Tamaño de descarga del modelo base en MLX: 19.5 GB en la primera carga según la model card.
- El adaptador LoRA por sí solo es de tamaño reducido (el repositorio aparece como 0.0 GB), pero la inferencia requiere cargar el modelo base completo.
- VRAM/RAM estimada para inferencia: no disponible detalladamente. El script permite limitar caché de MLX (`mx.set_cache_limit(2 * 1024**3)` = 2 GiB) para evitar crecimiento de memoria en ejecuciones largas.
- GPU recomendadas: no disponible. El script de referencia está implementado para Apple Silicon (MLX).
- Cabe en GPU de consumidor: no disponible.
- Opciones de despliegue conocidas: MLX en Apple Silicon mediante `typed_answers.py` y `merge_mlx.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor indica que el modelo se recarga en cada ejecución y recomienda agrupar muchas preguntas en una sola petición o mantener un modelo cargado con activación/desactivación del adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Typed Answer LoRA | Adaptador LoRA sobre Inkling-2-Mini | No disponible (adaptador de ~0 GB; base 19.5 GB MLX) | No disponible | apache-2.0 | HF: chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA; 26 descargas, 1 like |
| Inkling-2-Mini One-Pass Answer LoRA | Adaptador LoRA anterior sobre el mismo base | No disponible | No disponible | no disponible en la información | Recomendado por el autor para cascada (mejor probado en ese rol) |
| Inkling-2-Mini (base, sin adaptador) | Modelo base | No disponible | No disponible | no disponible en la información | Genera razonamiento escrito; referencia contra la que se compara el adaptador (score 0.195 frente a 0.193) |

Otros modelos comparables de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Probabilidades poco calibradas en el extremo bajo: en preguntas con plantilla cuyo texto indicaba 30% de probabilidad, la respuesta media de sí/no fue 8%; para 40% fue 14%. Si el texto declara explícitamente la probabilidad, debe leerse en código en lugar de confiar en el modelo.
- Sesgo hacia "no": en 1,200 preguntas con plantillas (50% sí / 50% no) dijo "sí" solo el 42.5% de las veces.
- Debilidad en preguntas que requieren cálculo: 75.5% en alert odds, 75.0% en date rules y 72.0% en juicio de corrección, frente a ≥97.0% en tipos simples.
- El scoring apenas mejora respecto a la base (0.193 frente a 0.195 de error sobre ratings humanos).
- La calibración no se transfiere de forma uniforme: mejora elección general (0.029 → 0.010) pero empeora HellaSwag (0.025 → 0.065). Debe verificarse sobre los datos propios.
- La calibración de sí/no está desactivada por defecto: activarla reduce la precisión de 86.2% a 78.3% con una diferencia significativa, aunque el autor advierte que las plantillas compartidas pueden estrechar el intervalo de confianza.
- Uso prohibido por el autor: decisiones críticas de seguridad, moderación o evaluación de personas sin revisión humana, agentes y despliegue general.
- No afiliado ni respaldado por Thinking Machines Lab (proyecto de investigación independiente).
- Licencia Apache 2.0: permite uso comercial según los términos estándar, pero las restricciones de uso declaradas por el autor deben respetarse como guía de buenas prácticas.
- Idiomas soportados: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA
- Adaptador anterior (One-Pass Answer LoRA): https://huggingface.co/chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2406.073
- Datasets de entrenamiento/calibración citados: https://huggingface.co/datasets/google/civil_comments, https://huggingface.co/datasets/nvidia/HelpSteer2, https://huggingface.co/datasets/ybisk/piqa, https://huggingface.co/datasets/allenai/social_i_qa, https://huggingface.co/datasets/allenai/cosmos_qa, https://huggingface.co/datasets/allenai/qasc

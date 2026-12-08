# bthe0/switchyard-decider

## Resumen

switchyard-decider es un modelo de clasificación de texto derivado de `answerdotai/ModernBERT-large` mediante fine-tuning, desarrollado por el usuario bthe0. Su función no es generar texto, sino puntuar la dificultad de una petición dirigida a un asistente de programación, de forma que un router local de LLM pueda decidir si la consulta se envía a un modelo de gama media más barato o a un modelo frontera más caro. El modelo devuelve una probabilidad calibrada de que el modelo de gama media pueda resolver la petición.

La versión 1.2 reporta un AUC de 0,9794 sobre un conjunto de validación congelado de 200 filas diseñado para evitar atajos por longitud, frente al 0,8396 de la versión 1.1, y un AUC de 0,8966 sobre el conjunto de validación val2. La latencia es de 62,8 ms de mediana extremo a extremo en un Apple M4 Max con MPS. El modelo tiene 395.838.471 parámetros y un tamaño de repositorio de 1,6 GB.

Es relevante porque aborda un problema de ingeniería de costes en producción: enrutar tráfico de asistentes de código según dificultad estimada permite reducir gasto en modelos frontera sin degradar la calidad percibida. Se distribuye con licencia Apache 2.0 y está pensado exclusivamente para prompts en inglés de asistentes de programación y chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) con cabeza de clasificación de 7 logits |
| Parametros totales | 395.838.471 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 768 tokens en entrenamiento; en v1.2 se aplica recorte cabeza+cola (primeros 384 + últimos 384) para entradas más largas |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~792 MB en fp16), más `config.json`, `tokenizer.json`, `tokenizer_config.json` y `calib.npz` |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atención de longitud completa, y le añade una cabeza de clasificación que emite siete logits: tres para dificultad derivada de arena (fácil, medio, difícil), tres para dificultad según jueces LLM (fácil, medio, difícil) y uno para la puntuación gold de los profesores del modelo de decisión. La puntuación de dureza combina el percentil medio de las cabezas de arena y juez con el logit gold negado, y se mezcla por rangos con una sonda ridge sobre el embedding CLS+media de los estados ocultos finales. El archivo `calib.npz` contiene los arrays de referencia que mapean la dureza a una distribución de salida objetivo para que los umbrales existentes del router mantengan la misma proporción de tráfico.

El entrenamiento usó aproximadamente 153.000 prompts de WildChat-1M, LMArena arena-human-preference-140k, OpenAssistant oasst2, Magicoder-Evol-Instruct-110K, CodeFeedback-Filtered-Instruction, SWE-bench, SWE-Gym y SWE-rebench, con etiquetas de resultados de batallas de arena, jueces LLM (Claude Haiku, GPT-6-luna) y modelos de decisión de OpenRouter. La versión 1.0 se entrenó con lr 3e-5, longitud máxima 768, bf16 y una sola RTX 5070 Ti, con checkpoint en el paso 3.600 y weight soup greedy. La versión 1.1 añadió la sonda ridge. La versión 1.2 se reajustó desde los pesos de 1.1 con 1 época a lr 1e-5 sobre 20.000 filas de replay y 4.653 filas de aumento que preserva etiquetas, cubriendo peticiones fáciles envueltas en logs largos, JSON o código pegado, preguntas difíciles escuetas y pares emparejados. El reajuste de la sonda ridge se hizo sin peso de aumento. El entrenamiento de 1.2 tardó unos 45 minutos en una RTX 5070 Ti.

## Capacidades

- Clasificación de dificultad de peticiones de asistente de programación y chat, con salida de probabilidad calibrada de que un modelo de gama media resuelva la petición.
- Emisión de siete logits con semántica diferenciada (arena, juez LLM y gold), que permiten análisis secundarios además del score final.
- Manejo de entradas largas mediante recorte cabeza+cola (primeros 384 y últimos 384 tokens) en la versión 1.2.
- Integración con servidor HTTP propio (`switchyard-decider-serve`) con endpoint `/v1/systemone` que acepta estado de conversación con `opening_task` y `latest_follow_up`.
- Uso directo con `transformers` y `numpy` mediante `AutoModelForSequenceClassification`.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés; no evaluado fuera de prompts en inglés.

## Casos de uso

- Enrutamiento de costes en asistentes de código: el modelo puntúa cada petición entrante y el router envía las de menor dureza a un modelo de gama media y las de mayor dureza a un modelo frontera, reduciendo el gasto en inferencia sin degradar la calidad en tareas complejas.
- Puerta de calidad en pipelines de CI/CD: antes de invocar un modelo caro para revisar un parche o explicar un fallo, el clasificador decide si basta un modelo ligero, con latencias de decenas de milisegundos que no bloquean el pipeline.
- Priorización de colas de soporte técnico: las peticiones clasificadas como difíciles se enrutan a agentes humanos o a modelos avanzados, mientras que las triviales se resuelven automáticamente con modelos económicos.
- Filtrado de tráfico en plataformas de chat con múltiples modelos: el score calibrado permite mantener la proporción de tráfico por nivel de servicio ajustando umbrales sobre la distribución de salida, sin reentrenar el router.
- Monitorización y analítica de dificultad: los siete logits permiten estudiar la composición de las peticiones recibidas (fáciles, medias, difíciles) y detectar cambios en la distribución de carga.
- Despliegue en hardware de consumo: con 396 millones de parámetros y latencia de 62,8 ms de mediana en un M4 Max, puede ejecutarse localmente en estaciones de desarrollo o en servidores modestos como paso previo al enrutamiento.
- Evaluación de currículos de entrenamiento: la señal de dureza puede usarse para muestrear o ponderar datos en la construcción de datasets de instrucciones de código.

## Benchmarks y rendimiento

Los datos disponibles comparan la versión 1.2 con la 1.1 sobre un holdout congelado de 200 filas (35 de cada categoría short_easy, short_hard, long_easy y long_hard, 20 pares emparejados y 20 filas borderline), con sha256 `967dc16e4d61e90ed14a1f4c048a14be285264f8193a1b14b211a87ed6c61357`, sin coincidencias exactas ni casi duplicados frente a los conjuntos de entrenamiento, aumento, dev-aug y fresh100. La longitud por sí sola obtiene AUC 0,5065 en ese holdout, por lo que no separa las clases.

| Metrica | v1.1 | v1.2 |
|---|---|---|
| AUC en holdout congelado (200 filas) | 0,8396 | 0,9794 |
| AUC en val2 | 0,8952 | 0,8966 |
| Latencia p50 extremo a extremo (Apple M4 Max MPS) | no disponible | 62,8 ms |

Candidatos evaluados durante la selección de v1.2 (val2 / dev-aug): r5 0,8936 / 0,9463; r10 0,8968 / 0,9483; r20 0,8987 / 0,9505; r10ht 0,8966 / 0,9576 (elegido). La regla de selección se fijó antes de calcular métricas del holdout: mayor AUC dev-aug entre ejecuciones con val2 AUC ≥ 0,8902. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp16 para los pesos (792 MB), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 5070 Ti (usada en entrenamiento), Apple M4 Max con MPS (62,8 ms p50), cualquier GPU consumer moderna; también funciona en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en todas las GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` con PyTorch, servidor HTTP propio `switchyard-decider-serve` (puerto configurable, por defecto 4126), y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia y throughput: 62,8 ms p50 extremo a extremo en Apple M4 Max MPS; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento por dificultad en la documentación proporcionada. Como referencia estructural, el modelo base es `answerdotai/ModernBERT-large`, del que hereda arquitectura y tokenizador, pero no se han publicado comparativas directas con otros clasificadores de enrutamiento.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| switchyard-decider | 395,8 M | 768 tokens (recorte cabeza+cola) | Clasificación de dificultad para enrutamiento | Apache 2.0 | Hugging Face y GitHub |
| answerdotai/ModernBERT-large | no disponible en la información | no disponible en la información | Encoder base | no disponible en la información | Hugging Face |
| Alternativas de enrutamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un clasificador de propósito general: solo se ha evaluado con prompts en inglés de asistentes de programación y chat, y su uso fuera de ese dominio no está validado.
- La versión 1.2 requiere el recorte cabeza+cola del código 1.2 (`switchyard_decider/serve.py`, paquete 1.2.0); servir estos pesos con el servidor 1.1, que conserva solo los primeros 768 tokens, produce resultados incorrectos.
- Riesgo de sesgo derivado de las fuentes de etiquetado: resultados de batallas de arena, jueces LLM concretos (Claude Haiku, GPT-6-luna) y modelos de decisión de OpenRouter, lo que puede heredar sus preferencias y sesgos.
- Riesgo de alucinación en el sentido de calibración: el score es una estimación probabilística y puede fallar en peticiones atípicas, borderline o con formatos no vistos durante el entrenamiento.
- Limitación de contexto: las entradas se truncan a 768 tokens en entrenamiento; en 1.2 el recorte cabeza+cola mitiga pero no elimina la pérdida de información en textos muy largos.
- El holdout de evaluación tiene solo 200 filas, por lo que las métricas tienen intervalos de confianza amplios pese a los valores reportados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 48 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy temprana y escasa validación externa.
- Dependencia de `calib.npz` para la calibración: omitir o modificar los arrays de referencia altera la semántica del score y rompe la correspondencia con los umbrales del router.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bthe0/switchyard-decider
- Repositorio de código: https://github.com/bthe0/switchyard-decider
- Release v1.2: https://github.com/bthe0/switchyard-decider/releases/tag/v1.2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large

# jinzijie-bupt/deixis-pointer-vlabench

## Resumen

Deixis pointer VLABench es un modelo de grounding visual especializado en robótica, desarrollado por jinzijie-bupt (Zijie Jin y colaboradores) a partir de un ajuste fino completo de Qwen/Qwen3-VL-4B-Instruct. Su función es señalar, sobre el primer fotograma de una escena de VLABench, las coordenadas normalizadas (x, y) en una rejilla 0-1000 del objeto que debe recogerse y, cuando la tarea lo exige, del punto donde debe colocarse. No genera acciones de robot: un policy separado (X-VLA o π0.5) consume esos dos puntos para ejecutar la manipulación.

El modelo responde a un problema concreto de la investigación en robots guiados por lenguaje: las instrucciones contrafactuales (cambios de identidad de objeto, relaciones espaciales y negación) degradan la selección de objetivo en policies end-to-end. Deixis separa la localización del control y logra una precisión de pick del 92,3 % en el test contrafactual de VLABench. Tiene 4.437.815.808 parámetros (aproximadamente 4,4 B), formato safetensors, licencia Apache 2.0 y está publicado en diciembre de 2026.

Es relevante ahora porque demuestra que un pointer de 4,4 B puede mantener la localización correcta mientras el policy falla, convirtiendo el grounding visual en un módulo independiente y auditable. El repositorio ocupa 8,9 GB y las descargas y likes registrados en el Hub son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL (image-text-to-text), ajuste fino completo de Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.815.808 (aproximadamente 4,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 8,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa una imagen y texto en un único mensaje de usuario. La entrada es una imagen RGB frontal de 512 × 512 píxeles seguida del texto de la instrucción, y la salida es un par de enteros `(x, y)` en coordenadas normalizadas 0-1000 (x crece hacia la derecha, y hacia abajo). La conversión a píxel central se hace con `n / 1000 * lado - 0.5`, usando el ancho para x y el alto para y. La generación en el script de referencia usa decodificación greedy con un límite de 24 tokens nuevos por rol.

El entrenamiento parte del checkpoint de negación en inglés antes de reformular, sobre un conjunto de 114.283 consultas etiquetadas que mezcla datos de LIBERO y VLABench. El 12 % corresponde a picks relacionales de VLABench y el 2 % a sus etiquetas de place. Los objetivos de VLABench son los píxeles de máscara más alejados del borde; las etiquetas de LIBERO usan centroides de máscara del simulador, desplazados sobre la máscara si es necesario. Se actualizan los 4,4 B parámetros durante 3.000 pasos con AdamW (β = 0,9 y 0,95), batch de 32 y cómputo en bf16 con pesos maestros en fp32. El learning rate hace warmup de 100 pasos hasta 1e-5 y sigue un schedule coseno hasta cero; el encoder de visión usa 0,2 veces esa tasa.

## Capacidades

- Grounding visual de un solo fotograma: devuelve un punto `(x, y)` en rejilla 0-1000 para el objeto a recoger.
- Localización del destino: devuelve un segundo punto para el lugar donde depositar el objeto recogido.
- Comprensión de instrucciones contrafactuales: cambios de identidad de objeto, relaciones espaciales y negación.
- Procesamiento de imagen y texto en una sola petición conversacional (pipeline image-text-to-text).
- Resolución de instrucciones en inglés.
- Salida estructurada como par de enteros sobre la rejilla normalizada 0-1000.
- No incluye tool calling, function calling, planificación de agentes, visión 3D, audio ni modo de razonamiento extendido (etiquetas think) según la información disponible.

## Casos de uso

- Localización de objetivo en manipulación robótica simulada: se pasa el fotograma frontal del primer paso y la instrucción de la tarea; el punto de pick se mantiene fijo durante todo el episodio y alimenta a un policy como X-VLA o π0.5.
- Selección de objeto y destino en tareas de pick-and-place: se ejecutan por separado las consultas de pick y place para obtener el objeto y su destino con dos puntos normalizados.
- Evaluación de robustez contrafactual de policies: el modelo sirve como ground truth de localización en pruebas con cambios de identidad, relaciones y negación, y permite medir si el fallo está en el grounding o en el control.
- Generación de etiquetas de grounding para nuevos episodios: con `front.png` y el texto de la instrucción, el script `scripts/point.py` dibuja un overlay para revisar los puntos antes de entrenar o evaluar otro policy.
- Auditoría de datos de VLABench y LIBERO: los puntos devueltos pueden contrastarse con las máscaras del simulador, ya que las etiquetas de entrenamiento derivan de esas máscaras.
- Conjunto de pruebas para pipelines de robótica guiada por lenguaje: como el modelo solo devuelve dos puntos y no secuencias de movimiento, se integra en un pipeline donde el policy consume coordenadas y el evaluador registra aciertos de máscara en el primer fotograma.
- Monitorización de escenas de pick-and-place en simulación antes de desplegar un policy: el overlay permite inspección visual humana barata de los puntos propuestos.

## Benchmarks y rendimiento

Test contrafactual de VLABench (cinco primitivas; cambios de identidad, relaciones y negación). La precisión de pick usa aciertos de máscara del primer fotograma con X-VLA; el resto de filas informan de finalización de tarea.

| Test | Ambas semillas 0 | Pooled |
|---|---:|---:|
| X-VLA | 26/300 (8,7 %) | 103/900 (11,4 %) |
| π0.5 | 55/300 (18,3 %) | 129/900 (14,3 %) |
| Pick sobre el objetivo, X-VLA | 277/300 (92,3 %) | 831/900 (92,3 %) |

Cada fracción cuenta éxitos sobre episodios salvo la fila que especifica acierto de punto. La columna de semilla empareja este pointer con la semilla 0 del policy; el pool del artículo mantiene este pointer fijo y combina tres semillas de policy.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; con 4.437.815.808 parámetros, el peso en bf16 ronda los 8,9 GB (tamaño del repo) y en fp16 lo mismo, más overhead de activaciones y del encoder de visión.
- GPU recomendadas: no disponibles en la información proporcionada. El script oficial requiere Transformers y CUDA.
- Cabe en GPU de consumo: no confirmado en la información; por tamaño de pesos sería viable en GPUs con 16 GB o más en bf16, pero no hay dato oficial.
- Opciones de despliegue: Transformers con CUDA mediante el script `scripts/point.py` del repositorio Deixis; no se documentan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints del Hub, sin detalle de latencia.
- Latencia y throughput: no disponibles; el script limita la generación a 24 tokens nuevos por rol con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis pointer VLABench | 4,4 B | No disponible | 92,3 % de pick sobre objetivo (831/900) en test contrafactual VLABench | Apache 2.0 | Hugging Face, safetensors, Transformers |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4 B clase | No disponible | No disponible en este test | No disponible en la información | Hugging Face |
| X-VLA (policy, no pointer) | No disponible | No disponible | 8,7 % con semilla 0 / 11,4 % pooled en el mismo test | No disponible en la información | No disponible en la información |
| π0.5 (policy, no pointer) | No disponible | No disponible | 18,3 % con semilla 0 / 14,3 % pooled en el mismo test | No disponible en la información | No disponible en la información |

Los dos últimos son policies consumidores de los puntos, no pointers alternativos; se incluyen porque son la referencia directa del test publicado. No se conocen en la información proporcionada otros pointers de grounding visual comparables de la misma categoría.

## Limitaciones y advertencias

- Símbolos pequeños impresos en tarjetas o fichas son difíciles de resolver; puede fallar la localización en escenas con texto o iconos diminutos.
- Un punto correcto no garantiza una sujeción estable: el modelo no predice ángulo de agarre ni secuencia de movimiento.
- En el test contrafactual, solo π0.5 mejora la finalización global; X-VLA pierde éxito en las instrucciones originales. Los resultados no implican mejora universal al añadir el pointer.
- Los experimentos se limitan a escenas simuladas de pick-and-place; no hay evidencia publicada en robots reales en la información disponible.
- Entrada limitada a inglés (`language: en`); no se declara soporte multilingüe.
- Entrada de imagen fija a 512 × 512 píxeles en el procedimiento documentado; no se especifica comportamiento con otras resoluciones.
- Contexto máximo no documentado.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso; no consta ninguna restricción adicional en la información proporcionada.
- Solo devuelve puntos en rejilla 0-1000; requiere un policy externo para control robótico y revisión del overlay antes de usarlo.
- El estado del repositorio en el Hub es reciente y con 0 descargas y 0 likes; no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-vlabench
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio GitHub: https://github.com/jinzijie-bupt/Deixis
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper (arXiv preprint, 2026): "Deixis: Following Counterfactual Robot Instructions through Two Points", Zijie Jin, Shuai Zhao, Chaomin Huang, Haoran Tao, Tianchi Xu, Changyue Shi, Yufeng Zhang, Jianguo Qiu (sin enlace directo disponible en la información)

# jinzijie-bupt/deixis-pointer-three-bowls

## Resumen

Deixis pointer three-bowls es un modelo de visión-lenguaje especializado en "deixis" robótica: dado un frame RGB frontal y una instrucción en inglés, devuelve un punto `(x, y)` en coordenadas normalizadas 0-1000 que señala el objeto a recoger o el lugar donde colocarlo. Es un ajuste fino completo de Qwen3-VL-4B-Instruct desarrollado por el autor jinzijie-bupt, con 4.437.815.808 parámetros y licencia Apache 2.0.

El modelo resuelve un problema concreto de manipulación robótica: cuando hay varios objetos visualmente idénticos (en este caso, tres cuencos negros indistinguibles), el puntero debe elegir el correcto aplicando relaciones espaciales extraídas de la instrucción. La salida son dos puntos independientes (pick y place) que luego consume una política LIBERO separada para generar las acciones del robot.

Su relevancia radica en el enfoque de descomposición: separar la localización visual (este modelo) de la planificación motora (política externa), lo que permite reutilizar el puntero con distintas políticas y evaluar la comprensión de instrucciones con negaciones y conjunciones de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-4B-Instruct, vision-language) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ajuste usa bf16 con pesos maestros fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 8,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct y se somete a un ajuste fino completo de sus aproximadamente 4,4B parámetros durante 3.000 pasos con AdamW (β = 0,9 y 0,95), batch size 32, cálculo en bf16 con pesos maestros en fp32 y una tasa de aprendizaje con warmup de 100 pasos hasta 1e-5 seguida de un decaimiento coseno hasta cero. El codificador de visión usa 0,2 veces esa tasa de aprendizaje.

El conjunto de entrenamiento contiene 114.766 consultas etiquetadas. La mezcla asigna un 82 % a la mezcla inglesa de negaciones antes de reformular (filtrada por relación y landmark), un 15 % a picks sobre la escena de tres cuencos y un 3 % a las etiquetas de place correspondientes. Además, 2.412 escenas adicionales usan relaciones simples. Las etiquetas de LIBERO se obtienen como centroides de las máscaras del simulador, desplazándolas sobre la máscara si es necesario.

El contrato de entrada es estricto: el procesador recibe una imagen de 512 × 512 antes del texto en un único mensaje de usuario, y las consultas de pick y place se envían por separado. La primera coordenada crece hacia la derecha y la segunda hacia abajo; para convertir el entero `n` a centro de píxel se aplica `n / 1000 * side - 0.5`. La inferencia de referencia usa decodificación voraz con un límite de 24 tokens nuevos por rol. En LIBERO es necesario rotar 180 grados la imagen cruda del simulador antes de usarla, y aplicar la regla de los tres cuencos del repositorio en la evaluación reformulada, que transforma una conjunción negada en "el cuenco negro que no es R1 y R2 a la vez".

## Capacidades

- Generación de texto multimodal orientada a grounding visual: devuelve coordenadas `(x, y)` sobre la imagen en una rejilla 0-1000.
- Localización de objetos a recoger (pick) según una instrucción en inglés.
- Localización de destinos (place) donde debe colocarse el objeto recogido.
- Comprensión de relaciones espaciales y de combinaciones de dos relaciones (aunque con limitaciones, ver advertencias).
- Resolución de referencias ambiguas entre objetos visualmente idénticos mediante descripciones de relación.
- Formato de salida altamente restringido: un único par de enteros, apto para parseo directo por un pipeline de robótica.
- No incluye tool calling, function calling ni razonamiento agente multistep formal; es un puntero de propósito único.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Selección de objeto en escenas con ambigüedad visual: cuando varios objetos son idénticos, el modelo aplica las relaciones espaciales de la instrucción ("el cuenco negro que no es ni el izquierdo ni el central") para devolver el punto de recogida.
- Integración como módulo perceptivo en una pila de manipulación robótica: en LIBERO, el punto de pick se pasa a una política (X-VLA o π0.5) que genera las acciones; la separación permite sustituir la política sin reentrenar el puntero.
- Etiquetado automático de demostraciones: dado un dataset de episodios simulados con instrucciones en inglés, el modelo puede generar pseudo-etiquetas de punto para entrenar o filtrar trayectorias.
- Evaluación aislada de comprensión de negaciones: los experimentos de tres cuencos comparan "as written" frente a "restating", permitiendo medir cuánto degrada la comprensión cuando la instrucción contiene negaciones complejas.
- Aplicaciones de pick-and-place con drones o brazos en entornos simulados: el pipeline completo permite ejecutar tareas de manipulación con instrucciones en lenguaje natural en el orden de decenas de segundos por episodio simulado.
- Investigación sobre descomposición de tareas: servir como línea base para comparar punteros especializados frente a modelos generalistas de visión-lenguaje en tareas de grounding.

## Benchmarks y rendimiento

Resultados publicados por el autor en el test de tres cuencos (1.080 instrucciones sobre 270 estados de test):

| Metrica | Resultado |
|---|---|
| Primer pick correcto, con restating | 59,4 % |
| Primer pick correcto, as written | 50,2 % |

Rendimiento en bucle cerrado con la evaluación reformulada (cada semilla de política ejecuta los mismos 360 episodios sobre 90 estados):

| Test | Ambas semillas (semilla 0) | Agrupado |
|---|---|---|
| X-VLA | 83/360 (23,1 %) | 222/1.080 (20,6 %) |
| π0.5 | 101/360 (28,1 %) | 274/1.080 (25,4 %) |

Las fracciones cuentan éxitos sobre episodios salvo que la fila especifique acierto de punto. La columna de semilla empareja este puntero con la semilla 0 de la política; la agrupación del artículo mantiene el puntero fijo y combina tres semillas de política. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos bf16, aproximadamente 8,9 GB de pesos más overhead del procesador de imagen; en torno a 10-12 GB. La cuantización a 8 bits o 4 bits reduciría el requisito a ~5 y ~3 GB respectivamente, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o cualquier GPU con ≥12 GB de VRAM para bf16; RTX 4090 (24 GB) cabe con holgura en bf16.
- ¿Cabe en consumer GPU?: sí, en tarjetas con 12 GB o más en bf16; en GPUs de 8 GB no está garantizado y no se ofrecen cuantizaciones oficiales.
- Opciones de despliegue: inferencia con Transformers y CUDA mediante el script de referencia del repositorio (`scripts/point.py`); el tag `endpoints_compatible` del Hub permite uso vía Inference API de Hugging Face. Los datos sobre vLLM, llama.cpp, Ollama o TGI no están disponibles en la información proporcionada.
- Latencia y throughput: no disponibles; la model card menciona decodificación voraz con límite de 24 tokens nuevos, pero no publica tiempos por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis pointer three-bowls | 4,44B | no disponible | 59,4 % pick correcto (restating) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-VL-4B-Instruct (base) | ~4,4B | no disponible | no evaluado en la tarea de tres cuencos | Apache 2.0 | Hugging Face |
| X-VLA (política LIBERO) | no disponible | no disponible | 23,1 % episodios (semilla 0) | no disponible | no disponible |
| π0.5 (política LIBERO) | no disponible | no disponible | 28,1 % episodios (semilla 0) | no disponible | no disponible |

X-VLA y π0.5 se incluyen porque son las políticas evaluadas en el artículo junto a este puntero; no son alternativas directas al puntero sino consumidores de su salida. No se dispone de datos sobre otros modelos de grounding con la misma especialización.

## Limitaciones y advertencias

- Las instrucciones que combinan dos relaciones siguen siendo difíciles; incluso con restating, el pick correcto solo llega al 59,4 %.
- Un primer punto correcto no garantiza que la política consiga el agarre o la colocación: el éxito end-to-end en simulación está entre el 20 % y el 28 %.
- Los experimentos se limitan a escenas simuladas de pick-and-place; no hay evidencia de transferencia a robots reales.
- La salida son solo dos puntos: no describe ángulo de agarre, secuencia de movimiento ni trayectoria.
- Requiere imagen rotada 180 grados en LIBERO y la regla de reformulación de negaciones para replicar los resultados; sin esos preprocesamientos el comportamiento cambia.
- Idioma limitado a inglés; posibles sesgos heredados de los datos de simulación y de Qwen3-VL-4B-Instruct (composición de escenas, iluminación sintética, vocabulario robótico acotado).
- Riesgo de alucinación de coordenadas plausible: el modelo puede devolver un punto bien formado pero fuera del objeto, especialmente con instrucciones ambiguas o sin landing landmarks.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se ha entrenado sobre escenas y etiquetas derivadas de LIBERO; los activos del simulador y las demostraciones originales se distribuyen por separado y conviene revisar sus licencias antes de reutilizarlos.
- Modelo con 0 descargas y 0 likes en el Hub: no hay validación comunitaria ni issues publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-three-bowls
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis

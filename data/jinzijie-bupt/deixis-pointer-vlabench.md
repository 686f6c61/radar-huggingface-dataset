# jinzijie-bupt/deixis-pointer-vlabench

## Resumen

Deixis pointer VLABench es un modelo de visión-lenguaje especializado en localización visual (visual grounding) para robótica, desarrollado por jinzijie-bupt. Se trata de un fine-tune completo de Qwen3-VL-4B-Instruct (4.437.815.808 parámetros) que, dada una instrucción en lenguaje natural y una imagen RGB frontal de un entorno simulado, devuelve las coordenadas normalizadas (0-1000) del punto donde hay que coger un objeto y, cuando procede, del punto donde hay que depositarlo. Un policy de VLABench independiente es el encargado de traducir esos dos puntos en acciones del robot.

El modelo resuelve el problema de la deixis en instrucciones robóticas: instrucciones con referencias relacionales, negaciones y cambios de identidad de objeto que requieren localizar el referente correcto en la primera fase de una tarea de pick-and-place. Su relevancia radica en que desacopla la comprensión del lenguaje y la escena (el pointer) de la ejecución motora (el policy), de modo que un único pointer puede combinarse con policies distintos como X-VLA o π0.5.

El entrenamiento se realizó sobre 114.283 consultas etiquetadas mezclando datos de LIBERO y VLABench, con 3.000 pasos de ajuste completo de todos los parámetros. El modelo se publica bajo licencia Apache 2.0 y está orientado exclusivamente a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de visión-lenguaje (familia Qwen3-VL, variante qwen3_vl; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 8,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, una arquitectura transformer multimodal que procesa imagen y texto en un único mensaje de usuario; el processor recibe una imagen de 512 × 512 píxeles antes del texto. El ajuste es completo: se actualizan los 4.400 millones de parámetros durante 3.000 pasos con AdamW (β = 0,9 y 0,95), batch size 32, cálculo en bf16 con pesos maestros en fp32, warmup de 100 pasos hasta una tasa de aprendizaje de 1e-5 y schedule coseno hasta cero. El encoder de visión usa 0,2 veces esa tasa. El modelo se entrena continuando desde el checkpoint de negación en inglés antes del reformulado de instrucciones.

El conjunto de entrenamiento contiene 114.283 consultas etiquetadas que mezclan datos de LIBERO y VLABench. El 12 % corresponde a picks relacionales de VLABench y el 2 % a sus etiquetas de place. Los objetivos de VLABench son los píxeles de máscara más alejados del borde; las etiquetas de LIBERO usan centroides de máscara del simulador, desplazados a la máscara si es necesario. La inferencia recomendada usa decodificación greedy con un límite de 24 tokens nuevos por rol y produce un par entero (x, y) en una rejilla 0-1000, donde la primera coordenada crece hacia la derecha y la segunda hacia abajo. La conversión a píxel se realiza con `n / 1000 * lado - 0.5`.

## Capacidades

- Localización visual (visual grounding): devuelve un punto (x, y) normalizado sobre la imagen para "pick" y otro para "place".
- Comprensión de instrucciones relacionales, negaciones y cambios de identidad de objeto (pruebas contrafactuales de VLABench).
- Procesamiento image-text-to-text: recibe imagen RGB frontal más texto y genera la respuesta en texto con las coordenadas.
- Integración como componente pointer en pipelines de robótica con un policy separado (X-VLA, π0.5) que genera las acciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo genera una única pareja de puntos por consulta.
- Capacidades multilingües: solo inglés.
- Capacidad especial: formato de salida restringido a un par de enteros (x, y), con decodificación greedy recomendada.

## Casos de uso

- Localización de objeto en pick-and-place simulado: dado el frame RGB inicial y la instrucción de la tarea, el modelo devuelve el punto del objeto a coger; se fija durante todo el episodio y se pasa al policy de VLABench para generar la trayectoria.
- Localización del destino (place): con la misma imagen inicial y la instrucción, se ejecuta la consulta de "place" en paralelo a la de "pick" para obtener el punto donde depositar el objeto; aplicable a tareas como "add condiment" y "select drink".
- Evaluación de instrucciones contrafactuales: el modelo sirve para medir la robustez de un pipeline robótico ante cambios de identidad de objeto, relaciones y negaciones, comparando el acierto de pick en la máscara del objetivo.
- Sustitución de un módulo de grounding en un stack existente: al devolver coordenadas en rejilla 0-1000 y pixel centres mediante una fórmula documentada, puede integrarse en cualquier policy que acepte puntos objetivo sin reentrenar el policy.
- Análisis de fallos de agarre: al separar la localización (pointer) de la ejecución (policy), permite diagnosticar si un fallo de tarea se debe a un punto erróneo o a una mala planificación motora.
- Prototipado de nuevas instrucciones en entornos LIBERO/VLABench: se puede lanzar el script `scripts/point.py` con una imagen propia y una instrucción para generar una superposición (`points.png`) y revisar visualmente los puntos antes de usarlos con un policy.

## Benchmarks y rendimiento

Prueba contrafactual de VLABench (a cinco primitivas, con cambios de identidad de objeto, relaciones y negación). La precisión de pick se mide como impactos en la máscara del objetivo en el primer frame producidos por X-VLA; el resto de filas reportan finalización de tarea. Ambos policies usan este pointer en las tres semillas de policy.

| Test | Both seeds 0 | Pooled |
|---|---:|---:|
| X-VLA | 26/300 (8,7 %) | 103/900 (11,4 %) |
| π0.5 | 55/300 (18,3 %) | 129/900 (14,3 %) |
| Pick on target, X-VLA | 277/300 (92,3 %) | 831/900 (92,3 %) |

Cada fracción cuenta aciertos por episodio, salvo la fila "Pick on target, X-VLA", que especifica un impacto de punto. La columna "Both seeds 0" empareja este pointer con la semilla 0 del policy; el pool del paper mantiene el pointer fijo y combina tres semillas de policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la información proporcionada; con 4.437.815.808 parámetros en bf16, el peso ronda los 8,9 GB y el repo ocupa 8,9 GB, por lo que se requiere una GPU con capacidad suficiente para los pesos más las activaciones de la torre de visión y el contexto de imagen.
- GPU recomendadas: no disponible en la información proporcionada; la inferencia documentada se realiza con Transformers y CUDA.
- ¿Cabe en GPU de consumo?: no disponible en la información proporcionada.
- Opciones de despliegue: Transformers con CUDA (script `scripts/point.py` del repositorio Deixis); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada; la decodificación utilizada es greedy con un límite de 24 tokens nuevos por rol.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jinzijie-bupt/deixis-pointer-vlabench | 4.437.815.808 | No disponible | Pointer de pick/place en VLABench; pick on target 92,3 % (831/900) | Apache 2.0 | Hugging Face (44 descargas, 1 like) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4.437.815.808 | No disponible | Modelo generalista image-text-to-text; no es un pointer de robótica | Apache 2.0 (según el modelo base, no confirmado en la información disponible) | Hugging Face |
| Policies X-VLA / π0.5 | No disponible | No disponible | Generación de acciones; en la prueba contrafactual, finalización de tarea 11,4 % y 14,3 % respectivamente con este pointer | No disponible | No disponible |

La comparación con otros pointers de robótica específicos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Símbolos impresos pequeños en tarjetas o fichas resultan difíciles de localizar.
- Un punto correcto no garantiza un agarre estable; el par de puntos no describe ángulo de agarre ni secuencia de movimiento.
- En la prueba contrafactual, solo π0.5 mejora la finalización global; X-VLA pierde éxito en instrucciones originales.
- Los experimentos se realizan en escenas simuladas de pick-and-place; no se reporta validación en robots reales.
- Solo se publican resultados en inglés; el modelo está entrenado exclusivamente con datos en inglés.
- El uso previsto es como pointer de un pipeline con un policy separado; no debe interpretarse como un modelo de control motor.
- Riesgo de alucinación en la salida de coordenadas: el modelo devuelve siempre un par (x, y) entero, por lo que se recomienda revisar la superposición `points.png` antes de pasar los puntos al policy.
- Licencia Apache 2.0 permite uso comercial; los assets del simulador y las demostraciones robóticas originales se distribuyen por separado (verificar sus licencias).
- Fecha de creación del repo: 2026-12-29; modelo muy reciente (actualizado 2026-12-30) y con bajo número de descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-vlabench
- Repositorio Deixis (instalación e inferencia): https://github.com/jinzijie-bupt/Deixis
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Paper Deixis (arXiv:2612.46275): https://arxiv.org/abs/2612.46275
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct

# jinzijie-bupt/deixis-pointer-base

## Resumen

Deixis pointer base es un modelo de visión-lenguaje especializado en *deixis* visual para robótica: localiza en una imagen el punto exacto de un objeto que debe recogerse (*pick*) y el punto de destino donde debe colocarse (*place*) a partir de una instrucción en lenguaje natural. Lo desarrolla jinzijie-bupt (Zijie Jin y colaboradores) y es un ajuste fino completo de Qwen3-VL-4B-Instruct, con 4.437.815.808 parámetros totales.

El modelo resuelve un problema concreto en robótica de manipulación: convertir instrucciones como «coge el ramekin y déjalo en el plato» en coordenadas de imagen sobre las que un policy separado (X-VLA, π0.5) genera acciones motoras. Devuelve pares de enteros (x, y) en una rejilla normalizada 0-1000, no ángulos de agarre ni secuencias de movimiento.

Su relevancia actual radica en que se distribuye como modelo abierto con licencia Apache 2.0, se apoya en la infraestructura de Transformers y Qwen3-VL, y publica resultados reproducibles en los tests LIBERO-CF (CF-Spatial y CF-Object), una familia de benchmarks robóticos con instrucciones contrafactuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL (image-text-to-text), ajuste fino completo de Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.815.808 (4,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct (pipeline `image-text-to-text`, librería `transformers`, arquitectura `qwen3_vl`) y se somete a un ajuste fino completo: los 4,4B parámetros se actualizan durante 3.000 pasos con AdamW (β = 0.9, 0.95), batch size 32, cómputo en bf16 con pesos maestros en fp32. El learning rate hace warmup de 100 pasos hasta 1e-5 y sigue un schedule coseno hasta cero; el vision encoder usa 0,2 veces esa tasa. No se documenta RLHF ni DPO.

El pool de entrenamiento contiene 83.211 consultas etiquetadas, distribuidas por muestreo: 38 % pick y 7 % place en layouts reordenados, 5 % demostraciones scriptadas, 13 % LIBERO-Spatial, 8 % LIBERO-90, 10 % consultas generadas de relación y nombrado, 4 % etiquetas de place sobre frames oficiales y 15 % objetivos de demostración en LIBERO-Object y LIBERO-90. Las etiquetas de LIBERO se derivan de centroides de máscaras del simulador, desplazados sobre la máscara cuando es necesario. El modelo base usa etiquetas think internamente; la salida esperada de pointer es un único par de enteros `(x, y)`.

## Capacidades

- Localización visual de puntos (*pick*) sobre un objeto indicado por instrucción.
- Localización visual del punto de destino (*place*) para colocar un objeto.
- Salida en coordenadas normalizadas 0-1000 sobre la imagen de entrada, con conversión a píxel centro mediante `n / 1000 * side - 0.5`.
- Comprensión de instrucciones de manipulación de estilo LIBERO en inglés.
- Capacidad multimodal: procesa una imagen RGB frontal de 512 × 512 junto al texto en un único mensaje de usuario.
- Diseño para encadenarse con un policy robótico externo (X-VLA, π0.5) que genera las acciones motoras.
- No se documentan tool calling, capacidades de agente multi-paso, audio ni *thinking mode* como funcionalidades expuestas del pointer.

## Casos de uso

- **Manipulación robótica pick-and-place en simulación LIBERO**: dada una instrucción y un frame frontal, el modelo devuelve el punto de pick; un policy aparte convierte ese punto en acciones. Adecuado porque su entrenamiento está alineado con los centroides de máscara del simulador.
- **Evaluación de benchmarks contrafactuales (CF-Spatial, CF-Object)**: se usa como pointer de referencia para medir si un policy sigue instrucciones contrafactuales, ya que publica tasas de acierto de primer pick del 100,0 % en CF-Spatial y 84,2 % en CF-Object (seed 0).
- **Prototipado de interfaz instrucción-a-coordenada**: el script `scripts/point.py` con `--overlay` permite inspeccionar visualmente los puntos predichos sobre la imagen antes de integrarlos en una cadena de control.
- **Etiquetado asistido de datos robóticos**: para generar candidatos de coordenadas pick/place en nuevos frames grabados, revisables manualmente mediante overlay.
- **Investigación en *visual grounding* aplicado a robótica**: comparar pointers de distintos seeds o arquitecturas frente a las métricas publicadas de CF-Spatial y CF-Object.
- **Integración en pipelines de evaluación reproducibles**: al ser un full fine-tune de Qwen3-VL-4B-Instruct con licencia Apache 2.0 y pesos safetensors, se puede servir con Transformers y CUDA siguiendo el repositorio de Deixis.

## Benchmarks y rendimiento

| Test | Ambos seeds 0 | Pooled |
|---|---:|---:|
| CF-Spatial, X-VLA | 84/150 (56,0 %) | 715/1.350 (53,0 %) |
| CF-Object, X-VLA | 48/150 (32,0 %) | 315/1.350 (23,3 %) |
| CF-Spatial, π0.5 | 98/150 (65,3 %) | 829/1.350 (61,4 %) |
| CF-Object, π0.5 | 65/150 (43,3 %) | 485/1.350 (35,9 %) |

Cada fracción cuenta éxitos sobre episodios, salvo donde la fila especifica acierto de punto. La columna «Ambos seeds 0» empareja este pointer con el seed 0 del policy; la columna «Pooled» agrupa tres seeds de policy y tres de pointer. Con el seed 0 de pointer y los tres seeds de policy se obtiene 52,9 % (X-VLA) y 64,4 % (π0.5) en CF-Spatial, y 26,0 % y 39,1 % en CF-Object (450 episodios por policy y test).

En acierto del primer pick, con este pointer: 100,0 % en CF-Spatial y 84,2 % en CF-Object a lo largo de los tres seeds de X-VLA (450 episodios cada uno); el promedio sobre seeds de pointer fue 100,0 % y 77,6 %. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4,4B parámetros y pesos en safetensors (repo de 8,9 GB), la inferencia en bf16 requiere del orden de 9-10 GB de VRAM solo para pesos, más el vision encoder y activaciones del procesador de imagen de 512 × 512.
- GPU recomendadas: no se especifican; el repositorio Deixis documenta inferencia con Transformers y CUDA.
- Encaje en GPU de consumo: no confirmado en la documentación; por tamaño de pesos, sería viable en GPUs con 16 GB o más en bf16 y en GPUs de 8-12 GB solo con cuantización, que no está documentada.
- Opciones de despliegue: Transformers con CUDA (flujo documentado vía `python scripts/point.py`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El script documentado usa decodificación greedy con un límite de 24 tokens nuevos por rol.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deixis-pointer-base | 4,4B | no disponible | Pointer pick/place en LIBERO | Apache 2.0 | Hub, Transformers |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,4B | no disponible | VLM general image-text-to-text | no disponible en esta ficha | Hub, Transformers |
| X-VLA | no disponible | no disponible | Policy robótico | no disponible | usado en evaluación |
| π0.5 | no disponible | no disponible | Policy robótico | no disponible | usado en evaluación |

Las alternativas directas como pointer especializado en LIBERO-CF no están documentadas en la información proporcionada; X-VLA y π0.5 son policies con los que este pointer se combina, no modelos equivalentes.

## Limitaciones y advertencias

- La negación puede hacer que el pointer marque el cuenco excluido; el autor indica que existe un «negation pointer» separado para ese caso.
- El par de puntos no describe un ángulo de agarre ni una secuencia de movimiento: no sustituye a un policy de control.
- Los experimentos se limitan a escenas simuladas de pick-and-place (LIBERO); no hay evidencia publicada de transferencia a robot real.
- Entrada muy específica: frame RGB frontal de 512 × 512 y rotación de 180 grados del frame crudo del simulador LIBERO antes de usarlo; un uso incorrecto invalida las coordenadas.
- Solo inglés documentado como idioma soportado.
- Riesgo de alucinación de coordenadas en escenas fuera de distribución: el modelo devuelve siempre un par (x, y), por lo que conviene inspeccionar el overlay antes de pasarlo a un policy.
- Licencia Apache 2.0 permite uso comercial, pero los assets del simulador y las demostraciones originales del robot se distribuyen por separado y no cubren este repositorio.
- El modelo base está etiquetado con etiquetas think; la salida esperada del pointer es un par de enteros, sin razonamiento expuesto.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis
- Paper: https://arxiv.org/abs/2612.46275

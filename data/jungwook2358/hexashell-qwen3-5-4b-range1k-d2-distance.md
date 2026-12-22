# jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Distance

## Resumen

HexaShell-Qwen3.5-4B-Range1K-D2-Distance es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario jungwook2358, orientado a la generacion de codigo a partir de observaciones del entorno HexaShell en tareas de robotica. El modelo recibe entradas de imagen y texto (pipeline image-text-to-text) y produce codigo ejecutable, entrenado sobre 1.000 demostraciones exitosas del benchmark LIBERO-PRO.

La peculiaridad del ajuste es el objetivo D2, que pondera los candidatos de entrenamiento segun su distancia al punto de fallo valido observado mas cercano; los grupos sin puntos de fallo usan pesos estandar. Se trata de un modelo de nicho para investigacion en robotica y generacion de codigo de control, no de un modelo de proposito general.

Con 4.539.265.536 parametros (aproximadamente 4,5 mil millones) y licencia Apache 2.0, el modelo es relevante para quienes trabajan en imitation learning, planificacion de acciones robotizadas y evaluacion de estrategias de ponderacion de datos en SFT multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, vision encoder + merger + LLM) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal con encoder de vision, merger y un LLM subyacente. Durante el ajuste fino se congelaron el encoder de vision y el merger, y se actualizaron todos los parametros de lenguaje del modelo base. El objetivo de entrenamiento es la generacion de codigo a partir de observaciones HexaShell (entradas imagen-texto).

El dataset de entrenamiento, jungwook2358/hexashell-range1k-d2-qstudy, contiene 1.000 demostraciones exitosas de LIBERO-PRO y 10.527 ejemplos de entrenamiento. La ponderacion D2 asigna pesos a los candidatos en funcion de su distancia al punto de fallo valido observado mas cercano, mientras que los grupos sin puntos de fallo reciben pesos estandar. El entrenamiento se realizo durante una epoca, con 329 pasos de optimizador, batch global de 32, optimizador AdamW, learning rate pico de 1e-5, 5% de warmup, decaimiento coseno y semilla 42. Se recomienda cargar los pesos BF16 y el procesador multimodal de la misma revision con Transformers 5.4.0, usar el formato de observacion HexaShell y desactivar el modo thinking (etiquetas think).

## Capacidades

- Generacion de codigo a partir de observaciones multimodales (imagen + texto) del entorno HexaShell.
- Razonamiento multimodal orientado a robotica y control de manipuladores en simulacion LIBERO-PRO.
- Comprension de instrucciones en lenguaje natural combinadas con imagenes del entorno.
- Capacidades heredadas del modelo base Qwen3.5-4B (generacion de texto, razonamiento, codigo y matematicas), aunque el ajuste esta especializado en la tarea HexaShell.
- Modo thinking disponible en el modelo base, pero el autor recomienda desactivarlo para esta tarea.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo de control robotico en simulacion: el modelo transforma observaciones visuales y textuales de LIBERO-PRO en codigo de accion, adecuado para pipelines de evaluacion en imitation learning.
- Investigacion en ponderacion de datos SFT: el objetivo D2 permite estudiar como la distancia al fallo afecta la calidad del codigo generado, util en experimentos comparativos de estrategias de entrenamiento.
- Prototipado de politicas de manipulacion: integrado en un bucle de simulacion, el modelo propone secuencias de acciones que se validan antes de su ejecucion.
- Analisis de fallos en robotica: al estar entrenado con ejemplos ponderados por proximidad a fallos, puede emplearse para generar codigo en escenarios cercanos a condiciones de error conocidas.
- Evaluacion de modelos multimodales en tareas de grounding visual: sirve como referencia para medir la capacidad de un LLM de 4,5B en tareas de imagen-texto-a-codigo.
- Docencia y formacion en robotica: ejemplo reproducible de ajuste fino de un modelo multimodal con dataset propio y objetivo de ponderacion personalizado.
- Generacion asistida de scripts de simulacion: el modelo puede producir codigo de entorno HexaShell para pruebas en LIBERO-PRO, siempre validado en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y KV cache (el repo ocupa 9,1 GB).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits: alrededor de 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con margen; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16; en GPUs de 8-12 GB requeriria cuantizacion.
- Opciones de despliegue: Transformers 5.4.0 (requisito indicado por el autor); vLLM, TGI o llama.cpp no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Range1K-D2-Distance | 4,54B | No disponible | Imagen-texto-a-codigo (robotica) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Otros ajustes de robotica sobre LLM de ~4B | No disponible | No disponible | Generacion de codigo de control | Variable | No disponible |

El modelo se diferencia del base Qwen3.5-4B por su especializacion en HexaShell/LIBERO-PRO y por el objetivo de ponderacion D2; no hay datos publicados de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera del formato de observacion HexaShell y del dominio LIBERO-PRO no esta garantizado.
- Riesgo de alucinacion en la generacion de codigo: el autor recomienda explicitamente validar el codigo generado en simulacion antes de usarlo para controlar hardware.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue mas alla del modelo base.
- Longitud de contexto no especificada en la informacion disponible.
- Requiere Transformers 5.4.0 y cargar pesos BF16 y procesador de la misma revision; versiones distintas pueden fallar.
- El modo thinking debe desactivarse para esta tarea segun el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y los datos LIBERO-PRO pueden tener condiciones adicionales que deben revisarse.
- Sin resultados de benchmarks publicados; no hay evidencia cuantitativa de mejora frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Distance
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy/tree/3ba50d9bbe790a84231801de87d660422789a9e3
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a

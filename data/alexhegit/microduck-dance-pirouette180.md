# alexhegit/microduck-dance-pirouette180

## Resumen

MicroDuck DancePirouette180 es una política de control entrenada mediante aprendizaje por refuerzo (RL) para el robot cuadrúpedo MicroDuck, orientada a la ejecución de una maniobra de baile concreta: un giro (pirouette) de 180 grados. Lo publica el usuario alexhegit y se distribuye como un único artefacto ONNX autocontenido listo para inferencia, no como pesos de un modelo de lenguaje.

La pieza es relevante dentro de un pipeline de robótica denominado "microduck-policy": el modelo no genera texto, sino que consume un vector de observaciones de 61 elementos y emite 14 acciones de control a 50 Hz. Su distribución bajo licencia Apache-2.0 y el formato ONNX lo hacen portable a runtimes de inferencia habituales en robótica (ONNX Runtime, etc.) y encaja en un ecosistema de políticas especializadas por habilidad, aquí la habilidad "dance".

Este repositorio es una réplica ("mirror") de una versión canónica alojada en el repositorio de colección `alexhegit/microduck-ft-hd1910-policies`, donde se agrupan las políticas de distintas habilidades. No hay información sobre arquitectura, tamaño de red ni datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control; artefacto ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija obs[1,61], salida actions[1,14]) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |
| Frecuencia de control | 50 Hz |
| Delay | 1 |
| Escala | 1.0 |
| Filtro paso bajo | ninguno |
| Instrucción | vector de instrucción todo ceros |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura (capas, dimensiones, tipo de red) en la información disponible. Lo que sí se documenta es el contrato de inferencia: el modelo toma como entrada un tensor de observaciones con forma `obs[1, 61]`, emite un tensor de acciones con forma `actions[1, 14]`, opera a 50 Hz, con `delay=1`, `scale=1.0` y sin filtro de paso bajo, con el canal de instrucción fijado a ceros. La etiqueta "HD1910 BAM" aparece asociada al contrato, presumiblemente referida a la plataforma hardware/actuador objetivo, pero no se describe en detalle.

El modelo se entrena con aprendizaje por refuerzo para una habilidad específica de baile (pirouette de 180 grados), dentro de una familia de políticas etiquetadas como `microduck-policy`. No hay información pública sobre el simulador utilizado, número de pasos de entrenamiento, algoritmo (PPO, SAC, etc.), currículum de recompensas ni composición de datos.

## Capacidades

- Genera 14 comandos de control (acciones) a partir de 61 observaciones a 50 Hz.
- Ejecuta una maniobra concreta de baile: girar 180 grados ("pirouette").
- Funciona como política reactiva determinista bajo un contrato estricto de observaciones/acciones.
- No tiene capacidades de generación de texto, código, matemáticas, visión ni lenguaje natural.
- No soporta tool calling, agentes razonadores ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingües.

## Casos de uso

- Coreografía robótica de exhibición: el artefacto ONNX puede desplegarse en el controlador del robot MicroDuck para ejecutar el giro de 180 grados en una demo, exposición o vídeo promocional, gracias a su inferencia en tiempo real a 50 Hz.
- Composición de secuencias de baile: al ser una política aislada, se puede encadenar con otras políticas de la colección `microduck-ft-hd1910-policies` (definidas en la carpeta `policies/dance/releases/pirouette180-v1`) para construir una rutina de múltiples habilidades.
- Evaluación en entornos simulados tipo Arena: la model card indica que el repositorio existe para "Arena / 单链引用", lo que sugiere su uso como política de referencia en un entorno de evaluación comparativa de habilidades.
- Benchmarking de pipelines RL en robótica: los desarrolladores pueden usarlo como baseline con un contrato bien definido (obs[1,61]→actions[1,14], delay=1) para medir latencia y estabilidad de nuevos runtimes de inferencia (ONNX Runtime, ejecución embebida).
- Integración en runtimes embebidos: al ser un `.onnx` sin dependencias de framework, puede cargarse en ONNX Runtime (CPU/GPU/NPU) en sistemas con recursos limitados típicos de robots cuadrúpedos pequeños.
- Reproducibilidad de resultados: el contrato fijo (delays, escala, sin filtro) permite reejecutar la maniobra en simulación o hardware para comparar versiones futuras (" nuevas versiones se ubican en el repositorio de colección").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: no disponible en la model card (el repositorio figura con tamaño 0.0 GB, por debajo de la precisión de medida de Hugging Face).
- Al no conocerse la arquitectura ni el número de parámetros, no puede estimarse VRAM de forma fiable; el contrato entrada/salida (obs[1,61] → actions[1,14]) y la frecuencia de 50 Hz son compatibles con inferencia en CPU en hardware de robótica embebida.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible (no confirmable sin datos de arquitectura).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles. La política debe ejecutarse dentro de un bucle de 20 ms (50 Hz).

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de LLM ni usarse para tareas de texto, código o visión.
- Sesgos: no hay información sobre sesgos de comportamiento (e.g. deriva de la política fuera de las condiciones de entrenamiento) en la documentación disponible.
- Riesgo de fallo fuera de dominio: al ser una política RL específica de una maniobra, es probable que no generalice a otras tareas o a perturbaciones no vistas; esto es una inferencia técnica estándar, no está documentado por el autor.
- Dependencia estricta del contrato: hay que respetar 50 Hz, delay=1, scale=1.0, sin filtro de paso bajo y vector de instrucción todo ceros; cualquier desviación puede degradar la ejecución.
- Repositorio espejo: la versión canónica y las actualizaciones están en `alexhegit/microduck-ft-hd1910-policies`; el repositorio aquí descrito puede quedar desactualizado.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales (aviso de licencia y de cambios), sin garantías.
- No hay información sobre evaluaciones de seguridad física del robot al ejecutar la maniobra; conviene validar en simulación antes de hardware real.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/alexhegit/microduck-dance-pirouette180
- Repositorio canónico de colección: https://huggingface.co/alexhegit/microduck-ft-hd1910-policies
- Carpeta de la versión pirouette180-v1: https://huggingface.co/alexhegit/microduck-ft-hd1910-policies/tree/main/policies/dance/releases/pirouette180-v1
- Artefacto ONNX en el repositorio canónico: https://huggingface.co/alexhegit/microduck-ft-hd1910-policies/resolve/main/policies/dance/releases/pirouette180-v1/dance-pirouette180-v1.onnx

# Dexverse-CSI/DexVerse_XL-VLA_space_full

## Resumen

DexVerse_XL-VLA_space_full es un conjunto de pesos de un modelo de vision-lenguaje-accion (VLA) publicado por Dexverse-CSI dentro del proyecto DexVerse, orientado a manipulacion diestra y transferencia entre morfologias de mano (cross-embodiment). El repositorio contiene espacios latentes compartidos de 32 dimensiones para la mano derecha, entrenados sobre todas las celdas de entrenamiento del banco DexVerse.

El modelo aprende un espacio latente compartido entre seis manos roboticas distintas (shadow, allegro, inspire, leap, sharpa y wuji), lo que permite mapear poses y acciones entre morfologias con distinto numero de articulaciones. El entrenamiento se realizo durante 30000 pasos con batch de 1024 y learning rate 3e-4, mezclando al 50% poses de demostracion y poses articulares aleatorias.

Es relevante porque aborda uno de los cuellos de botella de la robotica de manipulacion: reutilizar politicas entrenadas en una mano sobre hardware diferente. El repositorio no incluye informacion sobre arquitectura interna, licencia ni datos de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XL-VLA (vision-lenguaje-accion); estructura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) acompanado de `settings.json` |
| Dimension del espacio latente | 32-D |
| Manos soportadas | shadow, allegro, inspire, leap, sharpa, wuji |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la estructura de XL-VLA, segun indica la model card, aunque no se detalla la arquitectura interna (backbone visual, encoder de lenguaje, cabeza de accion). Lo especifico de esta publicacion es un espacio latente compartido de 32 dimensiones por lado de mano, en este caso solo para la mano derecha (carpeta `right/`).

El entrenamiento cubre 60 celdas de entrenamiento y ninguna celda reservada (held-out). En cada celda se usan las demostraciones 0-49. Cada batch combina un 50% de poses de demostracion y un 50% de poses articulares aleatorias, durante 30000 pasos, con batch 1024, optimizador AdamW con scheduler OneCycle, learning rate 3e-4 y 5% de warmup. Se conserva el checkpoint del ultimo paso. Los pesos de las funciones de perdida son los de XL-VLA, no desglosados en la informacion disponible.

## Capacidades

- Generacion de acciones de manipulacion diestra en el espacio de articulaciones de la mano.
- Representacion de poses en un espacio latente compartido de 32 dimensiones entre seis manos distintas.
- Transferencia cross-embodiment: mapear acciones entre shadow, allegro, inspire, leap, sharpa y wuji.
- Condicionamiento por vision y lenguaje propio de un modelo VLA (segun la denominacion XL-VLA).
- No se documenta soporte de tool calling, agentes multi-paso ni capacidades multilingues de texto.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Politica de manipulacion diestra en produccion: el modelo puede generar acciones articulares para una mano concreta a partir de observaciones visuales y una instruccion, al estar entrenado sobre demostraciones de 60 celdas de tarea.
- Transferencia de politicas entre manos: un mismo espacio latente de 32 dimensiones permite reutilizar una politica entrenada en shadow sobre allegro o inspire, reduciendo el coste de reentrenamiento por hardware.
- Aprendizaje por imitacion con datos escasos: al mezclar poses de demostracion con poses articulares aleatorias, el modelo puede regularizar el espacio de poses en zonas no cubiertas por las demostraciones.
- Generacion de poses articulares aleatorias validas: util para aumentacion de datos y para inicializar controladores de bajo nivel en simulacion.
- Integracion en pipelines de robotica con PyTorch: los pesos `model.pt` y `settings.json` se cargan directamente en un entorno de inferencia PyTorch, sin necesidad de conversiones.
- Evaluacion de cross-embodiment en investigacion: sirve como referencia para medir cuanto se degrada el rendimiento al cambiar de mano cuando el espacio latente es compartido.
- Prototipado de tareas nuevas: las 60 celdas de entrenamiento cubren tareas variadas que pueden servir de base para fine-tuning en tareas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni tamano de checkpoint; el repo figura con 0.0 GB en metadatos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa en PyTorch mediante `model.pt` y `settings.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto, rendimiento ni licencia de este modelo, por lo que no es posible construir una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_XL-VLA_space_full | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo publico) |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se publica el lado derecho de la mano (`right/`); no hay carpeta para la mano izquierda en la informacion disponible.
- No hay celdas held-out, por lo que no se aporta evidencia de generalizacion fuera de las 60 celdas de entrenamiento.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de distribucion.
- El repositorio figura con 0.0 GB en metadatos, por lo que conviene verificar que los ficheros `model.pt` estan efectivamente subidos antes de integrarlo.
- Al ser un modelo de robotica, no aplican las metricas habituales de modelos de lenguaje (MMLU, HumanEval, GSM8K) y no se proporcionan equivalentes en tareas de manipulacion.
- La arquitectura interna y los pesos de perdida no se detallan, lo que dificulta reproducir el entrenamiento o auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_full

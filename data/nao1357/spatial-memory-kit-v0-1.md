# nao1357/spatial-memory-kit-v0.1

## Resumen

Spatial Memory Kit v0.1 es un kit de investigación publicado por el usuario nao1357 que agrupa 12 modelos recurrentes pequeños (276.501 parámetros cada uno) entrenados para estudiar la memoria espacial en world models recurrentes. El objetivo del proyecto es distinguir entre dos fenómenos que a menudo se confunden: que un modelo use su historial de observaciones y que tenga una representación de lugar que se transfiera entre rutas distintas. La release incluye además 12 estados iniciales emparejados, 24 trayectorias registradas y controles de memoria reproducibles.

No se trata de un modelo de lenguaje ni de un checkpoint compatible con Transformers, sino de un modelo PyTorch personalizado con estado recurrente GRU de 128 dimensiones, entrada visual egocéntrica de 16×16 píxeles en escala de grises y señales corporales y de acción discretas. El autor declara explícitamente que los resultados son en gran parte negativos: se mejoró la predicción sensorial y se observó un uso limitado de la memoria, pero no se estableció una comprensión espacial estable frente a cambios de ruta, dirección y distancia.

La relevancia actual reside en su valor como material de reproducibilidad: código fuente, tests, ejemplos, trazas numéricas y documentación en inglés y japonés, todo bajo licencia MIT. Es un recurso útil para investigadores interesados en world models, memoria recurrente y publicación de resultados negativos con controles experimentales rigurosos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red recurrente personalizada con encoder visual, GRU de observación y GRUCell de transición de acción |
| Parámetros totales | 276.501 por modelo (18 tensores FP32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente de 128 dimensiones; trayectorias de 49 pasos observados) |
| Tipos de cuantización | No disponible (pesos en FP32) |
| Idiomas soportados | Inglés y japonés (documentación); el modelo no procesa lenguaje |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32) y JSON de arquitectura |

## Arquitectura y entrenamiento

Cada modelo recibe una imagen egocéntrica de 16×16 en escala de grises que un encoder visual proyecta a 64 características. Estas se concatenan con cinco valores corporales (dos señales de contacto, dos valores de movimiento y un valor de energía) y cuatro valores de codificación de la acción previa, dando 73 entradas al GRU de observación. Un GRUCell de transición basado solo en la acción avanza estados imaginados, y un decoder de anchura 280 produce 256 valores de imagen, dos logits de contacto, dos valores de movimiento y un valor de energía. La predicción se evalúa en horizontes 1 y 5.

Existen cuatro condiciones experimentales (`separate_b2`, `coupled_b2`, `separate_b7`, `coupled_b7`) cruzadas con tres semillas emparejadas (33101, 33113, 33127), lo que da 12 modelos finales y 12 estados iniciales emparejados. En la condición `coupled`, la transición de acción aporta un prior antes de la corrección por observación; en `separate`, la asimilación de observación usa una actualización independiente. Los sufijos `b2` y `b7` describen la inicialización del sesgo de la puerta de actualización de la transición de acción, mientras que el sesgo de memoria de observación se fija en 4. El entrenamiento original fue de 1.125 épocas y 18.000 actualizaciones por modelo final.

Las coordenadas, mapas, identificadores de ruta e identidades de objetos se excluyen tanto de las entradas como de los profesores de entrenamiento. El autor advierte que las cuatro condiciones comparten tres grupos de semillas emparejadas y no constituyen doce réplicas experimentales independientes; entre grupos de semillas varían tanto la inicialización como la energía de entrenamiento muestreada, y aunque se igualaron parámetros y actualizaciones, no se garantizó un coste computacional idéntico.

## Capacidades

- Predicción sensorial a partir de historial de observaciones y acciones conocidas, con horizontes de 1 y 5 pasos.
- Asimilación de observaciones en un estado recurrente GRU de 128 dimensiones.
- Transición de estado condicionada por acción, con un modo `coupled` que combina prior de acción y corrección por observación.
- Evaluación controlada de memoria mediante ventanas de reinicio (`reset8`, `reset-now`) y comparación con estados iniciales.
- Reproducción completa mediante los comandos `verify`, `replay`, `compare_memory_controls` y `smoke-train`.
- Inspección directa de checkpoints en safetensors y de trazas numéricas registradas.
- No soporta generación de texto, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües de lenguaje.

## Casos de uso

- Investigación en world models recurrentes: el kit permite reproducir el experimento completo con `python -m spatial_memory_kit verify --root .` y comparar las cuatro condiciones para estudiar cómo la transición de acción acoplada afecta al uso de memoria.
- Estudio de controles de memoria: los comandos `replay` con `--history reset8` y `--history reset-now` permiten aislar cuánto depende la predicción del historial reciente frente al estado acumulado.
- Publicación de resultados negativos: el repositorio sirve como plantilla metodológica para documentar qué no funcionó, con manifiestos, checksums SHA-256 y trazas verificables.
- Docencia en aprendizaje por refuerzo y modelos recurrentes: los modelos de 276.501 parámetros se entrenan y ejecutan en CPU, lo que facilita su uso en aulas y talleres sin GPU.
- Auditoría de reproducibilidad: `manifest.json` registra el checksum del ZIP, el checksum de configuración, el checksum del checkpoint fuente y el número de tensores de cada modelo, lo que permite verificar la integridad de la release.
- Desarrollo de experimentos derivados: el comando `smoke-train` y el código fuente permiten extender el kit con nuevas condiciones, semillas o tareas de memoria espacial.
- Análisis de trayectorias: las 24 trayectorias registradas (12 modelos entrenados × dos rutas, 49 pasos observados cada una) permiten estudiar entradas, objetivos de predicción futura y estados ocultos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor describe cualitativamente que el estudio original encontró mejora en la predicción sensorial y un uso limitado de la memoria, pero no estableció comprensión espacial estable entre cambios de ruta, dirección y distancia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; cada modelo tiene 276.501 parámetros en FP32 (aproximadamente 1,1 MB por checkpoint).
- CPU suficiente para todos los comandos documentados; el autor lo indica explícitamente.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Cabe en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: paquete Python `spatial_memory_kit` instalado con `pip install --no-deps -e .` desde el directorio extraído del ZIP; no es instalable desde la raíz del repositorio de Hugging Face.
- Latencia y throughput estimados: no disponibles.
- Entorno probado: Python 3.12 con `requirements-tested.txt`.

## Comparativa con modelos similares

No disponible. El kit es un modelo de investigación personalizado, no un modelo de lenguaje, y no se han proporcionado comparaciones con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados del estudio son en gran parte negativos: no se estableció comprensión espacial estable frente a cambios de ruta, dirección y distancia, ni un organismo artificial integrado.
- Las cuatro condiciones comparten tres grupos de semillas emparejadas; no son doce réplicas experimentales independientes.
- Entre grupos de semillas varían la inicialización y la energía de entrenamiento muestreada; el coste computacional no se garantizó idéntico.
- Las comprobaciones asistidas por agentes de IA no constituyen revisión por pares externa ni replicación independiente de laboratorio.
- El repositorio de Hugging Face tiene una disposición plana deliberada y no es instalable con `pip`; hay que descargar y extraer el ZIP `spatial-memory-kit-v0.1.0.zip` antes de instalar.
- El modelo no procesa lenguaje natural ni admite generación de texto, tool calling o agentes.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento del modelo en producción.
- El modelo está pensado para investigación exploratoria, no para despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nao1357/spatial-memory-kit-v0.1
- Código fuente y documentación en GitHub: https://github.com/qwel64/spatial-memory-kit
- Release v0.1.0: https://github.com/qwel64/spatial-memory-kit/releases/tag/v0.1.0
- Explorador de trazas registradas (Space): https://huggingface.co/spaces/nao1357/spatial-memory-kit
- Documentación detallada en japonés: https://github.com/qwel64/spatial-memory-kit/blob/v0.1.0/README.ja.md

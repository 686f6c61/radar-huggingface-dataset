# BlossomsGarden/DefinitePour

## Resumen

DefinitePour es un repositorio de robótica de código abierto publicado por BlossomsGarden que agrupa dos habilidades táctiles de manipulación para la plataforma OpenWAM: POUR y STOP, compartiendo una única política entrenada hasta el paso 20.000. El repositorio incluye tres componentes diferenciados: la política WiTac (carpeta `openwam-v2`), un detector de landmarks basado en DINOv3 con un codificador ViT-S/16 congelado y un decodificador de siete puntos (carpeta `liquid-dinov3`) y un conjunto de datos de imágenes y anotaciones para el detector (1.031 muestras de entrenamiento y 397 de validación). Un modelo de taza calibrado y el detector separado proporcionan la señal de transición geométrica necesaria para ejecutar las habilidades.

El modelo no es un LLM ni un modelo de lenguaje multimodal generativo: es un artefacto de aprendizaje por imitación orientado a control robótico de vertido de líquidos. Su relevancia reside en demostrar cómo combinar una política táctil compartida con supervisión geométrica externa para tareas de precisión física, un enfoque poco frecuente en los repositorios públicos de robótica.

El repositorio pesa 25,3 GB en Hugging Face, se publica bajo licencia Apache 2.0 y fue creado el 25 de diciembre de 2026. No consta pipeline declarado, no tiene descargas ni likes, y no se listan idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política WiTac (aprendizaje por imitación) + detector DINOv3 ViT-S/16 con decodificador de 7 puntos |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el tag no anula la licencia DINOv3 ni los términos del dataset) |
| Formato de pesos | no disponible (repo de 25,3 GB con carpetas `openwam-v2`, `liquid-dinov3` y `liquid-data`) |

## Arquitectura y entrenamiento

El sistema combina dos módulos. Por un lado, la política WiTac, entrenada hasta el paso 20.000, implementa dos habilidades táctiles que comparten política: POUR (verter) y STOP (detener). Por otro lado, el detector `liquid-dinov3` emplea un codificador ViT-S/16 congelado de DINOv3 y un decodificador de siete puntos entrenado en una etapa posterior, cuyo objetivo es localizar landmarks del entorno de vertido. Un modelo de taza calibrado complementa al detector para producir la señal de transición geométrica que guía la ejecución de las habilidades.

Los datos de entrenamiento del detector están en la carpeta `liquid-data`, con 1.031 imágenes de entrenamiento y 397 de validación, junto con sus anotaciones. No se describen en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO, ya que no es un modelo de lenguaje. Las demostraciones originales de OpenWAM en formato LeRobot v3 no están incluidas en el repositorio.

## Capacidades

- Habilidad táctil POUR para vertido de líquidos, ejecutada mediante la política WiTac compartida.
- Habilidad táctil STOP para detener el vertido ante una transición geométrica detectada.
- Detección de landmarks de líquido mediante un decodificador de siete puntos sobre un ViT-S/16 congelado.
- Detección geométrica de la taza calibrada como señal auxiliar de transición.
- Reproducción offline del detector a partir de las imágenes y anotaciones incluidas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes, capacidades multilingües ni thinking mode, puesto que no es un modelo de lenguaje.

## Casos de uso

- Vertido robótico controlado: la política WiTac ejecuta la habilidad POUR sobre una taza detectada, usando la señal de transición geométrica para determinar cuándo detener el vertido.
- Detención automática en el punto de transición: la habilidad STOP actúa cuando el detector DINOv3 identifica los landmarks que indican cambio de estado, evitando derrames.
- Reproducción offline del detector para depuración: la carpeta `liquid-dinov3` permite reejecutar el detector sobre las imágenes de `liquid-data` sin necesidad de hardware físico.
- Evaluación de anotaciones: las 397 muestras de validación de `liquid-data` sirven para medir la precisión de los siete puntos clave localizados por el decodificador.
- Integración en experimentos de aprendizaje por imitación táctil: la política compartida entre POUR y STOP es un punto de partida para estudiar transferencia entre habilidades.
- Calibración de modelos de taza: el modelo de taza calibrado puede reutilizarse para otros objetos compatibles en experimentos de manipulación de líquidos.
- Reproducción de experimentos con OpenWAM: el repositorio actúa como referencia para replicar las habilidades táctiles sobre la plataforma OpenWAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las reproducciones offline del detector no constituyen mediciones de precisión física de vertido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa 25,3 GB en disco, pero no se detalla la distribución entre pesos, datos y ficheros de calibración.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables en la categoría de políticas táctiles de robótica para tareas de vertido ni de destilación geométrica con DINOv3.

## Limitaciones y advertencias

- El tag de licencia Apache 2.0 del repositorio no anula la licencia DINOv3 ni los términos y la atribución del dataset; cualquier uso comercial debe revisar ambos documentos.
- Las demostraciones originales de OpenWAM en formato LeRobot v3 no están incluidas, por lo que no es posible reproducir el entrenamiento completo de la política WiTac a partir de este repositorio.
- Las reproducciones offline del detector no miden precisión física de vertido; no deben presentarse como validación de rendimiento real.
- No consta información sobre sesgos, alucinación, cobertura idiomática ni limitaciones de contexto porque el artefacto no es un modelo de lenguaje.
- No hay descargas ni likes registrados y no consta pipeline declarado, lo que indica ausencia de validación externa o de uso documentado.
- El repositorio se actualizó por primera vez el mismo día de su creación; no hay historial de versiones que garantice estabilidad de la API o de los archivos.
- No se detallan requisitos de hardware ni formatos de pesos, lo que complica la estimación de recursos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/BlossomsGarden/DefinitePour
- Repositorio con código, ficheros de calibración y demos offline: https://github.com/BlossomsGarden/DefinitePour
- Licencia DINOv3 referenciada en la model card: `liquid-dinov3/DINOv3-LICENSE.md` (ruta relativa dentro del repositorio)
- Atribución y términos del dataset: `liquid-data/README.md#attribution` (ruta relativa dentro del repositorio)

# Janniella/llm-assignment1

## Resumen

`Janniella/llm-assignment1` es un repositorio de Hugging Face publicado por el usuario Janniella que contiene la entrega de un trabajo de asignatura sobre modelos de lenguaje. No se trata de un modelo preentrenado de propósito general, sino de un paquete de artefactos de curso: dos implementaciones en PyTorch (`baseline` y `variant`), cada una con su código fuente en Python, un checkpoint `best.pt`, un entorno de dependencias registrado en `environment.txt`, tests y un `manifest.json` que debe preservarse. El tamaño total del repositorio es de 0,2 GB.

La model card es explícitamente académica: describe comandos para generar texto y evaluar los checkpoints desde la línea de comandos, advierte de que solo se debe ejecutar código de confianza y remite a un entorno de curso con dependencias de PyTorch y tokenizador. No se documenta arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni licencia. La fecha de creación indicada (2026-12-07) es futura respecto a la redacción habitual de estas fichas, lo que conviene tratar con cautela.

Por su naturaleza, el interés del repositorio es limitado para desarrolladores e investigadores externos: sirve como ejemplo de entrega reproducible de un modelo pequeño entrenado desde cero en el marco de un curso, no como un modelo listo para producción. Cualquier evaluación rigurosa requeriría inspeccionar el código fuente y los checkpoints, que no están descritos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo personalizado en PyTorch, según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` de PyTorch (`baseline/best.pt`, `variant/best.pt`) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de modelos personalizados en PyTorch, con dos variantes que mantienen código fuente Python separado: `baseline` y `variant`. No se especifica si la arquitectura es un transformer decoder-only, un modelo recurrente o cualquier otra familia, ni se detallan capas, dimensiones ocultas, cabezas de atención o vocabulario. Tampoco se documenta el tokenizador empleado más allá de mencionar que forma parte de las dependencias del entorno de curso.

Respecto al entrenamiento, no hay información sobre número de tokens, composición del dataset, uso de RLHF/DPO, ni técnicas de optimización. El único dato operativo es que existe un archivo `environment.txt` que registra los paquetes usados durante el entrenamiento y que el paquete incluye tests del estudiante y un `manifest.json` que debe conservarse junto con el SHA del commit en el Hub. La distinción entre `baseline` y `variant` sugiere una comparación experimental dentro del curso, pero no se describe en qué difieren.

## Capacidades

- Generación de texto mediante el comando `generate`, con prompt y número de tokens configurables (`--prompt`, `--tokens`).
- Evaluación sobre un texto externo mediante el comando `evaluate` (`--text`, `--device`).
- Ejecución en CPU según los ejemplos de la model card (`--device cpu`); no se documenta soporte explícito de GPU.
- Dos variantes comparables (`baseline` y `variant`) con código fuente independiente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos docentes: el paquete permite ejecutar `generate` y `evaluate` sobre los checkpoints `baseline/best.pt` y `variant/best.pt` para comparar dos configuraciones dentro del entorno de curso.
- Auditoría de código de modelos: al incluir el código fuente Python de cada variante y un `manifest.json`, sirve para revisar cómo se implementó el modelo y verificar la integridad de la entrega.
- Pruebas de integración de un pipeline mínimo de generación: los comandos de la model card ofrecen un punto de partida para validar tokenizador, carga de checkpoint y decodificación en CPU.
- Ejecución de la batería de tests incluida en `tests/`: útil para comprobar que el entorno de dependencias y los artefactos son consistentes antes de reutilizarlos.
- Material de referencia para asignaturas de IA: el repositorio puede emplearse como ejemplo de estructura de entrega (código, pesos, entorno, tests y manifiesto).
- Experimentación controlada en CPU: al no requerir GPU en los ejemplos documentados, permite probar generación de pocos tokens en máquinas sin acelerador.
- No se recomienda su uso en escenarios de producción, atención al cliente, generación de código o agentes, ya que no hay evidencia de capacidades ni de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,2 GB) incluye código, tests y pesos, pero no permite derivar el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; los ejemplos de la model card usan `--device cpu`.
- Opciones de despliegue: ejecución directa con el código incluido (`python baseline/source/tools.py` y `python variant/source/tools.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la información publicada no describe arquitectura, tamaño ni rendimiento, y el repositorio parece ser una entrega académica más que un modelo publicado para uso general.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: sin arquitectura, parámetros, contexto ni datos de entrenamiento, no es posible evaluar su idoneidad para ningún uso.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; debe contactarse con el autor antes de cualquier uso fuera del ámbito del curso.
- Idiomas no declarados: se desconoce si el tokenizador y el entrenamiento cubren castellano u otras lenguas.
- Riesgo de alucinación y sesgos: no evaluable por falta de información y de benchmarks.
- Ejecución de código no verificado: la propia model card advierte de que solo se ejecute código de confianza; cargar los `.pt` implica deserialización de objetos Python.
- Fecha de creación anómala (2026-12-07): conviene verificar la procedencia y el commit antes de reutilizar el paquete.
- Sin pipeline declarado en el Hub ni descargas ni likes: no hay señal de uso comunitario ni de validación externa.
- El `manifest.json` y el SHA del commit deben preservarse según la model card; alterarlos puede invalidar la entrega.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Janniella/llm-assignment1
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.

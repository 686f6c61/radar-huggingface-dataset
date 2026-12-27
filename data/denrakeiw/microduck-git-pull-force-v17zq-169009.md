# DenRakEiw/microduck-git-pull-force-v17zq-169009

## Resumen

`microduck-git-pull-force-v17zq-169009` es una política de control para el robot de código abierto microduck (Pollen Robotics), publicada por el usuario DenRakEiw en Hugging Face bajo la librería `microduck` y la etiqueta de pipeline `robotics`. Se trata de un fine-tuning de `jrubiosainz/microduck-tug-r206-1068aa9f` orientado a la tarea "Tug of War" (tirar de una cuerda), y combina en un único archivo dos componentes: una red de "cup" entrenada por self-play a partir de checkpoints propios, y cinco "rating bouts" almacenados como cintas de acciones fijas (`action tapes`) remezcladas a partir de políticas de otros autores (jrubiosainz, alinalabaz, GinDuck).

El repositorio aparece vacío en el momento de la consulta (tamaño 0.0 GB), con 0 descargas y 0 likes, y la model card no documenta arquitectura, número de parámetros, contexto (no aplica: es un modelo de robótica, no un LLM) ni licencia explícita. La relevancia es acotada: se trata de un artefacto de simulación de una comunidad pequeña que iterada políticas de control mediante búsqueda local sobre evaluaciones de bouts, no de un modelo de propósito general.

La model card advierte explícitamente: "Simulation only, not for a real robot". Los valores en centímetros asociados a cada bout (p. ej. 169.071156 cm, 169.469422 cm, 168.55801 cm) funcionan como métricas de rendimiento de la política en la simulación, no como benchmarks estándar de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para robótica, librería `microduck`; el nombre sugiere red neuronal de política, sin detalle arquitectónico en la card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible (observación de 61 dimensiones, 14 acciones según la card) |
| Tipos de cuantizacion | No disponible (tag `onnx`; no se listan variantes de cuantización) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible (campo de licencia vacío en Hugging Face y en la card) |
| Formato de pesos | No disponible en detalle; etiquetado como ONNX y empaquetado en un solo archivo |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de la red (capas, tamaño de embeddings, tipo de política). Lo que sí se explicita es la composición del artefacto en dos partes dentro de un mismo archivo: (1) una red de "cup" propia, "Tug of War network", entrenada por self-play y promediada a partir de checkpoints propios del autor, que juega todos los bouts de copa; y (2) cinco "rating bouts" que son cintas fijas de acciones, construidas a partir de un remix de policies de jrubiosainz, alinalabaz y el propio DenRakEiw.

El entrenamiento de las cintas se ha realizado mediante búsqueda local iterativa ("local search") sobre los bouts de modelos anteriores, con mejoras descritas como "very slightly" en cada iteración y una genealogía muy detallada de derivaciones (de v17za a v17zp, y de microduck-tug-r26 a r206). No se especifican el número de pasos de entrenamiento, el dataset de simulación, ni si hay RLHF/DPO (no aplica en este dominio). La innovación destacable es procedimental: la co-evolución colaborativa entre usuarios de la comunidad mediante búsqueda local encadenada sobre bouts previos, sin reutilizar las redes de las entradas anteriores.

## Capacidades

- Control de política para el robot microduck en simulación (no para robot real, advertido en la card).
- Entrada de observación de 61 dimensiones y salida de 14 acciones según la descripción de la card.
- Ejecución de bouts de "Tug of War" mediante la red de cup entrenada por self-play.
- Reproducción de cinco rating bouts fijos (cintas de acciones) a partir de semillas con métricas en centímetros.
- Compatibilidad con el ecosistema de la librería `microduck` y formato de exportación ONNX.
- No dispone de capacidades de generación de texto, razonamiento verbal, código ni visión; no es un LLM.
- No se indica soporte de tool calling, agentes ni capacidad multilingüe.

## Casos de uso

- Simulación de referencia para "Tug of War": usar la red de cup como política base para evaluar nuevas políticas contra un oponente de fuerza conocida, aprovechando que la card documenta las métricas en centímetros de cada semilla.
- Reproducción de bouts fijos: emplear las cintas de acciones como conjuntos de prueba deterministas (semillas 1 a 5 con valores 169.071156, 169.126952, 168.82381, 169.469422 y 168.55801 cm) para comparar experimentos entre autores.
- Investigación en co-evolución de políticas: caso de estudio de cómo una comunidad pequeña mejora iterativamente políticas mediante búsqueda local encadenada, útil para metodologías de optimización colaborativa.
- Integración en pipelines de evaluación ONNX: cargar el artefacto como modelo ONNX en un entorno de simulación microduck para medir latencia de inferencia de la política.
- Benchmark de búsqueda local: servir como línea base frente a la que medir la ganancia de nuevos algoritmos de búsqueda o RL sobre la misma tarea.
- Docencia o experimentación sobre artefactos de modelos con procedencia y genealogía: la card detalla exhaustivamente el linaje de cada bout, lo que permite ilustrar trazabilidad de derivaciones.

Nota: todos los casos se restringen a simulación; la card excluye expresamente el uso en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K (no es un modelo de lenguaje). La única métrica proporcionada por el autor es el resultado de cada bout en centímetros:

| Semilla / bout | Metrica (cm) | Fuente indicada en la card |
|---|---|---|
| Seed 1 | 169.071156 | jrubiosainz/microduck-tug-r206-1068aa9f (169.07114) + búsqueda local |
| Seed 2 | 169.126952 | jrubiosainz/microduck-tug-r187-35f36e4a (169.12693) + búsqueda local |
| Seed 3 | 168.82381 | jrubiosainz/microduck-tug-r134-d7d8e28d (sin cambios) |
| Seed 4 | 169.469422 | jrubiosainz/microduck-tug-r202-5a75c7a7 (169.46942) (sin cambios) |
| Seed 5 | 168.55801 | jrubiosainz/microduck-tug-r195-5e76a3d2 (sin cambios) |

No hay datos de comparación de latencia ni de otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio figura con tamaño 0.0 GB y no se documenta el tamaño real de los pesos).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: etiqueta `onnx` y librería `microduck`; no se detallan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Metrica principal (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zq-169009 | No disponible | 61-D observacion, 14 acciones | 169.071156 / 169.126952 / 168.82381 / 169.469422 / 168.55801 (segun semilla) | No disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r206-1068aa9f (modelo base) | No disponible | No disponible | 169.07114 (seed 1) | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r195-5e76a3d2 | No disponible | No disponible | 169.07101 (seed 5 en la card: 168.55801) | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v58 | No disponible | No disponible | 169.07101 | No disponible | Hugging Face |

La comparación se limita a coincidir en familia de modelos microduck; no se dispone de datos de parámetros, contexto ni licencia para ninguna de las alternativas.

## Limitaciones y advertencias

- La model card indica explícitamente: "Simulation only, not for a real robot". No debe emplearse en un robot microduck real sin validación adicional.
- Repositorio vacío (0.0 GB), 0 descargas y 0 likes: artefacto no verificado ni reproducido por terceros; la integridad de los pesos no es comprobable.
- Licencia no indicada: no se puede asumir permiso de uso comercial ni de redistribución; existen referencias a políticas de otros autores (jrubiosainz, alinalabaz, GinDuck) cuyo uso no está formalizado y el autor invita a abrir una discusión si alguien objeta.
- La genealogía de bouts es muy compleja y el propio autor reconoce que no reutiliza las redes de las entradas anteriores, solo las cintas; cualquier análisis de procedencia debe hilar toda la cadena descrita.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas aplicable (no es un modelo de lenguaje).
- No se documentan semillas de reproducibilidad, hiperparámetros de entrenamiento ni condiciones de simulación, lo que limita la replicabilidad.
- No hay datos de cuantización, número de parámetros ni requisitos de cómputo, lo que impide estimar costes de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zq-169009
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r206-1068aa9f
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Referencias mencionadas en la card: https://huggingface.co/jrubiosainz/microduck-tug-r195-5e76a3d2, https://huggingface.co/alinalabaz/microduck-tug-rating-v58, https://huggingface.co/jrubiosainz/microduck-tug-r202-5a75c7a7
- No se han publicado papers, blogs ni demos en la información disponible.

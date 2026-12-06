# Lucasgitguy-co/spot-snake-minimind-jev-v0.1

## Resumen

Spot Snake MiniMind-JEV es un modelo de decisión derivado de cnfeichen/minimind-jev-v0.1, ajustado por Lucasgitguy-co para seleccionar movimientos en el juego Spot's Biscuit Snake. No es un generador de texto: es un cabezal de ranking (ranker) que recibe las jugadas que el juego ya marca como seguras y las ordena según su preferencia, imitando a un profesor heurístico que maximiza el espacio libre disponible en el tablero.

El modelo parte del MiniMind-JEV y se post-entrena con el dataset Spot Snake Decisions, compuesto por decisiones de juego etiquetadas. El repositorio ocupa 0,1 GB e incluye un cabezal de ranking entrenado (`head.safetensors`) y un codificador BAAI/bge-small-zh-v1.5 congelado en el directorio `encoder/`. La licencia es MIT tanto para el cabezal como para el codificador y el entrenamiento nuevo.

Su relevancia es acotada y de nicho: demuestra un patrón de post-entrenamiento de un modelo base pequeño para una tarea de decisión concreta dentro de un juego, con métricas de acuerdo con el profesor en lugar de puntuaciones de juego. No mide tasa de victoria, puntuación ni velocidad, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MiniMind-JEV con cabezal de ranking sobre codificador BAAI/bge-small-zh-v1.5 congelado |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB; el cabezal es un ranker) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; sin GGUF (llama.cpp no tiene conversor para el cabezal de ranking personalizado) |
| Idiomas soportados | No disponible (el modelo no genera texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`head.safetensors`); codificador en `encoder/` |

## Arquitectura y entrenamiento

El modelo no es un transformer generativo en su uso final, sino un ranker: el codificador BGE-small-zh-v1.5 está congelado y sobre él se entrena un cabezal (`head.safetensors`) que puntúa movimientos candidatos. El modelo base es cnfeichen/minimind-jev-v0.1, fijado en el commit `fa26d3e20f`. El proceso de entrenamiento consiste en post-entrenar ese modelo para ordenar las jugadas seguras que ofrece el juego, copiando a un profesor heurístico que prioriza mantener el mayor espacio libre en el tablero.

El dataset de entrenamiento es Lucasgitguy-co/spot-snake-decisions-v0.1. Los resultados reportados se basan en 1.785 filas de validación, 1.708 filas de test reservado y una comprobación de recarga sobre 32 filas. Se entrenaron 5 épocas, con selección del mejor checkpoint según acuerdo con el profesor. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el objetivo es imitación supervisada de un profesor heurístico.

## Capacidades

- Ranking de movimientos seguros en Spot's Biscuit Snake: recibe las jugadas que el juego ya valida como seguras y las ordena por preferencia.
- Imitación de un profesor heurístico que maximiza el espacio libre en el tablero.
- No genera texto: el autor indica explícitamente que el cabezal es un ranker, no un generador.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión, audio o modo de razonamiento.
- No incluye puntuaciones de confianza calibradas tras el entrenamiento.

## Casos de uso

- Asistente de juego local: el repositorio incluye `scripts/serve.py`, que levanta el juego en `http://127.0.0.1:8000`; el modelo ordena las jugadas seguras para sugerir el siguiente movimiento al jugador.
- Investigación sobre post-entrenamiento de modelos pequeños: sirve como ejemplo reproducible de cómo adaptar un modelo base a una tarea de decisión acotada con un dataset propio y métricas de acuerdo con un profesor.
- Generación de datasets de decisiones: el dataset repo incluye el generador y las instrucciones paso a paso, útiles para crear datos etiquetados de juego con una heurística como profesor.
- Evaluación de rankers sobre candidatos prevalidados: el patrón de "el juego filtra, el modelo ordena" es reutilizable en otros dominios donde existe un conjunto de acciones seguras y una heurística de referencia.
- Baseline para comparar políticas en Spot's Biscuit Snake: el acuerdo con el profesor (55,80 % en test) sirve como referencia frente a otras políticas entrenadas sobre el mismo dataset.
- Docencia sobre licencias y atribución: el repositorio incluye `LICENSE`, `NOTICE` y `licenses/`, lo que permite estudiar cómo se compone la atribución cuando el cabezal, el codificador y el entrenamiento tienen licencia MIT.

## Benchmarks y rendimiento

Los únicos datos publicados miden acuerdo con el profesor (teacher agreement), no puntuación de juego, tasa de victoria ni velocidad.

| Comprobacion | Acuerdo con el profesor |
|---|---|
| Modelo base, validacion | 56,30 % (1.785 filas) |
| Mejor de 5 epocas, validacion | 57,70 % (1.785 filas) |
| Checkpoint seleccionado, test reservado | 55,80 % (1.708 filas) |
| Archivos guardados recargados, subconjunto de test | 56,25 % (32 filas) |

El acuerdo por época en validación fue: 56,08 %, 55,69 %, 56,47 %, 57,70 % y 57,03 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el tamaño del artefacto sugiere que una GPU de gama baja o incluso CPU es suficiente, aunque no hay datos de latencia.
- Cabe en GPU consumer: sí, por tamaño del repositorio (0,1 GB), sin cifras oficiales de consumo.
- Opciones de despliegue: `scripts/serve.py` del repositorio del dataset, que sirve el juego en local en el puerto 8000. No hay soporte de llama.cpp ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (rankers de decisión para juegos concretos) en la información proporcionada. El único punto de referencia documentado es el modelo base cnfeichen/minimind-jev-v0.1, frente al que se reporta una mejora en acuerdo con el profesor (56,30 % en validación del base frente a 57,70 % del mejor checkpoint entrenado).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spot Snake MiniMind-JEV | No disponible (repo de 0,1 GB) | No disponible | 55,80 % de acuerdo con el profesor en test | MIT | Hugging Face |
| cnfeichen/minimind-jev-v0.1 (base) | No disponible | No disponible | 56,30 % de acuerdo con el profesor en validación | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ordena movimientos que el juego ya marca como seguros; es imprescindible mantener las comprobaciones de colisión del juego.
- El profesor es una heurística, no un jugador óptimo; igualarlo es el objetivo declarado, no superarlo.
- Las puntuaciones de confianza no están calibradas tras el entrenamiento.
- No se han medido puntuación de juego, tasa de victoria ni velocidad.
- No hay soporte de GGUF ni conversión a llama.cpp.
- No es un generador de texto: no debe usarse para generación, tool calling ni tareas de lenguaje.
- No se documentan sesgos conocidos ni riesgos de alucinación en el contexto de su tarea de ranking.
- La licencia MIT permite uso comercial, pero conviene revisar `NOTICE` y `licenses/` por la atribución del codificador BGE y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/spot-snake-minimind-jev-v0.1
- Modelo base: https://huggingface.co/cnfeichen/minimind-jev-v0.1
- Dataset de decisiones: https://huggingface.co/datasets/Lucasgitguy-co/spot-snake-decisions-v0.1
- Colección Spot Snake models: https://huggingface.co/collections/Lucasgitguy-co/spot-snake-models-6aec255c05f37ecf15f1fe33
- Repositorio del juego Spot's Biscuit Snake: https://github.com/Gitguy268/spot-snake
- Informe técnico (paper): docs/paper.md, docs/paper.pdf y docs/citation.bib dentro del repositorio del modelo
- Índice de modelos: docs/MODEL_INDEX.md dentro del repositorio del modelo

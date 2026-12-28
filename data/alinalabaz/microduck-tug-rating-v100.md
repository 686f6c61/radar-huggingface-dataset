# alinalabaz/microduck-tug-rating-v100

## Resumen

`microduck-tug-rating-v100` es una política de control para robótica simulación, publicada por el usuario `alinalabaz` en Hugging Face y vinculada a la librería `microduck` y a la competición Tug of War de la Microduck Arena. El modelo es un artefacto ONNX que recibe 61 observaciones y devuelve 14 acciones, pensado exclusivamente para el entorno de simulación de la arena y no como controlador de un robot físico. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo para una tarea concreta de arrastre o forcejeo entre robots simulados.

Es relevante por su carácter de "remix" competitivo y por su metodología: la política combina un conjunto de cintas de acciones en lazo abierto para los cinco combates de la categoría rating, seleccionadas según los ángulos articulares de la pose inicial, con una red neuronal afinada mediante aprendizaje por refuerzo para el resto de combates, incluidos los de copa. La red subyacente se inicializó a partir de `tug-rating-v99`, con tanto entrenamiento que los pesos de las cuatro capas se movieron como máximo 0,09, mientras que la normalización de observaciones permanece sin cambios.

Su relevancia inmediata es acotada al ranking de la arena: la model card cita una puntuación de 169,179245 cm, frente a 169,178909 cm de su `tug-rating-v99` y 169,179125 cm de la entrada `tug-r598 search remix` de `jrubiosainz`. El repositorio ocupa 0,0 GB, no tiene descargas ni likes registrados y carece de licencia e idiomas declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta de cuatro capas exportada a ONNX (entrada de 61 observaciones, salida de 14 acciones); no disponible la arquitectura interna detallada |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje); no disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto es un único archivo ONNX cuya política se comporta de dos maneras según el combate. En los cinco combates de rating, cinco cintas de acciones en lazo abierto: la política reconoce el inicio de un combate de este tipo a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, usando como clave la acción ejecutada en el paso anterior. En el resto de combates, incluidos todos los de copa, actúa la red afinada desde el primer paso, con la misma forma y escala que su punto de partida (`rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa retocada).

El entrenamiento se describe como un proceso de ajuste fino por aprendizaje por refuerzo frente al campo de copa, en siete ejecuciones encadenadas; esta v100 corresponde a la séptima. La red base procede de `tug-rating-v99` y el desplazamiento de pesos durante el ajuste es pequeño (ningún peso se movió más de 0,09), con el normalizador de observaciones intacto. Las cinco cintas de rating provienen de las cintas publicadas por `jrubiosainz`, mejoradas de forma iterativa por búsqueda local del propio autor y de `DenRakEiw`, con ganancias citadas de entre 0,00000 y 0,0017 cm. No se detalla el número de tokens ni de episodios, el algoritmo de RL empleado ni la composición del dataset.

## Capacidades

- Control de arrastre (tug of war) en el simulador Microduck Arena, con observaciones de 61 dimensiones y acciones de 14 dimensiones.
- Selección y reproducción de cintas de acciones en lazo abierto (cinco cintas de rating) basada en los ángulos articulares de la pose inicial y en la acción del paso anterior.
- Política reactiva por red neuronal activa desde el primer paso en el resto de combates, incluidos los de copa.
- Habilidad de arrastre heredada de las políticas de `DenRakEiw` y `rumezhak`.
- No soporta tool calling, function calling, generación de texto, razonamiento multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Evaluación en la categoría rating de Microduck Arena: el modelo está diseñado para puntuar en combates de rating gracias a sus cinco cintas específicas, con la puntuación citada de 169,179245 cm.
- Competición de copa en la arena: en combates de copa replica exactamente el comportamiento de `tug-rating-v99` paso a paso, por lo que sirve para mantener la misma política base con el refresco de rating.
- Referencia baseline para investigación en políticas de control simulado: el archivo ONNX de 61 a 14 dimensiones es ligero y reproducible para comparar variantes de búsqueda local o ajuste por RL.
- Búsqueda iterativa de cintas de acciones: los casos de rating permiten estudiar el efecto de pequeñas mejoras (0,00000 a 0,0017 cm) sobre cintas compartidas entre autores.
- Experimentos de ajuste fino de RL desde un punto de partida conocido (`tug-rating-v99`): el ajuste mínimo de pesos y la normalización intacta lo convierten en un punto de comparación controlado.
- Integración en pipelines de evaluación de la arena: al ser un único archivo ONNX sin dependencias declaradas adicionales, puede cargarse en un entorno de simulación para ejecutar torneos.
- Reproducción de remixes: la model card documenta el linaje de cada cinta, lo que permite auditar el origen de cada combate de rating en estudios de colaboración entre autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de la categoría rating:

| Entrada | Puntuación (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v100` | 169,179245 |
| `alinalabaz/microduck-tug-rating-v99` | 169,178909 |
| `jrubiosainz/microduck-tug-r598` (search remix) | 169,179125 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo ONNX es muy pequeño (repositorio de 0,0 GB), por lo que se espera que quepa en cualquier dispositivo, pero no se aportan cifras.
- GPU recomendadas: no disponibles; no se citan A100, H100, RTX 4090 ni otras.
- ¿Cabe en GPU de consumo?: no disponible, aunque por la naturaleza del artefacto (una red de cuatro capas en ONNX) es plausible, sin dato confirmado.
- Opciones de despliegue: carga del archivo ONNX con la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota del autor: uso exclusivamente en simulación; no es un controlador para un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v100` | Política RL ONNX para Microduck Arena | No disponible | No aplica | Rating 169,179245 cm | No disponible | Pública en HF; 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v99` | Política RL ONNX (predecesora directa) | No disponible | No aplica | Rating 169,178909 cm | No disponible | Pública en HF |
| `jrubiosainz/microduck-tug-r598` (search remix) | Política RL ONNX | No disponible | No aplica | Rating 169,179125 cm | No disponible | Pública en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política RL ONNX (punto de partida de la red de copa) | No disponible | No aplica | No disponible | No disponible | Pública en HF |

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial ni las condiciones de redistribución.
- Comportamiento en copa idéntico a `tug-rating-v99`: la propia red no cambia respecto a la versión anterior, por lo que las mejoras solo aplican a los combates de rating.
- Las cintas de rating son en lazo abierto y dependen de reconocer la pose inicial; cualquier variación en el entorno o en la inicialización puede invalidar el reconocimiento.
- Ausencia de datos de entrenamiento: no se publican número de episodios, algoritmo de RL, composición del dataset ni semillas.
- Ausencia de benchmarks externos: no hay MMLU, HumanEval ni equivalentes; las comparaciones se limitan a la puntuación interna de la arena.
- Repositorio recién creado (2026-12-28) y sin tracción (0 descargas, 0 likes), con la model card truncada en la información disponible, lo que impide verificar el comportamiento fuera del Rating.
- No dispone de capacidades de lenguaje, visión ni audio, por lo que no debe evaluarse con los criterios habituales de modelos generativos.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v100
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base intermedio: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Predecesor directo: https://huggingface.co/alinalabaz/microduck-tug-rating-v99
- Entrada comparable de `jrubiosainz`: https://huggingface.co/jrubiosainz/microduck-tug-r598
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.

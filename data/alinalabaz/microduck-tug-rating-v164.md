# alinalabaz/microduck-tug-rating-v164

## Resumen

`microduck-tug-rating-v164` es una política de control para el entorno de simulación Tug of War de la Microduck Arena, desarrollada por el usuario de Hugging Face alinalabaz. No es un modelo de lenguaje ni un modelo fundacional: es una red neuronal pequeña entrenada mediante aprendizaje por refuerzo para controlar un robot simulado (un "duck") en una competición de tirar de la cuerda, y se publica como entrada para la arena de simulación de Pollen Robotics. El repositorio se etiqueta con el pipeline `robotics` y la librería `microduck`, y el propio autor advierte explícitamente de que es solo para simulación y no sirve como controlador de un robot real.

El modelo es el resultado de un proceso de remezcla (merge) y búsqueda local sobre una cadena larga de políticas predecesoras publicadas por otros usuarios (jrubiosainz, DenRakEiw, rumezhak), con más de cien entradas `base_model` en el encabezado. La versión v164 es una actualización diaria de la clasificación ("rating refresh") del 28 de diciembre de 2026, cuyo objetivo es mejorar la puntuación de la política en los combates de la arena. El autor reporta una puntuación de 169,722357 cm, ligeramente superior a la de su versión anterior (169,722009 cm) y a la del líder previo (169,722320 cm).

Su relevancia es acotada pero clara dentro de su nicho: ilustra un ecosistema de competición abierta donde múltiples autores iteran políticas de control mediante RL y búsqueda local, publicando cada mejora en el Hub. El tamaño del repositorio es de 0,0 GB según los metadatos, lo que indica un artefacto muy pequeño (coherente con una política de control ligera en formato ONNX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (no se detalla la topología; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Relacion con modelos base | merge (mas de 100 entradas `base_model`) |

## Arquitectura y entrenamiento

La información disponible no describe la topología interna de la red (número de capas, dimensiones, tipo de activaciones). Lo que sí se documenta es el proceso de construcción: la política se obtiene mediante un merge de políticas predecesoras y, para los combates de copa, mediante ajuste fino con aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es un reajuste de la última capa de `DenRakEiw/microduck-songkran-duck-tug14`).

La versión v164 es un "remix": los combates de clasificación de la semilla 4 parten de la política `tug-r1060 search remix` de jrubiosainz, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v163`. El autor indica que su búsqueda local aporta una ganancia de entre 0,00000 y 0,0004 cm sobre cada combate de origen. No se proporcionan datos sobre número de tokens, composición de datasets ni uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control de un robot simulado en el entorno Tug of War de la Microduck Arena.
- Participación en combates de copa ("cup bouts") contra el campo de políticas de la arena.
- Participación en combates de clasificación ("rating bouts") de la semilla 4.
- Ejecución de la política en formato ONNX, apta para inferencia ligera.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no aplica).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Competición en la Microduck Arena: la política se envía como entrada al espacio de Hugging Face de la arena para competir en la modalidad Tug of War, donde se evalúa su puntuación frente a otras políticas publicadas.
- Investigación en aprendizaje por refuerzo aplicado a control: sirve como punto de partida o referencia para estudiar cómo la búsqueda local y el merge de políticas mejoran el rendimiento en un entorno de control continuo.
- Estudio de cadenas de merge y linaje de políticas: el repositorio documenta más de cien modelos base y un historial de remezclas, útil para analizar cómo evolucionan las políticas en un ecosistema colaborativo.
- Benchmarking de políticas de control en simulación: permite comparar la puntuación (169,722357 cm) frente a versiones anteriores y a políticas de otros autores en el mismo entorno.
- Reproducción de experimentos de RL: el autor detalla el proceso de siete ejecuciones de ajuste fino contra el campo de la copa, lo que facilita replicar el procedimiento en el simulador.
- Evaluación de formatos ONNX para políticas ligeras: el artefacto en ONNX puede integrarse en pipelines de inferencia de bajo coste para probar despliegue de políticas en entornos simulados.
- Docencia en robótica simulada: como ejemplo didáctico de política entrenada por RL y publicada de forma abierta, aunque con la advertencia de que no es un controlador para robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la puntuación de la política en la arena:

| Metrica | Valor |
|---|---|
| Puntuacion en la arena (v164) | 169,722357 cm |
| Puntuacion de tug-rating-v163 | 169,722009 cm |
| Puntuacion de tug-r1060 search remix (lider previo) | 169,722320 cm |
| Ganancia de la busqueda local por combate | 0,00000 a 0,0004 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es ONNX, por lo que la inferencia es muy ligera y probablemente cabe en CPU.
- GPU recomendadas: no disponible; al ser una política de control pequeña, no requiere GPU de datacenter.
- Cabe en GPU consumer: previsiblemente sí, aunque no se especifica.
- Opciones de despliegue: el formato ONNX permite ejecución con ONNX Runtime; la librería `microduck` y el espacio de la Microduck Arena son los entornos previstos. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion en arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v164 | Politica de control (ONNX) | 169,722357 cm | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v163 | Politica de control (ONNX) | 169,722009 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1060 search remix | Politica de control | 169,722320 cm | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Politica de control | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que debe consultarse con el autor antes de cualquier uso fuera de la arena.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no aplican.
- La red subyacente es idéntica a la de `tug-rating-v163`, por lo que en combates de copa se comporta exactamente igual; la mejora se limita a los combates de clasificación de la semilla 4.
- La ganancia de la búsqueda local es muy pequeña (0,00000 a 0,0004 cm), lo que sugiere rendimientos marginales en esta iteración.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación externa.
- No se documenta la topología de la red ni los hiperparámetros de entrenamiento, lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v164
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009

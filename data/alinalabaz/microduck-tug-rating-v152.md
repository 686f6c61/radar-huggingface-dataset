# alinalabaz/microduck-tug-rating-v152

## Resumen

`alinalabaz/microduck-tug-rating-v152` es una politica de control para robótica publicada en Hugging Face dentro del ecosistema Microduck, orientada específicamente a la prueba de "Tug of War" de la Microduck Arena. Lo desarrolla el usuario `alinalabaz` como una entrada de simulación: la model card indica de forma explícita que es un modelo de simulación y no un controlador para un robot real. Su relevancia es acotada y experimental, propia de un espacio de competición donde distintas politicas compiten por una métrica de distancia.

El modelo es el resultado de una cadena de mezclas (merge) muy extensa: el campo `base_model` contiene más de cien repositorios de tres autores distintos (`jrubiosainz`, `DenRakEiw` y `rumezhak`), con relación `merge`. El tamaño del repositorio es de 0,0 GB y no hay pesos publicados en la información disponible, lo que apunta a que el artefacto no está efectivamente alojado o es de tamaño despreciable.

La model card indica que la "rating refresh" del 28 de diciembre de 2026 parte de `tug-r978 search remix` de `jrubiosainz` y reporta una puntuación de 169,719882 cm frente a 169,719871 de su versión `tug-rating-v151` y 169,719872 del citado `tug-r978 search remix`. La red subyacente es la misma que la de `tug-rating-v151`, por lo que el comportamiento en un combate de copa es idéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de redes neuronales del ecosistema Microduck; la model card no describe la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el tag indica ONNX, sin detallar formatos de cuantizacion) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible; el tag `onnx` sugiere exportacion ONNX, pero el repositorio ocupa 0,0 GB y no se enumeran ficheros |

## Arquitectura y entrenamiento

La model card no documenta una arquitectura de red concreta (transformer, MoE, SSM u otra). Lo que describe es el proceso de construccion: una mezcla de más de cien checkpoints previos de la familia `microduck-tug`, con `base_model_relation: merge`, combinada con un ajuste propio mediante aprendizaje por refuerzo. Segun el texto, las cinco "rating bouts" parten de combates publicados por `jrubiosainz` y se han mejorado de forma iterativa por la busqueda local del autor y la de `DenRakEiw`, cada uno partiendo de las cintas publicadas del otro. La ganancia atribuida a la busqueda local se sitúa entre 0,00000 y 0,0005 cm.

Para los combates de copa, la model card describe una red afinada por RL contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. No se informa del número de tokens, de la composición del dataset ni del uso de RLHF o DPO en el sentido de los modelos de lenguaje, ya que la tarea es de control motor en simulación, no de generación de texto.

## Capacidades

- Control de politica para la prueba de Tug of War en entorno simulado de la Microduck Arena; no es un modelo de lenguaje ni un modelo de visión.
- Exportación en formato ONNX segun el tag `onnx` del repositorio.
- Integración con la librería `microduck`, indicada en `library_name`.
- Puntuación de rating publicado: 169,719882 cm en la actualización del 28 de diciembre de 2026.
- Comportamiento idéntico a `tug-rating-v151` en combates de copa segun la propia model card.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles, no es el dominio del modelo.

## Casos de uso

- Competición en la Microduck Arena: publicar el checkpoint como entrada en la prueba de Tug of War y medir su rating frente al resto de politicas del ranking.
- Investigación en busqueda local sobre politicas de control: usar la cadena de mezclas documentada para replicar el procedimiento de búsqueda y comparar ganancias en centímetros.
- Experimentos de aprendizaje por refuerzo en simulación: partir de la receta de siete ejecuciones consecutivas sobre `tug-cup7-tug14-search-own` para estudiar el efecto de la afinación por RL en politicas de locomoción o tracción.
- Exportación e inferencia con ONNX: validar el pipeline de despliegue de politicas en runtime ONNX dentro de entornos de simulación.
- Comparación de metodos de "bout tape remixing": evaluar cómo los remixes iterativos entre autores distintos afectan al rating final frente a politicas individuales como `tug-r978 search remix`.
- Reproducibilidad de rankings: servir como referencia histórica de la iteración v151/v152 dentro de la cadena de versiones del autor.

## Benchmarks y rendimiento

La model card reporta únicamente la métrica de rating del entorno de simulación (distancia en centímetros), sin benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta politica de robótica.

| Metrica | Valor | Referencia |
|---|---|---|
| Rating (modelo) | 169,719882 cm | `alinalabaz/microduck-tug-rating-v152` |
| Rating (version anterior) | 169,719871 cm | `alinalabaz/microduck-tug-rating-v151` |
| Rating (lider al construir) | 169,719872 cm | `jrubiosainz/microduck-tug-r978 search remix` |
| Ganancia de busqueda local | 0,00000 a 0,0005 cm | Sobre cada bout de origen |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,0 GB y no se enumeran pesos, por lo que no es posible estimar VRAM de forma fiable con la información disponible.
- Tarjetas gráficas recomendadas: no disponibles; el tag `onnx` sugiere ejecución en CPU o GPU mediante runtime ONNX, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible, si bien un artefacto de tamaño despreciable apuntaría a un modelo ligero.
- Despliegue: librería `microduck` y `onnx` segun los metadatos; vLLM, llama.cpp, Ollama o TGI no son aplicables a una politica de robótica de este tipo.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating publicado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v152` | Politica de simulación (ONNX) | 169,719882 cm | No disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v151` | Politica de simulación | 169,719871 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r978 search remix` | Politica de simulación | 169,719872 cm | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica de simulación (padre de la cadena RL) | No disponible | No disponible | Hugging Face |

Las diferencias de rating entre las tres variantes son del orden de 1e-5 cm, lo que sitúa la mejora v152 dentro del margen de variación experimental; la propia model card reconoce que la red es idéntica a la de v151 en comportamiento de copa.

## Limitaciones y advertencias

- Modelo de simulación exclusivamente: no es un controlador válido para un robot real, advertencia explícita de la model card.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución.
- Sin idiomas ni capacidades de texto: no es aplicable como modelo de lenguaje, pese a los metadatos estándar de Hub.
- Repositorio de 0,0 GB: no hay pesos publicados en la información disponible, por lo que el artefacto no es directamente desplegable.
- Trazabilidad compleja: el campo `base_model` se satura al límite de 100 entradas permitidas por el Hub, lo que dificulta auditar la cadena completa de mezclas.
- Dependencia de la arena y de la versión del entorno: el rating solo es válido dentro de la Microduck Arena y cambia con cada actualización (la propia v151 pasó de 169,719871 a 169,719882 en la v152 sin cambiar la red).
- Riesgo de alucinación: no aplicable; el riesgo real es sobreajuste al campo de la copa o degradación en escenarios fuera de la distribución de los combates de entrenamiento.
- Sesgos: no disponibles por falta de documentación sobre datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v152
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `alinalabaz/microduck-tug-rating-v151`: https://huggingface.co/alinalabaz/microduck-tug-rating-v151
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- `DenRakEiw/microduck-git-pull-force-v17zs-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009

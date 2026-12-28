# alinalabaz/microduck-tug-rating-v172

## Resumen

`alinalabaz/microduck-tug-rating-v172` es una política neuronal para el juego Tug of War de la Microduck Arena, una competición de simulación de robótica. El modelo lo publica el usuario `alinalabaz` y se distribuye en formato ONNX bajo la librería `microduck`, con etiqueta de pipeline `robotics`.

Se trata de un *remix* construido el 28 de diciembre de 2026 que combina una red base ya presente en `tug-rating-v171` (idéntica «respuesta por respuesta») con una cadena de *bouts* de rating procedentes de repositorios de `jrubiosainz`, `DenRakEiw` y `rumezhak`. El autor declara una puntuación de 169,723499 cm, ligeramente por encima de las 169,723438 cm de su versión anterior y de las 169,723493 cm del líder previo, una mejora del orden de 0,00001 cm.

Su relevancia es acotada: es una entrada de tablero de clasificación (leaderboard) para una arena simulada, no un controlador de robot físico. Ofrece poco interés fuera de la competición y no aporta información sobre arquitectura, parámetros o entrenamiento más allá de la cadena de fusión declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para política de control en simulación; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, tamaño de las mismas, tipo de entrada o salida). Lo que sí se documenta es el procedimiento de construcción: el modelo es una fusión (`base_model_relation: merge`) de un número elevado de repositorios base de la familia `microduck-tug`, procedentes de `jrubiosainz`, `DenRakEiw` y `rumezhak`. La red subyacente es la de `tug-rating-v171`, reutilizada sin cambios funcionales, de modo que en un combate de copa el fichero se comporta exactamente igual que esa versión.

Los *bouts* de rating han pasado por búsqueda local iterativa del propio autor y de `DenRakEiw`, partiendo cada uno de las cintas publicadas por el otro; el autor cifra la ganancia de esa búsqueda entre 0,00000 y 0,0004 cm. Por otra parte, la política empleada en los combates de copa se obtuvo por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es una versión de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. No se indican volúmenes de datos, número de pasos ni hiperparámetros.

## Capacidades

- Control de política para el juego Tug of War dentro de la Microduck Arena (entorno simulado).
- Participación en *bouts* de rating y en combates de copa generados a partir de semillas concretas (se mencionan las de semilla 4).
- Ejecución como fichero ONNX mediante la librería `microduck`.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- Soporte multilingüe: no aplica / no disponible.

## Casos de uso

- Evaluación en la Microduck Arena: enviar el fichero como participante del Tug of War simulado para medir su puntuación (169,723499 cm) frente a otras entradas.
- Reproducción de combates de copa: dado que la red es idéntica a la de `tug-rating-v171`, permite verificar que dos ficheros distintos producen el mismo comportamiento en combate.
- Comparación de variantes de fusión: sirve para aislar el efecto de la selección de *bouts* de rating frente a cambios en la red, al mantenerse la red constante.
- Estudio de búsqueda local en políticas de control: la tabla de fuentes por *bout* permite analizar qué ganancia aporta la búsqueda local sobre cintas publicadas por otros autores.
- Trazabilidad de linaje de modelos: el listado extenso de `base_model` documenta la cadena de derivaciones y fusiones de la familia `microduck-tug`, útil para auditar procedencias.
- Pruebas de carga de modelos ONNX con la librería `microduck`: el repositorio puede usarse como caso de prueba mínimo de integración de artefactos de la arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la puntuación de rating declarada por el autor:

| Entrada | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v172` | 169,723499 |
| `alinalabaz/microduck-tug-rating-v171` | 169,723438 |
| `jrubiosainz/microduck-tug-r1116 search remix` | 169,723493 |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio se reporta como 0,0 GB y el formato es ONNX, lo que sugiere un artefacto muy pequeño, pero no se publican cifras de huella en memoria.
- GPU recomendadas: no disponibles. Con un tamaño declarado de 0,0 GB, la ejecución en CPU debería ser viable en el Tug of War de microduck, aunque no se aporta medida de latencia.
- GPU de consumo: no disponible. Por tamaño de artefacto probable ejecución en CPU y en cualquier GPU de consumo, sin datos concretos de tiempos.
- Opciones de despliegue: inferencia mediante la librería `microduck` cargando el ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un artefacto de política de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v172` | Política ONNX (merge) | 169,723499 | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v171` | Política ONNX (merge) | 169,723438 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1116` search remix | Política ONNX | 169,723493 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX | no disponible | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de simulación: la propia model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: sin un término legal publicado no conviene asumir permisos de uso comercial ni redistribución.
- Sin especificaciones de arquitectura ni de entrenamiento, lo que impide reproducir o auditar su construcción.
- Sube sobre una cadena de 100 entradas `base_model` de terceros, algunas de ellas fusiones, lo que complica determinar qué partes del artefacto son originales del autor.
- La mejora de rating frente a la versión anterior es de 0,000061 cm y frente al líder previo de 0,000006 cm, cifras sujetas a precisión numérica y sin intervalo de confianza declarado.
- Sesgos conocidos de la política: no disponibles. Riesgo de alucinación: no aplica a un modelo de control.
- Descargas e interacciones en el momento de la consulta: 0 descargas y 0 likes, sin documentación externa de uso.

## Enlaces

- Repositorio: https://huggingface.co/alinalabaz/microduck-tug-rating-v172
- Microduck Arena (Space enlazado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio base destacado: https://huggingface.co/jrubiosainz/microduck-tug-r1116-4b70cb4e
- Repositorio base de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio base inicial: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

# jrubiosainz/microduck-tug-r885-9597819b

## Resumen

`jrubiosainz/microduck-tug-r885-9597819b` es una política neuronal publicada en Hugging Face para la competición Tug of War de la Microduck Arena, un banco de pruebas de robótica en simulación (MuJoCo) impulsado por la comunidad. Lo desarrolla el usuario jrubiosainz y se presenta explícitamente como una entrada "solo simulación", no como un controlador para un robot real.

El modelo es un "remix" por fusión (`base_model_relation: merge`) de veinte políticas previas de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre las que se aplicó una búsqueda de acciones de muy bajo alcance: se modifican unos pocos valores de acción al final de cada asalto y se conservan solo si la puntuación mejora al reproducir el episodio en el código de la Arena. Los primeros 26 pasos de cada asalto son idénticos a los de las políticas de origen.

Su relevancia es acotada y experimental: no es un modelo de lenguaje ni de propósito general, sino un artefacto de política robótica en ONNX evaluado con métricas concretas de distancia recorrida en cinco asaltos de rating (media de 169,641186 cm). Se publica con un nivel de trazabilidad inusual en este tipo de entradas (hash SHA-256 del policy, recibo de reproducción en dos procesos independientes), aunque con importantes salvedades de licencia y de utilidad fuera del entorno de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica (familia microduck); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control por pasos de acción, no un modelo de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible; el autor indica que las fuentes no declaran licencia, salvo el trabajo de alexhegit, que es Apache-2.0 |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4 en los pruebas del autor) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensiones, función de activación) ni un proceso de entrenamiento convencional con dataset y número de tokens. Lo que sí se documenta es el procedimiento de construcción: la política es una fusión de veinte modelos base de la comunidad, con `base_model_relation: merge`. La arena se ejecuta en MuJoCo 3.10.0 con NumPy 2.4.1 y ONNX Runtime 1.24.4 sobre Linux x86_64.

La innovación técnica declarada es una búsqueda local de acciones sobre los asaltos de rating: cada asalto de rating parte del mejor asalto publicado para esa semilla y la búsqueda modifica unos pocos valores de acción cerca del final del episodio, reproduciéndolo con el código de la Arena y conservando el cambio solo si la puntuación aumenta. Los primeros 26 pasos de cada asalto quedan intactos. Los asaltos de copa (cup), no incluidos en el rating, se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

Resultados de los cinco asaltos de rating declarados:

| Asalto | Resultado (cm) | Origen y efecto de la búsqueda |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `tug-rating-v123` de alinalabaz (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `tug-rating-v66` de alinalabaz (169,13251 cm); la búsqueda añade 0,101489 cm |
| Seed 3 | 169,62739 | Parte de `tug-rating-v137` de alinalabaz (169,62739 cm); sin cambios |
| Seed 4 | 170,30351 | Parte de `tug-rating-v116` de alinalabaz (169,47455 cm); la búsqueda añade 0,828958 cm |
| Seed 5 | 169,32173 | Parte de `tug-rating-v136` de alinalabaz (169,32173 cm); misma puntuación, 4 valores de acción ajustados |
| Media | 169,641186 | — |

## Capacidades

- Control de política en simulación para la tarea Tug of War de la Microduck Arena (generación de secuencias de acción a partir del estado observado).
- Ejecución en el runtime de la Arena: MuJoCo 3.10.0, ONNX Runtime 1.24.4 y NumPy 2.4.1 sobre Linux x86_64.
- Reproducibilidad verificada: dos procesos independientes en el runner 5 del autor produjeron los mismos cinco resultados y la misma traza.
- Identificación íntegra del artefacto: SHA-256 del policy `9597819be8adb36577cd11869dc0b01d56d625bc5b6dcfe432416fd829c7292a`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control numérico, no un modelo de lenguaje.
- No es un controlador válido para un robot físico, según advierte el propio autor.

## Casos de uso

- Evaluación en la Microduck Arena: la política se carga como entrada del space de la Arena para competir en la modalidad Tug of War y comparar distancia recorrida frente a otras políticas publicadas.
- Reproducción de resultados de investigación en simulación: el recibo de reproducción y el hash permiten verificar de forma determinista las cinco puntuaciones en un entorno con las versiones exactas de MuJoCo, ONNX Runtime y NumPy.
- Punto de partida para búsqueda de políticas: el procedimiento de búsqueda de acciones descrito (modificar unos pocos valores de acción al final del asalto y conservar el cambio si mejora) sirve de base metodológica para experimentos de optimización local sobre políticas existentes.
- Estudio de fusión de modelos comunitarios: el repositorio documenta una fusión de veinte políticas base con créditos y revisiones exactas, útil como ejemplo de trazabilidad de procedencia en modelos derivados.
- Análisis de sensibilidad del score: la tabla de asaltos permite medir cuánto aporta la búsqueda local por semilla (desde 0,000197 cm en el Seed 1 hasta 0,828958 cm en el Seed 4), útil para calibrar el esfuerzo computacional de la búsqueda.
- Referencia de linaje para la comunidad: al enumerar los modelos base y sus autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit), el repositorio facilita reconstruir el árbol de derivaciones de las políticas microduck-tug.

## Benchmarks y rendimiento

Los únicos resultados publicados son la distancia recorrida en los cinco asaltos de rating de la Arena:

| Asalto | Este modelo (cm) | Origen (cm) | Diferencia (cm) |
|---|---|---|---|
| Seed 1 | 169,71931 | 169,71912 | +0,000197 |
| Seed 2 | 169,23400 | 169,13251 | +0,101489 |
| Seed 3 | 169,62739 | 169,62739 | 0 |
| Seed 4 | 170,30351 | 169,47455 | +0,828958 |
| Seed 5 | 169,32173 | 169,32173 | 0 (4 valores de acción ajustados) |
| Media | 169,641186 | — | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de modelos de lenguaje o de política robótica en la información disponible.

## Requisitos de hardware

- No se documenta VRAM estimada ni tamaño de los pesos en el repositorio (tamaño del repo: 0,0 GB).
- No se indican GPU recomendadas. La evidencia de reproducción se obtuvo en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4 y NumPy 2.4.1, en el runner 5 de la Arena.
- No hay información sobre si cabe en GPU de consumo; al no publicarse tamaño ni arquitectura de la red, no puede estimarse.
- Opciones de despliegue: ejecución mediante ONNX Runtime en el código de la Arena (MuJoCo 3.10.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica en rating | Licencia | Notas |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r885-9597819b` (este modelo) | Remix/fusión de políticas, ONNX | Media 169,641186 cm en 5 asaltos | No disponible (fuentes sin licencia; alexhegit Apache-2.0) | Sin verificar contra otros modelos en la información disponible |
| `alinalabaz/microduck-tug-rating-v123` | Modelo base | 169,71912 cm (Seed 1) | No disponible | Fuente de partida del Seed 1 |
| `alinalabaz/microduck-tug-rating-v66` | Modelo base | 169,13251 cm (Seed 2) | No disponible | Fuente de partida del Seed 2 |
| `alinalabaz/microduck-tug-rating-v116` | Modelo base | 169,47455 cm (Seed 4) | No disponible | Fuente de partida del Seed 4; mayor ganancia de la búsqueda |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Modelo base | No disponible (asaltos de copa) | No disponible | Red que juega todos los asaltos de copa de este modelo |

No se dispone de comparativas frente a políticas de otros ecosistemas ni frente a modelos de lenguaje, porque la tarea y el formato (ONNX + MuJoCo) no son comparables.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- La ganancia sobre las políticas base es marginal en tres de los cinco asaltos (0,000197 cm, 0 y 0), y la búsqueda no altera los primeros 26 pasos de cada asalto.
- La arquitectura, el número de parámetros, la licencia y los idiomas no están documentados; el repositorio tiene 0,0 GB, por lo que no hay inspección posible de pesos en los metadatos.
- Riesgo de licencia para uso comercial: los modelos de origen no declaran licencia y el autor no re-licencia su trabajo; solo el trabajo de alexhegit es Apache-2.0. El autor reconoce no haber consultado a los autores originales y pide que se abra una discusión si alguien objeta.
- Riesgo de alucinación no aplicable como tal (no es un modelo generativo de texto), pero la política puede degradarse fuera del entorno y las semillas documentadas.
- Los resultados solo están verificados en MuJoCo 3.10.0, ONNX Runtime 1.24.4, NumPy 2.4.1 y Linux x86_64; cambios de versión pueden alterar las trazas.
- El modelo depende de un entorno y una competición concretos (Microduck Arena, modalidad Tug of War); no es reutilizable como política general de robótica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r885-9597819b
- Space de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de referencia para asaltos de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base del Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base del Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base del Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v137
- Modelo base del Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Modelo base del Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v136
- Modelo base de licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

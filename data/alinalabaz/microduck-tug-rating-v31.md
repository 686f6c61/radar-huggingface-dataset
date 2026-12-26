# alinalabaz/microduck-tug-rating-v31

## Resumen

`alinalabaz/microduck-tug-rating-v31` es una política de control para robótica, empaquetada como un único archivo ONNX, publicada el 26 de diciembre de 2026 por el usuario alinalabaz en el ecosistema Microduck. Entrada de 61 observaciones y salida de 14 acciones; está pensada exclusivamente como participante en la prueba de Tug of War de la Microduck Arena, un entorno de simulación gestionado en Hugging Face Spaces. El autor advierte de forma explícita de que el modelo no es un controlador para un robot real.

Técnicamente es un remix: combina cinco cintas de acciones en lazo abierto (una por cada semilla de la ronda de clasificación o "rating") con una red neuronal de cuatro capas entrenada por refuerzo. La red procede de un punto de partida de terceros —`rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez reajusta la última capa de `DenRakEiw/microduck-songkran-duck-tug14`— sobre la que alinalabaz aplicó siete rondas consecutivas de ajuste. El modelo no tiene relación alguna con modelos de lenguaje: no genera texto, no razona y no procesa lenguaje natural.

Su relevancia es acotada pero ilustrativa del ecosistema Microduck: muestra una cadena de linaje entre autores distintos (DenRakEiw, rumezhak, jrubiosainz, alinalabaz) donde cada uno publica fusiones y reajustes incrementales, con ganancias medidas en centésimas de milímetro sobre la puntuación de la arena. La puntuación declarada es de 169,006734 cm, frente a 169,006687 cm de su versión anterior `tug-rating-v30` y 169,006698 cm del líder `git-pull-force-v17h-169006` en el momento de la construcción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (red neuronal de cuatro capas para política de control, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo único) |
| Entrada | 61 observaciones |
| Salida | 14 acciones |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Modo de decisión | Cintas en lazo abierto en bouts de rating; red en el resto (incluidos los cup bouts) |

## Arquitectura y entrenamiento

El modelo contiene dos componentes diferenciados. Por un lado, cinco cintas de acciones en lazo abierto que corresponden a las cinco semillas de la ronda de rating. La política identifica el inicio de un rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. El autor documenta el origen de cada cinta junto con la ganancia obtenida por búsqueda local (entre 0,00000 y 0,00020 cm sobre la puntuación heredada). Las cintas 1 y 2 provienen de `DenRakEiw/microduck-git-pull-force-v17g-169006@f40493f7` y `v17b-169006@a880221b`; la cinta 3, de `jrubiosainz/microduck-tug-r27-8ad6477d@09609730`; y las cintas 4 y 5, de `DenRakEiw/microduck-git-pull-force-v17f-169006@27a21a7f`.

Por otro lado, la red de la política, que actúa desde el primer paso en cualquier otro bout, incluidos los cup bouts que arrancan con una semilla aleatoria secreta y por tanto nunca activan una cinta. Esa red de cuatro capas se obtuvo por aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` (que conserva las capas ocultas y la escala de observaciones de `DenRakEiw/microduck-songkran-duck-tug14` y reajusta la última capa y la media del normalizador). El ajuste de alinalabaz movió las cuatro capas pero ningún peso más de 0,088, con un cambio típico alrededor de 0,01, y dejó el normalizador de observaciones sin tocar. La búsqueda se realiza sobre la puntuación del bout de rating, que es el número de 32 bits correspondiente a la posición del marcador cuando el pato de referencia cae al foso.

## Capacidades

- Control robótico simulado en tareas de Tug of War dentro de la Microduck Arena.
- Reproducción de cintas de acciones en lazo abierto para cinco semillas deterministas de rating.
- Política neuronal de cuatro capas que actúa en tiempo de simulación desde el primer paso en los cup bouts.
- Detección de inicio de rating a partir de ángulos articulares de la pose inicial.
- Indexación de la acción siguiente en función de la acción previa emitida.
- No soporta tool calling, no tiene modo de razonamiento ni etiquetas think, y no presenta capacidades multilingües, de visión o de audio.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo está diseñado para inscribirse como entrada en la arena y competir en la ronda de rating y en la copa. Es el uso declarado por el autor.
- Investigación sobre cadenas de linaje de modelos: permite estudiar cómo se propagan y mejoran políticas entre autores que fusionan y reajustan sobre el trabajo de otros, con métricas trazables por bout.
- Búsqueda local sobre cintas de acciones: las cinco cintas sirven de base para ejecutar búsquedas locales que optimicen la puntuación del rating, técnica que el autor documenta con ganancias de hasta 0,00020 cm.
- Evaluación de aprendizaje por refuerzo en entornos continuos de baja dimensión: 61 observaciones y 14 acciones constituyen un espacio compacto adecuado para experimentar con ajuste fino por RL en pocas ejecuciones.
- Desarrollo de pipelines de fusión de modelos en el ecosistema Microduck: el modelo refleja el patrón habitual de la librería (merge de pesos, reajuste de capas, normalizadores preservados) y sirve como referencia de implementación.
- Reproducción y validación de resultados de cintas: al documentarse el origen de cada cinta con revisión y run concretos, es posible auditar la procedencia y reproducir los bouts de rating contra los repositorios originales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Rating (este modelo, `tug-rating-v31`) | 169,006734 cm |
| Rating (`tug-rating-v30`, versión anterior del mismo autor) | 169,006687 cm |
| Rating (`DenRakEiw/git-pull-force-v17h-169006`, líder al construir esta entrada) | 169,006698 cm |
| Cinta, semilla 1 | 169,05715 cm (+0,00020 cm por búsqueda local) |
| Cinta, semilla 2 | 169,12675 cm (+0,00000 cm por búsqueda local) |
| Cinta, semilla 3 | 168,82380 cm (+0,00000 cm por búsqueda local) |
| Cinta, semilla 4 | 169,46824 cm (+0,00000 cm por búsqueda local) |
| Cinta, semilla 5 | 168,55773 cm (+0,00006 cm por búsqueda local) |

No se han publicado resultados de benchmarks en la información disponible (no existen MMLU, HumanEval, GSM8K ni métricas equivalentes; el único indicador publicado es la puntuación de la arena). Los metadatos registran 0 descargas y 0 likes.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa menos de 0,1 GB según los metadatos de Hugging Face y el formato es un único archivo ONNX.
- GPU recomendadas: no disponibles; al ser un archivo ONNX de tamaño mínimo, cabe en cualquier GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con soporte ONNX Runtime, aunque el autor no publica requisitos.
- Opciones de despliegue: la librería declarada es `microduck`, con formato ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput: no disponibles.
- El autor no publica tiempos de inferencia ni resultados de ejecución fuera del entorno de la arena.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v31` | Política de control, ONNX | 169,006734 cm | no aplica | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v30` | Política de control, ONNX | 169,006687 cm | no aplica | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17h-169006` | Política de control, ONNX | 169,006698 cm | no aplica | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de control (punto de partida de la red) | no disponible | no aplica | no disponible | Hugging Face |
| `GinDuck` (entrada "Tug Norris", 13-12-2026) | Política de control | misma puntuación que `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` en los cinco bouts de rating, hasta cinco decimales | no aplica | no disponible | Hugging Face Spaces de la arena |

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin comprobar con el autor.
- La cadena de linaje es compleja (al menos cuatro autores y más de 18 repositorios base registrados); cualquier reutilización requiere trazar licencias y atribuciones de toda la cadena.
- Rendimiento dependiente del entorno: la puntuación de 169,006734 cm solo es válida dentro de la Microduck Arena y de sus condiciones de simulación; no es transferible a otros simuladores sin reevaluación.
- Riesgo de sobreajuste a la ronda de rating: las cintas son en lazo abierto y están optimizadas para cinco semillas concretas; en cup bouts con semilla aleatoria no se activan y el comportamiento depende íntegramente de la red.
- Dependencia de un punto de partida ajeno: la red hereda la arquitectura y el normalizador de observaciones sin modificar, por lo que arrastra las limitaciones de `songkran-duck-tug14` y de `tug-cup7-tug14-search-own`.
- Ambigüedad de autoría de cintas: el autor declara no saber si las cintas de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` preceden o siguen a la entrada "Tug Norris" de GinDuck, que obtiene los mismos valores con cinco decimales.
- Sin resultados de benchmarks fuera de la arena, sin tiempos de latencia y sin métricas de robustez ante perturbaciones.
- El modelo se publicó el 26 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no existe validación independiente de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v31
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio base con revisiones citadas: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own/tree/916771bdb7e9273f943ec581f8b6783e2aa2d125
- No se han encontrado otros enlaces (papers, blogs, repositorios adicionales ni demos) en la información disponible.

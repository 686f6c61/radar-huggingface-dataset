# alinalabaz/microduck-tug-rating-v210

## Resumen

`alinalabaz/microduck-tug-rating-v210` es una política de control entrenada mediante aprendizaje por refuerzo para la prueba de Tug of War de la Microduck Arena, un entorno de simulación de robótica. Lo publica el usuario `alinalabaz` en Hugging Face como un *remix* de varias políticas previas de la misma familia (`jrubiosainz`, `DenRakEiw`, `rumezhak`), con un linaje declarado de más de cien repositorios base mediante la relación `merge`.

El artefacto no es un modelo de lenguaje: es una red neuronal de política exportada en formato ONNX, con `library_name: microduck` y `pipeline_tag: robotics`, pensada para ejecutarse dentro del simulador. Su valor radica en optimizar la puntuación de la modalidad de rating: según la model card alcanza 169,841144 cm, frente a 169,841136 cm de la política líder del momento (`jrubiosainz/microduck-tug-r1491 search remix`), y reproduce exactamente el comportamiento de la red de `tug-rating-v209` en los combates de copa.

Es relevante como ejemplo de ingeniería de políticas con búsqueda iterativa y fusión de modelos en un dominio acotado: cada versión incorpora los combates de rating de la anterior y añade una mejora de búsqueda local del orden de 0,00000 a 0,0001 cm. El repositorio ocupa 0,0 GB, no registra descargas ni *likes* en el momento de la consulta y no declara licencia, idiomas ni tamaño de parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se indican capas, dimensión de las representaciones, número de parámetros ni si combina capas densas con recurrentes o convolucionales. Lo que sí documenta la model card es el procedimiento de construcción: los cinco combates de rating de esta versión parten de combates publicados por `jrubiosainz` y se mejoran por turnos con búsqueda local propia y de `DenRakEiw`, partiendo cada uno de las grabaciones publicadas por el otro. La red subyacente es, respuesta por respuesta, la de `tug-rating-v209`, de modo que en un combate de copa el archivo se comporta exactamente igual que aquel.

Para los combates de copa, la política se obtuvo mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. No se detalla el algoritmo de RL, el número de pasos, el tamaño de los episodios, la función de recompensa ni la composición de los datos de entrenamiento. Tampoco se indica si hubo entrenamiento supervisado previo u otras técnicas como curriculum o self-play más allá de la cadena de remezclas descrita.

## Capacidades

- Control de políticas en la prueba de Tug of War de la Microduck Arena, en modalidades de rating y de copa.
- Ejecución en entorno simulado a partir de pesos ONNX, con la librería `microduck`.
- Reutilización exacta del comportamiento de `tug-rating-v209` en combates de copa, lo que permite comparar variantes de rating sin alterar el rendimiento en copa.
- Linaje trazable mediante la relación `merge` y la lista de `base_model`, que documenta los combates y políticas de los que deriva.
- Soporte de *tool calling*, agentes, razonamiento multi paso, capacidades multilingües, visión o audio: no disponibles (no es un modelo de lenguaje ni multimodal).
- Modos especiales como *thinking mode*: no disponibles.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: cargar el ONNX y enfrentarlo a las políticas de referencia en combates de rating para situar la puntuación de 169,841144 cm frente a las alternativas publicadas.
- Combates de copa reproducibles: al comportarse igual que `tug-rating-v209` respuesta por respuesta, sirve como control en experimentos de copa sin introducir variación no deseada.
- Investigación sobre búsqueda local en entornos continuos: las mejoras declaradas de entre 0,00000 y 0,0001 cm por ronda permiten estudiar el retorno marginal de la búsqueda iterativa sobre una política de RL ya entrenada.
- Estudio de técnicas de fusión y *remix* de políticas: la cadena de más de cien modelos base documenta cómo se acumulan combates y ajustes de última capa sobre una misma red.
- Punto de partida para nuevas rondas de RL: la policy de copa, entrenada en siete ejecuciones contra el campo de la copa, puede usarse como inicialización para experimentos posteriores en simulador.
- Reproducción de resultados de la comunidad: al referenciar explícitamente las políticas de `jrubiosainz`, `DenRakEiw` y `rumezhak`, facilita auditar por qué una variante puntúa más o menos en rating.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks al uso (MMLU, HumanEval, GSM8K u otros), sino una métrica de dominio: la puntuación de rating en centímetros.

| Métrica | Valor |
|---|---|
| Rating de `tug-rating-v210` | 169,841144 cm |
| Rating de `tug-rating-v209` | 169,841108 cm |
| Rating de `jrubiosainz/tug-r1491 search remix` (líder al construir) | 169,841136 cm |
| Ganancia declarada de la búsqueda local por combate | 0,00000 a 0,0001 cm |

No se han publicado resultados de benchmarks adicionales en la información disponible, ni comparativas cuantitativas con otras políticas de la misma familia más allá de las tres cifras anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el número de parámetros no se declara, por lo que no puede derivarse una estimación fiable.
- GPU recomendadas: no disponible. La model card no menciona requisitos de GPU; el sufijo `rocm` de dos de los modelos base sugiere entrenamiento o ejecución en GPUs AMD, pero no se documenta como requisito.
- Cabeza en GPU de consumo: no disponible como dato verificado; por el tamaño nulo del repositorio cabría esperar que sí, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: librería `microduck` con pesos ONNX, integrada en la Microduck Arena (Space de `pollen-robotics`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Linaje | Métrica publicada | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v210` | Política ONNX de rating/copa | Remix de `jrubiosainz`, `DenRakEiw` y `rumezhak` | 169,841144 cm en rating | no disponible |
| `alinalabaz/microduck-tug-rating-v209` | Política ONNX de rating | Versión anterior propia | 169,841108 cm en rating | no disponible |
| `jrubiosainz/microduck-tug-r1491 search remix` | Política ONNX de rating/copa | `jrubiosainz` | 169,841136 cm en rating | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de copa | `DenRakEiw/microduck-songkran-duck-tug14` con última capa reajustada | no disponible | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política de copa | Base de la cadena de copa | no disponible | no disponible |

La diferencia entre las tres primeras políticas se mide en diezmilésimas de centímetro, por lo que las cifras son prácticamente indistinguibles; el criterio diferenciador real es el linaje y las mejoras de búsqueda acumuladas. No hay datos de parámetros ni de contexto para ninguna de ellas, ya que no son modelos de lenguaje.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencia no declarada: sin licencia explícita, el uso comercial queda sin garantías y conviene contactar con el autor antes de explotarlo.
- Métricas de rendimiento limitadas a la modalidad de rating: la mejora sobre `tug-rating-v209` es de 0,000036 cm, dentro del rango de ganancia declarado por búsqueda y muy cercana a la del líder; no debe interpretarse como una mejora sustancial.
- En combates de copa el comportamiento es idéntico al de `tug-rating-v209`, por lo que no aporta mejoras en esa modalidad.
- No se documentan sesgos ni riesgos de alucinación porque el modelo no genera texto; su dominio de validez se restringe a la tarea Tug of War de la arena.
- La lista de `base_model` está truncada a 100 entradas por límite del Hub: el linaje completo solo es reconstruible consultando las model cards de versiones anteriores del autor.
- Sin número de parámetros, sin arquitectura documentada y con repositorio de tamaño nulo, la reproducibilidad del entrenamiento no está garantizada.
- Sin resultados de benchmarks estándar ni datos de latencia, el rendimiento solo puede evaluarse dentro del simulador de la Microduck Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v210
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de copa de `rumezhak`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base de copa de `DenRakEiw`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Políticas base de `jrubiosainz`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Versión anterior propia: https://huggingface.co/alinalabaz/microduck-tug-rating-v209

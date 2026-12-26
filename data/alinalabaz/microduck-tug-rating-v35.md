# alinalabaz/microduck-tug-rating-v35

## Resumen

`alinalabaz/microduck-tug-rating-v35` es una política de control para robótica simulada, publicada por el usuario alinalabaz el 26 de diciembre de 2026 y distribuida como un único archivo ONNX dentro del ecosistema Microduck. El modelo resuelve una tarea concreta de la competición Microduck Arena: el "Tug of War", en el que el agente debe arrastrar un marcador la máxima distancia posible mediante doce articulaciones. Su entrada son 61 observaciones y su salida 14 acciones.

Técnicamente es una red neuronal de cuatro capas (la model card no detalla tipo de capa ni número de parámetros) empaquetada en ONNX, con dos comportamientos diferenciados: en los cinco bouts de rating reproduce cintas de acciones en lazo abierto extraídas de modelos de otros autores y refinadas con búsqueda local, mientras que en el resto de bouts —incluidos todos los bouts de copa— actúa la red ajustada con refuerzo por el propio autor. El resultado declarado es una distancia de 169,006941 cm en el rating, prácticamente idéntica a la de sus rivales directos (169,006937 cm de `jrubiosainz/tug-r39`).

Su relevancia es acotada pero clara: el autor advierte explícitamente de que es un modelo solo para simulación y no un controlador para un robot real. Interesa como ejemplo de optimización extrema de métricas en entornos de arena e IA competitiva, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas en ONNX (tipo de capa no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: 61 observaciones de entrada, 14 acciones de salida, control por paso |
| Tipos de cuantizacion | No disponible (pesos en ONNX; cuantizaciones no documentadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX, un único archivo |

## Arquitectura y entrenamiento

La policy es un archivo ONNX de exactamente 61 entradas (observaciones) y 14 salidas (acciones), con la plataforma `pipeline_tag: robotics` y librería declarada `microduck`. La red consta de cuatro capas cuyo punto de partida es `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bd`), que a su vez derivaba de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa y la media del normalizador reajustadas por rumezhak.

Sobre esa base, el autor ejecutó siete rondas secuenciales de ajuste fino mediante aprendizaje por refuerzo contra el campo de la copa. El cambio máximo en cualquier peso fue de 0,088 (típico de 0,01) y el normalizador de observaciones quedó intacto. Adicionalmente, las cinco cintas de rating se tomaron de modelos publicados por otros autores y se mejoraron con búsqueda local (ganancias entre 0,00000 y 0,00121 cm). El artículo es, por tanto, un modelo de fusión (`base_model_relation: merge`) de veinte repositorios fuente.

## Capacidades

- Control robótico simulado para la tarea Tug of War de Microduck Arena: entrada de 61 observaciones, salida de 14 acciones.
- Ejecución en lazo abierto de cinco cintas de acciones fijas durante los bouts de rating, reconocidas a partir de los ángulos articulares de la pose inicial.
- Política reactiva por paso para cualquier otro bout, incluidos los de copa, donde las cintas no se activan porque la semilla es secreta y aleatoria.
- Inferencia determinista a partir de un archivo ONNX.
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Participación en Microduck Arena (Tug of War): el modelo está diseñado para registrar exactamente esta competición, tanto en la modalidad de rating como en la de copa.
- Investigación en IA competitiva: sirve como caso de estudio de cómo una búsqueda local sobre cintas de acciones puede exprimir décimas de milímetro (1,21 cm como máximo) en una métrica continua.
- Aprendizaje por refuerzo aplicado a control: el pipeline documented (siete rondas de RL partiendo de una policy de terceros) puede reproducirse en entornos simplificados para medir cuánto mejora un ajuste de bajo desplazamiento de pesos (máximo 0,088).
- Análisis de fusión de modelos: el artículo combina veinte repositorios de múltiples autores, útil para estudiar cómo se atribuyen contribuciones en cadenas de remixes.
- Evaluación de sistemas de simulación: al ser la métrica la distancia del marcador —del orden de 169 cm—, el modelo permite validar reproducibilidad de simuladores y cronometrar detección de condiciones iniciales.
- Integración en pipelines de ONNX Runtime para mantener un agente en tiempo real dentro de un entorno simulado, dado que es un único archivo y la inferencia es por paso.

## Benchmarks y rendimiento

Métricas declaradas por el autor en la model card (distancia del marcador en bouts de rating):

| Bount | Distancia (cm) | Fuente de la cinta | Ganancia de búsqueda local (cm) |
|---|---|---|---|
| Seed 1 | 169,05816 | `DenRakEiw/git-pull-force-v17g-169006` | +0,00121 |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` | +0,00000 |
| Seed 3 | 168,82380 | `jrubiosainz/microduck-tug-r27-8ad6477d` | +0,00000 |
| Seed 4 | 169,46826 | `DenRakEiw/git-pull-force-v17i-169006` | +0,00000 |
| Seed 5 | 168,55773 | `DenRakEiw/git-pull-force-v17f-169006` | +0,00006 |
| **Rating declarado** | **169,006941** | | |

Comparación directa: `alinalabaz/tug-rating-v34` puntúa 169,006932 cm; `jrubiosainz/tug-r39 search remix` puntúa 169,006937 cm. La red subyacente es idéntica a la de `tug-rating-v34`, por lo que en un bout de copa se comporta igual que ella. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y es un único ONNX con entrada de 61 valores y salida de 14; el consumo de memoria será previsiblemente mínimo, aunque no se han publicado cifras.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumidor: no consta verificación empírica; por tamaño de los datos de entrada y salida es razonable esperar que quepa en cualquier GPU, pero no hay datos publicados.
- Opciones de despliegue: ONNX Runtime es la vía natural al ser un archivo `.onnx`; el resto de runtimes no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Distancia en rating (cm) | Fuente de políticas | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v35` (este) | 169,006941 | 69% cintas ajenas, red propia ajustada con RL (7 rondas) | No disponible |
| `alinalabaz/microduck-tug-rating-v34` | 169,006932 | Misma red, cintas propias | No disponible |
| `jrubiosainz/microduck-tug-r39` (search remix) | 169,006937 | Remix de búsqueda del autor citado | No disponible |
| `GinDuck` "Tug Norris" (2026-12-13) | Igual al `rocm-2c9884b2` de jrubiosainz a cinco decimales | Cintas matching | No disponible |

Todas las alternativas pertenecen al ecosistema Microduck Arena, comparten el mismo formato ONNX de 61 observaciones y 14 acciones, y la comparativa sólo es posible en el rating declarado; no se dispone de datos de parámetros ni de contexto porque no son modelos de lenguaje.

## Limitaciones y advertencias

- Simulación únicamente: la propia model card declara "Not a controller for a real robot"; no se ha validado en hardware real.
- Reproducibilidad atada a la semilla: los bouts de copa usan semillas secretas, así que las cintas de rating no se activan en copa y el rendimiento real depende de la red.
- Sobreajuste al ranking: la diferencia con el líder es de 0,000004 cm (4 nanómetros), dentro del ruido de búsqueda; las mejoras de la búsqueda local alcanzan como máximo 1,21 cm.
- Atribución de contribuciones compleja: veinte `base_model` y un `base_model_relation: merge` hacen que las garantías sobre partes concretas sean débiles.
- Licencia no disponible, lo que impide confirmar si el uso comercial está permitido en cualquiera de los repositorios fuente.
- El normalizador de observaciones es heredado y no se reajustó; cambios en la escala de observaciones de la simulación podrían degradar la política.
- Advertencia expresa del autor: la red de este artículo no contiene ninguna parte de los modelos `git-pull-force` de DenRakEiw; la mención a `tug-rating-v34` no cubre mejoras de red, sólo de cintas.
- No hay resultados de benchmarks de propósito general; el uso fuera de la tarea Tug of War no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v35
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Base de la capa oculta: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14 (revisión `b4d99d68`)
- Modelo base de los bouts de rating: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Modelo base adicional: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Paper, blog o demo: no disponibles.

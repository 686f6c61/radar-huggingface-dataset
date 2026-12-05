# jzfitch/looped-lens-maps

## Resumen

`jzfitch/looped-lens-maps` no es un modelo de lenguaje, sino un conjunto de pesos auxiliares de interpretabilidad entrenados para un transformer con bucles (*looped transformer*). Concretamente, son mapas de edición (*edit maps*) que modifican el estado oculto del modelo `thinkingmachines/Inkling-2-Mini` en un token y una visita concretos, dejando que las capas restantes del modelo, congeladas, sigan ejecutándose sin cambios. El autor es el usuario de Hugging Face `jzfitch` y el artefacto corresponde a su entrada en el reto *Looped Lens Challenge*.

Cada mapa se implementa como una actualización de bajo rango sobre el estado normalizado: dado el estado `h` del último token que entra en una visita, con `rms(h)` su raíz cuadrática media y `x = h / rms(h)`, la edición es `h' = rms(h) * (x + x X Y + z)`. Los ficheros `edit_<visit>.safetensors` contienen los tensores `X` (2304 por r), `Y` (r por 2304) y `z` (2304), con rango 32 en float32 o rango 16 en float16. El repositorio incluye además controles aleatorios y nulos para validar el efecto de las ediciones.

La relevancia es acotada pero específica: sirve a investigadores que quieran reproducir o auditar el comportamiento de un *lens* sobre un modelo con bucles, comparar mapas entrenados frente a controles y estudiar cómo una intervención localizada en una visita afecta a la lectura de tokens del modelo. No es un modelo generativo utilizable de forma autónoma ni un checkpoint de `Inkling-2-Mini`; el propio autor lo indica explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; mapas de edición de bajo rango sobre un transformer con bucles (`thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (los mapas tienen `X` de 2304×r, `Y` de r×2304 y `z` de 2304 por visita; r = 32 o 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 (rango 32) y float16 (rango 16 truncado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del estado | 2304 |
| Visitas cubiertas | 32, 34, 36, 38, 39, 40 (numeradas de 0 a 47 por el estado entrante) |
| Tamano del repo | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Los mapas se ajustan por descenso de gradiente a través de las capas restantes del modelo congelado, sobre prompts escritos por el autor, con una pérdida sobre la salida del modelo en el token editado que favorece los tokens que nombran el objetivo etiquetado del prompt. El rango es 32 y el tamaño de lote 256. Cada ajuste se detiene al alcanzar un tope de pasos o antes, tras 10 pasos sin una mejora relativa de 0,002 en las filas de validación.

Se describen dos mezclas de datos. La primera mezcla tiene un tope de 60 pasos y 11.713 filas de entrenamiento con 462 de validación; los ajustes en las visitas 34, 36 y 38 llegaron al tope, con mejores pasos en 50, 60 y 60. La mezcla ampliada tiene un tope de 100 pasos y 14.864 filas de entrenamiento con 451 de validación; el ajuste en la visita 32 partió de cero y se detuvo en el paso 78 (mejor en 68), mientras que los de 34 y 36 partieron de los mapas de la primera mezcla en esas visitas, llegando el de 34 al tope (mejor en 96) y deteniéndose el de 36 en el paso 68 (mejor en 58). El repositorio incluye controles aleatorios (tensores gaussianos con la norma de cada tensor igualada a la de un mapa entrenado) y controles nulos (mapas de ceros de la misma forma), lo que permite separar el efecto de la edición entrenada del de una perturbación de igual magnitud o de ninguna perturbación.

## Capacidades

- Edición localizada del estado oculto de `Inkling-2-Mini` en un token y una visita concretos, sin modificar los pesos del modelo base.
- Lectura de los tokens principales en ese token tras ejecutar las capas restantes del modelo.
- Suministro de mapas entrenados para las visitas 32, 34, 36, 38, 39 y 40, con variantes de rango y precisión.
- Controles aleatorios y nulos para comparación experimental.
- Carga remota mediante `map_fetch.py` sobre NDIF, que descarga el fichero desde una URL de Hugging Face con un hash de commit completo y sin token.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües propias: depende enteramente del modelo base.

## Casos de uso

- Reproducción del reto: cargar los mapas del commit `47d125ed40d7d85c2818ef93597ff04e07c5040a` y la carpeta `w36_r32f32/` para replicar la entrada registrada, usando el código de `map_fetch.py` y los conjuntos del repositorio de datos `looped-lens-reproduce`.
- Auditoría de interpretabilidad: comparar la lectura de tokens con un mapa entrenado frente al control nulo de la misma forma, para aislar cuánto del comportamiento observado se debe a la edición y cuánto al propio modelo.
- Análisis de sensibilidad por visita: usar las carpetas `e343638_*` y `e343840_*` para estudiar cómo cambia la lectura al editar las visitas 34, 36 y 38 frente a 34, 38 y 40.
- Estudio de truncamiento: comparar `r32f32` con `r16f16` en las mismas visitas para medir la pérdida de fidelidad al reducir el rango y pasar a media precisión.
- Validación de controles: emplear `ctl_rand_r32f32/` para comprobar si una perturbación aleatoria de norma equivalente produce lecturas distinguibles de las de un mapa entrenado.
- Integración en flujos NDIF: reutilizar `map_fetch.py` como referencia para descargar artefactos versionados por commit completo y negarse a resolver ramas, una práctica útil en pipelines de experimentación reproducibles.
- Docencia y divulgación: ilustrar con un caso real cómo se interviene un estado intermedio de un transformer con bucles y cómo se diseñan controles nulos y aleatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas del proceso de ajuste (filas de entrenamiento y validación, topes de pasos y mejores pasos), no resultados de evaluación comparables con otros modelos.

## Requisitos de hardware

- No es un modelo desplegable: los mapas se aplican sobre `thinkingmachines/Inkling-2-Mini`, cuyos requisitos de VRAM no se detallan en la información disponible.
- El estado editado tiene dimensión 2304; cada mapa ocupa `X` (2304×32), `Y` (32×2304) y `z` (2304), es decir, del orden de 147.000 valores en float32 por visita, un tamaño despreciable frente a los pesos del modelo base.
- GPU recomendadas: no disponible para el modelo base; los mapas en sí caben en CPU y se mueven al dispositivo y precisión del estado que encuentran.
- Opciones de despliegue: la vía descrita es NDIF con `map_fetch.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Visitas | Rangos | Licencia | Uso |
|---|---|---|---|---|---|
| `jzfitch/looped-lens-maps` | Mapas de edición sobre `Inkling-2-Mini` | 32, 34, 36, 38, 39, 40 | 32 (f32), 16 (f16) | MIT | Interpretabilidad y reproducción del reto |
| Controles incluidos (`ctl_rand_*`, `*_zero_*`, `zero/`) | Mapas aleatorios y nulos | Mismas que el mapa de referencia | 32 (f32), 8 (ceros) | MIT | Baseline experimental |
| `thinkingmachines/Inkling-2-Mini` | Modelo base con bucles | No aplica | No aplica | No disponible en la información | Modelo sobre el que operan los mapas |

No se dispone de otros conjuntos de mapas de edición comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni puede usarse de forma autónoma; requiere `thinkingmachines/Inkling-2-Mini` y su código de ejecución.
- Los resultados dependen del commit exacto; el autor recomienda fijar siempre un hash completo y nunca una rama, y `map_fetch.py` rechaza revisiones que no sean un hash completo.
- Los mapas de las visitas 39 y 40, así como el mapa de la mezcla ampliada en la visita 38, no tienen sus listas de filas en `toplens/data/sets/fit_rows/` del repositorio de datos, lo que limita la reproducción exacta de esos ajustes.
- El repositorio no contiene preguntas ni respuestas; los conjuntos de entrenamiento y evaluación están en el repositorio de datos `looped-lens-reproduce`, por lo que la reproducibilidad completa exige ambos.
- El ajuste se realizó sobre prompts escritos por el autor y con objetivos etiquetados; el comportamiento fuera de esa distribución no está caracterizado.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática, al no tratarse de un modelo generativo.
- La licencia MIT permite uso comercial de los mapas, pero el uso del modelo base queda sujeto a la licencia de `thinkingmachines/Inkling-2-Mini`, no especificada aquí.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Repositorio de los mapas: https://huggingface.co/jzfitch/looped-lens-maps
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de datos para reproducir la entrada: `looped-lens-reproduce`, de la misma cuenta en Hugging Face (nombre completo en `repro/HUB_COMMIT.txt` de la entrada)
- Descarga directa de un mapa (patrón): `https://huggingface.co/jzfitch/looped-lens-maps/resolve/<commit-de-40-caracteres>/<carpeta>/edit_<visita>.safetensors`
- Commits citados en la model card: `47d125ed40d7d85c2818ef93597ff04e07c5040a`, `de480707c476f7e644db9087863fd425a5c2ef96`, `1ff051404ad3c699c9570928d80bf3bd9671829a`, `c3c265f2f7844df720d90172a01fb3ebb7f9d441`, `c8594682d17774fa259f98243ad6b001cf5077cc`, `3e9f815d645da5c234ec8e0cbbfa5b0b9eb1a9ea`, `3ebd6a55e37ceb361c8035b4cade50ebe1cec3a1`, `a5ac9c680eb9e1fdc66e4ebc073c5bc31f846c0e`
- NDIF (plataforma de ejecución remota mencionada): no se proporciona URL en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada

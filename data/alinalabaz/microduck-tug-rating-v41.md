# alinalabaz/microduck-tug-rating-v41

## Resumen

`alinalabaz/microduck-tug-rating-v41` es una política de control para robótica simulación creada por el usuario alinalabaz para la competición Tug of War de la Microduck Arena, un espacio de evaluación de políticas de robots impulsado por Hugging Face Spaces. El modelo resuelve la tarea de arrastre (tug of war) mediante un archivo ONNX único con 61 observaciones de entrada y 14 acciones de salida, combinando cintas de acción de bucle abierto para los cinco enfrentamientos de calificación (rating bouts) con una red neuronal ajustada mediante aprendizaje por refuerzo para el resto de combates de copa.

El modelo es un remix construido el 26 de diciembre de 2026 sobre los trabajos publicados de varios autores (jrubiosainz, DenRakEiw, rumezhak), con cinco cintas de rating heredadas y mejoradas mediante búsqueda local, y una red de cuatro capas fine-tuneada contra el campo de la copa en siete ejecuciones consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. Su puntuación de calificación es de 169,006975 cm, una mejora marginal (del orden de 0,0013 cm en el mejor de los casos) respecto a los modelos líderes contemporáneos.

Es relevante como ejemplo paradigmático de la metodología de la Microduck Arena: iteraciones diarias, remixes encadenados entre autores y una competición de búsqueda descentralizada. El autor advierte explícitamente de que es un modelo de simulación y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (representada en un único archivo ONNX); arquitectura interna no disponible en detalle |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control robótico, sin ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (archivo único) |

Observaciones relevantes: la entrada tiene 61 observaciones y la salida 14 acciones. El normalizador de observaciones es el del punto de partida (`rumezhak/microduck-tug-cup7-tug14-search-own@916771bd`) y no fue modificado durante el fine-tuning.

## Arquitectura y entrenamiento

El modelo combina dos modalidades de comportamiento. Para los cinco rating bouts, la política reconoce un inicio de combate a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones preguardada en bucle abierto, indexada por la acción emitida en el paso anterior. Para cualquier otro combate (todos los de copa), actúa desde el primer paso mediante la red neuronal fine-tuneada.

El entrenamiento de la red consistió en siete ejecuciones consecutivas de aprendizaje por refuerzo contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`, con la última capa y la media del normalizador reajustadas por rumezhak). Las siete ejecuciones movieron las cuatro capas ligeramente: el mayor cambio en cualquier peso fue de 0,088, con un cambio típico de 0,01. El normalizador de observaciones permaneció intacto.

Las cinco cintas de rating provienen de modelos anteriores de jrubiosainz y DenRakEiw, mejoradas con búsqueda local del autor; la ganancia sobre las cintas originales oscila entre 0,00000 y 0,00127 cm. Las semillas y puntuaciones individuales son: semilla 1 (169,05822 cm, desde `git-pull-force-v17g`, +0,00127 cm), semilla 2 (169,12675 cm, desde `git-pull-force-v17b`), semilla 3 (168,82380 cm, desde `tug-r27`), semilla 4 (169,46830 cm, desde `git-pull-force-v17k`) y semilla 5 (168,55780 cm, desde `tug-r45`).

## Capacidades

- Control robótico en simulación: genera secuencias de 14 acciones a partir de 61 observaciones para la tarea de tug of war.
- Detección y reproducción de secuencias de bucle abierto: identifica los inicios de rating bout por pose articular y reproduce cintas de acción memorizadas.
- Política reactiva en bucle cerrado: actúa paso a paso en combates de copa con semillas aleatorias secretas.
- Comportamiento de arrastre (pulling) ajustado por RL: capacidad heredada y refinada del linaje `songkran-duck-tug14` → `tug-cup7-tug14-search-own`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni multilingüismo.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: servir como entrada en los rating bouts y cup bouts del espacio oficial, donde la métrica es directamente la distancia de arrastre en centímetros (rating de 169,006975 cm).
- Investigación sobre metodología de remixes: estudiar cómo se acumulan mejoras marginales encadenadas entre autores y versiones diarias.
- Benchmark de búsqueda local sobre cintas de acción: partir de las cinco cintas documentadas y aplicar búsqueda local adicional para medir la ganancia alcanzable (hasta +0,0013 cm observados).
- Línea base de RL contra un campo de copa: reutilizar la red de cuatro capas como punto de partida o sustrato para nuevos fine-tunings con RL.
- Análisis de transferencia entre políticas de control: comparar el comportamiento del modo cinta (bucle abierto, semillas conocidas) frente a la red neuronal (bucle cerrado, semillas secretas).
- Estudio de robustez ante semillas: usar los cup bouts, que arrancan con semilla aleatoria secreta, para verificar que la política no depende de una cinta memorizada.
- Referencia educativa sobre despliegue ONNX en robótica simulada: ilustra un caso mínimo de entrada (61 observaciones) y salida (14 acciones) en un único archivo.

## Benchmarks y rendimiento

Métricas de rating recogidas en la model card (tarea: tug of war, distancia en cm):

| Enfrentamiento | Puntuacion propia | Origen de la cinta | Mejora local |
|---|---|---|---|
| Rating seed 1 | 169,05822 cm | `git-pull-force-v17g` (esta entrada: 169,05695 cm) | +0,00127 cm |
| Rating seed 2 | 169,12675 cm | `git-pull-force-v17b` | +0,00000 cm |
| Rating seed 3 | 168,82380 cm | `tug-r27` | +0,00000 cm |
| Rating seed 4 | 169,46830 cm | `git-pull-force-v17k` | +0,00000 cm |
| Rating seed 5 | 168,55780 cm | `tug-r45` | +0,00000 cm |
| Rating agregado | 169,006975 cm | — | — |

Comparación con modelos de referencia citados en la propia card: `tug-rating-v40` (169,006960 cm) y `jrubiosainz/microduck-tug-r45 search remix` (169,006963 cm). En un cup bout con semilla aleatoria no hay benchmark comparativo publicado en la información disponible. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo lingüístico.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es 0,0 GB, coherente con un ONNX pequeño de 61 entradas y 14 salidas; la inferencia cabe en CPU).
- GPU recomendada: no disponible; por la escala del modelo, cualquier GPU o incluso CPU es suficiente.
- GPU de consumo: sí cabe en cualquier GPU de consumo (RTX 4090 u otras) y en CPU, dado el tamaño reducido del artefacto ONNX.
- Opciones de despliegue: inferencia directa con ONNX Runtime; integración en la Microduck Arena (espacio `pollen-robotics/microduck-arena`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Rating agregado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v41` | Política ONNX (Microduck Arena) | 169,006975 cm | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v40` | Política ONNX | 169,006960 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r45` (search remix) | Política ONNX | 169,006963 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm` (variantes `2c9884b2`, `5a2c67fd`, `acf0caaa`) | Política ONNX | No disponible (la card menciona mejores bouts propios en semillas 4 y 5 para `acf0caaa`) | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX (linaje base de la red) | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (punto de partida del fine-tuning) | No disponible | No disponible | Hugging Face |

Los tres primeros modelos son prácticamente equivalentes en rating (diferencias del orden de 10⁻⁵ cm), lo que sugiere una convergencia estrecha del campo de búsqueda en estas puntuaciones. GinDuck "Tug Norris" (2026-12-13) puntúa igual que `rocm-2c9884b2` hasta el quinto decimal según la card; no se dispone de más datos.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Dependencia fuerte de las cintas de rating: los cinco rating bouts son bucle abierto y reproducen cintas memorizadas; el comportamiento en esas semillas no refleja generalización.
- Ganancia marginal: la mejora sobre los modelos líderes contemporáneos es de ~0,000015 cm en el agregado, indistinguible en la práctica; la diferenciación principal es metodológica (remix documentado).
- Atribución y precedencia: la card señala que GinDuck "Tug Norris" puntúa igual que `rocm-2c9884b2` hasta cinco decimales y que no se sabe cuál de los dos llegó antes; la procedencia de las cintas no está completamente resuelta.
- Red neuronal limitada a cuatro capas con cambios máximos de peso de 0,088: el fine-tuning por RL tuvo un efecto muy contenido, por lo que la capacidad de adaptación a semillas de copa no evaluadas no está caracterizada.
- Ausencia de datos de benchmarks estándar, latencia, throughput, sesgos o comportamiento fuera de la arena de competición.
- No aplica sesgo lingüístico ni riesgo de alucinación en el sentido convencional, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v41
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Linaje de la red: `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68`
- Fuentes de las cintas de rating:
  - `DenRakEiw/microduck-git-pull-force-v17g-169006@f40493f7`
  - `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b`
  - `jrubiosainz/microduck-tug-r27-8ad6477d@09609730`
  - `DenRakEiw/microduck-git-pull-force-v17k-169006@7696df86`
  - `jrubiosainz/microduck-tug-r45-ae0ff665@28cbc8ef`
- Comparativa citada: `alinalabaz/microduck-tug-rating-v40` y `jrubiosainz/microduck-tug-r45 search remix`
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.

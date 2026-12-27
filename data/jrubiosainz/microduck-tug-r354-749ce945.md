# jrubiosainz/microduck-tug-r354-749ce945

## Resumen
`jrubiosainz/microduck-tug-r354-749ce945` es una política de control entrenada para la modalidad de Tug of War del entorno de simulación Microduck Arena, impulsado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para robots físicos, sino una red neuronal empaquetada en ONNX que genera secuencias de acciones articulares para una simulación de fuerza de tracción en MuJoCo. El modelo es un remix de autoría propia sobre 20 políticas publicadas por otros usuarios (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit), etiquetado con la relación `merge`.

El interés actual de esta ficha es doble. Primero, documenta un caso atípico dentro de Hugging Face: un modelo de robótica procedente de una competición de simulación, con verificación criptográfica del SHA-256 de la política y pruebas de reproducibilidad entre procesos. Segundo, el repositorio explícitamente advierte de que los modelos base no tienen licencia declarada ni se ha consultado a sus autores, lo que sitúa la publicación en una zona legal ambigua.

Con un tamaño de repositorio de 0,0 GB y 0 descargas, la tarjeta solo publica métricas de competición (distancia en centímetros) y no proporciona especificaciones como número de parámetros, arquitectura interna o ventana de contexto.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política en formato ONNX (estructura interna no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (control secuencial con horizonte de acción; primero 26 acciones sin modificar) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (salida de acciones, no texto) |
| Licencia | No disponible (los modelos base declaran mayoritariamente sin licencia; solo alexhegit/microduck-tug-rocm es Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1) |

## Arquitectura y entrenamiento
La tarjeta no describe la arquitectura interna de la red: solo indica que la política está en ONNX y que se ejecuta en el runner 5 de la Arena de Pollen Robotics con MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4. El pipeline declarado es `robotics` y la librería `microduck`, que es específica de este ecosistema.

El modelo es un `merge` de 20 modelos base. Los bouts de rating (semillas 1-5) parten, respectivamente, de las políticas de DenRakEiw `git-pull-force-v17zs-169009`, alinalabaz `tug-rating-v66`, alinalabaz `tug-rating-v69`, DenRakEiw `git-pull-force-v17zm-169009` y DenRakEiw `git-pull-force-v17zt-169011`. Sobre cada una se aplica una búsqueda propia que ajusta unas pocas acciones cerca del final del bout y conserva el cambio solo si mejora la puntuación tras reproducirla en el código de la Arena. Los bouts de cup los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez encadena el ajuste de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

El SHA-256 de la política es `749ce94514ceee722d5f0ec3028e6dd91996e7dddf9f359387fe08be117d94a8`. Dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza (véase `x86-replay-receipt.json`). No se reporta número de tokens ni RLHF, al no ser aplicable a este tipo de política.

## Capacidades
- Generación de secuencias de acciones articulares para la simulación de Tug of War de Microduck Arena.
- Reproducción determinista en x86_64 Linux con ONNX Runtime y MuJoCo.
- Mejora incremental de bouts existentes (0,000054 cm a 0,001204 cm sobre el mejor bout publicado por semilla).
- Preservación intacta de las primeras 26 acciones de cada bout.
- Evaluación en 5 bouts (semillas 1-5) con media de 169,011557 cm.
- No incluye tool calling, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No es un controlador para robot real (la propia tarjeta lo advierte).

## Casos de uso
- Desarrollo de políticas para la competición Microduck Arena: el modelo sirve como punto de partida verificado para explorar variantes de búsqueda/ajuste fuera del bucle de entrenamiento, siguiendo el patrón de "remix" documentado.
- Reproducibilidad de resultados de competición: el SHA-256 y el recibo x86 permiten validar en pipelines propios que la inferencia reproduce exactamente las métricas declaradas.
- Investigación en ajuste post-entrenamiento por búsqueda: dado que las mejoras se obtienen cambiando pocas acciones al final del bout y manteniéndolas solo si suben la puntuación, sirve de banco para estudiar métodos de optimización discreta sobre secuencias de control.
- Evaluación comparativa de políticas en entorno simulado: permite construir tablas de resultados frente a los modelos base y frente a variantes de la misma familia.
- Enseñanza de formatos ONNX en contextos de robótica: el repo ilustra el empaquetado mínimo (0,0 GB) de una política con metadatos de competición y evidencia de ejecución.
- Integración en el código de la Arena: puede cargarse directamente en el runner de Pollen Robotics para lanzar bouts con las semillas 1-5.

## Benchmarks y rendimiento
Resultados declarados por el autor en la competición (distancia en centímetros):

| Rating bout | Resultado (cm) | Bout de origen | Mejora del autor (cm) |
|---|---|---|---|
| Seed 1 | 169,07264 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144) | +0,001204 |
| Seed 2 | 169,13319 | alinalabaz `tug-rating-v66` (169,13251) | +0,000679 |
| Seed 3 | 168,82390 | alinalabaz `tug-rating-v69` (168,82384) | +0,000054 |
| Seed 4 | 169,47002 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | +0,000668 |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169009` (168,55804) | 0,0 (25 valores de acción ajustados) |
| **Media** | **169,011557** | — | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; este modelo no está orientado a tareas de lenguaje.

## Requisitos de hardware
- Tamaño del repositorio: 0,0 GB, por lo que la huella de memoria del modelo es muy pequeña en comparación con modelos de lenguaje.
- VRAM estimada: no disponible numéricamente; la tarjeta no la especifica.
- GPU recomendadas: no disponible; la evidencia de reproducibilidad procede de ejecuciones en CPU con Linux x86_64 (runner 5 de la Arena).
- Compatibilidad con GPU de consumo: no documentada.
- Despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1; los modelos base incluyen variantes con soporte ROCm (por ejemplo `alexhegit/microduck-tug-rocm` y `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Resultado (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r354-749ce945` | Política ONNX, merge de 20 bases | 169,011557 (media de 5 bouts) | No disponible | Pública |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política ONNX | 169,07144 (seed 1) | No declarada | Pública |
| `alinalabaz/microduck-tug-rating-v66` | Política ONNX | 169,13251 (seed 2) | No declarada | Pública |
| `alinalabaz/microduck-tug-rating-v69` | Política ONNX | 168,82384 (seed 3) | No declarada | Pública |
| `alexhegit/microduck-tug-rocm` | Política ONNX con ROCm | No disponible | Apache-2.0 | Pública |

## Limitaciones y advertencias
- Solo simulación: la tarjeta afirma explícitamente que no es un controlador para robot real.
- Licencias: la mayoría de los 20 modelos base no declara licencia y el autor confirma que no se pidió permiso ni se relicencia nada. Solo alexhegit aporta texto Apache-2.0. El uso comercial queda, como mínimo, en una zona jurídica incierta.
- Origen de los datos: las métricas son de la competición Microduck Arena y no equivalen a benchmarks generales; no hay MMLU, HumanEval ni similares.
- No documentado: arquitectura interna de la red, número de parámetros, cuantizaciones, latencia y huella de memoria.
- Sesgos: no se han documentado sesgos, aunque el dataset y la metodología completos no están disponibles y podrían presentar sesgo hacia la semilla 5 y las 26 acciones iniciales preservadas.
- Dependencia de versiones: la reproducibilidad está ligada a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otros entornos pueden no reproducir el mismo resultado.
- Mejoras marginales: las ganancias sobre los bouts base oscilan entre 0,000054 cm y 0,001204 cm, y en seed 5 no hay mejora de puntuación (solo 25 valores de acción ajustados).
- Repositorio de 0,0 GB y 0 descargas: la información de empaquetado es escasa y la discusión pública está abierta a objeciones de los autores originales.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r354-749ce945
- Arena de Microduck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base citados: https://huggingface.co/DenRakEiw , https://huggingface.co/alinalabaz , https://huggingface.co/rumezhak , https://huggingface.co/alexhegit
- Repositorio de la arena y runner: no disponible en la información proporcionada

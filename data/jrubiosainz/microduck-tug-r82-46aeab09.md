# jrubiosainz/microduck-tug-r82-46aeab09

## Resumen

`jrubiosainz/microduck-tug-r82-46aeab09` es una política de control entrenada por jrubiosainz para la prueba de Tug of War de la Microduck Arena, un espacio de competición de robots simulados alojado en Hugging Face Spaces por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es una política de robótica en simulación, exportada en ONNX, que produce secuencias de acciones para un robot cuadrúpedo Microduck en un entorno MuJoCo.

El modelo es un remix construido mediante fusión (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (DenRakEiw, alinalabaz, rumezhak, alexhegit y el propio jrubiosainz). Su aportación propia es una búsqueda local que ajusta unas pocas acciones al final de cada combate y conserva el cambio solo si la puntuación en el código de la Arena mejora. Las primeras 26 acciones de cada combate no se tocan.

La relevancia es acotada pero clara para quien sigue la Microduck Arena: la ficha documenta con precisión trazable el origen de cada combate, el hash SHA-256 de la política y un recibo de reproducción reproducible en Linux x86_64. El puntaje medio declarado es de 169,007061 cm en cinco combates semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control exportada en ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte es el de un combate de la Arena) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible (el autor declara que las fuentes no tienen licencia salvo el componente de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se publican detalles de arquitectura de la red: la model card solo indica que la política se ejecuta con ONNX Runtime y se evalúa con MuJoCo, y que la librería asociada es `microduck` con etiquetas `microduck-policy` y `microduck-arena`. El pipeline declarado es `robotics`.

El entrenamiento combina el trabajo previo de veinte políticas fusionadas y una búsqueda local propia. Para cada uno de los cinco combates semilla se parte del mejor combate publicado para esa semilla y se aplica una búsqueda que modifica un número reducido de acciones cerca del final del combate; el cambio se acepta únicamente si la repetición sobre el código de la Arena obtiene una puntuación mayor. El resto de combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`. El SHA-256 de la política es `46aeab092f209555bb940209bb7f6734382006e1308414a479039dffc38e2d89`, y dos procesos independientes en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 reprodujeron los mismos resultados y la misma traza (`x86-replay-receipt.json`).

## Capacidades

- Control de un robot simulado Microduck en la prueba de Tug of War de la Microduck Arena.
- Generación de secuencias de acciones en el entorno MuJoCo, ejecutadas a través de ONNX Runtime.
- Reproducción determinista verificada en dos procesos separados en Linux x86_64 con las versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Operación por fusión de políticas: reutiliza redes de otros autores para los combates de copa y aplica ajustes propios en los combates de rating.
- Trazabilidad de resultados: la model card reporta por semilla la puntuación en centímetros y la fuente exacta del combate de partida.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Participación en la Microduck Arena: la política está pensada para inscribirse en el espacio de competición Tug of War y competir en las semillas de rating. Es adecuada porque su puntuación está medida sobre el código oficial de la Arena.
- Sustitución de políticas base en experimentos de búsqueda: el autor documenta cuánto añadió su búsqueda sobre cada combate de partida, lo que permite medir con precisión el efecto de una estrategia de optimización local concreta.
- Referencia para fusión de políticas (`base_model_relation: merge`): la ficha enumera veinte modelos base y sus revisiones exactas, útil como caso de estudio de cómo componer redes con autoría múltiple y trazarla.
- Verificación de reproducibilidad: sirve como ejemplo de recibo de reproducción con hash de política y resultados consistentes en dos procesos, aplicable a auditorías de políticas de simulación.
- Baseline en experimentos de la librería `microduck`: al estar exportada en ONNX y con versiones de dependencias fijadas, se puede cargar en un pipeline de evaluación local sin las dependencias del espacio de competición.
- Estudio de estrategias de ajuste de trayectoria: la restricción de no tocar las primeras 26 acciones y ajustar solo el final del combate es un patrón reutilizable en problemas de control episódico con función de recompensa conocida.
- Evaluación comparativa de políticas publicadas: las cinco semillas y la media (169,007061 cm) permiten ordenar esta política frente a otras entradas de la Arena.

## Benchmarks y rendimiento

| Combate | Puntuacion (cm) | Punto de partida | Aportacion propia |
|---|---|---|---|
| Seed 1 | 169,05842 | DenRakEiw `git-pull-force-v17t-169007` (169,05842 cm) | sin cambios |
| Seed 2 | 169,12675 | DenRakEiw `git-pull-force-v17b-169006` (169,12675 cm) | sin cambios |
| Seed 3 | 168,82380 | `tug-rating-v23` de alinalabaz (168,82331 cm) | +0,000489 cm |
| Seed 4 | 169,46836 | DenRakEiw `git-pull-force-v17i-169006` (169,46826 cm) | +0,000095 cm |
| Seed 5 | 168,55797 | DenRakEiw `git-pull-force-v17r-169007` (168,55797 cm) | mismo resultado, 31 valores de acción ajustados |
| Media | 169,007061 | — | — |

## Requisitos de hardware

- El modelo es una política de control exportada en ONNX; la model card no publica tamaño de parámetros ni VRAM estimada, así que no hay cifra disponible para inferencia.
- La evaluación se realizó en CPU, en Linux x86_64, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en dos procesos separados del runner 5 de la Arena.
- No se indica ninguna GPU recomendada (A100, H100, RTX 4090 ni similares) ni tamaño de memoria necesario.
- No se ofrecen opciones de despliegue adicionales como vLLM, llama.cpp, Ollama o TGI; el entorno de referencia es ONNX Runtime junto a MuJoCo.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion de referencia | Fuente | Licencia declarada |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r82-46aeab09` | Política remix (merge) | Media 169,007061 cm en 5 seeds | Este repositorio | No disponible (fuentes sin licencia salvo componente Apache-2.0) |
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | Política base | 169,05842 cm en seed 1 | Cita en la model card | No disponible |
| `alinalabaz/microduck-tug-rating-v23` | Política base | 168,82331 cm en seed 3 | Cita en la model card | No disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base | No disponible | Cita en la model card | No disponible |
| `alexhegit/microduck-tug-rocm` | Política base | No disponible | Cita en la model card | Apache-2.0 |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- La licencia no está disponible a nivel del repositorio. El autor indica que las fuentes declaran no tener licencia, que no se relicencia su trabajo y que no pidió permiso previo a los autores; solo el componente de alexhegit es Apache-2.0 y su texto se incluye. Antes de un uso comercial hay que revisar `NOTICE` y contactar con cada autor.
- La contribución propia en las seeds 1, 2 y 5 es nula o nula en puntuación (en la seed 5 solo se ajustaron 31 valores de acción sin mejorar el resultado), por lo que la mayor parte del rendimiento proviene del trabajo de terceros.
- No se proporcionan datos sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de texto.
- La reproducibilidad verificada depende de las versiones exactas de numpy, MuJoCo y ONNX Runtime; cabe esperar divergencias con otras versiones.
- El tamaño del repositorio se indica como 0.0 GB en los metadatos; no hay detalles públicos de pesos, arquitectura ni número de parámetros.
- El autor pide que cualquier autor de las fuentes que se oponga abra una discusión en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r82-46aeab09
- Microduck Arena (Hugging Face Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base `DenRakEiw/microduck-git-pull-force-v17t-169007`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17t-169007
- Base `DenRakEiw/microduck-git-pull-force-v17b-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Base `DenRakEiw/microduck-git-pull-force-v16-169004`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Base `DenRakEiw/microduck-git-pull-force-v17-169005`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Base `DenRakEiw/microduck-git-pull-force-v17i-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Base `DenRakEiw/microduck-git-pull-force-v17r-169007`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17r-169007
- Base `DenRakEiw/microduck-git-pull-force-rating-v2-169002`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Base `alinalabaz/microduck-tug-rating-v22`: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Base `alinalabaz/microduck-tug-rating-v21`: https://huggingface.co/alinalabaz/microduck-tug-rating-v21
- Base `alinalabaz/microduck-tug-rating-v20`: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Base `alinalabaz/microduck-tug-rating-v19`: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Base `alinalabaz/microduck-tug-rating-v7`: https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Base `alinalabaz/microduck-tug-cup8`: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Base `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Paper, blog o repositorio adicional: no disponible.

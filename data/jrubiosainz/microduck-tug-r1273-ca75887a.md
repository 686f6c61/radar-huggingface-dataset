# jrubiosainz/microduck-tug-r1273-ca75887a

## Resumen

`microduck-tug-r1273-ca75887a` es una política neuronal para el entorno de simulación Tug of War de Microduck Arena, un espacio de competición de robótica editado por Pollen Robotics. Lo publica el usuario de Hugging Face jrubiosainz y se distribuye como modelo ONNX dentro de la librería `microduck`, con pipeline declarado `robotics`. No es un modelo de lenguaje: es un controlador entrenado para una tarea concreta de simulación, el arrastre (tug of war) de un microduck, y el propio autor advierte de que no sirve para controlar un robot real.

El modelo es un "remix": parte de las mejores puntuaciones publicadas por otros autores en cada uno de los cinco seeds de la modalidad rating y aplica una búsqueda propia que modifica únicamente unas pocas acciones cerca del final de cada combate. El resultado medio declarado es de 169,727274 cm, con mejoras de entre 0 y 0,029254 cm sobre las puntuaciones de partida. El resto de combates, incluidos todos los de la modalidad cup, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`.

Su relevancia es acotada pero clara: documenta un método reproducible de optimización de políticas de simulación con verificación por replay en dos procesos independientes de Linux x86_64, e ilustra los problemas de trazabilidad de licencias en modelos derivados de múltiples fuentes sin licencia declarada. El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de política en formato ONNX; no se detalla el tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control por pasos de simulación, no modelo de secuencia de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no especifican licencia; solo alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El autor no describe la arquitectura interna de la red ni el procedimiento de entrenamiento de las políticas originales. Lo que sí detalla es el mecanismo de construcción de esta entrada: cada combate de la modalidad rating arranca de la mejor política publicada para ese seed y se aplica una búsqueda que reescribe unas pocas acciones cerca del final del combate. El cambio se valida reproduciéndolo con el código propio de la Arena y se conserva solo si la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas.

La búsqueda solo produjo mejoras medibles en dos de los cinco seeds: 0,000197 cm en el Seed 1 (partiendo de `tug-rating-v123` de alinalabaz, 169,71912 cm) y 0,029254 cm en el Seed 4 (partiendo de `tug-rating-v157`, 170,31189 cm). Los Seeds 2, 3 y 5 se mantienen sin cambios respecto de `tug-r806-21fea38e`, `tug-rating-v176` y `tug-rating-v187`. Las puntuaciones finales son 169,71931, 169,23400, 170,02007, 170,34115 y 169,32185 cm.

La cadena de derivación tiene al menos cinco niveles: `songkran-duck-tug14` (DenRakEiw) → `tug-cup7-tug14-search-own` (rumezhak) → `tug-cup8-a66-g66-centre` (jrubiosainz) → esta entrada. Las 20 referencias a modelos base con relación `merge` confirman que el artefacto integra pesos de numerosos repositorios de terceros.

## Capacidades

- Generación de acciones de control para el entorno simulado Microduck Arena Tug of War.
- Rendimiento optimizado específicamente en la modalidad rating de cinco seeds; el resto de combates se resuelve con la red de `microduck-tug-cup8-a66-g66-centre`.
- Ejecución en ONNX Runtime 1.24.4 sobre Linux x86_64 con MuJoCo 3.10.0 y numpy 2.4.1.
- Replay determinista: dos procesos independientes produjeron los mismos cinco resultados y la misma traza.
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Competición en Microduck Arena: se sube como entrada de la modalidad rating del espacio de Pollen Robotics y se compara su puntuación media de 169,727274 cm frente a las existentes.
- Investigación en optimización por búsqueda local: el método de reescribir solo acciones finales y validar por replay sirve como referencia para experimentos de refinamiento de políticas ya publicadas.
- Reproducibilidad de resultados de simulación: el `x86-replay-receipt.json` permita replicar las cinco trazas en Linux x86_64 con las versiones exactas de numpy, MuJoCo y ONNX Runtime indicadas.
- Análisis de trazabilidad de modelos derivados: la cadena de 20 modelos base y el fichero `NOTICE` con revisiones exactas son un caso práctico para estudiar atribución y cumplimiento de licencias en artefactos de tipo merge.
- Docencia sobre clones y merge de políticas: sirve para mostrar cómo pequeñas variaciones de puntuación dependen de la semilla y de pocas acciones finales.
- Gestión de objeciones de autoría: el repositorio incluye un canal de discusión abierto explícitamente para que cualquier autor de las fuentes solicite retirada, útil como ejemplo de proceso de gobernanza en modelos derivados sin licencia.

## Benchmarks y rendimiento

| Seed | Puntuación (cm) | Fuente de partida | Aportación de esta búsqueda |
|---|---|---|---|
| 1 | 169,71931 | alinalabaz/`tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| 2 | 169,23400 | jrubiosainz/`tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| 3 | 170,02007 | alinalabaz/`tug-rating-v176` (170,02007 cm) | sin cambios |
| 4 | 170,34115 | alinalabaz/`tug-rating-v157` (170,31189 cm) | +0,029254 cm |
| 5 | 169,32185 | alinalabaz/`tug-rating-v187` (169,32185 cm) | sin cambios |
| Media | 169,727274 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no son aplicables a una política de control robótico en simulación.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto ocupa 0,0 GB en el repositorio, lo que sugiere un tamaño muy reducido, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponibles. El autor no cita hardware de ejecución; la verificación se hizo en Linux x86_64 con ONNX Runtime 1.24.4, sin detallar acelerador.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del repo, aunque no hay dato confirmado ni modelo de GPU equivalente para la política original de MuJoCo.
- Opciones de despliegue: ONNX Runtime 1.24.4 (única ruta documentada), con MuJoCo 3.10.0 y numpy 2.4.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Ámbito | Puntuación rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1273-ca75887a` | Tug of War, rating y cup | 169,727274 de media (máx. 170,34115 en Seed 4) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Tug of War, rating | 169,71912 (Seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Tug of War, rating | 170,31189 (Seed 4) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v176` | Tug of War, rating | 170,02007 (Seed 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v187` | Tug of War, rating | 169,32185 (Seed 5) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Tug of War, rating | 169,23400 (Seed 2) | no disponible | Hugging Face |

No hay comparación con modelos de otras categorías: se trata de un artefacto específico de un simulacro concreto.

## Limitaciones y advertencias

- Solo simulación: el propio autor indica explícitamente que no es un controlador para un robot real.
- Licencias sin resolver: las fuentes de alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit declaran mayoritariamente ausencia de licencia; solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye. El autor advierte de que no pidió permiso y de que nada se vuelve a licenciar. Riesgo legal para uso comercial.
- Cadena de derivación larga y poco verificable: 20 modelos base declarados con relación `merge`, varios de ellos "remix" a su vez, lo que complica la atribución.
- Mejoras marginales: solo dos de los cinco seeds cambian, con incrementos de 0,000197 cm y 0,029254 cm, dentro del ruido esperable de una evaluación física simulada.
- Dependencia de semilla: las puntuaciones están ligadas a los cinco seeds concretos; no hay evidencia generalizada a otros seeds u otras tareas.
- Reproducibilidad condicionada al entorno exacto: MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4 sobre Linux x86_64.
- Zero descargas y zero "likes": sin validación externa de la comunidad en el momento de la consulta.
- El repositorio declara 0,0 GB, lo que impide verificar empíricamente el contenido del paquete.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jrubiosainz/microduck-tug-r1273-ca75887a
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente Seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Fuente Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Fuente Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Repositorio con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros mencionados en la model card: `x86-replay-receipt.json` y `NOTICE` (dentro del repositorio del modelo)

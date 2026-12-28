# jrubiosainz/microduck-tug-r1003-22555fca

## Resumen

`microduck-tug-r1003-22555fca` es una política de control para robótica publicada por el usuario de Hugging Face `jrubiosainz` dentro del ecosistema Microduck Arena, un entorno de simulación de MuJoCo orientado a competiciones de robots articulados. El modelo resuelve una tarea concreta de la competición Tug of War: generar secuencias de acciones para que un robot simulado gane un pulso ("tug") maximizando la distancia medida en centímetros. No es un modelo de lenguaje ni un controlador para hardware real: la propia model card indica explícitamente que es solo de simulación y que no debe usarse en un robot físico.

Se trata de un remix construido sobre más de veinte políticas previas de otros autores (fundamentalmente `alinalabaz`, `DenRakEiw` y `rumezhak`), con una contribución propia de búsqueda sobre las acciones finales de cada combate. El resultado publicado es una política en formato ONNX con cinco combates de rating, con una media de 169,72 cm. Su relevancia es acotada pero clara: el repositorio documenta el linaje completo de los pesos, el hash SHA-256 de la política y un recibo de reproducción verificada en dos procesos independientes de Linux x86_64, lo que en este tipo de competiciones es una práctica de trazabilidad poco habitual.

El tamaño del repositorio es de 0,0 GB según la ficha de Hugging Face, lo que indica un artefacto de pesos muy pequeño y un pipeline de tipo `robotics`. No hay información sobre arquitectura, parámetros ni contexto, porque no aplica al tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en ONNX; red neuronal de descripción no publicada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible para este artefacto; las fuentes déclaran licencias heterogéneas (algunas sin licencia, `alexhegit` bajo Apache-2.0) |
| Formato de pesos | ONNX (biblioteca `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

No se ha publicado la arquitectura interna de la red. La información disponible indica que la política se distribuye en ONNX y que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1 en el runner de la Arena. El modelo es un artefacto derivado con relación `merge` respecto a más de veinte modelos base, entre ellos `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, las series `alinalabaz/microduck-tug-rating-v7` a `v153`, las `DenRakEiw/microduck-git-pull-force-v16` a `v17` y `microduck-songkran-duck-tug14`, y `rumezhak/microduck-tug-cup7-tug14-search-own`.

El proceso de creación descrito es una búsqueda local sobre las acciones finales de cada combate de rating: cada combate parte del mejor resultado publicado para su semilla, se modifican unas pocas acciones cerca del final, se reproduce el combate con el código oficial de la Arena y se conserva el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate se dejan intactas. La contribución declarada es pequeña en magnitud (0,000197 cm a 0,834411 cm) y nula en dos de las cinco semillas. El hash SHA-256 de la política es `22555fca6f680e4aa9be520ed2804ee4f2d03cce9d98afb922754fe30f415f3d`, y el `NOTICE` del repositorio lista cada fuente con su revisión exacta.

## Capacidades

- Control de política para la tarea Tug of War de Microduck Arena: genera acciones para el robot simulado y maximiza la distancia en centímetros.
- Aplicable a los combates de rating con semillas 1 a 5, con los resultados publicados en la model card.
- Aplicable a los combates de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`, según indica el autor.
- Inferencia en ONNX Runtime sobre Linux x86_64 en el runner de la Arena.
- Reproducibilidad verificada: dos procesos independientes dieron los mismos cinco resultados y la misma traza (recibo `x86-replay-receipt.json`).
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni capacidades de visión, audio o texto, por ser una política de control de robótica.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como entrada de rating en la competición Tug of War para medir la puntuación frente a otras políticas, con resultados numéricos trazables por semilla.
- Reproducción de experimentos de simulación: el recibo `x86-replay-receipt.json` permite a un investigador verificar los cinco combates en un entorno controlado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y comprobar que la política reproduce el mismo comportamiento.
- Base para nuevas búsquedas locales: el procedimiento de modificar acciones finales y revalidar con el código de la Arena se puede reutilizar como punto de partida para iterar sobre estas cinco semillas.
- Punto de partida para innersourcing de políticas: el autor documenta el linaje de más de veinte políticas previas, lo que permite rastrear qué contribución de cada ancestro llega a esta versión.
- Formación de benchmarks de robótica simulada: puede usarse como referencia de puntuación (media de 169,72 cm) en comparativas de políticas de control dentro del ecosistema microfabricado de Microduck.
- Análisis de robustez y sensibilidad de la búsqueda: las semillas 1, 2 y 4 muestran ganancias de 0,000197, 0,101489 y 0,834411 cm, lo que permite estudiar la varianza de la búsqueda según la semilla inicial.

## Benchmarks y rendimiento

La model card publica los resultados de los cinco combates de rating (distancia en centímetros):

| Combate de rating | Resultado (cm) | Fuente de partida | Aporte de la búsqueda |
|---|---|---|---|
| Semilla 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Semilla 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Semilla 3 | 170,01635 | `alinalabaz/microduck-tug-rating-v153` (170,01635 cm) | sin cambios |
| Semilla 4 | 170,30896 | `alinalabaz/microduck-tug-rating-v116` (169,47455 cm) | +0,834411 cm |
| Semilla 5 | 169,32176 | `alinalabaz/microduck-tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,720078 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto de pesos muy pequeño.
- GPU recomendadas: no disponible; la evaluación se realizó en CPU sobre Linux x86_64 con el runner de la Arena.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del artefacto, la inferencia parece viable en CPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1 en Linux x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La model card solo documenta que dos procesos separados produjeron los mismos resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Puntuación media o de referencia | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1003-22555fca` | Media de 169,720078 cm en las cinco semillas de rating | Política ONNX, relación `merge` | No disponible (fuentes heterogéneas) | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | 169,71912 cm en la semilla 1 | Política Microduck | No declarada | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v153` | 170,01635 cm en la semilla 3 | Política Microduck | No declarada | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | 169,47455 cm en la semilla 4 | Política Microduck | No declarada | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | No disponible | Política Microduck | No disponible | Pública en Hugging Face |

Las comparativas disponibles se limitan a las políticas citadas como base; no se han encontrado otros modelos comparables fuera del ecosistema Microduck en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card advierte explícitamente que no es un controlador para un robot real.
- Contribución marginal: dos de las cinco semillas no mejoran en absoluto y las ganancias en las demás van de 0,000197 cm a 0,834411 cm, por lo que la mejora neta es muy pequeña.
- Licencias heterogéneas: las fuentes `alinalabaz`, `DenRakEiw` y `rumezhak` no declaran licencia; solo `alexhegit` es Apache-2.0. El autor indica que el trabajo de esas fuentes no se relicencia y que no contactó con sus autores antes de publicar esta entrada. Si algún autor se opone, existe un hilo de discusión en el repositorio.
- Linaje complejo: el modelo declara más de veinte modelos base con relación `merge`, lo que dificulta determinar la contribución original concreta de cada uno.
- Sin arquitectura, parámetros ni contexto documentados: no es posible evaluar coste de inferencia, sesgos internalizados ni generalización fuera de la tarea.
- Sin idiomas soportados ni capacidad de texto: no debe utilizarse en aplicaciones de lenguaje.
- Posibles sesgos derivados de las políticas base: no hay información sobre los datos de entrenamiento de las fuentes originales.
- Riesgo de sobreajuste a las cinco semillas de rating: las mejoras se han verificado solo en esas semillas, no en los combates de copa ni en otras condiciones.
- El hash de la política y el recibo de reproducción están asociados a versiones concretas de dependencias (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios en estas versiones pueden invalidar la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1003-22555fca
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente principal citada: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Políticas base destacadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v153, https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Otras fuentes del linaje: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm

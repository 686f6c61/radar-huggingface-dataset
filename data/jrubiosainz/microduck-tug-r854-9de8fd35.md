# jrubiosainz/microduck-tug-r854-9de8fd35

## Resumen

`jrubiosainz/microduck-tug-r854-9de8fd35` es una política neuronal de control para robótica publicada por el usuario jrubiosainz en Hugging Face, pensada exclusivamente para su uso dentro de la Microduck Arena en la modalidad Tug of War (tira y afloja). No es un controlador para un robot físico: la model card indica de forma explícita que se trata de una entrada de simulación ("Simulation only"). Se distribuye con la librería `microduck`, pipeline `robotics` y etiquetas de ONNX, `microduck-policy` y `microduck-arena`.

El modelo es un remix derivado de veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz), construido mediante fusión (`base_model_relation: merge`) y una búsqueda posterior sobre los valores de acción de cada combate. Su relevancia es estrictamente de comunidad y de competición dentro del ecosistema Microduck Arena: no es un modelo de lenguaje, no tiene capacidades de chat ni de razonamiento general, y su desempeño se mide únicamente en centímetros recorridos en el simulador.

El resultado agregado es una media de 169,639019 cm en los cinco combates de rating (seeds 1 a 5), con mejoras marginales sobre las políticas base que van de 0,000191 cm a 0,818831 cm. El repositorio ocupa 0,0 GB según los metadatos de Hugging Face y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para robótica simulada, distribuida en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible (la card declara que las fuentes no se relicencian; solo el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (según las etiquetas y la mención a ONNX Runtime en la card) |

Datos adicionales de trazabilidad:

| Parametro | Valor |
|---|---|
| SHA-256 de la política | `9de8fd3501d402f95055064452ef64796bd680e5c317172d52de970f453eb571` |
| Pipeline | robotics |
| Librería | microduck |
| Relación con modelos base | merge |
| Tamaño del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-28T10:32:37.000Z |
| Fecha de actualización | 2026-12-28T10:32:39.000Z |
| Región | us |
| Número de modelos base | 20 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se indica número de capas, tipo de capa, dimensión de las activaciones ni número de parámetros. Lo que sí se detalla es el procedimiento de construcción. Partiendo de fuentes publicadas por otros autores, se entrenó una red propia derivada de `microduck-tug-cup8-a66-g66-centre` —a su vez un fine-tuning de `rumezhak/microduck-tug-cup7-tug14-search-own` realizado sobre `DenRakEiw/songkran-duck-tug14`, con un pequeño ajuste propio—, que se emplea en todos los combates de copa.

El método de búsqueda descrito en la model card es de tipo hill climbing discreto sobre la trayectoria de acciones: cada combate de rating parte del mejor combate publicado para esa semilla y el search modifica unos pocos valores de acción cerca del final del episodio, reproduce el combate con el código de la Arena y conserva el cambio únicamente si la puntuación mejora. Las primeras 26 acciones de cada combate se dejan intactas. Para la semilla 5 no se mejora la puntuación (169,32169 cm en ambos casos), pero sí se ajustan 40 valores de acción. Este esquema implica un sobreajuste deliberado a las condiciones concretas de cada semilla del simulador.

La validación es reproducible: dos procesos Linux x86_64 independientes ejecutados en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, documentados en `x86-replay-receipt.json`. No consta uso de RLHF, DPO ni ningún esquema de entrenamiento por preferencias humanas, ni datasets de texto.

## Capacidades

- Política de control para la modalidad Tug of War de Microduck Arena, con acción discreta sobre valores de acción de la red.
- Inferencia en formato ONNX, ejecutable con ONNX Runtime.
- Comportamiento de rating por semilla: la card publica cinco combates (seeds 1 a 5) con puntuaciones específicas.
- Reutilización de la red de copa (`microduck-tug-cup8-a66-g66-centre`) para todos los combates de copa.
- Reproducibilidad verificable mediante SHA-256 y recibo de replay en x86_64.
- No soporta generación de texto, visión, audio, tool calling, agentes, multi-step reasoning ni capacidades multilingües.
- No dispone de modo "thinking"; las etiquetas think no aparecen en la model card.

## Casos de uso

- Competición en Microduck Arena, Tug of War de rating: el modelo sirve como entrada en las semillas 1 a 5, donde sus puntuaciones de 169,71931, 169,23400, 169,62672, 170,29338 y 169,32169 cm mejoran o igualan a las políticas base con la misma semilla.
- Combates de copa en la Arena: al emplear la red de `microduck-tug-cup8-a66-g66-centre`, el modelo puede usarse como referencia para evaluar si una nueva política de copa gana o pierde frente a una base consolidada.
- Validación de infraestructura de simulación: el repositorio incluye `x86-replay-receipt.json` generado con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, por lo que sirve como caso de prueba de reproducibilidad de un pipeline de simulación en dos procesos independientes.
- Estudio de métodos de búsqueda sobre trayectorias: el cambio controlado de un subconjunto de valores de acción (con las 26 primeras acciones fijas) es un ejemplo reproducible de búsqueda local aplicada a políticas ya publicadas, útil para comparar estrategias de refinado.
- Benchmarking comunitario de políticas: las puntuaciones por semilla permiten situar nuevas propuestas frente a un listón explícito y verificado por tres ejecuciones en la misma máquina.
- Publicación de derivados trazables: la lista de 20 modelos base con relación `merge` y el archivo `NOTICE` con revisiones exactas ofrecen un patrón de atribución para repositorios que fusionan políticas de varios autores.
- Integración en scripts de evaluación propios: al cargarse como ONNX, la política puede invocarse desde un script Python con ONNX Runtime dentro del código de la Arena, sin necesidad de infraestructura de GPU de grandes modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos en centímetros recorridos en el simulador (no se emplean MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje):

| Combate | Puntuación (cm) | Política base | Puntuación base (cm) | Mejora del search (cm) |
|---|---|---|---|---|
| Seed 1 | 169.71931 | alinalabaz/tug-rating-v123 | 169.71912 | 0.000191 |
| Seed 2 | 169.23400 | alinalabaz/tug-rating-v66 | 169.13251 | 0.101489 |
| Seed 3 | 169.62672 | alinalabaz/tug-rating-v88 | 168.93774 | 0.688976 |
| Seed 4 | 170.29338 | alinalabaz/tug-rating-v116 | 169.47455 | 0.818831 |
| Seed 5 | 169.32169 | alinalabaz/tug-rating-v132 | 169.32169 | 0 (40 valores de acción ajustados) |
| Media | 169.639019 | — | — | — |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K o similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política se ejecuta en ONNX Runtime sobre CPU, según la evidencia de replay en dos procesos Linux x86_64 del runner de la Arena.
- GPU recomendadas: no disponible; el entorno de verificación documentado es CPU con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible explícitamente, aunque el tamaño nulo del repositorio y la ejecución en CPU del runner sugieren requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4); el resto de servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) no son aplicables a este tipo de política y no constan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de referencia | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r854-9de8fd35 | Política ONNX para Tug of War, remix de 20 modelos | Media de 169.639019 cm en seeds 1-5 | no aplica | no disponible | Hugging Face, 0 descargas |
| alinalabaz/microduck-tug-rating-v123 | Política base citada (seed 1) | 169.71912 cm en la misma semilla | no aplica | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v66 | Política base citada (seed 2) | 169.13251 cm en la misma semilla | no aplica | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v88 | Política base citada (seed 3) | 168.93774 cm en la misma semilla | no aplica | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v116 | Política base citada (seed 4) | 169.47455 cm en la misma semilla | no aplica | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v132 | Política base citada (seed 5) | 169.32169 cm en la misma semilla | no aplica | no disponible | Hugging Face |

Las comparaciones con arquitecturas de robotica o con modelos de lenguaje alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte de forma explícita de que el modelo no es un controlador para un robot real.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no responde a prompts en el sentido habitual.
- Sobreajuste a semillas: las mejoras provienen de cambios en los valores de acción cerca del final de cada combate, con las primeras 26 acciones fijas; esto limita la generalización a condiciones distintas de las cinco semillas del rating.
- Herencia de licencias no resueltas: la card indica que las fuentes no declaran licencia y que no se relicencian; solo el trabajo de alexhegit es Apache-2.0. Para uso derivado hay que revisar el archivo `NOTICE` y las condiciones de cada fuente.
- Restricciones de uso comercial: no disponibles de forma explícita; la ausencia de licencia declarada en las fuentes es un riesgo legal que debe evaluarse antes de cualquier uso fuera de la Arena.
- Autoría compartida: el autor reconoce que no pidió permiso a los autores de las fuentes antes de publicar la fusión y ofrece el hilo de discusión del repositorio para que cualquier autor muestre objeción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero existe riesgo de resultados inflados si se cambia el entorno de ejecución, la versión de MuJoCo o el conjunto de semillas.
- Idiomas: no aplica; no se declaran idiomas soportados.
- Sesgos: no disponibles en la información proporcionada.
- Métricas ausentes: no se publican parámetros, arquitectura, latencia ni throughput, lo que impide cualquier análisis de eficiencia más allá de la reproducción en el runner de la Arena.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r854-9de8fd35
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado para combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Fuente seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v132
- Fuente de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente bajo Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Otros modelos base citados: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/alinalabaz/microduck-tug-cup8, https://huggingface.co/alinalabaz/microduck-tug-rating-v19, https://huggingface.co/alinalabaz/microduck-tug-rating-v20, https://huggingface.co/alinalabaz/microduck-tug-rating-v21, https://huggingface.co/alinalabaz/microduck-tug-rating-v22, https://huggingface.co/alinalabaz/microduck-tug-rating-v7
- Otros modelos propios citados: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Archivos de evidencia y atribución en el repositorio: `x86-replay-receipt.json` y `NOTICE`

# AI-KSK/offseries-seven-image-models-arena-210

## Resumen

AI-KSK/offseries-seven-image-models-arena-210 no es un modelo de IA, sino un repositorio documental publicado por el proyecto AI-KSK que recoge un experimento comparativo (arena test) sobre siete modelos abiertos de generacion de imagen. El repositorio contiene el registro escrito, tablas de puntuacion y notas por genero de un episodio de 15 minutos en el que se generaron 210 imagenes (7 modelos x 10 generos x 3 semillas) con un mismo conjunto de prompts y se evaluaron con dos rubricas independientes.

Los siete modelos evaluados son MiniMax H3 Image, SenseNova U1.6, FLUX.2 Dev, Qwen-Image-2.1, Ming Image Design, BRIA FIBO 2.0 Dev y Krea 2 RAW. El interes del material reside en que reporta de forma transparente las puntuaciones de ambas rubricas, los tiempos medianos de generacion por imagen, la estabilidad entre semillas y una tabla de recomendacion de modelo segun el tipo de trabajo, sin redistribuir pesos.

El repositorio no incluye ningun modelo entrenado ni codigo ejecutable: su tamano es de 0.0 GB y su contenido son documentos Markdown, CSV y una portada en WebP. La licencia declarada es Apache 2.0 y los idiomas de la documentacion son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio documental, no contiene modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se redistribuyen pesos; assets en Markdown, CSV, JSON y WebP) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Se trata de un registro de evaluacion (benchmark) de terceros. El diseno experimental consistio en aplicar un mismo conjunto de prompts por genero a siete modelos de generacion de imagen, renderizando tres semillas por combinacion modelo-genero, lo que da una matriz de 210 imagenes.

La evaluacion se realizo con dos rubricas independientes que no comparten codigo de puntuacion: una rubrica de agente local con seis dimensiones (estetica, detalle, seguimiento de instrucciones, composicion, estructura y control de defectos) y una rubrica GPT en linea con dos componentes ponderados al 50 por ciento (seguimiento de instrucciones y calidad visual). El autor advierte explicitamente que las escalas de ambas rubricas son distintas y que solo son comparables el orden y el solapamiento, no las puntuaciones absolutas.

## Capacidades

- El repositorio no ofrece capacidades de inferencia; su funcion es documental y comparativa.
- Incluye una matriz de prompts (extracto) con una fila por imagen generada.
- Incluye una comprobacion de instrucciones complejas con cinco restricciones por modelo.
- Incluye notas por genero que indican que modelos destacan en cada uno.
- Incluye estadisticas de tiempo mediano por imagen y de estabilidad entre tres semillas.
- Incluye dos tablas de puntuacion en CSV (rubrica de agente local y rubrica GPT en linea).
- Incluye una tabla de seleccion de modelo segun el tipo de trabajo.
- Incluye un resumen del episodio con el resultado de interseccion entre ambas rubricas.

## Casos de uso

- Seleccion de modelo de generacion de imagen por genero: consultar `reports/十大题材评价.md` antes de elegir un modelo para retrato realista, ilustracion de comic chino, paisaje, macro comercial, concepto surrealista, vestuario de epoca, accion de dos personas, poster chino/ingles, vinculacion de atributos en grupos o estructura mecanica.
- Planificacion de latencia en produccion: usar `reports/Seed波动与耗时统计.md` para estimar el tiempo mediano por imagen de cada candidato (SenseNova 20.9 s, Ming 22.7 s, H3 30.3 s, FIBO 39.1 s, Qwen 47.5 s, Krea 61.9 s, FLUX.2 150.5 s) y dimensionar colas de trabajo.
- Validacion de consistencia entre semillas: consultar la nota de estabilidad para decidir que modelo usar en flujos donde la reproducibilidad importa; FIBO varia menos y FLUX.2 es estable en general, mientras que la composicion de Krea oscila en algunos generos.
- Evaluacion de seguimiento de instrucciones complejas: usar `reports/复杂指令核对结果.md` como aviso previo en tareas con multiples restricciones simultaneas (cinco personas, cinco props, vinculacion de color y orden); Qwen-Image-2.1 es el que mas se acerca, mientras que H3 y FLUX.2 lo completan parcialmente.
- Diseno de rubricas de evaluacion propias: el repositorio sirve como referencia metodologica para montar dos rubricas independientes y comparar su solapamiento en lugar de confiar en una unica puntuacion agregada.
- Auditoria de resultados agregados: las tablas CSV permiten recalcular totales y verificar que los totales ocultan la mayor parte de la senal util, tal como senala el autor.
- Referencia para comparativas de modelos abiertos de imagen: el material permite contrastar ordenaciones entre rubricas (por ejemplo, Qwen-Image-2.1 aparece cuarto en la rubrica local con 8.58 y tercero en la GPT con 8.80).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Si se publican puntuaciones de la arena comparativa propia del autor:

| Modelo | Total rubrica agente local | Total rubrica GPT en linea | Segundos medianos por imagen |
|---|---|---|---|
| MiniMax H3 Image | 8.85 | 8.85 | 30.3 |
| FLUX.2 Dev | 8.85 | 8.80 | 150.5 |
| SenseNova U1.6 | 8.72 | 8.70 | 20.9 |
| Qwen-Image-2.1 | 8.58 | 8.80 | 47.5 |
| Ming Image Design | 8.47 | 8.45 | 22.7 |
| BRIA FIBO 2.0 Dev | 8.30 | 8.30 | 39.1 |
| Krea 2 RAW | 8.20 | 8.05 | 61.9 |

Resultado de interseccion: ambas rubricas colocan a los mismos tres modelos en el top tres (con orden distinto): MiniMax H3, SenseNova U1.6 y FLUX.2 Dev. El autor advierte que las escalas de ambas rubricas no son comparables en valor absoluto y que la latencia de H3 no es directamente comparable porque renderiza de forma nativa a 2048x2048.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos ni codigo de ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el repositorio es documental y no requiere instalacion. Las puntuaciones se leen directamente de los dos archivos CSV.
- Latencia y throughput: se reportan tiempos medianos por imagen de los siete modelos evaluados (entre 20.9 s y 150.5 s), medidos en el entorno del autor y no necesariamente trasladables a otro hardware.

## Comparativa con modelos similares

No disponible en el sentido de modelos comparables a este artefacto, ya que se trata de un repositorio de documentacion y no de un modelo. La comparativa interna que si ofrece el repositorio es la siguiente:

| Modelo evaluado | Rubrica local | Rubrica GPT | Latencia mediana (s) | Estabilidad entre semillas |
|---|---|---|---|---|
| MiniMax H3 Image | 8.85 | 8.85 | 30.3 | no disponible en el extracto |
| FLUX.2 Dev | 8.85 | 8.80 | 150.5 | estable en general |
| SenseNova U1.6 | 8.72 | 8.70 | 20.9 | no disponible en el extracto |
| Qwen-Image-2.1 | 8.58 | 8.80 | 47.5 | no disponible en el extracto |
| Ming Image Design | 8.47 | 8.45 | 22.7 | no disponible en el extracto |
| BRIA FIBO 2.0 Dev | 8.30 | 8.30 | 39.1 | varia menos |
| Krea 2 RAW | 8.20 | 8.05 | 61.9 | composicion oscila en algunos generos |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ejecutable; no puede usarse para generar imagenes por si mismo.
- Las puntuaciones de las dos rubricas usan escalas distintas y no deben compararse en valor absoluto; solo el orden y el solapamiento son interpretables.
- La latencia de MiniMax H3 no es directamente comparable con la del resto porque renderiza de forma nativa a 2048x2048.
- Los totales agregados ocultan la mayor parte de la senal util; el propio autor recomienda consultar la tabla por genero antes de elegir modelo.
- El experimento se limita a 10 generos y 3 semillas por modelo, por lo que la variabilidad estimada es acotada.
- La documentacion esta en chino e ingles; no se declara version en castellano.
- El episodio es una prueba de arena de 15 minutos (offseries) y no forma parte de la matriz de 337 episodios del proyecto.
- No se han encontrado datos sobre sesgos, tasas de alucinacion o restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 declarada para el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/offseries-seven-image-models-arena-210
- Indice del proyecto en siete plataformas: https://AIKSK.cc (mencionado en la model card)
- Canal original en Bilibili: no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible

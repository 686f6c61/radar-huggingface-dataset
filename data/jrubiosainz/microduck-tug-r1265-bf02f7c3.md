# jrubiosainz/microduck-tug-r1265-bf02f7c3

## Resumen

`jrubiosainz/microduck-tug-r1265-bf02f7c3` es una politica neuronal en formato ONNX para el juego Tug of War de la Microduck Arena, un entorno de simulacion de robotica mantenido por Pollen Robotics. El modelo lo publica el usuario jrubiosainz y se presenta como un remix de politicas ya publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y GinDuck), con una busqueda propia que mejora ligeramente algunas acciones al final de cada combate.

El problema que resuelve es acotado: maximizar la distancia de tiron (medida en centimetros) en cinco combates de rating (semillas 1 a 5) dentro de la simulacion de la Arena. El autor reporta una media de 169,726995 cm y documenta su contribucion incremental (por ejemplo, +0,000197 cm en la semilla 1 y +0,027859 cm en la semilla 4). Es relevante como ejemplo de investigacion colaborativa y acumulativa en entornos de simulacion, no como controlador de robot real: la propia model card advierte explicitamente de que es solo simulacion.

No hay informacion sobre arquitectura, numero de parametros, longitud de contexto ni licencia de estos pesos. El repositorio ocupa 0,0 GB y el archivo de pesos tiene SHA-256 `bf02f7c30de8bf9e427c38e365d754167f01146e6b1aa41d18263e55731d775e`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal para robotica; fichero de pesos en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible para los pesos; los componentes de alexhegit son Apache-2.0 y el resto de fuentes no declara licencia |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| SHA-256 del fichero de politica | bf02f7c30de8bf9e427c38e365d754167f01146e6b1aa41d18263e55731d775e |
| Relacion con modelos base | merge (20 modelos fuente listados) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura: la informacion publicada solo indica que se trata de una politica neuronal exportada a ONNX y evaluada con el entorno de la Microduck Arena sobre MuJoCo. El autor menciona que la evaluacion se ejecuto en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, y que ambos produjeron los mismos cinco resultados y la misma traza, recogida en `x86-replay-receipt.json`.

El proceso de construccion es de remix y busqueda local: cada combate de rating parte del mejor combate publicado para esa semilla (por ejemplo, `alinalabaz/microduck-tug-rating-v123` para la semilla 1 o `alinalabaz/microduck-tug-rating-v157` para la semilla 4) y una busqueda propia modifica algunas acciones cerca del final del combate. Los cambios se aceptan solo si, al reproducirlos con el codigo de la Arena, la puntuacion mejora. Las primeras 26 acciones de cada combate no se tocan. El resto de combates (todos los de copa) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. No se documentan datos de entrenamiento, numero de tokens, ni etapas de RLHF o DPO.

## Capacidades

- Generacion de acciones de control para el juego Tug of War de la Microduck Arena en simulacion.
- Optimizacion de la distancia de tiron en cinco combates de rating concretos (semillas 1 a 5).
- Reproducibilidad verificada: dos procesos independientes obtienen los mismos resultados y la misma traza.
- Compatibilidad con los combates de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.
- No es un controlador valido para un robot fisico, segun advierte la model card.

## Casos de uso

- Evaluacion de politicas en la Microduck Arena: el modelo sirve como punto de partida o referencia para comparar nuevas busquedas o fine-tunings en los combates de rating de las semillas 1 a 5.
- Investigacion en busqueda y optimizacion de politicas: el caso documenta una metodologia concreta (partir del mejor combate publicado, modificar acciones finales, aceptar solo mejoras verificadas en el simulador) reutilizable en otros entornos.
- Reproduccion de experimentos de robotica simulada: la traza y el recibo de replicacion en x86 permiten auditar resultados de forma independiente con ONNX Runtime y MuJoCo.
- Construccion de politicas por fusion de modelos (model merging): el modelo es un ejemplo real de merge de 20 politicas fuente, util para estudiar estrategias de combinacion de pesos y resultados.
- Linea base para competiciones comunitarias: los resultados de rating por semilla (169,71931 cm, 169,23400 cm, 170,02007 cm, 170,33975 cm y 169,32185 cm) sirven como referencia a batir por otros participantes.
- Validacion de pipelines de inferencia ONNX en simulacion: el autor demuestra el uso de ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64, replicable como test de integracion de despliegue.
- Analisis de atribucion de autorias en modelos derivados: el fichero `NOTICE` y la tabla de origenes permiten trazar que aporta cada autor en un modelo resultado de un merge comunitario.

## Benchmarks y rendimiento

Resultados de rating documentados en la model card (distancia de tiron en centimetros):

| Combate de rating | Resultado (cm) | Origen y aportacion |
|---|---|---|
| Semilla 1 | 169,71931 | Parte de `alinalabaz/microduck-tug-rating-v123` (169,71912 cm); la busqueda anade 0,000197 cm |
| Semilla 2 | 169,23400 | Parte de `jrubiosainz/microduck-tug-r806-21fea38e` (169,23400 cm); sin cambios |
| Semilla 3 | 170,02007 | Parte de `alinalabaz/microduck-tug-rating-v176` (170,02007 cm); sin cambios |
| Semilla 4 | 170,33975 | Parte de `alinalabaz/microduck-tug-rating-v157` (170,31189 cm); la busqueda anade 0,027859 cm |
| Semilla 5 | 169,32185 | Parte de `alinalabaz/microduck-tug-rating-v187` (169,32185 cm); sin cambios |
| Media | 169,726995 | Calculada por el autor |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0,0 GB y no se informa del tamano de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Entorno de ejecucion verificado por el autor: Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; se mencionan variantes `rocm` en modelos base, pero no se especifica si esta politica se ejecuto en ROCm.
- Opciones de despliegue: ONNX Runtime es la unica confirmada; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de rating | Licencia | Relacion con este modelo |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | Politica ONNX para Tug of War | 169,71912 cm (semilla 1) | no disponible | Fuente del combate de la semilla 1; este modelo lo mejora en 0,000197 cm |
| `alinalabaz/microduck-tug-rating-v157` | Politica ONNX para Tug of War | 170,31189 cm (semilla 4) | no disponible | Fuente del combate de la semilla 4; este modelo lo mejora en 0,027859 cm |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Politica ONNX para Tug of War | 169,23400 cm (semilla 2) | no disponible | Fuente del combate de la semilla 2; sin cambios en este modelo |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Politica ONNX para Tug of War | no disponible | no disponible | Red usada por este modelo para todos los combates de copa |

Comparativa de parametros, contexto, rendimiento general y disponibilidad comercial: no disponible.

## Limitaciones y advertencias

- El modelo es solo para simulacion. No es un controlador valido para un robot fisico.
- Su rendimiento esta atado a los cinco combates de rating de la Arena; no hay evidencia publicada de generalizacion a otras semillas, escenarios o tareas.
- Mejora marginal sobre las politicas base: en tres de las cinco semillas los resultados son identicos y en las otras dos las ganancias son de 0,000197 cm y 0,027859 cm.
- La distribucion de los pesos no declara licencia propia. Los componentes de alexhegit son Apache-2.0, pero el resto de fuentes no declara licencia y el autor no pidio permiso previo a los autores; sugiere abrir una discusion en el repositorio si alguno se opone.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma y contexto, por no tratarse de un modelo de lenguaje.
- El repositorio tiene 0,0 GB y 0 descargas y 0 likes en el momento de la consulta; la verificacion de integridad debe hacerse contra el SHA-256 publicado.
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware, por lo que el despliegue en produccion requeria medirlo por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1265-bf02f7c3
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Fuente semilla 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Fuente semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Fuente de la cadena `tug-cup7`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente `songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

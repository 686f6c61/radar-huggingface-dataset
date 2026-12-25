# alinalabaz/microduck-sock-heist-tape-v6

## Resumen

`microduck-sock-heist-tape-v6` es una politica de control para el entorno simulado Microduck Arena (tarea Sock Heist de 6 m), publicada por el usuario de Hugging Face alinalabaz. No es un modelo de lenguaje ni contiene ninguna red neuronal: es un unico archivo ONNX que recibe 61 observaciones y emite 14 acciones, y que internamente almacena cinco cintas de acciones en bucle abierto (una por cada seed oficial del evaluador).

La politica identifica la seed a partir de los angulos articulares de la postura inicial y, a continuacion, reproduce la cinta correspondiente usando como clave la accion que emitio en el paso anterior. Es un remix declarado de la politica `DenRakEiw/microduck-sockrates-v1-4660`: cuatro de las cinco trayectorias son de ese autor y se reproducen sin cambios; solo la seed 1 se ha optimizado aqui (de 4.545 s a 4.540 s), lo justo para cruzar un escalon de temporizacion de 5 ms.

Su relevancia es acotada pero clara dentro de la comunidad de robótica simulada: sirve como ejemplo de ingenieria de evaluacion (replay determinista, busqueda local sobre acciones, ajuste de trayectoria con horizonte decreciente) y mejora marginalmente la media oficial del evaluador, de 4.660 s a 4.659 s, con 5 de 5 episodios finalizados. No es un controlador para un robot real y solo esta evaluada en las cinco seeds oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: tabla de busqueda de cintas de acciones en bucle abierto (lookup por seed) empaquetada en ONNX |
| Parametros totales | No disponible (el modelo no tiene parametros entrenables; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones y salida de 14 acciones por paso |
| Tipos de cuantizacion | No disponible (no procede para un archivo ONNX de tabla de acciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor declara que no se declara licencia para las cintas upstream y que no se afirma ni concede ninguna) |
| Formato de pesos | ONNX (un unico archivo) |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. El archivo ONNX codifica una maquina de estados determinista: lee 61 observaciones, extrae la seed a partir de los angulos articulares de la pose inicial y reproduce una de las cinco cintas de acciones almacenadas, indexando el siguiente paso mediante la accion emitida en el paso previo. Segun la model card, no contiene ninguna red neuronal.

Las cintas proceden de la politica `DenRakEiw/microduck-sockrates-v1-4660` (commit `108f254268f276cd3fb01c4ffb602492831b6496`), ejecutada en una replica exacta x86-64 del evaluador de la Arena para grabar las acciones emitidas. La cadena de autoría upstream incluye `rumezhak/microduck-sock-heist-composite-v19` (seeds 2 y 4) y `rumezhak/microduck-sock-heist-composite-v18` (seeds 1, 3 y 5), con busqueda posterior de DenRakEiw; la card de rumezhak agradece a bp-tsuji y HlibPlakhtii (motion de salida de sprint), lphatnguyen, jrubiosainz y a1rb4Ck.

La unica innovacion tecnica propia se aplica a la seed 1 y se valida en el simulador exacto: (1) busqueda local de acciones individuales sobre el tiempo de finalizacion (ganancia de 1,07 ms); (2) adelantar la postura durante la luz roja, aprovechando que el pato puede permanecer a 3 cm de la marca del gigante y que la geometria del carril es uniforme, mediante un seguidor de movimiento (ajuste de horizonte decreciente de los objetivos articulares sobre diferencias finitas) que desliza al pato 3 mm hacia delante y deja libre su posicion absoluta (24,3 mm de la marca al ultimo paso observado, dentro del circulo); (3) restitucion de los ultimos pasos del run original y nueva busqueda local sobre el tramo final. Se emplea ademas la observacion de limite de motor descrita por DenRakEiw. En total, 174 de los 252 pasos de control difieren de la cinta de origen.

## Capacidades

- Control de politica en simulacion para la tarea Microduck Arena Sock Heist de 6 m, con 5 cintas de acciones en bucle abierto (una por seed oficial).
- Identificacion de seed mediante los angulos articulares de la postura inicial y secuenciacion de acciones indexada por la accion previa.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (el comportamiento es una reproduccion determinista de cintas).
- Capacidades multilingues: no disponible (no es un modelo de texto).
- Capacidad especial: replay optimizado de trayectorias con busqueda local sobre el tiempo de finalizacion y ajuste de horizonte decreciente del seguidor de movimiento (solo seed 1).
- Finalizacion 5/5 en el evaluador oficial (`arena.evaluate`) con una media de 4,659 s.

## Casos de uso

- Evaluacion comparativa de politicas en Microduck Arena: usar este ONNX como referencia de linea base (4,659 s de media oficial) contra la que medir nuevas politicas o tecnicas de busqueda en la misma tarea, en condiciones reproducidas por el evaluador x86-64.
- Analisis de sensibilidad temporal: los escalones de 5 ms del evaluador permiten estudiar cuanto margen real existe entre 4,545 s y 4,540 s en la seed 1, util para agentes de busqueda que optimizan sobre el criterio de tiempo.
- Estudio de ingenieria de replay: el codigo de la card documenta el proceso de grabacion de acciones desde una politica publicada sobre una replica exacta del evaluador, reutilizable como metodologia para exportar politicas GNN o RL a cintas deterministas.
- Investigacion sobre imitacion y destilacion en robótica simulada: las cintas en bucle abierto sirven como conjuntos de datos de trayectoria etiquetados por seed para entrenar o validar regresores de estados a acciones.
- Auditoria de autoría en modelos derivados: la tabla de atribucion por seed (fuente, commit y tiempo) y la nota de licencia no declarada constituyen una plantilla de trazabilidad para remixes de politicas publicas.
- Dispositivos de muy bajo coste: al ser un unico archivo ONNX y no tener red neuronal, el modelo es adecuado para ejecutar la politica en microcontroladores o placas embebidas para validar el flujo de inferencia sin necesidad de GPU.

## Benchmarks y rendimiento

| Seed | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 4.540 | `DenRakEiw/microduck-sockrates-v1-4660@108f254268f276cd3fb01c4ffb602492831b6496` (4.545 s), modificada aqui |
| 2 | 4.965 | Grabada de `DenRakEiw/microduck-sockrates-v1-4660`, sin cambios |
| 3 | 4.545 | Grabada de `DenRakEiw/microduck-sockrates-v1-4660`, sin cambios |
| 4 | 4.525 | Grabada de `DenRakEiw/microduck-sockrates-v1-4660`, sin cambios |
| 5 | 4.720 | Grabada de `DenRakEiw/microduck-sockrates-v1-4660`, sin cambios |

Evaluador oficial (`arena.evaluate`), x86-64 Linux: media de **4,659 s** ([4.540, 4.965, 4.545, 4.525, 4.720]), 5/5 finalizados, frente a 4,660 s de `DenRakEiw/microduck-sockrates-v1-4660`.

| Metrica | `sock-heist-tape-v6` | `sockrates-v1-4660` |
|---|---:|---:|
| Media oficial (5 seeds) | 4.659 s | 4.660 s |
| Seed 1 (exacto) | 4.541374 s | 4.539517 s (según la card, 4.545 s en su tabla) |
| Finalizados | 5/5 | 5/5 |

No se han publicado resultados de otros benchmarks en la informacion disponible. La evaluacion es in-sample: solo se reproducen las cinco seeds oficiales; cualquier otra seed no esta evaluada.

## Requisitos de hardware

- VRAM estimada: minimo; el repo ocupa 0.0 GB y el unico artefacto es un ONNX con cinco cintas de acciones. No se especifica cuantizacion al no proceder.
- GPU recomendadas: ninguna en particular; el modelo no se beneficia de aceleracion GPU mas alla de ejecutar el grafo ONNX (runtime de ONNX Runtime y similares).
- Cabe en cualquier consumer GPU y en CPU, ademas de en dispositivos embebidos con ONNX Runtime (incluida la libreria microduck si el entorno de la Arena la soporta).
- Opciones de despliegue: `arena.evaluate` del evaluador oficial de Microduck Arena, cara a cara en el Space `pollen-robotics/microduck-arena`, y ejecucion local con ONNX Runtime.
- Latencia y throughput: no disponibles como medicion general; la unica cifra reportada es la mejora de 1.07 ms en la busqueda local de acciones y los escalones de 5 ms del evaluador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 5 seeds) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `microduck-sock-heist-tape-v6` | No disponible (tabla de acciones) | No aplica | 4.659 s, 5/5 | No disponible | Hugging Face (alinalabaz) |
| `DenRakEiw/microduck-sockrates-v1-4660` | No disponible | No aplica | 4.660 s, 5/5 | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v19` | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v18` | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de otros modelos fuera de la cadena upstream citada.

## Limitaciones y advertencias

- Solo simulacion: el autor indica explicitamente que no es un controlador para un robot real.
- Solo cinco seeds: la politica reconoce la seed por la pose inicial y reproduce la cinta asociada; cualquier otra seed no esta evaluada y probablemente no se resuelva correctamente.
- No contiene red neuronal: no generaliza, no aprende y no adapta su comportamiento ante perturbaciones fuera del replay.
- Licencia no declarada: el autor senala que no hay licencia para las cintas upstream y que no se afirma ni concede ninguna; cualquier uso comercial requiere aclarar la situación con los autores originales.
- Cuatro de las cinco trayectorias no son propias y corresponden a `DenRakEiw/microduck-sockrates-v1-4660`; la ganancia sobre el modelo base es de 1 ms en la media, practicamente nula.
- Los tiempos son in-sample: 4,659 s frente a 4,660 s no debe interpretarse como mejora generalizable.
- Dependencia de la copia exacta del evaluador x86-64: los tiempos reportados pueden variar en otra plataforma o version del simulador.
- No hay informacion sobre sesgos, datos de entrenamiento adicionales, ni soporte de idiomas por tratarse de una politica numerica.
- La mejora de la seed 1 se basa en una holgura de 3 cm respecto a la marca del gigante y en la uniformidad del carril; una modificacion del entorno puede invalidar esa ventaja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v6
- Modelo base: https://huggingface.co/DenRakEiw/microduck-sockrates-v1-4660 (commit `108f254268f276cd3fb01c4ffb602492831b6496`)
- Modelos rumezhak: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19 y https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Paper, blog o demo: no disponibles en la informacion proporcionada.

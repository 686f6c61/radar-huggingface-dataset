# alinalabaz/microduck-tug-rating-v87

## Resumen

`microduck-tug-rating-v87` es una politica neuronal empaquetada en un unico fichero ONNX (61 observaciones de entrada, 14 acciones de salida) desarrollada por el usuario alinalabaz para el entorno de simulacion Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un controlador para robot fisico: la propia model card lo declara explicitamente como "simulation only" y "not a controller for a real robot".

El modelo combina dos comportamientos en el mismo fichero: para los cinco combates de rating, reconoce la pose inicial a partir de los angulos articulares y reproduce una cinta de acciones en bucle abierto; para cualquier otro combate (incluidos todos los de copa), ejecuta una red neuronal afinada mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia radica en que es un remix mas: los cinco combates de rating se remezclan a partir de cintas publicadas por jrubiosainz, DenRakEiw y rumezhak, refinadas iterativamente con busqueda local. El rating reportado es de 169,050977 cm, practicamente identico al de `tug-rating-v86` (169,050626 cm) y al lider en el momento de la construccion (`r469 search remix`, 169,050896 cm), con una red subyacente identica respuesta por respuesta a la de v86.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa de 4 capas empaquetada en un unico fichero ONNX (arquitectura exacta no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observacion de 61 entradas) |
| Tipos de cuantizacion | No disponible (formato ONNX nativo, sin cuantizaciones documentadas) |
| Idiomas soportados | No aplica (politica de control de simulacion) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un unico fichero) |

Detalle adicional de interfaz: 61 observaciones de entrada, 14 acciones de salida, normalizador de observaciones sin modificar respecto al modelo base. Tamano del repositorio: 0,0 GB reportados en la ficha.

## Arquitectura y entrenamiento

La red tiene forma identica a la de su punto de partida, `rumezhak/microduck-tug-cup7-tug14-search-own` en la revision `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su ultima capa reajustada por rumezhak. El afinado de alinalabaz se llevo a cabo mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas; la red de `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas siete ejecuciones y esta version es la septima. El afinado movio las cuatro capas ligeramente (ningun peso en mas de 0,09) y no toco el normalizador de observaciones.

El fichero incorpora tambien cinco cintas de acciones en bucle abierto para los combates de rating: la politica identifica un inicio de rating por los angulos articulares de la pose inicial y reproduce la cinta correspondiente a ese inicio, indexandola por la accion emitida en el paso anterior. Cada cinta proviene de combates publicados por otros autores y se ha mejorado por turnos con la busqueda local del autor y la de DenRakEiw, con ganancias declaradas de entre 0,00000 y 0,0018 cm. En combates de copa el inicio es una semilla aleatoria secreta, por lo que ninguna cinta llega a activarse y actua siempre la red afinada.

## Capacidades

- Control de politica en simulacion para el entorno de Tug of War de la Microduck Arena.
- Reconocimiento de inicio de rating a partir de los angulos articulares de la pose inicial y reproduccion determinista de cintas de accion en bucle abierto.
- Ejecucion de la red neuronal afinada desde el primer paso en cualquier combate distinto de los cinco de rating, incluidos los de copa.
- Interfaz ONNX de una sola pieza con 61 observaciones de entrada y 14 acciones de salida.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, tool calling, soporte de agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: desplegar el fichero ONNX como participante en el espacio de la arena y medir su rating frente a otras entradas del ranking, con el dato declarado de 169,050977 cm.
- Experimentos de busqueda local en politicas de simulacion: usar las cinco cintas de rating como punto de partida para refinar acciones en bucle abierto y cuantificar mejoras del orden de 0,00000 a 0,0018 cm por iteracion.
- Estudio de tecnicas de mezcla (merge) de politicas: el modelo documenta explicitamente su relacion `merge` con decenas de modelos base de tres autores distintos, lo que permite analizar el efecto de combinar cintas y redes afinadas.
- Reproduccion de combates de rating: las cintas reproducen de forma determinista el comportamiento de los combates registrados, util para auditar resultados y trazar la procedencia de cada cinta.
- Banco de pruebas de entornos de simulacion de polea y traccion: el modelo sirve como politica de referencia frente a la que comparar nuevas arquitecturas en el mismo espacio de observacion y accion.
- Analisis de robustez frente a semillas: al no activarse ninguna cinta en combates de copa, el modelo permite estudiar el comportamiento de la red afinada ante inicios aleatorios no vistos.
- Integracion en pipelines de evaluacion automatica: al ser un unico fichero ONNX con interfaz fija, se puede cargar en un runtime ONNX dentro de un arnes de evaluacion sin dependencias de framework adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos cuantitativos son de la liga de la arena:

| Metrica | Valor |
|---|---|
| Rating de `microduck-tug-rating-v87` | 169,050977 cm |
| Rating de `tug-rating-v86` (autor) | 169,050626 cm |
| Rating de `jrubiosainz/microduck-tug-r469 search remix` (lider al construir) | 169,050896 cm |
| Ganancia de la busqueda local por cinta | 0,00000 a 0,0018 cm |
| Desviacion maxima de pesos en el afinado | 0,09 |

No hay MMLU, HumanEval, GSM8K ni equivalentes: el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio reporta 0,0 GB y el artefacto es un unico fichero ONNX con 61 entradas y 14 salidas, por lo que el consumo de memoria es con toda probabilidad minimo, aunque no hay cifras oficiales.
- GPU recomendadas: no disponibles. El entorno de la Microduck Arena es un espacio de Hugging Face; la model card no especifica hardware de ejecucion.
- GPU de consumo: no disponible, aunque por el tamano declarado del repositorio cabe esperar ejecucion en CPU sin problemas; no hay confirmacion oficial.
- Opciones de despliegue: runtime ONNX; libreria `microduck` (campo `library_name` de la ficha); el espacio Microduck Arena de Pollen Robotics. No se documentan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Formato | Entrenamiento | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v87` | 169,050977 | ONNX | RL en 7 ejecuciones + cintas de rating remezcladas | No disponible |
| `alinalabaz/microduck-tug-rating-v86` | 169,050626 | ONNX | Red subyacente identica a v87 | No disponible |
| `jrubiosainz/microduck-tug-r469 search remix` | 169,050896 | No disponible | Fuente de las cintas de rating de v87 | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No disponible | Punto de partida de la red de v87 | No disponible |

Las diferencias de rating entre estos dos modelos y el lider son del orden de decenas de milesimas de centimetro, dentro del rango de mejora que el autor atribuye a la busqueda local. Otros modelos comparables listados como base son `DenRakEiw/microduck-songkran-duck-tug14`, `DenRakEiw/microduck-git-pull-force-rating-v2/v3/v4` y `jrubiosainz/microduck-tug-r25` a `r469`, todos sin rating desglosado en la informacion disponible.

## Limitaciones y advertencias

- El propio autor declara que es solo simulacion y que no es un controlador para un robot real; no debe usarse en hardware fisico.
- La red subyacente es identica, respuesta por respuesta, a la de `tug-rating-v86`, por lo que en un combate de copa el comportamiento es exactamente el mismo que el de v86.
- Las cintas de rating funcionan en bucle abierto y dependen de reconocer la pose inicial; ante variaciones de pose o perturbaciones no esta documentado su comportamiento.
- En combates de copa la semilla de inicio es aleatoria y secreta, por lo que ninguna cinta se activa y el rendimiento depende por completo de la red afinada.
- La ficha no proporciona licencia, idiomas ni tamano de parametros; el uso comercial queda sin regular de forma explicita en la informacion disponible.
- El afinado produjo cambios muy pequenos en los pesos (maximo 0,09), de modo que la mejora sobre el modelo base es marginal y no debe extrapolarse a otros entornos.
- El repositorio reporta 0,0 GB y 0 descargas, sin senales de uso en produccion ni validacion independiente.
- Existen decenas de modelos base y relaciones `merge` encadenadas de tres autores distintos; la trazabilidad de cada cinta depende de las tablas de la model card, que estan parcialmente truncadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v87
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base del afinado de rumezhak: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de la cinta de rating (seed 1): https://huggingface.co/jrubiosainz/microduck-tug-r469-d4527a70
- Revision citada del modelo base: revision `916771bdb7e9273f943ec581f8b6783e2aa2d125` de `rumezhak/microduck-tug-cup7-tug14-search-own`
- Revision citada de la cinta de rating: revision `46c25bc5` de `jrubiosainz/microduck-tug-r469-d4527a70`
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.

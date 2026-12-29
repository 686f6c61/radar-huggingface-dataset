# alinalabaz/microduck-tug-rating-v187

## Resumen

`alinalabaz/microduck-tug-rating-v187` es una politica de control entrenada para la competicion de robots simulados Tug of War del Microduck Arena, publicada en el Hub por el usuario `alinalabaz`. No es un modelo de lenguaje: es una red neuronal que produce acciones de control para un robot simulado, exportada en formato ONNX y etiquetada con el pipeline `robotics` y la libreria `microduck`. El autor advierte explicitamente en la model card que se trata de un artefacto de simulacion y no de un controlador para un robot real.

El modelo es un remix construido por fusion (`base_model_relation: merge`) de una cadena muy larga de modelos anteriores: la red subyacente es la de `tug-rating-v186`, mientras que los bouts de rating del seed 4 parten de `jrubiosainz/microduck-tug-r1228` ("search remix"), que era el lider del ranking en el momento de la construccion. Ademas, el autor incorpora un ajuste propio mediante busqueda local sobre cintas de bouts publicadas por `jrubiosainz` y `DenRakEiw`.

Su relevancia es acotada pero concreta: sirve como entrada de ranking para el leaderboard del Microduck Arena, con una puntuacion reportada de 169,725670 cm, apenas superior a la de sus competidores inmediatos (169,725653 cm del lider previo y 169,725204 cm de su propia version v186). Las diferencias son del orden de micras, lo que indica que el modelo opera en el regimen de saturacion del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de politica, exportada a ONNX; libreria `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB reportados en el Hub |
| Relacion con modelos base | `merge`, con 100 entradas `base_model` en la cabecera |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red: la model card no describe numero de capas, dimensiones, funcion de activacion ni tipo de entrada/salida. Lo unico que se puede afirmar con rigor es que se trata de una politica de control para el entorno simulado Microduck Arena, distribuida como archivo ONNX y consumida a traves de la libreria `microduck`.

En cuanto al entrenamiento, el autor indica tres componentes. Primero, una red heredada de su version anterior `tug-rating-v186`, identica "respuesta por respuesta", de modo que en un bout de copa este archivo se comporta exactamente igual que aquel. Segundo, un ajuste por refuerzo contra el campo de la copa realizado en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su ultima capa reajustada por `rumezhak`. Tercero, una busqueda local propia sobre los bouts de rating del seed 4, con una ganancia declarada de entre 0,00000 y 0,0005 cm respecto a las cintas de partida de `jrubiosainz`. No se especifican hiperparametros, volumen de datos, numero de episodios ni funcion de recompensa.

## Capacidades

- Generacion de acciones de control para el robot simulado Microduck en la prueba Tug of War del Microduck Arena.
- Participacion en bouts de rating (seed 4) y en bouts de copa contra otros modelos del mismo campo.
- Ejecucion en inferencia mediante ONNX, lo que permite desplegarlo con runtimes compatibles sin dependencias de frameworks de entrenamiento.
- Comportamiento equivalente a `tug-rating-v186` en bouts de copa, por herencia directa de la red.
- Mejora incremental de rating sobre las cintas base del seed 4 mediante busqueda local.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa en el Microduck Arena: el modelo se registra en el leaderboard del espacio `pollen-robotics/microduck-arena` y compite en bouts de rating del seed 4 para obtener una medida en centimetros comparable con el resto de entradas.
- Referencia de linea base en investigacion sobre fusion de politicas: al declarar 100 modelos base con relacion `merge`, sirve como caso de estudio de cadenas de fusion largas y de su trazabilidad en el Hub.
- Reproduccion de resultados del ranking: la model card documenta la fuente de cada bout, lo que permite reconstruir la genealogia del rating 169,725670 cm y verificar la contribucion de cada ancestro.
- Pruebas de integracion de la libreria `microduck`: el artefacto ONNX y el tag `microduck-policy` lo convierten en una entrada util para validar pipelines de carga, inferencia y evaluacion de politicas.
- Controlador de partida en torneos simulados de Tug of War: al comportarse igual que `tug-rating-v186` en bouts de copa, puede sustituir a este en competiciones sin alterar el resultado esperado.
- Experimentos de busqueda local sobre cintas publicadas: la metodologia descrita (ganancias de 0,00000 a 0,0005 cm sobre bouts de `jrubiosainz`) es replicable como protocolo de mejora marginal en entornos de simulacion con recompensa muy saturada.
- Docencia y divulgacion sobre RL aplicado a robotica simulada: el par simulacion/robot real explicitamente advertido en la model card lo hace util como ejemplo de las precauciones necesarias al transferir politicas entrenadas en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de rendimiento son las puntuaciones de rating del propio modelo y de sus comparadores directos:

| Modelo | Rating declarado (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v187` | 169,725670 |
| `jrubiosainz/microduck-tug-r1228` (search remix) | 169,725653 |
| `alinalabaz/microduck-tug-rating-v186` | 169,725204 |

Las diferencias entre los tres son inferiores a 0,0005 cm, es decir, la mejora sobre el lider previo es de 0,000017 cm y sobre la version anterior del propio autor de 0,000466 cm. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra metrica estandar, que por otra parte no aplicarian a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio reporta un tamano de 0,0 GB en el Hub y no se publican el numero de parametros ni el tamano real del archivo ONNX.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de politica para simulacion, es previsible que pueda ejecutarse en CPU, pero no hay datos publicados que lo confirmen.
- Encaje en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: inferencia via ONNX con la libreria `microduck`, en el entorno del espacio Microduck Arena. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Relacion con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v187` | 169,725670 | Modelo evaluado | no disponible | Publico en el Hub, 0 descargas y 0 likes |
| `jrubiosainz/microduck-tug-r1228` | 169,725653 | Lider previo; fuente de los bouts de rating del seed 4 | no disponible | Publico en el Hub |
| `alinalabaz/microduck-tug-rating-v186` | 169,725204 | Version anterior del mismo autor; red heredada | no disponible | Publico en el Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Punto de partida del ajuste por RL contra el campo de la copa | no disponible | Publico en el Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | Ancestro de la cadena de copa | no disponible | Publico en el Hub |

No se dispone de datos de parametros, contexto ni licencia para ninguno de los comparadores. Las diferencias de rating entre los tres primeros son del orden de 10^-4 cm, por lo que la comparativa practica se reduce a trazar la genealogia de los merges mas que a diferencias funcionales medibles.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es solo para simulacion ("Simulation only") y que no es un controlador para un robot real. No debe desplegarse en hardware fisico.
- Licencia no disponible: no se especifican condiciones de uso comercial, atribucion ni redistribucion. Cualquier uso fuera del espacio del Arena requiere contactar con el autor.
- Sesgos conocidos: no disponibles. No obstante, el modelo esta especializado en un unico escenario (Tug of War del Microduck Arena) y su comportamiento fuera de ese entorno no esta caracterizado.
- Riesgo de sobreajuste al benchmark: la red subyacente es identica a la de `tug-rating-v186` y las mejoras declaradas son de hasta 0,0005 cm, lo que sugiere que la senal de rating esta practicamente saturada y que las diferencias entre entradas pueden no ser significativas.
- Trazabilidad compleja: la cabecera declara 100 entradas `base_model` con relacion `merge`, y la propia model card advierte de que el limite del Hub obliga a truncar la lista, remitiendo a fichas anteriores para los pasos mas antiguos. Reproducir la cadena completa exige recorrer varias fichas.
- Ausencia de documentacion tecnica: no se publican arquitectura, parametros, datos de entrenamiento, hiperparametros ni curvas de aprendizaje, lo que impide auditar el metodo.
- Estado de adopcion nulo: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso independiente por terceros.
- No apto para tareas de lenguaje, vision, codigo ni agentes: no es un modelo de lenguaje y no tiene contexto, tokenizador ni capacidades de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (bouts de rating): https://huggingface.co/jrubiosainz/microduck-tug-r1228-4723fbe7
- Punto de partida del ajuste de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Ancestro de la cadena de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Version anterior del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v186

# alinalabaz/microduck-tug-rating-v128

## Resumen

`microduck-tug-rating-v128` es una politica neuronal para el juego de simulacion Tug of War de la arena Microduck, publicada por el usuario de Hugging Face `alinalabaz`. No es un modelo de lenguaje ni un controlador de robot real: el propio autor indica explicitamente que se trata de "simulation only" y que la ficha es una entrada para la Microduck Arena del Space de Pollen Robotics. La arquitectura concreta no se detalla en la informacion disponible; la libreria declarada es `microduck` y los pesos se distribuyen en formato ONNX.

El modelo es un remix de v128 construido sobre una red ya existente (`tug-rating-v127`), de la que hereda el comportamiento: la model card afirma que "in a cup bout this file plays exactly like it", es decir, la red subyacente es identica respuesta por respuesta y solo cambian los combates de rating, que parten de `jrubiosainz/microduck-tug-r810`. La metrica declarada es una longitud de combate de 169.337595 cm, frente a 169.337562 cm de `tug-rating-v127` y 169.337574 cm de `tug-r810 search remix`, una mejora de orden milesimal.

Su relevancia es acotada pero concreta para la comunidad de investigacion en control simulado de la arena: documenta un bucle de mejora por RL y busqueda local entre varios autores, con linaje de mas de 100 repositorios base encadenados por merges. Las cifras de descargas y likes son 0 en el momento de la consulta, y el tamano del repositorio figura como 0.0 GB, dato que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal de simulacion; red subyacente identica a `tug-rating-v127`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB (segun metadatos del Hub) |
| Relacion con el modelo base | merge |

## Arquitectura y entrenamiento

La arquitectura no se describe en la informacion disponible mas alla de su naturaleza de politica para un entorno simulado y de la red que hereda de `tug-rating-v127`. El proceso declarado consta de dos partes. Primero, un remix: los cinco combates de rating (`rating bouts`) del indice 5 parten de los combates publicados por `jrubiosainz` (`tug-r810 search remix`), y la tabla de la model card —no transcrita en la informacion recibida— asigna a cada combate su fuente y la ganancia obtenida por la busqueda local del autor, en un rango declarado de 0.00000 a 0.0003 cm.

Segundo, el linaje de la red: la model card indica que la red se afinó por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con la ultima capa reajustada por `rumezhak`. No consta numero de tokens, composicion de dataset, ni uso de RLHF o DPO, que no son conceptos aplicables a este tipo de modelo. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.), por lo que dichos apartados quedan como no disponibles.

## Capacidades

- Ejecucion de politicas de control en el simulador Tug of War de la Microduck Arena.
- Participacion en combates de rating y de copa del entorno simulado.
- Reutilizacion de los pesos ONNX para inferencia en el pipeline `microduck`.
- Comportamiento identico en combates de copa al de `tug-rating-v127`, por herencia directa de la red.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas ni vision: no es un modelo de lenguaje y la tarjeta no le atribuye ninguna de esas capacidades.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Investigacion en sim2sim de politicas de control: el modelo permite reproducir un combate concreto de Tug of War en la Microduck Arena y comparar la metrica de longitud (169.337595 cm) frente a variantes anteriores, con la ventaja de que el comportamiento en copa es identico a `tug-rating-v127` y aislado de los cambios de rating.
- Iteracion de busqueda local sobre una linea base publicada: un investigador puede partir de `tug-r810 search remix` y aplicar su propio algoritmo de busqueda sobre los combates de rating, usando la ganancia declarada (0.00000 a 0.0003 cm) como referencia de escala.
- Reproducibilidad de linajes de merge: al encadenar mas de cien repositorios base por merge, el modelo sirve como caso de estudio de trazabilidad de experimentos en el Hub y de gestion del limite de 100 entradas `base_model`.
- Auditoria de la metodologia RL del entorno Microduck: los siete ejecuciones de refinamiento por refuerzo contra el campo de copa documentan un protocolo reproducible cuando se dispone de los repositorios intermedios.
- Integracion en herramientas de evaluacion locales: al estar en ONNX, puede cargarse con el runtime de inferencia de la libreria `microduck` en un puesto de trabajo sin GPU dedicada, dado que el repo ocupa 0.0 GB segun los metadatos.
- Analisis de escalado de mejoras marginales: la comparacion entre `tug-rating-v127` (169.337562 cm), `tug-r810 search remix` (169.337574 cm) y `tug-rating-v128` (169.337595 cm) permite estudiar el retorno decreciente de las ultimas iteraciones.
- Base para contribuciones comunitarias a la Microduck Arena: el autor invita implicitamente a publicar transcripciones y variantes, y este formato de ficha muestra como documentar un remix dentro del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento declarado es la metrica de los combates de rating:

| Modelo | Metrica (longitud en cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v128` | 169.337595 |
| `alinalabaz/microduck-tug-rating-v127` | 169.337562 |
| `jrubiosainz/microduck-tug-r810 search remix` | 169.337574 |

La ganancia de v128 sobre v127 es de 0.000033 cm y sobre `tug-r810` de 0.000021 cm, dentro del rango declarado de 0.00000 a 0.0003 cm para la busqueda local.

## Requisitos de hardware

- VRAM estimada: no disponible; los metadatos del repositorio indican 0.0 GB, lo que apunta a un artefacto muy pequeno, pero no se especifica el coste de memoria de inferencia.
- GPU recomendadas: no disponibles; el formato ONNX permite ejecucion en CPU y en aceleradores ONNX Runtime (CUDA, ROCm, DirectML), aunque el autor no confirma una configuracion concreta.
- Compatibilidad con GPU de consumo: previsiblemente alta por el tamano declarado (0.0 GB) y el formato ONNX, pero sin cifras confirmadas en la informacion disponible.
- Opciones de despliegue: carga mediante la libreria `microduck` y ejecucion con ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas que no aplican a una politica de simulacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Metrica (cm) | Relacion con v128 | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v128` | 169.337595 | — | no disponible |
| `alinalabaz/microduck-tug-rating-v127` | 169.337562 | Red subyacente heredada; v128 la modifica en los cinco combates de rating | no disponible |
| `jrubiosainz/microduck-tug-r810 search remix` | 169.337574 | Punto de partida de los combates de rating de v128; lider del ranking cuando se construyo v128 | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Base del afinado por refuerzo en siete ejecuciones de la red | no disponible |

Comparativa fuera de la arena Microduck: no disponible; no se ha proporcionado informacion sobre modelos equivalentes de otras familias.

## Limitaciones y advertencias

- El autor declara explicitamente que es un modelo de simulacion ("simulation only") y que no es un controlador para un robot real; no debe emplearse en hardware fisico.
- Licencia no disponible: el Hub no informa de licencia, por lo que no puede asumirse uso comercial ni redistribucion sin contactar con el autor.
- Idiomas no disponibles y ausencia total de capacidades linguisticas: no aplica a tareas de texto.
- Mejoras marginales: la diferencia de 0.000033 cm respecto a v127 y de 0.000021 cm respecto a `tug-r810` se encuentra dentro del error de la metrica declarada y no debe sobreinterpretarse como una ventaja robusta.
- La red subyacente es identica a `tug-rating-v127`; en combates de copa el comportamiento es el mismo, por lo que la novedad se limita a los combates de rating.
- Linaje de mas de 100 repositorios base por merge: el Hub limita la lista a 100 entradas `base_model`, de modo que la trazabilidad completa depende de consultar las fichas de entradas anteriores del autor.
- Sin verificación independiente ni datos de comunidad: 0 descargas y 0 likes en el momento de la consulta; ausencia de resultados de terceros.
- No se especifican sesgos, riesgo de alucinacion, restricciones de contexto ni latencia porque el modelo no opera en esos dominios.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/alinalabaz/microduck-tug-rating-v128>
- Microduck Arena (Space de Pollen Robotics): <https://huggingface.co/spaces/pollen-robotics/microduck-arena>
- Referencia citada en la ficha: <https://huggingface.co/alinalabaz/microduck-tug-rating-v127>
- Referencia citada en la ficha: <https://huggingface.co/jrubiosainz/microduck-tug-r810>
- Referencia citada en la ficha: <https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own>
- Referencia citada en la ficha: <https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14>

# jrubiosainz/microduck-tug-r1278-055eddcd

## Resumen

`microduck-tug-r1278-055eddcd` es una policy de robotica para la competicion Tug of War del Microduck Arena de Pollen Robotics, publicado por el usuario jrubiosainz. No es un modelo de lenguaje: es una policy de control en formato ONNX (libreria `microduck`, pipeline `robotics`) pensada exclusivamente para simulacion en MuJoCo mediante el runner de la Arena. Su funcion es conducir el microduck durante una prueba de tira y afloja y maximizar la distancia conseguida en centimetros.

El modelo es un "remix" construido como merge de veinte modelos base publicados por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Cada bout de rating parte del mejor bout publicado para esa semilla, y sobre el se aplica una busqueda local propia que modifica algunas acciones cerca del final del episodio. Las cinco semillas de rating evaluadas alcanzan una media de 169,727412 cm, con un maximo de 170,34169 cm en la seed 4.

Es relevante ahora porque documenta un flujo de trabajo reproducible de evaluacion y mutacion de policies dentro de la Arena, con verificacion en dos procesos x86_64 independientes y trazabilidad completa mediante SHA-256 y ficheros de evidencia. La model card advierte explicitamente de que el modelo es solo para simulacion y no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy neuronal para control en simulacion, exportada a ONNX (arquitectura interna detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible (los modelos base no declaran licencia; alexhegit publica bajo Apache-2.0) |
| Formato de pesos | ONNX (nota tecnica: la libreria declarada es `microduck`; el tamano de repo es 0.0 GB) |

Metadatos adicionales: SHA-256 de la policy `055eddcd8aa775c96bafa880c68ec071b2ffff26eec2bcca7c6cf5070f139060`; relacion con bases `merge`; entorno de verificacion numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la policy (capas, dimensiones, funcion de perdida ni procedimiento de entrenamiento). Lo que si se documenta es el metodo de construccion: un merge de veinte policies previas (`base_model_relation: merge`), que incluye `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v123`, `v157`, `v187` y `v192`; `DenRakEiw/microduck-git-pull-force-v16-169004`, `v17-169005` y `rating-v2-169002`, ademas de `songkran-duck-tug14`; `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `tug-r806-21fea38e` y dos variantes `tug-cup7-rocm`; `rumezhak/microduck-tug-cup7-tug14-search-own`; y `alexhegit/microduck-tug-rocm`.

Sobre las bases, la innovacion declarada es una busqueda local ("search") que modifica un numero reducido de acciones cerca del final de cada bout, reejecuta el episodio con el codigo de la Arena y conserva la modificacion si la puntuacion mejora. Las primeras 26 acciones de cada episodio no se tocan. En las seeds 1 y 4 la busqueda aporto 0,000197 cm y 0,029802 cm respectivamente; las seeds 2, 3 y 5 quedaron sin cambios respecto a sus fuentes. Todos los demas bouts (y por tanto los de copa) se ejecutan con la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/songkran-duck-tug14`, con un pequeno ajuste propio.

## Capacidades

- Control de policy en simulacion MuJoCo para la tarea Tug of War del Microduck Arena.
- Inferencia en ONNX Runtime (verificado con la version 1.24.4).
- Reproducibilidad determinista: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza (fichero `x86-replay-receipt.json`).
- Generacion de trazas de episodio con metrica de distancia en centimetros por semilla.
- Composicion por merge de multiples policies para combinar comportamientos aprendidos de distintas fuentes.
- Evaluacion multi-semilla: resultados reportados para las seeds 1 a 5.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso, al no ser un modelo linguistico.

## Casos de uso

- Evaluacion de policies en competicion simulada: ejecutar el modelo en el runner 5 del Microduck Arena sobre las seeds 1 a 5 y comprobar que se reproducen 169,71931, 169,23400, 170,02021, 170,34169 y 169,32185 cm.
- Baseline para busqueda local de acciones: usar las metricas por semilla como punto de partida y aplicar mutaciones de acciones finales, validando cada cambio con las reejecuciones del propio entorno.
- Reproduccion de experimentos: al fijarse el SHA-256 de la policy y las versiones exactas de numpy, MuJoCo y ONNX Runtime, el modelo sirve para auditar resultados de terceros en un entorno equivalente.
- Estudio de fusiones de modelos: como ejemplo documentado de merge de veinte policies con trazabilidad de revisiones y fichero `NOTICE`, util para analizar como se combinan pesos entrenados por separado.
- Pruebas de integracion de pipelines ONNX en robotica simulada: permitevalidar el ciclo carga de ONNX, bucle de simulacion, lectura de observaciones y escritura de acciones antes de portar el flujo a otras tareas.
- Benchmarking interno de infraestructura: comparar tiempos de inferencia y throughput entre ONNX Runtime y otros backends sobre un mismo episodio de Tug of War, aunque el modelo no aporta cifras de latencia.
- Publicacion de resultados de Arena con evidencia: usar los receipts y el hash como plantilla para documentar entradas en una competicion reproducible.

## Benchmarks y rendimiento

Los unicos resultados publicados son las distancias por semilla del rating del Microduck Arena:

| Semilla | Distancia (cm) | Bout de origen | Aportacion de la busqueda propia |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02021 | alinalabaz `tug-rating-v192` (170,02021 cm) | sin cambios |
| Seed 4 | 170,34169 | alinalabaz `tug-rating-v157` (170,31189 cm) | +0,029802 cm |
| Seed 5 | 169,32185 | alinalabaz `tug-rating-v187` (169,32185 cm) | sin cambios |
| Media | 169,727412 | - | - |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K u otros) porque el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano de repo declarado es 0.0 GB y el fichero circundante es una policy ONNX de dimensiones no publicadas.
- GPU recomendadas: no disponible; la verificacion publicada se hizo en Linux x86_64, sin mencionar GPU, lo que sugiere ejecucion en CPU mediante ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; las ejecuciones de referencia son en CPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 es el unico runtime documentado. No hay indicios de soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El coste conocido es el de ejecutar un episodio completo de MuJoCo 3.10.0 con numpy 2.4.1, sin cifras publicadas.
- Entorno de referencia: dos procesos separados en el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

## Comparativa con modelos similares

| Modelo | Relacion | Resultado rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r1278-055eddcd` (este) | - | Media 169,727412 cm en seeds 1-5 | no disponible | repositorio HF, 0 descargas y 0 likes en el momento de la ficha |
| `alinalabaz/microduck-tug-rating-v123` | fuente del bout de la seed 1 | 169,71912 cm (seed 1) | no declarada | repositorio HF publico |
| `alinalabaz/microduck-tug-rating-v157` | fuente del bout de la seed 4 | 170,31189 cm (seed 4) | no declarada | repositorio HF publico |
| `alinalababaz/microduck-tug-rating-v192` (id real `alinalabaz/...`) | fuente del bout de la seed 3 | 170,02021 cm (seed 3) | no declarada | repositorio HF publico |
| `jrubiosainz/microduck-tug-r806-21fea38e` | fuente del bout de la seed 2 | 169,23400 cm (seed 2) | no declarada | repositorio HF publico |
| `alinalabaz/microduck-tug-rating-v187` | fuente del bout de la seed 5 | 169,32185 cm (seed 5) | no declarada | repositorio HF publico |

Comparativa de parametros, contexto y arquitectura entre estas policies: no disponible en la informacion proporcionada. La comparativa solo puede hacerse por resultado en el rating del Arena, donde este modelo iguala o supera ligeramente a sus cinco fuentes por semilla.

## Limitaciones y advertencias

- Uso restringido a simulacion: la model card indica "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware fisico.
- Dependiente del entorno: los resultados estan atados a las versiones de numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 y al codigo del runner 5 de la Arena; otros entornos pueden alterar la traza.
- Ambito muy estrecho: solo realizan Tug of War en el Microduck Arena; no hay capacidad de transferencia documentada a otras tareas roboticas.
- Mejora marginal: la busqueda propia aporta 0,000197 cm en la seed 1 y 0,029802 cm en la seed 4 sobre los modelos de origen; tres de las cinco seeds no se modifican.
- Procedencia de licencia: las fuentes de alinalabaz, DenRakEiw, rumezhak y jrubiosainz no declaran licencia; solo el trabajo de alexhegit es Apache-2.0 con el texto de licencia incluido. El autor senala que no se relicencia contenido ajeno y que no pidio permiso previo a los autores; si algun autor objetara, propone abrir una discusion en el repositorio.
- Riesgo reputacional y de atribucion: el modelo incorpora 20 bases mediante merge; un error en el fichero `NOTICE` o en las revisiones referenciadas afectaria a la trazabilidad.
- Riesgo de alucinacion: no aplica en sentido linguistico; el riesgo equivalente es de sobreinterpretacion de las metricas de simulacion como rendimiento real.
- Sin datos publicados de generalizacion fuera de las cinco seeds del rating, ni de comportamiento en bouts de copa propios.
- Sin descargas ni likes en el momento de la consulta: falta validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1278-055eddcd
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente directa del bout de la seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente directa del bout de la seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente directa del bout de la seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v192
- Fuente directa del bout de la seed 4: https://huggingface.co/alinalabaz/microduck-tug-r157
- Fuente directa del bout de la seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Red de bouts de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Linaje de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Linaje de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

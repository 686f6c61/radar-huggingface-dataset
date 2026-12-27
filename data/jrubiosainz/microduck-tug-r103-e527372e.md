# jrubiosainz/microduck-tug-r103-e527372e

## Resumen

`jrubiosainz/microduck-tug-r103-e527372e` es una politica de simulacion para la prueba Tug of War de Microduck Arena, un entorno de robotica en simulacion mantenido por Pollen Robotics. El modelo lo publica el usuario jrubiosainz como una entrada ("rating bout") para el ranking de la arena, no como un controlador para un robot fisico.

Tecnicamente es una mezcla (merge) de 20 politicas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con una busqueda local propia que ajusta un numero reducido de acciones cerca del final de cada combate. El artefacto se distribuye en formato ONNX y la libreria declarada es `microduck`. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

Su relevancia es acotada pero concreta: documenta una contribucion marginal y verificable (incrementos de entre 0,000006 cm y 0,000554 cm sobre los mejores combates publicados) sobre una media de 169,007167 cm en cinco semillas, con reproducibilidad comprobada en dos procesos Linux x86_64 independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para robotica en simulacion; arquitectura interna no disponible |
| Parametros totales | no disponible (tamano de repo 0,0 GB; no se informa del numero de parametros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la politica actua sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robotica, no de lenguaje) |
| Licencia | no disponible en el repositorio; las fuentes declaradas no tienen licencia salvo el trabajo de alexhegit, que es Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna de la red (capas, dimensiones, tipo de encoder). Lo que si documenta es el proceso de construccion: el modelo es un merge de 20 politicas (`base_model_relation: merge`) y cada combate de rating parte del mejor combate publicado para esa semilla. La tabla del autor indica la procedencia y la mejora aportada por su busqueda:

| Combate | Resultado (cm) | Origen |
|---|---|---|
| Seed 1 | 169,05843 | `DenRakEiw/microduck-git-pull-force-v17t-169007` (169,05842 cm); mejora de 0,000006 cm |
| Seed 2 | 169,12681 | `DenRakEiw/microduck-git-pull-force-v17v-169007` (169,12681 cm); misma puntuacion, 9 valores de accion ajustados |
| Seed 3 | 168,82380 | combate de `alinalabaz/microduck-tug-rating-v23` (168,82331 cm), a su vez sobre `DenRakEiw/microduck-git-pull-force-v16-169004`; mejora de 0,000489 cm |
| Seed 4 | 169,46881 | `DenRakEiw/microduck-git-pull-force-v17i-169006` (169,46826 cm); mejora de 0,000554 cm |
| Seed 5 | 168,55797 | `DenRakEiw/microduck-git-pull-force-v17r-169007` (168,55797 cm); mejora de 0,000006 cm |

Media declarada: 169,007167 cm. El procedimiento de optimizacion consiste en modificar unas pocas acciones cerca del final del combate, reproducirlo con el codigo propio de la Arena y conservar el cambio solo si la puntuacion aumenta; las 26 primeras acciones de cada combate quedan intactas. El resto de combates (y por tanto todos los de copa) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`. No se informa de numero de tokens, dataset de entrenamiento ni uso de RLHF o DPO, porque el dominio no es de lenguaje.

## Capacidades

- Generacion de acciones de control en un entorno simulado de MuJoCo (Tug of War, modalidad rating y modalidad copa).
- Politica de evaluacion reproducible: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Integracion con el framework de ejecucion de Microduck Arena mediante modelo en formato ONNX.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del bucle de simulacion del entorno.
- No tiene capacidades multilingues.
- Capacidad especial: artefacto de verificacion `x86-replay-receipt.json` con la traza de reproduccion; huella SHA-256 de la politica `e527372e91ec9a26df26b290e316e31c6fa8203688bf1fdb52a62eba6735122a`.

## Casos de uso

- Reproduccion de resultados de la Arena: verificar con dos ejecuciones independientes los 169,007167 cm de media usando el recibo `x86-replay-receipt.json`, util para auditar entradas del ranking.
- Investigacion en optimizacion local de politicas: el modelo sirve de referencia de una busqueda que solo toca acciones tardias (las 26 primeras quedan fijas), lo que permite comparar tecnicas de refinamiento de politicas preentrenadas existentes.
- Linea base para merges de politicas: al combinar 20 repositorios con `base_model_relation: merge`, es un ejemplo documentado de agregacion de pesos de la comunidad para comparar estrategias de fusion.
- Pruebas de integracion de ONNX Runtime en entornos de simulacion robotica: sirve para validar versiones concretas (ONNX Runtime 1.24.4, MuJoCo 3.10.0, numpy 2.4.1) frente a resultados de referencia.
- Estudio de trazas y estabilidad numerica: las diferencias documentadas son del orden de 10^-5 a 10^-4 cm, por lo que el artefacto es adecuado para analizar sensibilidad numerica entre procesos y runners.
- Ejecucion de la modalidad de copa: los combates de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, lo que permite evaluar el comportamiento de esa rama concreta del merge en el entorno de la Arena.

## Benchmarks y rendimiento

Los datos disponibles son los resultados de la propia Arena (metrico: distancia en centimetros en Tug of War), no benchmarks estandar tipo MMLU o HumanEval, que no aplican a este tipo de modelo.

| Combate | Este modelo (cm) | Referencia usada (cm) | Delta (cm) |
|---|---|---|---|
| Seed 1 | 169,05843 | 169,05842 | +0,000006 |
| Seed 2 | 169,12681 | 169,12681 | 0 (9 acciones ajustadas) |
| Seed 3 | 168,82380 | 168,82331 | +0,000489 |
| Seed 4 | 169,46881 | 169,46826 | +0,000554 |
| Seed 5 | 168,55797 | 168,55797 | +0,000006 |
| Media | 169,007167 | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0,0 GB de tamano y no se indica el tamano de la red.
- GPU recomendadas: no disponibles; el entorno de referencia usa CPU bajo Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Cabe en GPU de consumo: no disponible como dato explicito; el formato ONNX y el tamano de repositorio permiten ejecucion en CPU segun la evidencia de reproduccion.
- Opciones de despliegue: ONNX Runtime 1.24.4 (entorno verificado), MuJoCo 3.10.0 y numpy 2.4.1; el entorno de ejecucion es la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Resultado en Arena | Licencia |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r103-e527372e | Este modelo | no disponible | no disponible | Media de 169,007167 cm en 5 semillas | no disponible |
| DenRakEiw/microduck-git-pull-force-v17t-169007 | Fuente del combate Seed 1 | no disponible | no disponible | 169,05842 cm | no disponible |
| alinalabaz/microduck-tug-rating-v23 | Fuente del combate Seed 3 | no disponible | no disponible | 168,82331 cm | no disponible |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Red usada en combates de copa | no disponible | no disponible | no disponible | no disponible |

Los datos de parametros, contexto y licencia no estan publicados para ninguno de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- Solo simulacion: la model card advierte explicitamente de que no es un controlador para un robot real.
- Mejora marginal: los deltas frente a las politicas de partida son de 0,000006 a 0,000554 cm, y en la Seed 2 la puntuacion no mejora.
- Solo se modifican acciones tardias del combate; las 26 primeras acciones no se tocan, lo que limita el alcance de la optimizacion.
- Licencias incompletas: la mayoria de las fuentes declara no tener licencia; solo el trabajo de alexhegit es Apache-2.0. Ninguna obra se relicencia y no se pidio permiso previo a los autores, por lo que el uso comercial queda sin cobertura clara.
- El autor pide abrir una discusion en el repositorio si algun autor original objeta la reutilizacion.
- Sin datos de arquitectura, parametros, contexto, cuantizacion ni idiomas, lo que impide estimar requisitos de despliegue fuera del entorno verificado.
- Riesgo de alucinacion: no aplica al ser una politica de control y no un modelo generativo de texto; en cambio, existen riesgos de sobreajuste al simulador y a las condiciones concretas de la Arena (runner, versiones de numpy, MuJoCo y ONNX Runtime).
- Repositorio de 0,0 GB y sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia externa de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r103-e527372e
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base Seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17t-169007
- Modelo base Seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Modelo base Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Modelo base Seed 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17r-169007
- Modelo base de la rama de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la rama de copa (segundo nivel): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

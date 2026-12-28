# jrubiosainz/microduck-tug-r856-4beb07eb

## Resumen

`microduck-tug-r856-4beb07eb` es una politica neuronal en formato ONNX para Microduck, un simulador de robotica ligero mantenido por Pollen Robotics, preparada como participante en el Tug of War de la Microduck Arena. No es un modelo de lenguaje ni un modelo fundacional: es una politica de control que genera acciones de robot dentro de una simulacion de MuJoCo, y el propio autor avisa de que no sirve como controlador para un robot real.

Se trata de un remix construido por `jrubiosainz` a partir de una fusion de veinte politicas publicadas por otros autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y el propio autor). Sobre esa base, el autor aplica una busqueda local que modifica unas pocas acciones al final de cada combate de evaluacion, conservando el cambio solo si la puntuacion mejora al reproducirlo con el codigo oficial de la Arena. El resultado en los cinco combates de rating es una media de 169,639124 cm.

Su relevancia es acotada y de nicho: documenta una metodologia reproducible de refinamiento de politicas por busqueda en simulacion, con verificacion en dos procesos separados, y sirve como referencia para quien trabaje en optimizacion de controladores robóticos en entornos de benchmark tipo arena. El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal en formato ONNX; libreria `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no declaran licencia; solo la obra de `alexhegit` es Apache-2.0 y su texto se incluye) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de la red: la model card solo indica que los pesos se distribuyen en ONNX y que se ejecutan con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1. La libreria asociada es `microduck` y el pipeline declarado es `robotics`. No consta numero de capas, dimensiones de las activaciones ni tipo de red.

El proceso de obtencion si esta documentado con cierto detalle. El modelo parte de una fusion (`base_model_relation: merge`) de veinte politicas de terceros, entre ellas las de `alinalabaz` (`tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v66`, `v88`, `v116`, `v123`, `v132`, `tug-cup8`), las de `DenRakEiw` (`git-pull-force-v16-169004`, `v17-169005`, `rating-v2-169002`, `songkran-duck-tug14`), las de `rumezhak` y `alexhegit` (`microduck-tug-rocm`), y las propias de `jrubiosainz` (`cup7-rocm`, `cup8-a66-g66-centre`). El autor aplica una busqueda sobre los ultimos pasos de cada combate: modifica unos pocos valores de accion cerca del final, reproduce el combate con el codigo de la Arena y acepta el cambio solo si la puntuacion sube. Las primeras 26 acciones de cada combate quedan intactas.

## Capacidades

- Control de un agente en el entorno de simulacion Tug of War de la Microduck Arena.
- Generacion de secuencias de accion en un simulador MuJoCo, consumidas por el codigo de la Arena.
- Ejecucion via ONNX Runtime en Linux x86_64.
- Reproducibilidad verificada: dos procesos separados obtienen los mismos cinco resultados y la misma traza.
- No tiene capacidades de generacion de texto, razonamiento, codigo, matemáticas, vision, audio, tool calling ni multilingues: es una politica de control, no un modelo de lenguaje.
- No hay informacion sobre funcionamiento en tiempo real ni sobre control de un robot fisico; el autor lo desaconseja explicitamente.

## Casos de uso

- Participacion en la Microduck Arena: la politica se sube como entrada al espacio de Hugging Face `microduck-arena` para competir en la categoria Tug of War, tanto en los cinco combates de rating como en los combates de copa, que juega con la red de `microduck-tug-cup8-a66-g66-centre`. Es aplicable porque el entorno de la Arena es exactamente el entorno para el que se optimizo.
- Reproduccion de resultados de investigacion: el repositorio incluye el recibo `x86-replay-receipt.json` y el hash SHA-256 de la politica (`4beb07ebf9a1cee08c3138d6e1f8144f601862d056b9d63282a3547f40695781`), de modo que cualquier tercero puede reejecutar los combates y comprobar las puntuaciones con reconstitucion exacta.
- Estudio de metodos de busqueda local en politicas: el registro de que se ajustan 40 valores de accion en el combate del seed 5 sin cambiar la puntuacion permite analizar el impacto marginal de modificaciones tardias sobre la recompensa.
- Linea base para fusion de politicas: al declarar sus veinte modelos base con `base_model_relation: merge`, sirve como punto de partida documentado para comparar estrategias de mezcla de pesos y de busqueda.
- Trabajo de trazabilidad academica: el fichero `NOTICE` enumera cada fuente con su revision exacta, lo que permite citar y reproducir procedencias en trabajos que analicen politicas publicadas en repositorios abiertos.
- Pruebas de integracion de ONNX Runtime con MuJoCo: la politica es un artefacto pequeno (0,0 GB) y reproducible, util como caso de prueba en pipelines de CI que verifiquen versiones de numpy, MuJoCo y ONNX Runtime compatibles con la ejecucion de politicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento es la puntuacion obtenida en el entorno especifico del Tug of War, de la que se muestran los cinco combates de rating:

| Combate | Resultado (cm) | Fuente de partida | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | 0,000191 cm |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | 0,101489 cm |
| Seed 3 | 169,62672 | `alinalabaz/tug-rating-v88` (168,93774 cm) | 0,688976 cm |
| Seed 4 | 170,29390 | `alinalabaz/tug-rating-v116` (169,47455 cm) | 0,819355 cm |
| Seed 5 | 169,32169 | `alinalabaz/tug-rating-v132` (169,32169 cm) | 0,000000 cm (40 valores de accion ajustados) |

Media de los cinco combates: 169,639124 cm.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB, lo que sugiere un artefacto de muy pequeno tamano, pero no se indican parametros ni memoria necesaria.
- GPU recomendadas: no disponible. La evidencia de ejecucion publicada corresponde a procesos Linux x86_64 con CPU, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en el runner 5 de la Arena.
- Cabe en GPU consumer: no disponible de forma explicita, aunque la ejecucion documentada en CPU de x86_64 indica que no se requiere GPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de robotica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r856-4beb07eb` | Remix en ONNX | Media de 169,639124 cm en cinco seeds | no disponible | Publico en Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-r123` | Politica base | 169,71912 cm en seed 1, 169,13251 en seed 2, 168,93774 en seed 3, 169,47455 en seed 4 y 169,32169 en seed 5 (valores citados en la model card) | no disponible | Publico en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Fine-tuning usado para los combates de copa | no disponible en la informacion | no disponible | Publico en Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Base de la anterior, sobre `songkran-duck-tug14` | no disponible en la informacion | no disponible | Publico en Hugging Face |

El resto de modelos base listados en `base_model` son las fuentes de la fusion; no se dispone de numeros de rendimiento concretos para compararlas individualmente.

## Limitaciones y advertencias

- Solo para simulacion. El autor indica explicitamente que el modelo no es un controlador para un robot real.
- Riesgo de sobreajuste al entorno: la busqueda modifica acciones muy cercanas al final de cada combate concreto, por lo que la mejora puede no generalizar a otros seeds distintos de los cinco evaluados.
- La mejora mas grande (0,819355 cm) corresponda a un solo seed; en el seed 5 la puntuacion no cambia, lo que acota el alcance real del refinamiento.
- Sesgos conocidos: no disponible; no hay analisis de sesgo publicado.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de lenguaje.
- Idioma: no aplica, no maneja texto; la descripcion del repositorio esta en ingles.
- Restricciones de licencia: el autor declara que las fuentes distintas de la de `alexhegit` (Apache-2.0) no declaran licencia y que no fueron relicenciadas; tampoco se pidio permiso a los autores antes de publicar la entrada. Uso comercial sujeto a las condiciones que cada autor reclame.
- Trazabilidad: el autor pide que, si algun autor original objeta, se abra una discusion en el repositorio, de modo que la situacion legal del artefacto puede cambiar.
- No se documenta arquitectura, numero de parametros ni requisitos de memoria, lo que dificulta evaluar su coste computacional en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la licencia no esta declarada en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r856-4beb07eb
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de `rumezhak`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de `alexhegit` (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm

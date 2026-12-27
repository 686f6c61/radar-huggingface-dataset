# jrubiosainz/microduck-tug-r413-926ea6b8

## Resumen

microduck-tug-r413-926ea6b8 es una policy neuronal para el juego Tug of War de la Microduck Arena, un entorno de simulacion de robots publicado por Pollen Robotics. El modelo es un reempaquetado de peso muerto (solo inferencia, formato ONNX) que corresponde a una entrada de la Arena, no a un controlador para un robot fisico. Su autoria corresponde al usuario de Hugging Face jrubiosainz y se presenta explicitamente como un "search remix": una mezcla de politicas ya publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck) con ajustes propios obtenidos mediante una busqueda que modifica unas pocas acciones al final de cada combate y conserva el cambio si la puntuacion mejora.

La relevancia del modelo es acotada pero ilustrativa: documenta con trazabilidad completa un proceso de busqueda sobre policies de una arena competitiva, con verificacion determinista en dos procesos separados (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 en Linux x86_64) y un registro de huella SHA-256 de la policy. No es un modelo de lenguaje ni un modelo de vision: no tiene contexto, no procesa texto y su salida es una accion de control en el simulador. La informacion disponible no detalla la arquitectura, el numero de parametros ni la licencia de la propia policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (policy neuronal serializada en ONNX dentro del framework `microduck`); inferida por el entorno de ejecucion: red pequeña, entrada de observacion y salida de accion; no se publica capa ni dimension |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE; campo no disponible) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; no hay ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

Otros metadatos relevantes:

| Campo | Valor |
|---|---|
| ID en Hugging Face | `jrubiosainz/microduck-tug-r413-926ea6b8` |
| Autor | jrubiosainz |
| Pipeline | robotics |
| Libreria | microduck |
| Region | us |
| Tamano del repo | 0,0 GB (redistribucion muy ligera, consistente con una red pequeña) |
| Relacion con bases | merge de multiples policies |
| SHA-256 de la policy | `926ea6b87cd9fa499b2755a77cc2115b161b86b09a843b69d50871d1d7651380` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red. El modelo se distribuye como un artefacto ONNX ejecutable con ONNX Runtime 1.24.4 dentro de un entorno MuJoCo 3.10.0 (version de numpy: 2.4.1) y se carga mediante la libreria `microduck`, asociada al pipeline `microduck-policy` del ecosistema Microduck Arena. Por los metadatos de base_model, la policy procede de una fusion (merge) de 20 policies publicadas por terceros, con relacion declarada `merge`.

El proceso de obtencion de resultados combinaba, para cada combate de rating (seed 1 a 5), el mejor resultado publicado por otro autor como punto de partida y una busqueda propia que ajusta unas pocas acciones al final del combate (las primeras 26 acciones de cada combate quedan intactas). Cada cambio se reproduce con el codigo de la Arena y se conserva solo si la puntuacion aumenta. Las mejoras numericas registradas son: +0,001454 cm (seed 1), +0,072193 cm (seed 2), +0,000238 cm (seed 3), +0,000697 cm (seed 4) y 0 cm con 25 valores de accion ajustados (seed 5). El modelo no ha sido entrenado con RLHF, DPO ni ningun proceso de interpretacion de preferencias humanas.

Tabla de resultados por combate de rating documentada en la card:

| Combate | Distancia (cm) | Origen del punto de partida | Mejora atribuida a la busqueda |
|---|---|---|---|
| Seed 1 | 169,07289 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,001454 cm |
| Seed 2 | 169,20470 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,072193 cm |
| Seed 3 | 168,82408 | alinalabaz `tug-rating-v69` (168,82384 cm) | +0,000238 cm |
| Seed 4 | 169,47005 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000697 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | 0 (25 valores de accion ajustados) |
| Media | 169,025953 | — | — |

Los combates de copa (cup bouts) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez deriva del fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construida sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades

- Politica de control en simulacion para el juego Tug of War de la Microduck Arena: inferencia de acciones a partir de la observacion del entorno.
- Ejecucion determinista: dos procesos Linux x86_64 independientes producir los mismos cinco resultados y la misma traza, segun el recibo `x86-replay-receipt.json`.
- Inferencia portable mediante ONNX Runtime (validado con la version 1.24.4) y fisica simulada con MuJoCo 3.10.0.
- Resultados reproducibles con un SHA-256 explicito de la policy.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling, capacidades de agente ni multilingüismo (no son aplicables a este tipo de modelo).

## Casos de uso

- Participacion en la Microduck Arena de Tug of War: la policy puede registrarse como entrada de la arena y ejecutarse en los combates de rating y de copa, dado que su formato ONNX y su libreria `microduck` son los que consumen la Arena. Es el caso de uso previsto por el autor.
- Reproduccion de resultados competitivos: con el SHA-256 de la policy y el recibo de replay, un investigador puede verificar sobre Matplotlib/MuJoCo la misma puntuacion media (169,025953 cm) y comparar bit a bit o traza a traza frente a otras entradas.
- Estudio de fusion de policies: la lista de 20 modelos base permite analizar que combinacion y que relacion de merge producen mejor rendimiento en el juego, sirviendo como caso de estudio de merging de redes de control.
- Estudio de busqueda local sobre actions: los resultados muestran como una busqueda que solo modifica acciones tardias (dejando intactas las primeras 26) obtiene mejoras de hasta 0,072193 cm; util como referencia metodologica para optimizacion de politicas en simulacion.
- Benchmarking de entornos de simulacion: sirve para contrastar el comportamiento de MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en dos procesos independientes, validando reproducibilidad de resultados en pipelines de evaluacion.
- Prototipado de tecnicas de mixed-policy en robotica simulada: como ensamblaje de politicas de autores distintos, puede usarse para practicar el flujo de evaluacion, registro y atribucion de contribuciones antes de aplicar dichas tecnicas a controladores reales.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los resultados del propio juego Tug of War, que funcionan como metrica de la Arena (distancia en centimetros). No se han publicado resultados de benchmarks del tipo MMLU, HumanEval o GSM8K en la informacion disponible, porque no son aplicables a una policy de robotica.

| Metrica | Valor documentado |
|---|---|
| Distancia media en los cinco combates de rating | 169,025953 cm |
| Distancia maxima | 169,47005 cm (seed 4) |
| Distancia minima | 168,55804 cm (seed 5) |
| Numero de acciones ajustadas por la busqueda | 25 (en seed 5); el resto de mejoras son mas pequeñas |
| Determinismo | Identico en dos procesos Linux x86_64 independientes |
| Referencia de partida de los mejores resultados | 169,07144 cm (seed 1), 169,13251 cm (seed 2), 168,82384 cm (seed 3), 169,46935 cm (seed 4), 168,55804 cm (seed 5) |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repo es 0,0 GB y no se indica el numero de parametros, por lo que no hay estimacion de memoria publicada.
- GPU recomendadas: no disponibles. La ejecucion documentada se realizo en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- Ejecucion en GPU de consumo: no confirmada en la informacion disponible; el metodologia de evaluacion documentada no reporta uso de GPU.
- Opciones de despliegue: ONNX Runtime (validado en la version 1.24.4) y el runner de la Arena; la libreria declarada es `microduck`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni TensorFlow Serving, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de parametros, contexto ni rendimiento publicados para este modelo ni para las policies de base en la informacion disponible, mas alla de sus puntuaciones en la Arena. La siguiente tabla compara el resultado en la unidad propia del juego (distancia en cm) con las entradas de las que parte y con los modelos base de la copa.

| Modelo / policy | Distancia de rating (cm) | Fin-tuning / merge | Licencia declarada | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r413-926ea6b8 | 169,025953 (media) | merge de 20 politicas + busqueda local | no disponible | publicada en Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zs-169009 | 169,07144 | no disponible | no disponible | publicada en Hugging Face |
| alinalabaz/microduck-tug-rating-v66 | 169,13251 | no disponible | no disponible | publicada en Hugging Face |
| alinalabaz/microduck-tug-rating-v69 | 168,82384 | no disponible | no disponible | publicada en Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | 169,46935 | no disponible | no disponible | publicada en Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zt-169011 | 168,55804 | no disponible | no disponible | publicada en Hugging Face |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | no disponible (copa) | fine-tuning de alinalabaz sobre rumezhak | no disponible | publicada en Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no disponible | no disponible | publicada en Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | no disponible | no disponible | no disponible | publicada en Hugging Face |
| alexhegit/microduck-tug-rocm | no disponible | no disponible | Apache-2.0 | publicada en Hugging Face |

Se observa que la busqueda local solo mejora de forma apreciable el seed 2 (+0,072193 cm); en el resto de semillas el cambio es marginal o nulo, lo que sugiere que la policy resultante es muy cercana a las entradas de partida en rendimiento. No hay datos de parametros ni contexto para estas policies, priorizando la comparacion en la metrica de la Arena.

## Limitaciones y advertencias

- Solo simulacion: la card indica explicitamente que la policy no debe usarse como controlador de un robot real. Aplicarla a hardware fisico no esta validado y puede resultar peligrosa.
- Licencia no disponible: la licencia de esta policy no consta; las fuentes de las que deriva no declaran licencia alguna salvo alexhegit, cuyo trabajo es Apache-2.0 y cuyo texto de licencia se incluye en el repositorio. La card advierte que ningun trabajo fuente queda relicenciado y que no se pidio permiso a sus autores antes de esta entrada; en caso de objecion, el autor pide abrir discussion.
- Atribucion y cadena de procedencia larga: la policy es un merge de 20 modelos, lo que dificulta trazar la contribucion exacta de cada uno a las acciones finales; la propia card reduce el alcance de la mejora a ajustes muy pequenos al final de cada combate.
- Alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero si existe riesgo de una falsa sensacion de calidad: la distancia media (169,025953 cm) esta impulsada por las entradas de partida y no por mejoras sustanciales de la busqueda propia.
- Sin datos de parametros, cuantizacion, latencia ni requisitos de memoria: no se puede dimensionar el despliegue ni estimar el coste por inferencia a partir de la informacion disponible.
- Carga de dependencias del entorno: los resultados documentados se obtuvieron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones no han sido validadas en la informacion disponible.
- Uso comercial: no existe declaracion de licencia que ampare un uso comercial de este modelo, ni de la mayoria de sus fuentes.
- Cero traccion publica: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r413-926ea6b8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (copa): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- DenRakEiw/microduck-git-pull-force-v17zs-169009: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- DenRakEiw/microduck-git-pull-force-v17zm-169009: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- DenRakEiw/microduck-git-pull-force-v17zt-169011: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- alinalabaz/microduck-tug-rating-v66: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- alinalabaz/microduck-tug-rating-v69: https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- rumezhak/microduck-tug-cup7-tug14-search-own: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- DenRakEiw/microduck-songkran-duck-tug14: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- alexhegit/microduck-tug-rocm: https://huggingface.co/alexhegit/microduck-tug-rocm

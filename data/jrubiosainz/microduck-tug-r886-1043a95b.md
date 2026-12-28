# jrubiosainz/microduck-tug-r886-1043a95b

## Resumen

microduck-tug-r886-1043a95b es una policy neuronal para el escenario Tug of War de la Microduck Arena, una simulacion de robotica construida sobre MuJoCo y distribuida por el autor jrubiosainz. Resuelve un unico problema: maximizar la distancia de tiron (medida en centimetros) durante un combate simulado de tira y afloja, ejecutando 30 acciones discretas por episodio. No es un modelo de lenguaje ni un controlador para un robot real; es exclusivamente una politica competitiva para la arena.

El modelo es un remix construido mediante fusion de pesos (merge) de veinte policies publicadas por otros autores y autoras de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck, entre otros), con una busqueda local propia que ajusta un numero reducido de acciones al final de cada combate. La version r886 combina dos redes distintas: una red afinada para los cinco bouts de rating (semillas 1 a 5, con una media de 169,639447 cm) y otra red (la de `microduck-tug-cup8-a66-g66-centre`) para todos los combates de copa. Destaca por su trazabilidad: el identificador SHA-256 de la politica y un recibo de replay en dos procesos Linux x86_64 independientes permiten reproducir exactamente los resultados.

Su relevancia es acotada al mundo de la Microduck Arena: no compite en benchmarks generales de IA, sino en la clasificacion de Tug of War de la comunidad. La model card no proporciona datos de arquitectura, parametros, contexto ni licencia, por lo que las especificaciones tecnicas quedan en su mayor parte como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (policy neuronal para control en simulacion; red de 30 acciones por episodio) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (episodio de 30 acciones discretas en el escenario Tug of War) |
| Tipos de cuantizacion | No disponible (formato ONNX, dibujado en la model card con ONNX Runtime 1.24.4) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en la model card; los fuentes merges declaran en su mayoria ninguna licencia, salvo alexhegit con Apache-2.0 |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red: solo indica que es una policy para el benchmark Tug of War de la Microduck Arena, que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, y que emite 30 acciones por combate. El modelo resulta de una fusion (merge) de veinte policies base, procedentes de alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y jrubiosainz, combinadas con una busqueda local propia que modifica un conjunto reducido de acciones cerca del final de cada bout. Esa busqueda se reinyecta en el codigo de la propia arena y solo se conserva el cambio si mejora la puntuacion; las primeras 26 acciones de cada episodio quedan intactas.

El proceso de entrenamiento se describe en terminos de evaluacion, no de datos: cada bout de rating parte del mejor resultado publicado para esa semilla y la tabla de resultados indica la fuente y la mejora anadida. Para los cinco bouts de rating, la red trabaja sobre las semillas 1 a 5; para el resto de bouts (incluidos todos los de copa), se utiliza la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`. No se publican datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones tecnicas de arquitectura.

## Capacidades

- Politica de control para el escenario Tug of War de la Microduck Arena (entorno simulado en MuJoCo).
- Generacion de 30 acciones discretas por episodio; las primeras 26 no modificadas por la busqueda local.
- Optimizacion de la distancia de tiron en centimetros por bout, evaluada sobre 5 semillas de rating.
- Fusion de pesos de veinte policies base con busqueda local de acciones finales y verificacion por replay.
- Reproducibilidad verificada: el identificador SHA-256 de la politica (`1043a95b4fe84f8ded5db9e97bb48f611fb8385937fd39a01eab6f2715ee1263`) y el recibo `x86-replay-receipt.json` documentan dos ejecuciones independientes con identicos resultados y traza.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio, generacion de texto ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Competicion en Microduck Arena: inscribir la policy en la liga de Tug of War; sus cinco bouts de rating promedian 169,639447 cm, con la mejor marca en la semilla 4 (170,29476 cm), por encima de la linea base publicada.
- Evaluacion reproducible de politicas de robotica: el identificador SHA-256 y el recibo de replay en dos procesos x86_64 permiten verificar el comportamiento de la policy sin ambiguedad.
- Punto de partida para busqueda local: la tecnica de ajustar solo acciones finales sobre el mejor bout publicado de cada semilla es reutilizable como plantilla metodologica para nuevos experimentos.
- Estudio de fusiones de policies en simulacion: con veinte modelos base de seis autores, el repositorio sirve como ejemplo documentado de merge de pesos en un entorno de robotica simulado.
- Referencia para duelos de copa: la red secundaria (`microduck-tug-cup8-a66-g66-centre`) cubre los bouts no incluidos en rating y puede analizarse como caso de fine-tuning encadenado (`songkran-duck-tug14` a `tug-cup7-tug14-search-own` a `cup8`).
- Validacion de pipelines ONNX Runtime en robotica: las dependencias fijadas (ONNX Runtime 1.24.4, MuJoCo 3.10.0, numpy 2.4.1) permiten reproducir el entorno de inferencia exacto en un runner comparable.

## Benchmarks y rendimiento

| Bout | Distancia (cm) | Fuente y mejora |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `alinalabaz/tug-rating-v123` (169,71912 cm); mejora de 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `alinalabaz/tug-rating-v66` (169,13251 cm); mejora de 0,101489 cm |
| Seed 3 | 169,62744 | Parte de `alinalabaz/tug-rating-v137` (169,62739 cm); mejora de 0,000054 cm |
| Seed 4 | 170,29476 | Parte de `jrubiosainz/tug-r861-003fe17a` (170,29476 cm); sin cambios |
| Seed 5 | 169,32173 | Parte de `alinalabaz/tug-rating-v136` (169,32173 cm); mismo resultado con 4 valores de accion ajustados |

Media de los cinco bouts: 169,639447 cm. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es evaluable en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es de 0,0 GB y la model card no indica el numero de parametros; al ser una policy ONNX para un episodio de 30 acciones, el consumo de memoria previsible es muy bajo).
- GPU recomendadas: no disponible en la model card; las pruebas publicadas se ejecutaron en CPU Linux x86_64 (runner 5 de la arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4).
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU, dado el formato ONNX y el tamano del repo (0,0 GB); no se detalla que modelo concreto.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de policy).
- Latencia y throughput estimados: no disponibles; la model card no reporta tiempos de ejecucion, solo la coincidencia de resultados entre dos procesos x86_64 independientes.

## Comparativa con modelos similares

| Modelo | Certificado de medios | Distancia de referencia (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-tug-r886-1043a95b | No disponible | Media de 169,639447 en 5 semillas | No disponible | Hugging Face, 0 descargas |
| alinalabaz/microduck-tug-rating-v123 | No disponible | 169,71912 en seed 1 | Declara ninguna licencia | Hugging Face |
| alinalabaz/microduck-tug-rating-v66 | No disponible | 169,13251 en seed 2 | Declara ninguna licencia | Hugging Face |
| jrubiosainz/microduck-tug-r861-003fe17a | No disponible | 170,29476 en seed 4 | No disponible | Hugging Face |

La comparativa con alternativas de la misma categoria se limita a los bouts publicados citados en la model card; no hay datos para comparar parametros, contexto ni rendimiento en benchmarks generales.

## Limitaciones y advertencias

- Solo simulacion: la model card advierte explicitamente de que no es un controlador para un robot real.
- Licencias: alexhegit declara Apache-2.0 (texto incluido en el repositorio); el resto de fuentes no declara licencia, no se relicencia y no se pidio permiso a los autores antes de publicar esta entrada. El uso comercial queda, por tanto, indeterminado; los autores pueden abrir una discusion en el repositorio para objetar.
- Reproducibilidad dependiente de versiones: los resultados se certifican con ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1; otras versiones podrian alterar la traza.
- Sin datos de arquitectura ni de parametros: es imposible estimar coste computacional o mejorar la policy mas alla de la busqueda local descrita.
- Cobertura limitada: los bouts de rating cubren cinco semillas; el resto de combates los juega una red distinta (`cup8-a66-g66-centre`), lo que introduce una dependencia de reemplazo fuera del alcance de la busqueda local.
- Sin datos de sesgos alucinacion ni capacidades multilingues: no aplican al no ser un modelo de lenguaje; no consta ninguna evaluacion de robustez frente a perturbaciones del entorno.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de uso externo que valide el comportamiento fuera del runner de la arena.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r886-1043a95b
- Espacio de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `jrubiosainz/microduck-tug-r861-003fe17a`: https://huggingface.co/jrubiosainz/microduck-tug-r861-003fe17a
- Modelo base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Modelo base `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base `alinalabaz/microduck-tug-rating-v137`: https://huggingface.co/alinalabaz/microduck-tug-rating-v137
- Modelo base `alinalabaz/microduck-tug-rating-v136`: https://huggingface.co/alinalabaz/microduck-tug-r136
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm

# jrubiosainz/microduck-tug-r74-cc2a6727

## Resumen

microduck-tug-r74-cc2a6727 es una política neuronal para el juego Tug of War de la Microduck Arena, un entorno de simulación de robótica desarrollado en torno al robot Microduck de Pollen Robotics. El modelo lo publica el usuario jrubiosainz y se distribuye como artefacto ONNX dentro de la librería `microduck`, con pipeline declarado `robotics`. No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card advierte explícitamente que se trata de una entrada de simulación para la arena.

Técnicamente es un remix por fusión (`base_model_relation: merge`) que combina 20 políticas base publicadas por varios autores (DenRakEiw, alinalabaz, rumezhak, alexhegit y el propio jrubiosainz), entre ellas `microduck-tug-cup8-a66-g66-centre`, `microduck-git-pull-force-v17m-169006` y `microduck-tug-rating-v43`. Sobre esas bases, el autor aplica una búsqueda local que modifica unas pocas acciones cerca del final de cada combate de evaluación (las primeras 26 acciones de cada bout quedan intactas) y conserva el cambio solo si mejora la puntuación al reproducirlo con el código de la Arena.

Su relevancia es acotada pero concreta: documenta una puntuación media de 169,007055 cm en los cinco combates de rating, con trazabilidad criptográfica de la política (SHA-256) y una reproducción verificada en dos procesos Linux x86_64 independientes. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para el entorno Microduck; artefacto ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (política de control por pasos de simulación, no un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuye en formato ONNX) |
| Idiomas soportados | No aplica (política de robótica, sin salida textual) |
| Licencia | No disponible (las fuentes declaran ausencia de licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la politica | `cc2a6727c45e03109066dbfb2e92cf64317f221ad98aeb48dbd48c57edf9427e` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, dimensión de las activaciones ni tipo de bloque). Se sabe que la política se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en el runner 5 de la Arena, y que la librería de referencia es `microduck`. El modelo es el resultado de una fusión de 20 políticas base, muchas de las cuales son a su vez fine-tunings o búsquedas sobre otras anteriores, lo que forma una cadena de derivaciones: `songkran-duck-tug14` de DenRakEiw, sobre el que rumezhak construyó `tug-cup7-tug14-search-own`, sobre el que alinalabaz hizo fine-tuning para `tug-cup8`, con un ajuste posterior del autor.

No hay información sobre datos de entrenamiento, número de tokens, composición de datasets ni uso de RLHF o DPO, que por otra parte no aplican a este tipo de política. La innovación documentada es metodológica: cada uno de los cinco combates de rating parte de la mejor puntuación publicada para esa semilla, y la búsqueda local ajusta unas pocas acciones al final del combate, conservando el cambio únicamente si la puntuación mejora al reproducirlo. Los otros combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es el fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` con un pequeño ajuste del autor.

## Capacidades

- Generación de acciones de control para el juego Tug of War en la Microduck Arena, en entorno simulado.
- Comportamiento de política por pasos: la red produce acciones que se ejecutan en el simulador MuJoCo de la Arena.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza, documentado en `x86-replay-receipt.json`.
- Trazabilidad de artefacto mediante hash SHA-256 de la política.
- Composición por fusión de 20 políticas base, con cadenas de derivación documentadas en la tabla de combates de rating.
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo.
- No controla un robot físico: la model card lo declara expresamente.

## Casos de uso

- Evaluación comparativa en Microduck Arena: el modelo actúa como entrada de Tug of War y su puntuación media de 169,007055 cm se puede contrastar directamente con las políticas base publicadas por DenRakEiw y alinalabaz, usando el mismo runner y las mismas cinco semillas de rating.
- Experimentos de fusión de políticas: sirve como referencia de cómo fusionar 20 políticas derivadas y registrar cada origen con su revisión exacta en un fichero `NOTICE`, útil para investigaciones sobre combinación de agentes entrenados por búsqueda evolutiva.
- Reproducción y auditoría de resultados: el SHA-256 y el fichero `x86-replay-receipt.json` permiten verificar en dos procesos independientes que la puntuación es reproducible, lo que es útil como caso práctico de evaluación auditable en robótica simulada.
- Punto de partida para búsqueda local posterior: si se investiga en el mismo entorno, se puede partir de estos cinco bouts y aplicar la misma técnica de ajuste de acciones finales, teniendo en cuenta que las primeras 26 acciones de cada bout no se tocan.
- Docencia y demostraciones de simulación: el modelo ilustra el ciclo completo de publicación y evaluación en una arena de robótica, con ranking de puntuaciones y atribución de autoría, sin necesidad de hardware real.
- Análisis de cadenas de derivación de modelos: las 20 entradas de `base_model` permiten estudiar cómo evoluciona una política por búsqueda e injerto de mejoras entre autores, incluyendo la trazabilidad de qué bout parte de qué política.

## Benchmarks y rendimiento

Resultados de los combates de rating recogidos en la model card, en centímetros:

| Combate | cm | Origen y aportacion de esta busqueda |
|---|---|---|
| Seed 1 | 169,05842 | Parte de `DenRakEiw/git-pull-force-v17m-169006` (169,05825 cm); la busqueda anade 0,000173 cm |
| Seed 2 | 169,12675 | Parte de `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm); sin cambios |
| Seed 3 | 168,82380 | Parte de `alinalabaz/tug-rating-v23` (168,82331 cm), busca sobre `DenRakEiw/git-pull-force-v16-169004`; la busqueda anade 0,000489 cm |
| Seed 4 | 169,46834 | Parte de `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm); la busqueda anade 0,000083 cm |
| Seed 5 | 168,55795 | Parte de `alinalabaz/tug-rating-v43` (168,55795 cm); misma puntuacion, 52 valores de accion ajustados |

Media: 169,007055 cm. No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB, compatible con una política pequeña, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no disponibles. La evidencia se limita a CPU en Linux x86_64, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: no disponible, aunque el artefacto ONNX y el tamaño de repositorio sugieren que sí; no hay confirmación en la documentación.
- Opciones de despliegue: ONNX Runtime 1.24.4 como backend documentado, integrado en la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles. La única medida conocida es la ejecución determinista en dos procesos independientes del runner 5 de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r74-cc2a6727 | Fusion de 20 politicas | Media 169,007055 cm | No disponible | Hugging Face, 0 descargas, 0 likes |
| alinalabaz/microduck-tug-rating-v43 | Bot de rating | 168,55795 cm en Seed 5 (fuente de este modelo) | No disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17i-169006 | Bot de rating | 169,46826 cm en Seed 4 (fuente de este modelo) | No disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17m-169006 | Bot de rating | 169,05825 cm en Seed 1 (fuente de este modelo) | No disponible | Hugging Face |
| alinalabaz/microduck-tug-cup8 | Politica de copa | No disponible | No disponible | Hugging Face |
| alexhegit/microduck-tug-rocm | Politica base | No disponible | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos del propio ecosistema Microduck, porque no constan alternativas externas equivalentes en la información disponible. Conviene señalar que la mejora de esta entrada sobre sus fuentes es muy pequeña (del orden de 0,000083 a 0,000489 cm cuando la búsqueda modifica algo), y que el resultado medio depende de started bouts ya publicados por otros autores.

## Limitaciones y advertencias

- Únicamente simulación: la model card indica "Simulation only" y "Not a controller for a real robot". No debe desplegarse en el robot Microduck físico.
- Licencias en cascada: la mayoría de las fuentes declaran que no tienen licencia; solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye. El autor indica que no se relicencia nada de las fuentes y que no pidió permiso antes de publicar; en caso de objeción de algún autor, remite a abrir una discusión en el repositorio. El uso comercial, por tanto, no está claro.
- Atribución obligada: el fichero `NOTICE` lista cada fuente con su revisión exacta; cualquier redistribución debería conservarlo.
- Alcance de la mejora: los cambios del autor se aplican solo en unas pocas acciones al final de cada combate de rating; las primeras 26 acciones de cada bout no se modifican. Fuera de esos cinco bouts, todos los combates de copa los juega la red de `microduck-tug-cup8-a66-g66-centre`.
- Sin información de arquitectura ni hiperparámetros: no se puede estimar capacidad de generalización a otras tareas, semillas o entornos fuera de la Arena.
- Sin datos de sesgo, alucinación ni idioma por tratarse de una política de control sin salida textual; no aplican, pero tampoco hay evaluación de robustez frente a perturbaciones de simulación.
- Repositorio sin tracción (0 descargas, 0 likes en el momento de la consulta) y sin licencia declarada para esta entrada concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r74-cc2a6727
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Politica de copa base: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de Seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006
- Fuente de Seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Fuente de Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente de Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente de Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v43
- Cadena cup7: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Cadena songkran: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Base cup8 de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

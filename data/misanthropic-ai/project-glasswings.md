# misanthropic-ai/Project-Glasswings

## Resumen
Glasswings-1 es una publicacion de Misanthropic AI, una organizacion que se presenta como autora del "mayor modelo hasta la fecha", con 63,98 cuatrillones de parametros (63.984.000.000.000.000) y una ventana de contexto declarada de cero tokens. El repositorio de Hugging Face ocupa 450 GB y se distribuye en 19.995 shards de safetensors, pero la propia model card aclara en una nota final que se trata de una parodia y que el repositorio no contiene ningun modelo funcional.

No se trata, por tanto, de un modelo utilizable en produccion ni en investigacion: todas las metricas de tareas reportadas (Terminal-Bench, FrontierCode, AutomationBench, DeepSWE, HLE-Full) son 0.0, la modalidad de entrada y salida es "ninguna" y el quickstart consiste en asignar `None` a la variable del modelo. Su relevancia es documental: ejemplifica una tendencia de repositorios satiricos en el Hub que exageran parametros, tamanos y resultados de benchmarks, y sirve como caso de estudio sobre como leer criticamente model cards y tablas comparativas autoinformadas.

Ficha redactada con fines de catalogacion: los datos tecnicos que siguen provienen de la model card del autor y deben interpretarse como declaraciones de la parodia, no como especificaciones verificadas de un sistema entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe arquitectura; el autor no declara transformer, MoE ni SSM) |
| Parametros totales | 63.984.000.000.000.000 (63,98 cuatrillones) segun el autor |
| Parametros activos | no disponible |
| Longitud de contexto | 0 tokens (salida maxima declarada: 0 tokens) |
| Tipos de cuantizacion | no disponible (tag `compressed-tensors` en el repo, sin detalles) |
| Idiomas soportados | no disponibles (modalidades de entrada y salida: ninguna) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (19.995 shards; el autor indica que suman 8 PB frente a los 450 GB del repo) |

## Arquitectura y entrenamiento
La model card no describe ninguna arquitectura. No indica si el modelo seria un transformer denso, un MoE, un hibrido ni un modelo de estado recurrente; unicamente declara 63.984.000.000.000.000 de parametros repartidos en 19.995 ficheros safetensors, sin ficha de configuracion, sin `config.json` descrito y sin tokenizador. La referencia a "Maximum output: 0 tokens" y "Input and output modalities: none" es consistente con la ausencia de un modelo ejecutable.

En el apartado de trabajo relacionado se citan dos articulos fundacionales: Kaplan et al. (Scaling Laws for Neural Language Models, arXiv:2001.08361) y Hoffmann et al. (Training Compute-Optimal Large Language Models, arXiv:2203.15556), con el comentario de que "escalaron los parametros" y que "tomaron nota de sus recomendaciones". No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO u otras) ni innovaciones como decodificacion especulativa o atencion lineal. El propio autor indica que el modelo no se puede ejecutar y que el repositorio no contiene un modelo funcional.

## Capacidades
- Generacion de texto: no disponible; la modalidad de salida declarada es "ninguna".
- Razonamiento, codigo y matematicas: 0.0 en todos los benchmarks de tareas reportados.
- Vision y audio: no disponibles (modalidades de entrada: ninguna).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible; el autor declara 100% de resistencia a jailbreak porque ningun prompt ha modificado el comportamiento del modelo, al no producir salidas.
- Multilingue: no disponible; no se listan idiomas soportados.
- Capacidades especiales: ninguna; el quickstart oficial es `model = None`.

## Casos de uso
No existen casos de uso reales: el repositorio no contiene un modelo funcional y el autor lo declara explicitamente. Los escenarios siguientes describen unicamente usos posibles de la ficha y del repositorio como material, no del modelo:

- Estudio de model cards satiricas: usar la ficha para analizar como se construyen tablas de benchmarks con resultados 0.0 y metricas inventadas ("Being Cool On HF", "Being Huge On The Hub") y que señales permiten detectarlas.
- Auditoria de repositorios en el Hub: comprobar el desajuste entre el tamano del repo (450 GB) y el tamano declarado de los pesos (8 PB en 19.995 shards) como criterio de validacion automatica de metadatos.
- Formacion en evaluacion de modelos: emplear la tabla comparativa con Claude Opus 5.6, Claude Fable 5.2, Kimi K3.1 Pro y my-grandma-stinks para practicar la lectura critica de resultados autoinformados por el desarrollador.
- Documentacion de riesgos de almacenamiento: ilustrar el coste de intentar clonar repositorios con decenas de miles de shards.
- Analisis de licencias: caso practico de un modelo publicado bajo AGPL-3.0 sin pesos utilizables, util para discutir la relacion entre licencia y disponibilidad efectiva.
- Referencia de citacion: la entrada BibTeX del autor sirve como ejemplo de citacion de modelos no revisados por pares.

## Benchmarks y rendimiento
Los unicos datos disponibles son los de la model card, que el autor marca como 0.0 en todas las tareas y que en el caso de los comparadores presentan huecos (0 indica resultado no reportado por el desarrollador, segun el propio autor).

| Benchmark | Glasswings-1 | Claude Opus 5.6 | Claude Fable 5.2 | Kimi K3.1 Pro | my-grandma-stinks |
|---|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 0.0 | 73.0 | 68.0 | 0 | 0.0 |
| Terminal-Bench 4.0 | 0.0 | 0 | 0 | 65.7 | 0.0 |
| Terminal-Bench-Science 0.1 | 0.0 | 79.3 | 74.6 | 38.1 | 0.0 |
| FrontierCode 2.0 | 0.0 | 57.6 | 50.2 | 0 | 0.0 |
| AutomationBench 1.5 | 0.0 | 63.0 | 45.0 | 0 | 0.0 |
| DeepSWE v1.1 | 0.0 | 0 | 0 | 75.5 | 0.0 |
| HLE-Full with tools | 0.0 | 0 | 0 | 70.0 | 0.0 |
| Being Cool On HF (metrica interna) | 30.1 | 0 | 0 | 0.0013 | 18.61 |
| Being Huge On The Hub (metrica interna) | 161.7 | 0 | 0 | 0 | 100.0 |

Segun el autor, Claude Opus 5.6 y Claude Fable 5.2 se reportan a partir del anuncio de Anthropic y Kimi K3.1 Pro a partir de su model card, cada uno con los ajustes de evaluacion de su desarrollador. "Being Cool On HF" se define como una metrica interna que multiplica 30,1 por el numero de parametros del modelo y lo divide por el de Glasswings-1; "Being Huge On The Hub" procede de my-grandma-stinks y se escala por numero de parametros. Ninguna de las dos es una medida de calidad de modelo y no deben usarse para comparar capacidades.

## Requisitos de hardware
- VRAM para inferencia: 0 GB segun la tabla del autor, porque el modelo no es ejecutable.
- GPU recomendadas: "none" (minimo y recomendado) en la tabla del autor.
- Memoria de sistema: 0 GB minimo y 0 GB recomendado.
- Almacenamiento: 0 GB segun la tabla, aunque el repo ocupa 450 GB y el autor declara que los shards suman 8 PB; clonarlo "no es recomendado".
- Energia: "disconnected" (desconectado) segun la tabla del autor.
- Cluster: "un ordenador apagado" como minimo; "varios ordenadores apagados" como recomendado.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, transformers): no disponibles; no hay pesos funcionales ni configuracion que cargar.
- Latencia y throughput: no disponibles; el autor declara que el modelo no se puede ejecutar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados de tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glasswings-1 | 63,98 cuatrillones (declarados) | 0 tokens | 0.0 en todos los benchmarks citados | AGPL-3.0 | Repo de 450 GB sin modelo funcional; parodia reconocida |
| my-grandma-stinks (CreitinGameplays) | no disponible | no disponible | 0.0 en todas las tareas; 18,61 en "Being Cool On HF"; 100.0 en "Being Huge On The Hub" | no disponible en la informacion proporcionada | Repo satirico enlazado por el autor |
| The-Quettamind (yeths) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Repo enlazado sin datos tecnicos |
| Kimi K3.1 Pro (Moonshot AI) | no disponible | no disponible | Terminal-Bench 4.0: 65,7; Terminal-Bench-Science 0.1: 38,1; DeepSWE v1.1: 75,5; HLE-Full with tools: 70,0 | no disponible en la informacion proporcionada | Model card publica en Hugging Face |
| Claude Opus 5.6 / Claude Fable 5.2 (Anthropic) | no disponibles | no disponibles | Opus: 73,0 en Terminal-Bench 4.1; 79,3 en Terminal-Bench-Science 0.1; 57,6 en FrontierCode 2.0; 63,0 en AutomationBench 1.5. Fable: 68,0; 74,6; 50,2; 45,0 respectivamente | propietaria (no indicada en la informacion proporcionada) | Anunciados por Anthropic; no disponibles en abierto |

La unica comparativa util a nivel tecnico es la de los dos modelos Claude y Kimi K3.1 Pro frente a los cuales el autor coloca su 0.0: las cifras de esos tres comparadores provienen, segun la propia card, de los anuncios y model cards de sus desarrolladores, con ajustes propios, por lo que no son directamente homogeneas.

## Limitaciones y advertencias
- El autor declara en el pie de la model card que Glasswings-1 es una parodia y que el repositorio no contiene ningun modelo funcional. Cualquier intento de cargarlo o ejecutarlo fracasara.
- Los numeros de parametros (63.984.000.000.000.000), el numero de shards (19.995) y el tamano de los pesos (8 PB) son declaraciones no verificadas y ademas incoherentes entre si y con el tamano real del repositorio (450 GB).
- Contexto y salida maxima de 0 tokens: sin ventana de contexto util ni capacidad de generacion.
- Los benchmarks de tareas son 0.0 en todas las filas; las unicas cifras no nulas ("Being Cool On HF", "Being Huge On The Hub") son metricas internas satiricas basadas en el numero de parametros, no en calidad.
- Las afirmaciones de seguridad ("ninguna salida dañina observada", "100% de resistencia a jailbreak") se sostienen en que el modelo no produce salidas, no en evaluaciones de seguridad reales.
- No hay informacion sobre sesgos, alucinacion, idiomas ni comportamientos en produccion, porque no existe sistema que evaluar.
- Licencia AGPL-3.0 aplicada a un repositorio sin pesos funcionales: cualquier plan de uso comercial carece de objeto, y la licencia no otorga derechos sobre un modelo inexistente.
- Riesgo operativo real: clonar el repositorio consume 450 GB de disco, y el autor desaconseja explicitamente hacerlo.
- No hay soporte de tool calling, agentes, vision ni audio; no se debe asumir ninguna capacidad a partir de los tags (`glasswings`, `compressed-tensors`, `region:us`).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/misanthropic-ai/Project-Glasswings
- Model card de Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio my-grandma-stinks: https://huggingface.co/CreitinGameplays/my-grandma-stinks
- Repositorio The-Quettamind: https://huggingface.co/yeths/The-Quettamind
- Documentacion de safetensors: https://huggingface.co/docs/safetensors
- Anuncio de Claude Opus 5.6 (citado por el autor): https://www.anthropic.com/news/claude-opus-5-6
- Kaplan et al., Scaling Laws for Neural Language Models: https://arxiv.org/abs/2001.08361
- Hoffmann et al., Training Compute-Optimal Large Language Models: https://arxiv.org/abs/2203.15556

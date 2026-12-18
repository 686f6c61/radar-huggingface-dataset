# AlexLi0228/Glancer-4B

## Resumen

Glancer-4B es un modelo vision-lenguaje de 4B (5.174.964.736 parametros en los pesos completos segun metadatos del Hub) desarrollado por Xudong Li y colaboradores (repositorio gestionado por el usuario AlexLi0228). Se presenta como un "juez de ejecucion online" para agentes encarnados en bucle cerrado: dado un historial reciente de fotogramas RGB (presupuesto de 256 x 256 pixeles por fotograma) y un prompt textual conciso, emite en un unico pase forward una probabilidad escalar calibrada p_t en [0, 1] mediante los logits de las opciones A/B. Resuelve dos comprobaciones en tiempo de ejecucion: finalizacion de subtarea (comp) y anomalia de ejecucion (anom).

El modelo es un fine-tune con LoRA (fusionada en el modelo base en el paso 12.000) sobre Qwen/Qwen3.5-4B, por lo que hereda la arquitectura y el tokenizador de Qwen3.5-4B. Su relevancia actual reside en que propone un juez agnostico de politica y de baja latencia (29,0 ms por comprobacion, 34,5 FPS en flujo cerrado con un motor de inferencia en streaming sobre una A800) para monitorizar robots y agentes encarnados sin depender del modelo que genera las acciones.

La licencia es "research-only-upstream-inherited": los pesos se liberan para investigacion y evaluacion no comerciales, condicionados por las licencias del modelo base (Apache-2.0) y de los datasets de entrenamiento (algunos con terminos CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen/Qwen3.5-4B, fine-tune con LoRA fusionada) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | research-only-upstream-inherited (uso no comercial de investigacion y evaluacion) |
| Formato de pesos | safetensors (3 shards, bfloat16) + decision_head.json |

## Arquitectura y entrenamiento

Glancer-4B parte de Qwen/Qwen3.5-4B y aplica un fine-tune con LoRA que se fusiona en el modelo base en el paso 12.000. La tarea se formula como una clasificacion binaria por letra de opcion: el modelo consume fotogramas RGB recientes (256 x 256 por fotograma) junto con un prompt textual y produce, en un unico pase forward, los logits de los tokens A (32) y B (33). Un archivo decision_head.json aporta un sesgo escalar opcional por opcion que cargan automaticamente GlancerJudge y StreamingGlancerJudge para calibrar la probabilidad.

El entrenamiento combina corpus publicos de robotica, egocentricos, razonamiento visual y juicio textual. La model card no detalla el numero total de tokens ni la composicion exacta del dataset, aunque si indica que algunos corpus upstream tienen terminos no comerciales o share-alike (por ejemplo, CC BY-NC-SA 4.0). Se publica ademas un dataset de fallos, Glancer-Anomaly-50K. Las dos tareas tienen ventanas temporales definidas: comp usa 4 fotogramas por vista de camara nativa separados 0,5 s (intervalo [-1,5 s, 0 s]) y anom usa 8 fotogramas separados 0,25 s (intervalo [-1,75 s, 0 s]).

## Capacidades

- Juicio de finalizacion de subtarea (comp): probabilidad calibrada de que una subtarea se haya completado, a partir de 4 fotogramas RGB y un prompt de tarea/subtarea.
- Deteccion de anomalias de ejecucion (anom): probabilidad calibrada de que la ejecucion haya fallado, a partir de 8 fotogramas RGB y un prompt de tarea.
- Inferencia en un unico pase forward con salida escalar en [0, 1] mediante logits A/B, sin generacion autoregresiva larga.
- Juez agnostico de politica: no depende del modelo que genera las acciones del agente.
- Inferencia en streaming con CUDA graphs (StreamingGlancerJudge) para bucles cerrados.
- Procesamiento de imagen y texto (image-text-to-text) con preprocesador de imagen incluido.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Monitorizacion online de robots manipuladores: el juez consume los ultimos 4 u 8 fotogramas de la camara y devuelve una probabilidad de finalizacion o de anomalia en 29,0 ms por comprobacion en streaming, lo que permite disparar paradas de seguridad o transiciones de subtarea dentro del bucle de control.
- Deteccion temprana de fallos en tareas de pick-and-place: con la ventana de 8 fotogramas a 0,25 s ([-1,75 s, 0 s]) el modelo puede señalar agarres fallidos o colisiones antes de que el agente complete el episodio.
- Orquestacion de agentes encarnados multi-subtarea: al ser agnostico de politica, se puede colocar como capa de juicio entre cualquier policy (VLA, script de planificacion) y el actuador para decidir si una subtarea ha terminado.
- Evaluacion offline de trayectorias grabadas: procesar episodios de robotica almacenados y etiquetar automaticamente exito/fallo por subtarea para construir datasets de fallos o auditar demostraciones.
- Filtrado de datos para entrenamiento de politicas: usar las probabilidades de comp y anom para descartar episodios defectuosos antes de incorporarlos a un pipeline de aprendizaje por imitacion.
- Control de calidad en lineas de montaje o laboratorios automatizados: integrado como servicio de inferencia que recibe fotogramas por red y emite una señal binaria calibrada para supervision humana o automatica.
- Investigacion en seguridad de agentes: servir como juez de referencia en benchmarks de agentes encarnados en bucle cerrado, comparando su tasa de deteccion con otros monitores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados son de latencia y throughput con el motor de streaming del proyecto sobre una unica NVIDIA A800:

| Metrica | Valor |
|---|---|
| Latencia en flujo cerrado | 29,0 ms por comprobacion |
| Throughput en flujo cerrado | 34,5 FPS |
| Latencia standalone (consulta unica) | 52,4 ms |
| Throughput standalone | 19,08 FPS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.174.964.736 parametros en bfloat16, los pesos ocupan aproximadamente 10,4 GB (tamano del repo), por lo que se necesita al menos esa cantidad mas el overhead de activaciones y del procesador de imagen.
- GPU recomendadas: el autor reporta mediciones sobre una NVIDIA A800; no se especifican otras GPU.
- Cabe en GPU consumer: no confirmado en la informacion disponible; por tamano de pesos en bfloat16 (unos 10,4 GB) encajaria en GPUs consumer de 16 GB o mas, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: paquete `glancer` (GlancerJudge y StreamingGlancerJudge con CUDA graphs), libreria transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,0 ms/check (34,5 FPS) en streaming y 52,4 ms (19,08 FPS) en consulta unica sobre A800.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye comparativas con otros jueces de ejecucion ni con el modelo base Qwen/Qwen3.5-4B en terminos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Glancer-4B | 5.174.964.736 | no disponible | research-only-upstream-inherited | Juez online de ejecucion para agentes encarnados |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Apache-2.0 | Modelo base del fine-tune |
| Alternativas de jueces de ejecucion | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos se liberan solo para investigacion y evaluacion no comerciales, y quedan sujetos a las licencias del modelo base y de los datasets upstream (algunos con terminos CC BY-NC-SA 4.0). No es apto para uso comercial sin revisar esas condiciones.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; al ser un clasificador binario calibrado, el riesgo principal es de falsos positivos y falsos negativos en la deteccion de anomalias, no de generacion de texto libre.
- Dependencia de la ventana temporal: comp asume 4 fotogramas separados 0,5 s y anom 8 fotogramas separados 0,25 s; usar otras frecuencias o longitudes de ventana puede degradar la calibracion.
- Presupuesto de imagen fijo de 256 x 256 pixeles por fotograma: detalles finos de la escena pueden perderse.
- No se especifican idiomas soportados ni longitud de contexto; el uso previsto es con prompts textuales concisos en el formato del proyecto.
- El modelo esta pensado como juez auxiliar, no como politica de control; no genera acciones.
- El repositorio tiene muy poca traccion (38 descargas, 0 likes en el momento de la consulta) y la publicacion es reciente, por lo que la validacion externa es limitada.
- La model card no detalla el dataset de entrenamiento ni hiperparametros, lo que dificulta reproducir o auditar el fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/AlexLi0228/Glancer-4B
- Pagina del proyecto: https://glancer-project.github.io
- Paper (arXiv): https://arxiv.org/abs/2612.24607
- Codigo: https://github.com/Jackie-Li-0228/Glancer
- Dataset de fallos: https://huggingface.co/datasets/AlexLi0228/Glancer-Anomaly-50K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

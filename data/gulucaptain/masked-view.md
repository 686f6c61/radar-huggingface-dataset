# gulucaptain/Masked-View

## Resumen

Masked-View es un conjunto de 352 checkpoints de politica robotica entrenados con LeRobot para experimentos de oclusion propia en manipulacion bimanual con la plataforma ALOHA. Lo publica el usuario gulucaptain bajo licencia Apache 2.0 en un repositorio de 74,6 GB que contiene pesos en formato safetensors y no un modelo de lenguaje: la libreria declarada es `lerobot` y el pipeline es `robotics`.

El repositorio agrupa cuatro familias de experimentos: insercion de clavija (AlohaInsertion, 24 entrenamientos y 144 checkpoints), transferencia de cubo (AlohaTransferCube, 18 entrenamientos ACT y 6 de Diffusion Policy, 126 checkpoints), colocar en una almohadilla objetivo con 50 demostraciones (12 entrenamientos y 76 checkpoints, tarea abandonada, mas un `top_raw_s0_crash1` abortado) y un piloto con 200 demostraciones (1 entrenamiento y 6 checkpoints).

Su interes es metodologico: la nomenclatura de los directorios codifica la condicion de observacion (`raw` imagen original, `drop` se borra el objetivo cuando hay oclusion, `rep` se redibuja el objetivo segun su pose), lo que permite comparar sistematicamente politicas ACT y Diffusion Policy bajo distintos niveles de visibilidad de la tarea. Es material de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de imitacion para robotica: ACT (Action Chunking Transformer) y Diffusion Policy, sobre observaciones de camaras en ALOHA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de control robotico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de libreria LeRobot) |

## Arquitectura y entrenamiento

El repositorio contiene checkpoints de dos familias de politicas de imitacion supervisada. ACT es un transformer con codificador visual que predice fragmentos de acciones (*action chunks*) a partir de imagenes de camaras y el estado del robot; Diffusion Policy modela la distribucion de acciones mediante un proceso de difusion condicionado por las observaciones. Ambas se entrenan sobre demostraciones teleoperadas en la configuracion bimanual ALOHA (etiqueta `aloha` en la model card).

El eje del experimento es la manipulacion de la oclusion propia: cada directorio corresponde a una fuente de observacion (`top_*` camara superior, `pillar_*` camara lateral derecha) y a un tratamiento de la imagen (`raw` sin cambios, `drop` se elimina el objetivo cuando se ocluye, `rep` se vuelve a dibujar el objetivo segun su pose). El nombre completo sigue el patron `<observacion>_s<semilla>/step_<pasos>`. Cada directorio de entrenamiento incluye `args.json` con los hiperparametros y `train_log.jsonl` con la curva de entrenamiento. No se indica en la informacion disponible el numero de pasos de entrenamiento totales, el volumen de demostraciones por tarea salvo el indicado (50 y 200 para las tareas de almohadilla), ni si hubo tecnicas de aumento de datos adicionales.

El protocolo de evaluacion documentado usa `step_30000` para ACT y `step_60000` para Diffusion Policy; el resto de checkpoints son estados intermedios.

## Capacidades

- Control robotico bimanual por imitacion: generacion de comandos de accion a partir de imagenes de una o dos camaras (`top` y `pillar`).
- Tres tareas entrenadas: insercion de clavija (AlohaInsertion), transferencia de cubo (AlohaTransferCube) y colocacion en almohadilla objetivo.
- Dos algoritmos comparables en el mismo repositorio: ACT y Diffusion Policy.
- Variantes controladas de observacion para estudiar robustez frente a autooclusion: imagen cruda, objetivo eliminado y objetivo redibujado por pose.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes, capacidades multilingues, modo de razonamiento ni audio: no es un modelo de lenguaje ni un VLM.
- No dispone de servidor de inferencia ni API; la ejecucion se realiza a traves de LeRobot.

## Casos de uso

- Reproduccion de experimentos de autooclusion: los 352 checkpoints permiten comparar curvas de aprendizaje entre condiciones `raw`, `drop` y `rep` sin reentrenar, cargando cada directorio con LeRobot y evaluando en el simulador ALOHA.
- Estudio de robustez de politicas visuales: comparar ACT y Diffusion Policy en AlohaTransferCube con 18 y 6 entrenamientos respectivamente, para medir la caida de exito cuando el objetivo desaparece de la camara.
- Linea base para investigacion en manipulacion bimanual: usar los pesos de `step_30000` (ACT) y `step_60000` (Diffusion Policy) como referencia publicada de exito en las tareas de insercion y transferencia.
- Seleccion de arquitectura para nuevos proyectos: los `train_log.jsonl` de 55 directorios de entrenamiento permiten analizar estabilidad y convergencia antes de comprometerse con ACT o Diffusion Policy.
- Analisis de sensibilidad al numero de demostraciones: el piloto de 200 demostraciones (`runs_pad200`) frente al de 50 (`runs_pad`) sirve para estudiar el efecto del volumen de datos en tareas de colocacion.
- Diagnostico de fallos de entrenamiento: el checkpoint `top_raw_s0_crash1` documenta un entrenamiento interrumpido y puede usarse para comparar comportamiento de politicas parcialmente entrenadas.
- Banco de pruebas de despliegue con LeRobot: validar pipelines de carga de safetensors, lectura de `args.json` y evaluacion offline antes de lanzar entrenamientos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, numeros de evaluacion ni comparaciones cuantitativas entre condiciones; solo documenta los directorios, el numero de checkpoints y los pasos usados para evaluar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano de pesos por checkpoint no se detalla; el repositorio completo ocupa 74,6 GB, pero corresponde a 352 checkpoints y no a un unico modelo).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se puede determinar con los datos disponibles; la inferencia de ACT y Diffusion Policy es ligera en comparacion con modelos de lenguaje, pero no se aportan cifras.
- Opciones de despliegue: LeRobot (libreria oficial declarada), con carga de safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: la descarga completa requiere 74,6 GB; la model card propone descargar solo los pesos de evaluacion (`*/step_30000/*`, `*/dp_*/step_60000/*` y `*/args.json`) para reducir el espacio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de repo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masked-View (gulucaptain) | ACT + Diffusion Policy bimanual ALOHA | 74,6 GB (352 checkpoints) | no aplica | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| ACT (referencia AlohaInsertion / AlohaTransferCube) | Politica de imitacion | no disponible | no aplica | no disponible | checkpoints de referencia del ecosistema LeRobot/ALOHA |
| Diffusion Policy (referencia ALOHA) | Politica de difusion | no disponible | no aplica | no disponible | implementacion de referencia de Diffusion Policy y LeRobot |
| Otros repositorios LeRobot de tareas ALOHA | Politicas de imitacion | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos cuantitativos de rendimiento de estas alternativas en la informacion proporcionada para establecer una comparacion numerica; la comparativa se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde instrucciones; cualquier uso fuera de control robotico es invalido.
- Solo cubre tres tareas concretas de ALOHA (insercion, transferencia de cubo y colocacion en almohadilla); no generaliza a otras tareas ni morfologias sin reentrenamiento.
- La tarea de almohadilla con 50 demostraciones esta marcada como abandonada en la propia model card, por lo que sus pesos no deben tratarse como referencia de buen rendimiento.
- Un entrenamiento esta abortado (`top_raw_s0_crash1`); sus checkpoints no representan una politica completa.
- No hay informacion sobre sesgos, dominios de evaluacion ni metricas de exito; el riesgo de sobreajuste a las condiciones de laboratorio de ALOHA es alto.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion publicada impide garantizar fiabilidad en produccion.
- El repositorio es muy pesado (74,6 GB); la descarga completa puede ser prohibitiva y conviene filtrar por pasos de evaluacion.
- No se documentan requisitos de version de LeRobot ni compatibilidad con el formato actual de safetensors del framework.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/Masked-View
- Descarga completa: `hf download gulucaptain/Masked-View --local-dir checkpoints`
- Descarga de pesos de evaluacion: `hf download gulucaptain/Masked-View --local-dir checkpoints --include "*/step_30000/*" "*/dp_*/step_60000/*" "*/args.json"`
- LeRobot (libreria declarada): no se proporciona URL en la informacion disponible
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada

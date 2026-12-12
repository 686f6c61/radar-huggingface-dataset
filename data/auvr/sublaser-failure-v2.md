# AUVR/sublaser-failure-v2

## Resumen

Sub-LAser failure-v2 es un adaptador LoRA (QLoRA) sobre el modelo base google/gemma-4-E2B-it, desarrollado por AUVR como componente del sistema LAser. No es un modelo conversacional ni puede cargarse de forma autonoma: su unica funcion es la atribucion de fallos, es decir, clasificar una mensaje de error en chino en una de siete categorias predefinidas (args, file, perm, net, dep, timeout, output). El adaptador actua como un discriminador que permite al sistema LAser decidir si conviene reintentar, modificar parametros o instalar dependencias.

El modelo resuelve un problema muy concreto dentro de pipelines de agentes: la gestion automatica de errores. En lugar de generar texto libre, realiza una unica pasada forward y lee los logits de los tokens correspondientes a las siete clases, sin decodificacion autoregresiva. Esta restriccion de diseno lo hace extremadamente ligero y predecible, pero tambien lo limita exclusivamente a esa tarea.

Con un tamano de adaptador de unos 110 MiB (r=16, alpha=16, dropout=0.05) y un requisito de 8 GB de VRAM, es un componente de bajo coste pensado para ejecutarse en local junto al resto del sistema LAser. Su relevancia actual radica en la tendencia hacia agentes que necesitan mecanismos robustos de recuperacion ante fallos sin depender de modelos grandes en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only (Gemma 4 E2B) |
| Parametros totales | no disponible (adaptador de ~110 MiB; el modelo base es de clase 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base cargada en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | Chino (textos de error) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador emplea QLoRA con rango 16, alpha 16 y dropout 0.05 sobre el modelo google/gemma-4-E2B-it, cargado en cuantizacion 4 bits mediante la version unsloth/gemma-4-E2B-it-bnb-4bit. La innovacion principal no esta en la arquitectura del transformer subyacente, sino en el uso del modelo: en lugar de generar texto, se realiza una unica pasada forward y se leen los logits de los tokens que representan las siete categorias, seleccionando la de mayor probabilidad. Esto elimina la decodificacion autoregresiva y reduce la latencia y el coste computacional.

El entrenamiento se centra en la tarea de atribucion de fallos con datos de errores en chino. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset, aunque la model card indica que la evaluacion y la planificacion de entrenamiento incremental se documentan en el repositorio de GitHub (docs/33_增量训练计划.md). No se menciona el uso de RLHF o DPO; el ajuste es supervisado sobre pares entrada-categoria.

## Capacidades

- Clasificacion de errores en chino en siete categorias: args, file, perm, net, dep, timeout, output.
- Discriminacion de un unico token mediante lectura de logits (sin generacion de texto).
- Integracion como componente de un sistema de agentes (LAser) para decidir acciones de recuperacion.
- Ejecucion local en hardware de consumo (8 GB de VRAM).
- No soporta tool calling, function calling ni razonamiento multi-paso de forma autonoma.
- No soporta vision, audio ni generacion de codigo.
- Capacidad multilingue limitada al chino; el rendimiento en ingles no esta evaluado sistematicamente.

## Casos de uso

- Gestion automatica de errores en pipelines de agentes: el adaptador clasifica el fallo y el sistema LAser consulta una tabla de acciones para decidir si reintentar, cambiar parametros o instalar dependencias, reduciendo la intervencion manual.
- Monitorizacion de servicios en produccion: ante una excepcion en los logs, el modelo determina si es un problema de red, permisos o dependencias, permitiendo enrutar la alerta al equipo adecuado.
- Automatizacion de tareas de CI/CD: cuando un job falla, el adaptador identifica si el fallo es de argumentos, de ficheros o de timeout, y dispara la accion correctiva correspondiente.
- Sistemas de auto-reparacion en entornos de desarrollo: integrado en un agente local, permite reintentar tareas con parametros corregidos tras clasificar el error como args o file.
- Filtrado y triaje de incidencias: en un centro de soporte tecnico, clasifica tickets de error en chino para asignarlos a la cola correcta segun la categoria.
- Asistencia a operadores de infraestructura: el modelo actua como primer nivel de diagnostico ante errores de ejecucion, indicando la naturaleza del fallo antes de escalar a un humano.
- Componente de bajo coste en entornos con recursos limitados: al requerir solo 8 GB de VRAM y ejecutarse en local, es adecuado para despliegues en edge o en maquinas sin GPU de datacenter.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Precision | Detalle |
|---|---|---|
| 60 ejemplos de retencion (clasificacion manual) | 95,0% (57/60) | 1 error entre categorias principales |
| 34 ejemplos de errores nuevos (posteriores al entrenamiento) | 82,4% (28/34) | Textos no vistos durante el entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB (servicio en reposo ~3-5 GB de VRAM y 8 GB de RAM).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU de consumo: si, con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante).
- Opciones de despliegue: carga mediante transformers + peft sobre el modelo base cuantizado en 4 bits; integrado en el servicio local de LAser (tools/state_service.py). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una unica pasada forward sin decodificacion, la latencia deberia ser baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sub-LAser failure-v2 | Adaptador ~110 MiB sobre base 2B | no disponible | Clasificacion de fallos (7 clases) | Apache 2.0 | Hugging Face |
| state-tag-v1 (mismo autor) | Adaptador sobre base similar | no disponible | Compresion de estado de dialogo | no disponible | Hugging Face (mencionado) |
| Modelos de clasificacion de texto genericos | Variable | Variable | Clasificacion multietiqueta | Variable | Amplia |

No se dispone de informacion suficiente para comparar con alternativas especificas de atribucion de fallos, ya que es una tarea de nicho. La comparacion con state-tag-v1 es relevante por pertenecer al mismo sistema LAser y compartir enfoque de adaptadores ligeros.

## Limitaciones y advertencias

- No es un modelo de chat ni puede cargarse de forma independiente; requiere el modelo base y el sistema LAser.
- Solo ha sido entrenado y evaluado con textos de error en chino; el rendimiento en ingles no esta sistematicamente evaluado.
- Cuando un mensaje contiene dos problemas simultaneos, tiende a clasificar hacia la categoria mas "dura".
- Los errores fuera de las siete categorias se asignan forzosamente a la clase mas cercana, lo que puede producir clasificaciones incorrectas.
- Al ser un modelo de 2B, no garantiza una coincidencia del 100% con la clasificacion humana.
- Licencia Apache 2.0 para el adaptador, pero el modelo base google/gemma-4-E2B-it esta sujeto a la licencia de Gemma 4 de Google; "Gemma" es marca registrada de Google.
- El codigo de LAser es MIT, pero esa licencia no cubre el adaptador ni el modelo base.
- No se debe usar para generacion de texto, reparacion de codigo ni replanificacion de tareas.

## Enlaces

- Hugging Face: https://huggingface.co/AUVR/sublaser-failure-v2
- Repositorio principal de LAser: https://github.com/PTAVUR/LAser-public
- Codigo de entrenamiento y datos: https://github.com/PTAVUR/sub-LAser
- Issues: https://github.com/PTAVUR/LAser-public/issues
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

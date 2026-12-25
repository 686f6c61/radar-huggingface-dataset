# AUVR/sublaser-failure-v2

## Resumen

Sub-LAser-failure-v2 es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-E2B-it`, desarrollado por el autor AUVR/PTAVUR dentro del proyecto LAser. No es un modelo conversacional autonomo: su unica funcion es clasificar un mensaje de error en chino (texto de excepcion mas contexto) en una de siete categorias de fallo predefinidas: `args`, `file`, `perm`, `net`, `dep`, `timeout` y `output`.

El adaptador se entrena con QLoRA (rango 16, alpha 16, dropout 0.05) sobre una version cuantizada en 4 bits del modelo base (`unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`). La salida no es texto generado, sino un unico token de categoria obtenido directamente de los logits de la ultima posicion, lo que reduce la latencia y evita la decodificacion autoregresiva. El adaptador pesa aproximadamente 110 MiB y el conjunto puede ejecutarse en GPU de 8 GB de VRAM.

Su relevancia es acotada pero concreta: sirve como discriminador local para decidir si un fallo debe reintentarse, corregirse en parametros o resolverse instalando dependencias, dentro de un sistema de agentes que consulta una tabla de acciones. Los pesos se distribuyen bajo licencia Apache 2.0, heredada del modelo base Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E2B; inferencia con modelo base cuantizado en 4 bits |
| Parametros totales | No disponible (adaptador de ~110 MiB en `adapter_model.safetensors`; el modelo base no declara su numero de parametros en la informacion disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base cargado en 4 bits (BNB); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 (derivada de Gemma 4; enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | safetensors (PEFT: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 en su variante E2B (orientada a eficiencia). El entrenamiento se realizo mediante QLoRA con rango 16, alpha 16 y dropout 0.05, partiendo de la conversion 4 bits del modelo base publicada por Unsloth. La tarea es de clasificacion en siete clases: la entrada se compone de un mensaje de sistema con las definiciones de las siete categorias y un mensaje de usuario con el texto de error mas su contexto; la salida se obtiene leyendo los logits de los tokens de categoria en la ultima posicion, sin decodificacion.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el conjunto de evaluacion y las baselines estan descritos en el repositorio de GitHub (`docs/33_增量训练计划.md`), pero esos datos no aparecen en la informacion proporcionada. Como innovacion practica destacable, el diseno evita la generacion autoregresiva y reduce la inferencia a una unica pasada hacia delante con seleccion directa de logits, lo que abarata el coste por clasificacion en un servicio local.

## Capacidades

- Clasificacion de errores en chino en siete categorias fijas: `args`, `file`, `perm`, `net`, `dep`, `timeout` y `output`.
- Entrada compuesta por definiciones de categorias (system) y texto de fallo mas contexto (user).
- Salida de un unico token de categoria mediante lectura de logits, sin generacion de texto.
- No soporta generacion de texto libre, reparacion de codigo ni replanificacion de tareas.
- No dispone de tool calling ni de function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente autonomo.
- Capacidad multilingue limitada al chino en la practica: el autor senala que solo ha visto mensajes de error en chino y que el rendimiento sobre trazas en ingles no se ha evaluado sistematicamente.
- No incorpora vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de fallos en pipelines de automatizacion: el adaptador recibe el texto de la excepcion y el contexto de ejecucion y devuelve una de las siete categorias, que el sistema LAser traduce en una accion concreta (reintentar, ajustar parametros, instalar dependencias, revisar permisos).
- Enrutado de reintentos en servicios de ejecucion de tareas: si la categoria es `timeout` o `net`, el orquestador puede aplicar una politica de reintento con backoff; si es `args` o `file`, conviene detener la tarea y pedir correccion.
- Diagnostico de errores en herramientas de linea de comandos: el adaptador distingue entre dependencia ausente (`dep`), permiso denegado (`perm`) y ruta o codificacion incorrecta (`file`), lo que permite mostrar mensajes de ayuda especificos al usuario.
- Soporte a agentes locales con presupuesto de recursos reducido: al ejecutarse en 8 GB de VRAM y requerir una sola pasada hacia delante, puede integrarse en un servicio residente que clasifica fallos en milisegundos sin consumir cuota de API externa.
- Filtrado previo en sistemas de monitorizacion: agregar los codigos de categoria de los fallos registrados permite construir histogramas por tipo de error y detectar patrones (por ejemplo, aumento de `dep` tras un despliegue).
- Validacion de salidas en tareas automatizadas: la categoria `output` cubre el caso de ejecuciones que terminan sin excepcion pero cuyo resultado no cumple los requisitos, lo que permite separar fallos funcionales de fallos de formato o contenido.
- Evaluacion comparativa de agentes: usar el adaptador como juez de categoria para etiquetar automaticamente fallos de distintos agentes y comparar su distribucion de errores.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles provienen de la model card del autor:

| Conjunto de evaluacion | Tamano | Precision | Observaciones |
|---|---|---|---|
| Conjunto de retencion etiquetado manualmente | 60 ejemplos | 95,0 % (57/60) | 1 error de clasificacion entre categorias de distinto grupo |
| Nuevos mensajes de error aparecidos tras la actualizacion | 34 ejemplos | 82,4 % (28/34) | Muestra el deterioro ante textos no vistos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite al repositorio de GitHub para la composicion del conjunto de evaluacion, las baselines y los comandos de reproduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-5 GB en modo servicio residente, segun la model card; el autor indica que 8 GB de VRAM son suficientes para ejecutarlo.
- Memoria del sistema: alrededor de 8 GB de RAM en el despliegue de servicio indicado por el autor.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 8 GB de VRAM es suficiente para cargar el modelo base en 4 bits junto con el adaptador.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti de 8 GB o superiores), siempre que se use la version 4 bits del modelo base.
- Opciones de despliegue: el autor documenta el uso con `transformers` y `peft` (`AutoModelForCausalLM` + `PeftModel`), cargando `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` con `device_map="auto"`. El servicio local del proyecto LAser (`tools/state_service.py`) monta el adaptador por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas.
- Latencia y throughput: no disponibles. La model card solo indica que la inferencia consiste en una unica pasada hacia delante con lectura de logits, sin decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sub-LAser-failure-v2 (este adaptador) | No disponible (adaptador de ~110 MiB sobre Gemma 4 E2B cuantizado 4 bits) | No disponible | 95,0 % en 60 ejemplos de retencion; 82,4 % en 34 ejemplos nuevos | Apache 2.0 | Hugging Face (36 descargas, 0 likes) |
| `google/gemma-4-E2B-it` (modelo base) | No disponible | No disponible | No disponible en la informacion proporcionada | Apache 2.0 (Gemma 4) | Hugging Face |
| `state-tag-v1` (adaptador hermano del mismo proyecto) | No disponible | No disponible | No disponible | No disponible | Citado en la model card; no se proporciona enlace directo |

No se dispone de datos suficientes en la informacion proporcionada para comparar con clasificadores de errores de terceros ni con modelos de la misma categoria y tamano. La comparativa se limita al modelo base y al adaptador hermano del proyecto.

## Limitaciones y advertencias

- No es un modelo de chat ni puede cargarse de forma autonoma: requiere el modelo base `google/gemma-4-E2B-it` (en su version 4 bits de Unsloth) y el adaptador PEFT.
- Solo esta entrenado y evaluado con mensajes de error en chino; el rendimiento sobre trazas en ingles u otros idiomas no se ha evaluado sistematicamente.
- Cuando un mismo mensaje contiene dos problemas simultaneos, el modelo tiende a asignar la categoria mas "dura" de las dos.
- Los errores fuera de las siete categorias definidas se asignan por fuerza a la clase mas cercana, sin opcion de rechazo.
- La precision del 95,0 % corresponde a un conjunto de solo 60 ejemplos, por lo que la incertidumbre estadistica es alta; el 82,4 % en 34 ejemplos nuevos indica deterioro ante textos no vistos.
- Es un discriminador de 2B parametros: no garantiza coincidencia total con el etiquetado humano.
- No realiza generacion de texto, reparacion de codigo ni replanificacion de tareas; cualquier accion posterior debe implementarse en el sistema que lo invoca.
- La licencia Apache 2.0 del adaptador deriva de la licencia de Gemma 4; el codigo de LAser usa MIT, que no cubre ni el adaptador ni el modelo base. "Gemma" es marca registrada de Google y se usa solo de forma descriptiva.
- El repositorio tiene un tamano de 0,1 GB y un uso muy bajo (36 descargas, 0 likes), lo que sugiere poca validacion externa.
- La fecha de creacion del repositorio es 2026-12-12 y la ultima actualizacion 2026-12-23; conviene verificar la vigencia de la version antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AUVR/sublaser-failure-v2
- Repositorio principal de LAser: https://github.com/PTAVUR/LAser-public
- Documento de plan de entrenamiento incremental: https://github.com/PTAVUR/LAser-public/blob/main/docs/33_增量训练计划.md (ruta citada en la model card)
- Incidencias y comentarios: https://github.com/PTAVUR/LAser-public/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version 4 bits del modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit

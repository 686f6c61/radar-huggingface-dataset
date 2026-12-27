# litetune/gr00t-n1.7-libero-spatial-litert

## Resumen

GR00T N1.7 LIBERO-Spatial for LiteRT es una version cuantizada y compilada del modelo vision-lenguaje-accion (VLA) de NVIDIA `gr00t17-lerobot-libero_spatial-640`, preparada por el autor litetune para ejecutarse de forma integra en el NPU y la CPU del SoC Qualcomm QCS8275 (Hexagon V75), el procesador de la placa Arduino VENTUNO Q. El modelo recibe las camaras del robot, su estado y una instruccion en lenguaje natural, y devuelve los siguientes 16 comandos de accion, ejecutando todo el pipeline (embedding, vision, LLM y cabeza de accion) en local sin necesidad de conexion a la nube.

El modelo base ha sido afinado por NVIDIA sobre el benchmark de manipulacion robotica LIBERO-Spatial, y esta version lo convierte en cuatro grafos TFLite optimizados para el NPU con cuantizacion mixta (int8, int16, fp16). La relevancia practica radica en que una llamada completa tarda 0,75 s, dentro de los 0,8 s que duran las 16 acciones a 20 Hz, lo que permite cerrar el bucle de control en tiempo real sobre hardware embebido.

Se trata de un artefacto muy especifico de despliegue: los grafos estan compilados para un unico SoC, la tabla de embeddings se ejecuta en CPU y el resto en NPU. La calidad medida frente a la politica original en float32 muestra una desviacion media de 0,0022 en unidades normalizadas y completa 9 de las 10 tareas de `libero_spatial` a semilla 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) con torre de vision, LLM y cabeza de accion; convertida a grafos TFLite para NPU/CPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (tabla de embeddings y pesos de la cabeza), int16 (activaciones de la cabeza), fp16 (vision y LLM) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | TFLite (`.tflite`) cargados con ai-edge-litert 2.4.1; ficheros de procesador `.json` y `.safetensors` |

Desglose de los cuatro grafos incluidos en `qcs8275/`:

| Grafo | Ejecuta en | Precision | Tamano | Segundos por llamada |
|---|---|---|---|---|
| `embed.tflite` | CPU | tabla int8 | 313 MB | no disponible |
| `vision.tflite` | NPU | fp16 | 829 MB | 0,161 s |
| `llm.tflite` | NPU | fp16 | 1.631 MB | 0,136 s |
| `head.tflite` | NPU | pesos int8, activaciones int16 | 1.202 MB | 0,453 s |

## Arquitectura y entrenamiento

El modelo base `nvidia/gr00t17-lerobot-libero_spatial-640` es un modelo vision-lenguaje-accion de NVIDIA afinado sobre LIBERO-Spatial con el formato de datos de LeRobot. El pipeline consta de cuatro etapas encadenadas: una tabla de embeddings de tokens ejecutada en CPU, una torre de vision que extrae caracteristicas de las imagenes de camara, un modelo de lenguaje que fusiona la instruccion textual con las caracteristicas visuales, y una cabeza de accion que, junto con la mascara, el estado del robot y un vector de ruido gaussiano estandar, genera 16 acciones normalizadas. Esta cabeza emite acciones mediante un muestreador con ruido inicial normal, y las salidas se desnormalizan con `policy_postprocessor.json` y su `.safetensors`.

La conversion registrada en `qcs8275/convert.json` parte de la revision `32a6ec78` del modelo base y aplica cuantizacion heterogenea: int8 para la tabla de embeddings y los pesos de la cabeza, int16 para las activaciones de la cabeza, y fp16 para la torre de vision y el LLM. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base utilizo RLHF o DPO. El preprocesado de observaciones corresponde al de LeRobot GR00T N1.7, con el procesador de `nvidia/Cosmos-Reason2-2B`.

## Capacidades

- Generacion de acciones de robot a partir de imagenes de camara, estado del robot e instruccion en lenguaje natural.
- Prediccion de los siguientes 16 comandos de accion por llamada, a una frecuencia de ejecucion compatible con 20 Hz en LIBERO.
- Comprension de instrucciones en lenguaje natural (condicionamiento linguistico del VLA).
- Ejecucion completamente local en NPU (vision, LLM y cabeza) y CPU (embeddings), sin dependencia de red.
- Inferencia en tiempo real con 0,75 s por llamada, dentro del presupuesto de 0,8 s de las 16 acciones.
- Compatible con el pipeline de LeRobot GR00T N1.7 para preprocesado y postprocesado de observaciones y acciones.
- Afinado para las tareas del benchmark LIBERO-Spatial (manipulacion robotica en simulacion).

## Casos de uso

- Control en bucle cerrado de robots manipuladores sobre placa embebida: el modelo devuelve 16 acciones en 0,75 s, por debajo de los 0,8 s que duran a 20 Hz, lo que permite ejecutar el muestreo de acciones en cada ciclo sin acumular latencia.
- Investigacion en aprendizaje por imitacion con LIBERO-Spatial: replicar evaluaciones del benchmark en simulacion usando directamente la politica compilada para NPU, con 9 de las 10 tareas resueltas a semilla 0.
- Robotica de bajo consumo en borde: al ejecutar vision, LLM y cabeza en el NPU del QCS8275, la politica no requiere GPU ni servidor, lo que es adecuado para plataformas moviles o educativas como Arduino VENTUNO Q.
- Integracion con LeRobot: el modelo se alimenta con las salidas del preprocesador de GR00T N1.7 y se desnormaliza con el postprocesador incluido, lo que facilita insertarlo en pipelines existentes de manipulacion con LeRobot.
- Prototipado de politicas VLA por instruccion natural: permite pasar de una instruccion textual y las camaras del robot a trazas de acciones sin reescribir el sistema de control.
- Validacion de precision de cuantizacion: el checkpoint sirve para medir la deriva respecto a la politica float32 original (0,0022 en unidades normalizadas) antes de desplegar en produccion.
- Despliegue en demos de robotica educativa: ejecucion en un unico SoC con grafos TFLite y ai-edge-litert simplifica la distribucion del modelo en una placa fisica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar tipo MMLU, HumanEval o GSM8K. Los unicos datos de rendimiento indicados por el autor son de evaluacion funcional:

| Metrica | Valor |
|---|---|
| Tareas completadas en `libero_spatial` (semilla 0, 1 episodio por tarea) | 9 de 10 |
| Deriva media frente a la politica float32 original en 6 fotogramas | 0,0022 en unidades normalizadas |
| Tiempo por llamada completa | 0,75 s (vision 0,161 s + LLM 0,136 s + cabeza 0,453 s) |
| Presupuesto de tiempo de las 16 acciones a 20 Hz | 0,8 s |
| Tarea fallida (y tambien fallada por la politica original a esa semilla) | `libero_spatial` 5 |

## Requisitos de hardware

- Plataforma objetivo: SoC Qualcomm QCS8275 (NPU Hexagon V75) con CPU, sobre sistema Linux aarch64 (Arduino VENTUNO Q).
- Memoria en disco para los pesos: 4,0 GB en el repositorio; aproximadamente 3,98 GB sumando los cuatro grafos `qcs8275/*.tflite`.
- VRAM/GPU: no aplica; el modelo esta compilado para NPU Qualcomm. No se indica uso posible en GPU convencionales.
- Memoria de trabajo: no disponible de forma explicita; el grafo mayor ocupa 1.631 MB y la tabla de embeddings 313 MB.
- Software: Python 3.12, `ai-edge-litert==2.4.1`, `huggingface_hub`, QAIRT 2.52 y las cinco bibliotecas Qualcomm del directorio `lib/`, con `LD_LIBRARY_PATH` y `ADSP_LIBRARY_PATH` apuntando a ese directorio.
- Librerias de ejecucion: `ai_edge_litert.compiled_model`, `ai_edge_litert.environment`, `ai_edge_litert.hardware_accelerator` y `ai_edge_litert.options` con `QualcommOptions` en modo `HTP_PERFORMANCE_MODE.BURST`.
- Latencia: 0,75 s por llamada completa. Throughput no disponible.
- Opciones de despliegue: unicamente el runtime LiteRT sobre el SoC objetivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Plataforma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `litetune/gr00t-n1.7-libero-spatial-litert` | NPU Qualcomm QCS8275 + CPU | 4,0 GB en repo (4 grafos TFLite) | NVIDIA Open Model License | Hugging Face, ligado a un unico SoC |
| `nvidia/gr00t17-lerobot-libero_spatial-640` | Politica original en float32, sin compilar | no disponible | NVIDIA Open Model License | Hugging Face |
| `litetune/smolvla-libero-litert` | NPU Qualcomm con LiteRT | no disponible | no disponible | Hugging Face |

No hay datos publicados para comparar metricas como contexto, parametros exactos ni resultados estandarizados con otras alternativas VLA de NVIDIA o de la comunidad.

## Limitaciones y advertencias

- Ambiguedad: la model card declara `license: other` con nombre `nvidia-open-model-license` y un enlace a `LICENSE`; conviene revisar los terminos de uso comercial antes de desplegar.
- Hardware restringido: los grafos estan compilados exclusivamente para el NPU y la CPU del QCS8275 (Hexagon V75); no se garantiza ejecucion en otros SoC, en GPU convencionales ni en escritorio.
- Unica configuracion de despliegue probada: ai-edge-litert 2.4.1 con QAIRT 2.52; otras versiones pueden romper la compatibilidad de los grafos.
- La evaluacion de calidad recoge una unica semilla (0) con un episodio por tarea en LIBERO-Spatial; no hay validacion estadistica sobre mas semillas o episodios.
- La tarea `libero_spatial` 5 esta fallando tambien en la politica original, lo que sugiere un limite del modelo base y no solo de la cuantizacion.
- No hay informacion publicada sobre sesgos, tasa de alucinacion, cobertura lingueistica ni degradacion con instrucciones fuera de LIBERO-Spatial.
- Los grafos estan construidos para la tarea LIBERO-Spatial; su uso en robots o tareas fuera de ese dominio no ha sido validado y la model card no lo recomienda ni lo garantiza.
- La tabla de embeddings se ejecuta en CPU con int8; posibles errores de cuantizacion en esa etapa no estan documentados.
- Es un modelo de robotica de proposito especifico: no es un chatbot y no debe usarse para generacion de texto general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/gr00t-n1.7-libero-spatial-litert
- Modelo base: https://huggingface.co/nvidia/gr00t17-lerobot-libero_spatial-640
- Pagina del modelo en litetune.dev: https://litetune.dev/models/robots/gr00t-n1-7
- Modelo relacionado en Hugging Face: https://huggingface.co/litetune/smolvla-libero-litert
- Sitio de litetune: https://litetune.dev
- Licencia completa: disponible en el fichero `LICENSE` del repositorio (enlace no disponible como URL independiente)

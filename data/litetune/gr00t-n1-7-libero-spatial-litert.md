# litetune/gr00t-n1.7-libero-spatial-litert

## Resumen

`litetune/gr00t-n1.7-libero-spatial-litert` es un checkpoint convertido y cuantizado del modelo visión-lenguaje-acción (VLA) GR00T N1.7 de NVIDIA, afinado sobre el benchmark LIBERO-Spatial, para ejecutarse íntegramente en el NPU Hexagon V75 del SoC Qualcomm QCS8275 (procesador de la placa Arduino VENTUNO Q). La conversión la firma litetune y se distribuye en cuatro grafos TFLite que cubren el codificador de instrucciones (embedding), la torre de visión, el modelo de lenguaje y la cabeza de acciones.

El modelo recibe las cámaras del robot, su estado y una instrucción en lenguaje natural, y devuelve las siguientes 16 acciones de control. La relevancia de este checkpoint es que demuestra inferencia local de un VLA multi-componente dentro del presupuesto temporal de control: una llamada tarda 0,75 s frente a los 0,8 s que dura la secuencia de 16 acciones a 20 Hz de LIBERO, sin GPU externa ni conexión a la nube.

El repo pesa 4,0 GB y la inferencia completa combina precisión fp16 en visión y LLM con int8 en la cabeza de acciones, un compromiso orientado a dispositivos con memoria y cómputo restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7: embedding, torre de visión, LLM y cabeza de acciones, compilados como cuatro grafos TFLite |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de acción fija de 16 acciones; entrada de instrucción y observación) |
| Tipos de cuantizacion | Tabla de embedding int8; visión fp16; LLM fp16; cabeza de acciones int8 (pesos) con activaciones int16 |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (other) |
| Formato de pesos | TFLite (LiteRT) en la carpeta `qcs8275/`: `embed.tflite`, `vision.tflite`, `llm.tflite`, `head.tflite` |

## Arquitectura y entrenamiento

Se trata de una conversión del checkpoint `nvidia/gr00t17-lerobot-libero_spatial-640` en su revisión `32a6ec78`, que corresponde a GR00T N1.7 afinado sobre LIBERO-Spatial. La tubería de inferencia encadena cuatro grafos: `embed` ejecuta la tabla de embeddings en CPU (int8, 313 MB); `vision` procesa las imágenes en NPU (fp16, 829 MB, 0,161 s por llamada); `llm` combina las características visuales con los tokens de estado e instrucción en NPU (fp16, 1,631 MB, 0,136 s); y `head` genera las 16 acciones en NPU (int8 por paso con acumulación int16, 1,202 MB, 0,453 s). El preprocesado y postprocesado de observaciones y acciones corre a cargo del pipeline de LeRobot para GR00T N1.7 (ficheros `policy_preprocessor.json` y `policy_postprocessor.json` con sus safetensors), que utiliza el procesador de `nvidia/Cosmos-Reason2-2B`.

Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información disponible; heredan del checkpoint base de NVIDIA. La innovación técnica destacable de esta versión es la partición específica por hardware (NPU vs CPU) y la precisión mixta elegida por grafo, documentada en `qcs8275/convert.json`, junto con el presupuesto de latencia por llamada.

## Capacidades

- Control robótico basado en visión y lenguaje: genera las siguientes 16 acciones a partir de cámaras, estado del robot e instrucción textual.
- Comprensión de instrucciones en lenguaje natural para tareas de manipulación (entorno LIBERO-Spatial).
- Ejecución 100 % local en NPU y CPU del QCS8275, sin dependencia de nube ni GPU externa.
- Compatible con el preprocesado y postprocesado de LeRobot para GR00T N1.7.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión generalista ni audio en la información disponible.

## Casos de uso

- Control en bucle cerrado de un robot manipulador sobre la placa Arduino VENTUNO Q: el modelo cabe en el presupuesto de 0,8 s por secuencia de 16 acciones a 20 Hz, lo que permite operar sin tarjeta gráfica externa.
- Laboratorios de robótica con hardware embebido: inferencia local de un VLA multi-componente con NPU integrado, útil cuando no hay GPU ni conectividad de red por política de seguridad.
- Despliegue de políticas entrenadas con LeRobot en dispositivos de borde: los ficheros de preprocesado y postprocesado incluidos permiten integrar el checkpoint en pipelines existentes de LeRobot.
- Evaluación en simulación LIBERO-Spatial: el checkpoint se validó en el simulador con la placa ejecutando la política (9 de 10 tareas, seed 0), útil como referencia de calidad tras la cuantización.
- Prototipado de productos de robótica en Qualcomm QCS8275: la división por grafos permite medir latencia y memoria por etapa y ajustar la asignación NPU/CPU.
- Investigación en cuantización de VLA: la precisión mixta fp16/int8 con activaciones int16 y la ligera desviación respecto a fp32 (0,0022 de error medio) sirven como caso de estudio para compresión de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta solo dos medidas de calidad y latencia concretas:

| Metrica | Valor |
|---|---|
| Error medio de las acciones frente a la política original (fp32, mismo ruido, 6 fotogramas) | 0,0022 en unidades normalizadas |
| Tareas LIBERO-Spatial completadas (simulador, seed 0, una episodio por tarea) | 9 de 10 |
| Tiempo por llamada en QCS8275 | 0,75 s (frente a 0,8 s de duración de 16 acciones a 20 Hz) |
| Latencia por grafo | visión 0,161 s; LLM 0,136 s; cabeza 0,453 s |

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS8275 (Hexagon V75), NPU y CPU, en placa Arduino VENTUNO Q (Linux, aarch64, Python 3.12).
- Software: `ai-edge-litert==2.4.1`, QAIRT 2.52, cinco librerías Qualcomm en `lib/` y variables `LD_LIBRARY_PATH` y `ADSP_LIBRARY_PATH` apuntando a esa carpeta.
- Memoria: los grafos suman 3,98 GB (313 MB + 829 MB + 1,631 MB + 1,202 MB); los grafos compilados son específicos para este SoC.
- GPU de escritorio: no aplicable; no se documenta ejecución en A100, H100 ni RTX 4090.
- Opciones de despliegue: la información disponible solo detalla un despliegue vía `ai-edge-litert` sobre el NPU/CPU del QCS8275.
- Latencia: 0,75 s por llamada completa en la placa (visión 0,161 s, LLM 0,136 s, cabeza 0,453 s); el embedding se ejecuta en CPU y no informa tiempo.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Formato | Contexto via acciones | Licencia | Notas |
|---|---|---|---|---|---|
| `litetune/gr00t-n1.7-libero-spatial-litert` | QCS8275 (NPU/CPU) | TFLite (LiteRT), fp16/int8 | 16 acciones | NVIDIA Open Model License | 9/10 en LIBERO-Spatial, 0,75 s por llamada |
| `litetune/smolvla-libero-litert` | QCS8275 | TFLite (LiteRT) | No disponible | No disponible | Referencia de despliegue LiteRT del mismo autor |
| `nvidia/gr00t17-lerobot-libero_spatial-640` | No disponible | No disponible | 16 acciones | NVIDIA Open Model License | Política original fp32; el litert se desvía 0,0022 de media |

No se han publicado tampoco parámetros comparables para alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Los grafos compilados son específicos para el SoC QCS8275; no son portables a otros NPU ni a GPU de escritorio.
- Requiere las librerías propietarias de Qualcomm (QAIRT 2.52) y `ai-edge-litert 2.4.1`; un fallo de versiones o de rutas de librería impide la ejecución.
- La evaluación en LIBERO-Spatial es de una sola episodio por tarea y seed 0, por lo que la medida de 9/10 tiene alta varianza estadística.
- La salida es una política robotica de dominio estrecho (manipulación LIBERO-Spatial), no un modelo generalista de lenguaje o visión; no debe usarse fuera de su distribución de tareas.
- Los datos de entrenamiento y los sesgos del modelo base no están documentados en esta ficha.
- Licencia NVIDIA Open Model License: revisar `LICENSE` y `NOTICE` para condiciones de uso comercial y de redistribución de los pesos derivados.
- En producción, la latencia de 0,75 s deja un margen de 0,05 s sobre el presupuesto de 0,8 s a 20 Hz; cualquier carga adicional en la placa puede romper la restricción de tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/gr00t-n1.7-libero-spatial-litert
- Modelo base: https://huggingface.co/nvidia/gr00t17-lerobot-libero_spatial-640
- Procesador referenciado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Ficha de GR00T N1.7 en litetune.dev: https://litetune.dev/models/robots/gr00t-n1-7
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Despliegue de referencia en QCS8275: https://huggingface.co/litetune/smolvla-libero-litert
- Sitio de litetune: https://litetune.dev

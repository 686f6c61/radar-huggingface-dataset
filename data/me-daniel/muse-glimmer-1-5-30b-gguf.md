# Me-Daniel/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B GGUF es la version cuantizada del modelo multimodal de Meta `meta-models/Muse-Glimmer-1.5-30B`, orientado a programacion y tareas de agente (escritura y correccion de codigo, tool calling y razonamiento paso a paso). El autor de la cuantizacion es Me-Daniel, que publica varios ficheros GGUF optimizados para ejecutarse en Macs y GPUs de consumo mediante `llama.cpp`.

El modelo base es de tipo «image-text-to-text»: acepta texto, imagenes y video como entrada y responde en texto. Los ficheros GGUF cubren un rango de 8,4 GB a 12,4 GB, pensados para equipos con 10, 12, 16 o 24 GB de memoria, e incluyen el lector de imagen de Meta (1,7 GB). El repositorio suma 50,4 GB de pesos y acumula 31.684 descargas y 3 likes.

La relevancia actual reside en la combinacion de tamano contenido (27.854.794.240 parametros en pesos completos), capacidades multimodales y un esquema de cuantizacion mixta («DMix») que reduce la deriva frente a la version de 8 bits sin aumentar el tamano, ademas del soporte de decodificacion especulativa con el modelo auxiliar DFlash-2 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de `llama-server` (`-c 32768`); limite maximo del modelo no disponible |
| Tipos de cuantizacion | GGUF: `IQ2_XXS` (8,4 GB), `IQ2_S` (9,1 GB), `IQ2_M` (9,8 GB, version anterior), `IQ3_M` (12,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, datos de entrenamiento o uso de RLHF/DPO); solo se indica que es un modelo multimodal de Meta que lee texto, imagenes y video y responde en texto. La model card menciona que el fichero de 9,1 GB corresponde a un modelo de 52 capas, y describe una visualizacion de pesos feed-forward por capa, con mayor asignacion de espacio «poco despues de la mitad» de la red.

La innovacion tecnica documentada esta en el proceso de cuantizacion, denominado DMix: los ficheros de 8,4 GB y 9,1 GB se mezclan segun la deriva medida y se ajustan sobre las propias respuestas de la version de 8 bits. Para el fichero de 9,1 GB se entrenaron los valores de escalado internos de los pesos comprimidos (`IQ2_S`) para seguir mas de cerca la version de 8 bits, manteniendo tamano y velocidad. El resultado declarado es una reduccion del 31 % de la deriva (de 0,112 a 0,077) medida sobre 48 prompts de prueba de fuentes no usadas en entrenamiento. Ademas, se ofrece soporte de decodificacion especulativa mediante el modelo auxiliar DFlash-2 (1,9 GB) de Meta, con `--spec-type draft-dflash2` en llama.cpp, que acelera la generacion entre 1,4 y 1,7 veces sin cambiar la calidad.

## Capacidades

- Generacion de texto conversacional y multimodal: entrada de texto, imagenes y video, salida en texto.
- Razonamiento paso a paso, con niveles de esfuerzo de razonamiento configurables (`--reasoning-effort`, por defecto `xhigh`; Meta recomienda `high` para codigo, agentes y problemas dificiles).
- Programacion: escritura y correccion de codigo, segun la descripcion del modelo base.
- Tool calling y function calling, orientado a tareas de agente.
- Resolucion de problemas matematicos (se mencionan pruebas de tareas de matematicas).
- Seguimiento de instrucciones.
- Capacidad de agente y razonamiento multi-paso.
- Multilenguaje: no disponible.
- Decodificacion especulativa opcional con DFlash-2.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Asistente de programacion local: el modelo admite tool calling y correccion de codigo, por lo que puede integrarse en un IDE o en un pipeline de CI/CD para revision y generacion de parches ejecutando en una GPU de 12 GB con `IQ2_S`.
- Agente autonomo en estaciones de trabajo: con 32.768 tokens de contexto y niveles de razonamiento configurables (`high`/`xhigh`), es adecuado para tareas multi-paso que requieren memoria de conversacion y llamadas a herramientas.
- Analisis de imagenes y video en local: el soporte image-text-to-text permite describir capturas, diagramas o fotogramas de video sin enviar datos a servicios externos; en GPUs de 12 GB se recomienda `--no-mmproj-offload` para mantener el lector de imagen en memoria normal.
- Chat conversacional en portatil Apple Silicon: los ficheros `IQ2_S` (9,1 GB) y `IQ3_M` (12,4 GB) encajan en Macs de 16 y 24 GB respectivamente, con arranque sencillo mediante `llama-server -hf`.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo dentro de la ventana de 32.768 tokens, desplegando `llama.cpp` con `-np 1`.
- Procesamiento batch en hardware limitado: la cuantizacion `IQ2_XXS` (8,4 GB) permite ejecutar el modelo en tarjetas de 10 GB con `--fit-target 384 --fit-ctx 8192`, util para clasificacion de imagenes o extraccion de texto con presupuesto de VRAM reducido.
- Aceleracion de inferencia interactiva: con DFlash-2 y los ficheros de 9,1 o 12,4 GB se obtienen entre 1,4 y 1,7 veces mas tokens por segundo (24,2 frente a 14,4 tok/s en M5 Pro con `IQ3_M`), relevante para asistentes en tiempo real.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la «deriva» (drift, distancia en eleccion de palabras frente a la version de 8 bits) y tasas de tarea resueltas, no benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Fichero | Resultado | Referencia |
|---|---|---|---|
| Deriva (48 prompts) | `IQ2_S` 9,1 GB (nuevo) | 0,077 | 0,112 en version anterior |
| Deriva (48 prompts) | `IQ2_XXS` 8,4 GB | 0,139 | OM-IQ2_XXS: 0,167 |
| Deriva (72 prompts) | `IQ3_M` 12,4 GB | 0,025 | UD-Q2_K_XL: 0,029; UD-IQ2_M: 0,030; KLDQ-v4 IQ3_S: 0,042; IQ3_S (AtomicChat): 0,051; IQ3_XS: 0,065 |
| Tareas resueltas, instrucciones | `IQ3_M` 12,4 GB | 88,5 % | 87,4 % (4 bits de Meta) |
| Tareas resueltas, codigo | `IQ3_M` 12,4 GB | 79,6 % | 79,1 % (4 bits de Meta) |
| Tareas resueltas, tool calls | `IQ3_M` 12,4 GB | 84,5 % | 83,3 % (4 bits de Meta) |

El autor advierte que diferencias tan pequeñas pueden deberse al azar. En el fichero `IQ3_M` se indica que es un 15 % mas fiel a la version de 8 bits que UD-Q2_K_XL del mismo tamano.

| Velocidad (Mac M5 Pro, ajustes de muestreo de Meta) | Con DFlash-2 | Sin DFlash-2 |
|---|---|---|
| `IQ3_M` 12,4 GB | 24,2 tok/s | 14,4 tok/s |
| `IQ2_S` 9,1 GB | 24,3 tok/s | 15,5 tok/s |
| `IQ2_XXS` 8,4 GB | 22,6 tok/s | 16,5 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Mac de 16 GB: fichero `IQ2_S` (9,1 GB, descarga de 10,7 GB).
- Tarjeta grafica de 10 GB: fichero `IQ2_XXS` (8,4 GB, descarga de 10,0 GB), en modo ajustado (cerrar otras aplicaciones) con `--fit-target 384 --fit-ctx 8192 --no-mmproj-offload`; si se agota la memoria, subir 384 a 768.
- Tarjeta grafica de 12 GB: fichero `IQ2_S`; para imagenes anadir `--no-mmproj-offload`. Para texto sin imagen, usar `--no-mmproj` y reducir memoria.
- Mac de 24 GB o mas o GPU de 16 GB o mas: fichero `IQ3_M` (12,4 GB, descarga de 14,1 GB).
- El paquete de descarga incluye el lector de imagen de Meta (1,7 GB).
- Modelo auxiliar DFlash-2: 1,9 GB adicionales; requiere 32 GB en Mac o 24 GB en GPU para usarlo con imagenes, y en Mac de 24 GB o GPU de 16 GB solo con texto (`--no-mmproj`). En Mac de 16 GB, usar `-c 16384 --no-mmproj` y cerrar otras aplicaciones, o prescindir de el. No usarlo en tarjetas de 10 y 12 GB.
- Entorno de ejecucion: `llama.cpp` compilado desde el 18 de diciembre de 2026 (build probado b4db4eb) o aplicaciones basadas en el, como LM Studio, con una version interna reciente.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 64 --min-p 0`.
- Latencia y throughput: los datos de velocidad anteriores (14,4 a 24,3 tokens por segundo en Mac con M5 Pro) son la unica referencia publicada; no se dan cifras para GPUs dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B GGUF (`IQ3_M` 12,4 GB) | 27,85 B (pesos completos) | GGUF | Hasta 32.768 tokens en el ejemplo | Deriva 0,025 a 8 bits; instrucciones 88,5 %, codigo 79,6 %, tool calls 84,5 % | apache-2.0 |
| Version 4 bits de Meta del mismo modelo | no disponible | no disponible | no disponible | Instrucciones 87,4 %, codigo 79,1 %, tool calls 83,3 %; 3,3 GB mas grande (segun la model card) | no disponible |
| UD-Q2_K_XL (mismo tamano que `IQ3_M`) | no disponible | GGUF | no disponible | Deriva 0,029 (72 prompts) | no disponible |
| KLDQ-v4 IQ3_S / IQ3_S (AtomicChat) / IQ3_XS | no disponible | GGUF | no disponible | Deriva 0,042 / 0,051 / 0,065 | no disponible |

No se dispone en la informacion proporcionada de comparaciones con modelos de trayectoria propia o de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion introduzca deriva respecto a la version de 8 bits: 0,077 en `IQ2_S`, 0,139 en `IQ2_XXS` y 0,025 en `IQ3_M`, frente a 0,112 de la version anterior de 9,1 GB. Aunque el autor no observa perdida clara en tareas, el comportamiento en contextos no probados puede degradarse.
- Los ficheros de menor tamano (`IQ2_XXS` y `IQ2_S`) requieren ajustes adicionales de memoria y contexto; en 10 GB el margen es «ajustado» y el modelo debe cargar con limites explicitos de contexto y sin cargar el lector de imagen en GPU.
- La version de 9,1 GB fue reentrenada el 26 de diciembre de 2026: quien hubiera descargado el fichero anterior debe volver a descargarlo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados y sesgos: no disponible.
- Contexto: el ejemplo de arranque fija 32.768 tokens; no se documenta la longitud maxima real del modelo base.
- Licencia Apache 2.0: permite uso comercial, aunque conviene verificar la licencia original del modelo base y los terminos de Meta sobre el lector de imagen incluido.
- Requiere obligatoriamente `llama.cpp` posterior al 18 de diciembre de 2026; versiones mas antiguas o aplicaciones con binarios desactualizados pueden no cargar los ficheros.
- La decodificacion especulativa con DFlash-2 no cabe en 10 y 12 GB y compite por memoria en equipos de 16 a 24 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo auxiliar de decodificacion especulativa (DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp

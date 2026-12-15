# mixture88/DeepSeek-V4.1-Flash-1214-T1-Distill-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-T1-Distill-Basalt es un adaptador LoRA experimental publicado por el usuario mixture88 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se trata de un "estudiante" de destilacion de una sola pasada (one-pass LoRA student) entrenado a partir de un checkpoint intermedio (fitted T1 step 32) y supervisado de forma dispersa por un profesor de dos pasadas (corrected Loop v2 step 128) a profundidad dos, con un coeficiente de contraste de estados ocultos de 0,1. El snapshot exportado corresponde al paso 64 del estudiante e incluye parches dedicados de Basalt-Ada.

El modelo no es autonomo: requiere un paquete base compatible (Flash 1214 Basalt pack) que debe descargarse por separado. La inferencia emplea el paquete base junto con este estudiante. El worker ejecuta cada una de las 40 capas una sola vez; en las capas 24 a 37 aplica LoRA de rango 16 y escala 2 sobre cinco sitios de proyeccion de atencion y tres de experto compartido por capa, mientras que las capas 38 y 39 permanecen congeladas.

Su relevancia es limitada y de caracter experimental: el autor no reporta resultados en tareas independientes, generacion de codigo, tool calls, contextos largos, vision ni paquetes cuantizados concretos. La unica comparacion disponible es frente a su propio punto de partida en un conjunto de desarrollo de 98 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre modelo base DeepSeek-V4.1-Flash-1214 (40 capas; LoRA en capas 24-37, capas 38-39 congeladas) |
| Parametros totales | 27.467.776 parametros activos en las 420 matrices LoRA (de 428 tensores FP32; los 8 tensores de entrada tienen puertas a cero y no se usan en inferencia) |
| Parametros activos | 27.467.776 (LoRA rango 16, escala 2, sobre 5 sitios de atencion y 3 de experto compartido por capa en capas 24-37) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base nativo se menciona como MXFP4 en la evaluacion de desarrollo) |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | no disponible (snapshot de 0,1 GB con seis archivos, tres JSON de adaptador y parches; el loader C++ de Basalt lee solo esos seis archivos) |

## Arquitectura y entrenamiento

El estudiante parte de un checkpoint "fitted T1 step 32" y se entrena con supervision dispersa de un profesor de dos pasadas (corrected Loop v2 step 128) a profundidad dos, con coeficiente de contraste de estados ocultos de 0,1. El worker de inferencia no utiliza transferencia de estado recurrente ni contraste de estados ocultos, y el export conserva un esquema de tres slots por compatibilidad. La bandera de control y el worker seleccionan una sola pasada.

El entrenamiento completo abarco 64 pasos con 450 muestras supervisadas y 62 de retencion. En posiciones supervisadas seleccionadas, el profesor de dos pasadas aporto sus 128 probabilidades de token mas altas y masa residual. El objetivo supervisado combino entropia cruzada, divergencia respecto al profesor y divergencia respecto al modelo base original, con coeficientes 0,6, 0,4 y 0,1 respectivamente. El objetivo de retencion uso divergencia respecto al modelo base con coeficiente 0,2. La tasa de aprendizaje del estudiante fue 0,000003 y la semilla de muestreo 1215. Los pesos exportados corresponden al paso 64.

## Capacidades

- Generacion de texto en ingles y ruso (idiomas declarados en la model card).
- Destilacion de comportamiento del profesor de dos pasadas en posiciones supervisadas seleccionadas.
- Retencion del comportamiento del modelo base mediante el objetivo de divergencia con coeficiente 0,2.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte de contextos largos ni de generacion de codigo verificado.
- El autor advierte explicitamente que las observaciones de desarrollo no permiten establecer ganancias en tareas independientes, codigo generado, tool calls, contextos largos, vision ni paquetes cuantizados concretos.

## Casos de uso

- Investigacion sobre destilacion LoRA de una sola pasada: el modelo sirve como artefacto reproducible para estudiar la transferencia de un profesor de dos pasadas a un estudiante de una pasada con supervision dispersa, dado que el manifest y los hashes permiten verificar la carga.
- Inspeccion de resultados agregados: el release incluye metrics.json con los valores de NLL por tarea del conjunto de desarrollo, util para auditar la metodologia antes de replicar el entrenamiento.
- Experimentacion con el motor Basalt: el snapshot esta pensado para ejecutarse con el worker bin/basalt y los parches basalt-1214-loop, iq-tier, control-t1 y fit-t1 sobre una RTX 4090 con CUDA 13, lo que permite validar el pipeline de carga y emulacion en CPU de los 112 sitios de proyeccion.
- Pruebas de paridad numerica: los binarios ds41_loop_math, ds41_attn_index_parity y ds41_prefill_index_parity permiten comprobar la correccion de indices empaquetados de Ada y la paridad de prefill.
- Evaluacion comparativa frente al punto de partida: el estudiante mejora el NLL medio por tarea de 0,208647147 a 0,201526800 en las 98 tareas de desarrollo, lo que lo hace util como referencia interna en estudios de destilacion.
- No se recomienda su uso en produccion: el autor no reporta resultados en tareas independientes, generacion de codigo, tool calls, contextos largos ni vision, y el modelo requiere un paquete base separado y un toolchain especifico.

## Benchmarks y rendimiento

Los unicos datos disponibles son la comparacion de desarrollo frente al punto de partida (fitted T1 step 32), sobre 98 tareas y 19.481 posiciones supervisadas con el modelo nativo MXFP4 y backend MLX CUDA corregido. Menor NLL es mejor.

| Medida | Valor |
|---|---:|
| NLL medio por tarea del fitted T1 | 0,208647147 |
| NLL medio por tarea del estudiante | 0,201526800 |
| Ganancia media por tarea | +0,007120347 |
| Ganancia ponderada por tokens | +0,005267274 |
| Tareas con NLL menor en el estudiante | 93 |
| Tareas con NLL mayor en el estudiante | 5 |
| Empates | 0 |

Cada tarea aporta su perdida logaritmica natural media sobre los tokens supervisados; la ganancia es la linea base menos el estudiante. El mismo conjunto de desarrollo informo el ajuste previo y la revision de checkpoints, y el estudiante evaluo los pasos 0, 32 y 64 con seleccion explicita de un checkpoint. El autor indica que estas observaciones no pueden establecer ganancias en tareas independientes, codigo generado, tool calls, contextos largos, vision ni paquetes cuantizados concretos. No se reporta resultado de test independiente ni medicion de velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El snapshot del adaptador ocupa 0,1 GB, pero la inferencia requiere ademas el paquete base Flash 1214 Basalt pack, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendada segun la model card: RTX 4090 (las instrucciones de compilacion usan CMAKE_CUDA_ARCHITECTURES=89, correspondiente a Ada Lovelace).
- Requiere Linux con toolchain CUDA 13 compatible, Git, C++20, CMake y Ninja.
- Despliegue: worker bin/basalt del repositorio Basalt-Ada (commit b9ea827aa27ef32e034833e67e9360d228631195) con cuatro parches aplicados en orden: basalt-1214-loop.patch, iq-tier.patch, control-t1.patch y fit-t1.patch.
- Un solo dispositivo objetivo, con opcionalmente una segunda GPU en modo peer. La division por capas no esta soportada.
- En contenedores, montar el adaptador en solo lectura y usar su ruta dentro del contenedor.
- Latencia y throughput: no disponibles. El autor no reporta medicion de velocidad de inferencia.
- Un worker previamente compilado para fitted T1 o Loop no puede cargar estos pesos; el parche incremental fit-t1.patch es especifico de este estudiante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-T1-Distill-Basalt | 27.467.776 activos en LoRA | no disponible | NLL medio por tarea 0,201526800 en 98 tareas de desarrollo | MIT | Hugging Face, requiere paquete base separado |
| DeepSeek-V4.1-Flash-1214-T1-Basalt (fitted T1 step 32) | no disponible | no disponible | NLL medio por tarea 0,208647147 en las mismas 98 tareas | no disponible | Hugging Face (mixture88) |
| DeepSeek-V4.1-Flash-1214-Loop v2 step 128 | no disponible | no disponible | no disponible | no disponible | Hugging Face (mixture88) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los artefactos de la misma familia publicados por el mismo autor y al modelo base, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo autonomo: requiere el paquete base Flash 1214 Basalt pack descargado por separado y una version concreta del worker Basalt-Ada.
- El autor advierte que las observaciones de desarrollo no establecen ganancias en tareas independientes, codigo generado, tool calls, contextos largos, vision ni paquetes cuantizados concretos.
- No se reporta resultado de test independiente ni medicion de velocidad de inferencia.
- El conjunto de desarrollo informo tanto el ajuste previo como la revision de checkpoints y la seleccion del paso 64, por lo que existe riesgo de sobreajuste a esas 98 tareas.
- La supervision y los registros por tarea son privados: el release permite inferencia e inspeccion de resultados agregados, pero no reproducir el entrenamiento.
- Solo se declaran los idiomas en y ru; no hay informacion sobre sesgos, alucinacion o comportamiento en otros idiomas.
- La division por capas entre dispositivos no esta soportada, lo que limita el despliegue en configuraciones multi-GPU heterogeneas.
- Los ocho tensores de entrada tienen puertas a cero y no se usan en inferencia; el export conserva un esquema de tres slots solo por compatibilidad.
- La licencia MIT permite uso comercial, pero el modelo base y el paquete Basalt pack tienen condiciones propias que no se detallan en la informacion proporcionada.
- La model card se interrumpe en la frase "This independent community experiment", por lo que puede faltar informacion adicional del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-T1-Distill-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Punto de partida fitted T1 step 32: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-T1-Basalt
- Profesor corrected Loop v2 step 128: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Loop/tree/5e234edc344766c26495f7d7dce4173c83219d79
- Paquete base Flash 1214 Basalt pack: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt
- Repositorio Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Commit del worker: b9ea827aa27ef32e034833e67e9360d228631195

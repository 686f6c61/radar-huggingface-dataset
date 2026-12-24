# hoangp111/dlm

## Resumen
`hoangp111/dlm` es un repositorio de pesos en formato safetensors publicado por el usuario hoangp111 en Hugging Face el 18 de octubre de 2026 y actualizado el 17 de diciembre de 2026. La model card disponible no describe el modelo, sino una tabla de ejecuciones de entrenamiento con enlaces a registros de Weights & Biases (proyecto `marksmans/dlm`), lo que indica que se trata de un conjunto de checkpoints de un estudio experimental más que de un modelo final documentado.

La tabla muestra dos escalas de parámetros (155.437.824 y 1.271.060.224 parámetros) y varios presupuestos de cómputo expresados en FLOPs, denominados "arm" en los nombres de ejecución, con el prefijo `113M` o `1233M` y sufijos `6f`, `10f`, `30f`, `60f` y `100f` (donde `f` = 1e18 FLOPs, es decir, de 6e18 a 1e20 FLOPs). Para cada uno se registran una fase de preentrenamiento y checkpoints de postentrenamiento en los pasos 200, 400, 600, 800, 1000, 1200 y 1250.

El repositorio ocupa 575,8 GB y no tiene descargas ni "likes" en el momento de la consulta. No hay información pública sobre arquitectura, tokenizador, datos de entrenamiento ni licencia, por lo que su utilidad práctica queda limitada a la reproducibilidad de un estudio de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 155.437.824 y 1.271.060.224 (dos escalas presentes en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible no especifica la arquitectura (transformer, MoE, SSM o híbrida), el tamaño de las capas, el vocabulario ni la longitud de contexto. Los nombres de las ejecuciones (`arm/<escala>-<presupuesto>/pre-train` y `post-train/step-<n>`) documentan únicamente el protocolo de entrenamiento: para cada combinación de escala (`113M`, `1233M`) y presupuesto de cómputo (`6f`, `10f`, `30f`, `60f`, `100f`) existe una fase de preentrenamiento con pasos totales proporcionales al presupuesto (por ejemplo, 6.248 pasos para `113M-6f`, 10.413 para `113M-10f`, 31.241 para `113M-30f`, 62.482 para `113M-60f` y 104.137 para `113M-100f`) y una fase posterior de ajuste que se evalúa en checkpoints intermedios hasta el paso 1250.

En los enlaces de Weights & Biases aparece el usuario `marksmans` como destino de los registros, distinto del usuario `hoangp111` que publica el repositorio; la model card no aclara la relación entre ambos ni describe el dataset, el número de tokens vistos ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades
- No hay capabilities documentadas en la información disponible.
- No se especifica si el modelo realiza generación de texto, razonamiento, generación de código, matemáticas o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni idiomas de entrenamiento.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Estudio de leyes de escalado: el repositorio reúne checkpoints para dos escalas de parámetros y cinco presupuestos de cómputo (6e18 a 1e20 FLOPs), lo que permite reproducir curvas de pérdida frente a cómputo y comprobar si la asignación de presupuesto del preentrenamiento al postentrenamiento (hasta el paso 1250) mejora el rendimiento a un coste fijo.
- Análisis de dinámica de postentrenamiento: los checkpoints intermedios en los pasos 200, 400, 600, 800, 1000, 1200 y 1250 permiten medir la evolución de la pérdida o de métricas de evaluación durante el ajuste, y detectar saturación o sobreajuste.
- Reproducción de experimentos de Weights & Biases: cada ejecución enlaza a un run concreto (`marksmans/dlm`), lo que facilita reconstruir configuraciones de entrenamiento y comparar hiperparámetros entre ejecuciones equivalentes en distintos presupuestos de cómputo.
- Evaluación de la relación parámetros-computo: al disponer de dos escalas (`113M` y `1233M`) con el mismo conjunto de presupuestos, se puede estudiar si los modelos más pequeños alcanzan a los grandes cuando se igualan los FLOPs de entrenamiento.
- Auditoría de formatos y distribución de pesos: el repositorio en safetensors permite inspeccionar la estructura de los tensores (nombres, formas, dtype) para identificar la arquitectura real, dado que la model card no la describe.
- Referencia metodológica para nuevos entrenamientos: la nomenclatura jerárquica (arm / escala / presupuesto / fase / paso) sirve como plantilla de organización de artefactos para proyectos propios de preentrenamiento y postentrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: para la escala de 155.437.824 parámetros (activación del modelo en fp32: unos 0,62 GB; en bf16/fp16: unos 0,31 GB) y para la escala de 1.271.060.224 parámetros (fp32: unos 5,08 GB; bf16/fp16: unos 2,54 GB), sin contar caché de atención, activaciones ni el coste adicional de longitud de contexto, que no está documentada.
- GPU recomendadas: no es posible recomendar GPUs concretas para entrenamiento sin conocer el presupuesto computacional por ejecución; para inferencia, ambos tamaños de pesos son compatibles con tarjetas de consumo, dado que la escala pequeña cabe con holgura y la grande requiere del orden de 3 GB en bf16.
- Caben ambos tamaños en GPU de consumo si se usan cuantizaciones o bf16; no se confirma qué modelos específicos por falta de datos de contexto y activaciones.
- Opciones de despliegue: al no existir documentación de arquitectura, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI; el único formato verificado es safetensors, por lo que la carga requeriría una librería que entienda el formato de pesos (por ejemplo, Transformers) y la definición del modelo.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: el repositorio completo ocupa 575,8 GB, por lo que descargarlo para extraer un único checkpoint requiere capacidad de almacenamiento elevada o descarga selectiva de ficheros.

## Comparativa con modelos similares
No es posible establecer una comparativa fiable porque no hay datos de arquitectura, contexto, benchmarks ni licencia que permitan emparejar `dlm` con modelos de la misma categoría. Los únicos datos cuantitativos son el número de parámetros (155.437.824 y 1.271.060.224), el presupuesto de cómputo de entrenamiento y el tamaño del repositorio; el resto de campos figura como no disponible.

## Limitaciones y advertencias
- La model card no contiene descripción del modelo, tarea, tokenizador ni, en general, ninguna imagen no plegada; cualquier uso en producción queda bloqueado hasta obtener esa información.
- Licencia ausente: no se conoce si se permite uso comercial, modificación o redistribución.
- Sesgos: no hay información sobre composición del dataset, por lo que no se pueden evaluar sesgos.
- Riesgo de alucinación: no evaluable sin descripción de la tarea de entrenamiento ni de evaluación.
- Limitaciones de contexto e idioma: no documentadas.
- Trazabilidad de los registros: los enlaces de Weights & Biases apuntan al proyecto `marksmans/dlm`, mientras que el repositorio pertenece a `hoangp111`; conviene verificar la autoría antes de citar los resultados.
- Tamaño del repositorio (575,8 GB) y ausencia de variantes cuantizadas: la puesta en marcha exige descarga considerable y no hay rutas estándar de despliegue confirmadas.
- Los pesos parecen corresponder a un estudio de escalado en curso (fases de postentrenamiento hasta el paso 1250 en la última actualización); no hay indicios de un modelo final congelado ni de versiones etiquetadas como estables.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/hoangp111/dlm
- Ejecución de preentrenamiento y postentrenamiento más reciente listada en la model card (arm/1233M-10f): https://wandb.ai/marksmans/dlm/runs/5cec5c48
- Ejecución de preentrenamiento de arm/1233M-100f: https://wandb.ai/marksmans/dlm/runs/4e99db0b
- Proyecto de Weights & Biases: https://wandb.ai/marksmans/dlm

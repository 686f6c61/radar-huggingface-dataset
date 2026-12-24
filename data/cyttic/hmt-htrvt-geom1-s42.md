# cyttic/hmt-htrvt-geom1-s42

## Resumen

`cyttic/hmt-htrvt-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado con CTC y pesos en formato safetensors, publicado por el usuario cyttic. Pertenece a un estudio de aumento de datos (*htr-metrics-transfer*, ola 1) en el que se compara la variante de arquitectura `htrvt` con una política de *augmentation* concreta (`geom1`) y una semilla fija (42). El objetivo del modelo no es la generación de texto general, sino la transcripción automática de líneas manuscritas en hebreo (`he`) a texto plano.

El modelo cuenta con 13.821.574 parámetros según los metadatos del Hub y un tamaño de repositorio de aproximadamente 0,1 GB. Ha sido entrenado sobre el conjunto `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo, y evaluado sobre el test de la opción B con decodificación voraz (*greedy*) y sin modelo de lenguaje, obteniendo un CER de 0,0593 y un WER de 0,2669.

Su relevancia es acotada pero concreta: sirve como punto de referencia reproducible para investigaciones sobre transferencia de métricas en HTR con datos de escritores no vistos, y como pieza base para pipelines de digitalización de manuscritos hebreos. Su licencia no comercial limita su uso en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de HTR con cabecera CTC; detalles de backbone no publicados) |
| Parametros totales | 13.821.574 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de transcripción de línea, no autorregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card es muy escueta y no detalla el backbone: únicamente identifica la arquitectura como `htrvt` y el paradigma de entrenamiento como CTC (*Connectionist Temporal Classification*), lo que implica un modelo de secuencia a secuencia sin alineamiento explícito por carácter y una decodificación posterior sobre la matriz de probabilidades por paso temporal. El número de parámetros (13,8 millones) es coherente con una red de codificador visual compacta, pero no hay en la información disponible desglose de capas, resolución de entrada, vocabulario de salida ni dimensión del estado oculto.

El entrenamiento se realizó sobre el *split* de train de `cyttic/hhd-optionb-split`, retirando de ese conjunto los escritores presentes en el *dev* para evitar fuga de información entre particiones. La configuración corresponde a la variante `geom1` de aumento geométrico de datos y a la semilla 42, dentro de un estudio para medir la transferencia de métricas con HTR. No se indica número de épocas, tamaño del corpus, composición del dataset ni si hubo ajuste posterior con modelo de lenguaje; de hecho, la evaluación se hizo explícitamente sin LM.

## Capacidades

- Transcripción de líneas de texto manuscrito en hebreo a secuencia de caracteres mediante decodificación CTC.
- Decodificación voraz (*greedy*) evaluada sin modelo de lenguaje, pensada para aislar el rendimiento acústico/visual del modelo.
- Entrenamiento con aumento geométrico de datos (`geom1`), orientado a variabilidad de escritores y deformaciones de trazo.
- No es un modelo generativo: no dispone de ventana de contexto conversacional ni de instrucciones.
- No hay evidencia en la información disponible de soporte de *tool calling*, agentes, visión general, audio ni modo de razonamiento (*thinking*).
- Capacidad multilingüe: no, únicamente hebreo según el campo `language`.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo recibe la imagen de una línea y devuelve la transcripción, con un CER de 0,0593 en el test publicado, adecuado para procesos de restauración documental con revisión humana posterior.
- Investigación en transferencia de métricas HTR: al estar publicado el número de parámetros, la semilla (42), la variante (`geom1`) y las métricas exactas, sirve como punto de réplica para estudios comparativos de aumento de datos.
- Evaluación de generalización a escritores no vistos: el particionado excluye escritores del `dev`, lo que permite usar este checkpoint como línea base en experimentos de *writer-independent recognition*.
- Etiquetado previo de corpus para entrenar modelos mayores: su reducido tamaño (13,8 M de parámetros, repo de 0,1 GB) permite desplegarlo en CPU/GPU modestas y filtrar transcripciones de baja confianza con umbrales de confianza CTC.
- Demos académicas y cuadernos de investigación: el formato safetensors y el tamaño reducido facilitan su carga en entornos de evaluación con recursos limitados.
- Línea base en competiciones o benchmark internos de HTR hebreo: permite comparar el efecto de un LM externo frente a la decodificación voraz sin LM reportada (CER 0,0593, WER 0,2669).

## Benchmarks y rendimiento

| Conjunto | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0.0593 | 0.2669 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas dos metricas sobre el test indicado. No hay comparativa publicada en la model card frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,82 M de parámetros en precisión de 16 bits, los pesos ocupan en torno a 27 MB, y el pico de memoria lo marcaría el tamaño del lote y las imágenes de entrada.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna es suficiente y el modelo probablemente funciona en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con unos pocos GB de VRAM, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo CTC con safetensors, no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama sin adaptación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom1-s42 | 13,82 M | No aplica (CTC) | CER 0,0593; WER 0,2669 en HHD Option-B test | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| Otros modelos HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (HTR en hebreo) para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas; no sirve para producto sin acuerdo previo.
- Modelo entrenado y evaluado en un único idioma (hebreo); no hay evidencia de rendimiento en otras lenguas.
- El WER de 0,2669 indica una tasa apreciable de errores a nivel de palabra, aunque el CER de 0,0593 es bajo; conviene revisión humana en salidas que se publiquen.
- La evaluación se hizo sin modelo de lenguaje; no se ha medido el rendimiento con un LM externo ni con decodificación por haz.
- El modelo no publica detalles de arquitectura, datos de entrenamiento ni sesgos; la reproducibilidad depende de los repositorios asociados (`cyttic/hhd-optionb-split` y `results.json`).
- Riesgo de alucinación: al ser un modelo CTC no generativo, el riesgo se manifiesta como sustituciones, inserciones o borrados de caracteres, no como invención de contenido libre.
- No es un modelo de propósito general: no admite instrucciones, conversación ni contexto largo.
- Sin documentación sobre cuantización ni formatos alternativos de despliegue, su integración en stacks estándar exige trabajo de adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom1-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card, sin URL directa en la información disponible)
- `results.json` (mencionado en la model card, sin URL directa en la información disponible)

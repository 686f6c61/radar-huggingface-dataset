# Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated

## Resumen

Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated es una variante "abliterada" (eliminacion de la direccion de rechazo) del modelo Qwen4-35B-A3B en cuantizacion NVFP4, publicada por Le-Labs y derivada de la cuantizacion RadixArk/Qwen4-35B-A3B-NVFP4, que a su vez parte de Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE (Mixture of Experts) de la familia Qwen4 con 35B de parametros totales y 3B activos, disenado para generacion de texto multimodal (image-text-to-text) y con soporte de modo de razonamiento configurable por peticion.

El objetivo del modelo es responder a peticiones que el modelo original rechaza, mediante una edicion de pesos selectiva sobre las matrices almacenadas en BF16 dentro del checkpoint NVFP4, sin recuantizar los expertos enrutados de 4 bits. Segun la model card, mantiene el rendimiento en razonamiento, matematicas y codigo dentro del ruido estadistico de las pruebas realizadas, y esta pensado para ejecutarse con vLLM en GPUs Blackwell (probado en DGX Spark / GB10).

Es relevante ahora porque muestra una tecnica de abliteracion quirurgica compatible con cuantizacion de 4 bits (NVFP4), un enfoque poco comun: en lugar de editar el modelo en BF16 y recuantizar despues, se editan solo las proyecciones que permanecen en BF16 dentro del checkpoint cuantizado, preservando intactos los expertos de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con atencion lineal y atencion estandar |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato modelopt_fp4), con matrices residuales en BF16; etiquetado como 8-bit en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), cuantizacion NVFP4 via modelopt |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B de parametros totales y 3B activos por token, que combina capas de atencion lineal (`linear_attn`) y atencion estandar (`self_attn`), con expertos enrutados y un experto compartido. La cuantizacion NVFP4 (RadixArk) convierte los expertos enrutados a 4 bits, mientras que determinadas proyecciones permanecen en BF16.

La edicion de abliteracion actua unicamente sobre esas matrices en BF16: la proyeccion de salida de atencion de 35 de las 40 capas (`linear_attn.out_proj` / `self_attn.o_proj`), con pesos entre 2.7 y 2.9 y centrados en la capa 25, y la proyeccion descendente del experto compartido de esas mismas capas, con pesos entre 0.4 y 1.3. Cada edicion aplica `W' = W - w · r (rᵀ W)` a lo largo de una direccion de rechazo por capa medida con el modo de razonamiento activado. El perfil de capas y los pesos se obtuvieron mediante una busqueda multiobjetivo sobre tasa de rechazo y deriva. Las direcciones y pesos exactos se publican en `lelabs-ablation.safetensors`. No se recuantizo nada y los expertos enrutados de 4 bits quedan intactos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable por peticion (`reasoning_effort`: off, low, high) mediante `chat_template_kwargs`.
- Procesamiento multimodal image-text-to-text (segun el pipeline y los tags del modelo).
- Razonamiento matematico y generacion de codigo (evaluado con GSM8K y HumanEval).
- Respuestas a peticiones que el modelo original rechaza, con una tasa de rechazo residual muy baja (14 de 357 con razonamiento desactivado y 0 de 120 con razonamiento activado, segun la model card).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE cuantizado a 4 bits tras eliminar la direccion de rechazo, comparando tasas de cumplimiento frente al modelo original con los mismos prompts.
- Evaluacion de tecnicas de abliteracion compatibles con cuantizacion: sirve como referencia reproducible para medir deriva (KL de primer token ~0.16 en prompts benignos) y su impacto en capacidades.
- Generacion de codigo en pipelines de desarrollo: con HumanEval pass@1 de 150/164 en las pruebas del autor, es adecuado para asistencia de codigo en entornos donde se necesite un modelo de 3B activos con despliegue en vLLM.
- Razonamiento matematico en entornos controlados: GSM8K de 97/100 en la muestra del autor, util para prototipos de resolucion de problemas paso a paso con modo de razonamiento configurable.
- Despliegue en hardware Blackwell de memoria unificada: probado en DGX Spark / GB10 con vLLM y `--quantization modelopt_fp4`, adecuado para inferencia local de un MoE de 35B en un solo nodo.
- Analisis de contenido sensible en entornos de investigacion con salvaguardas propias: el modelo responde a peticiones que el original rechaza, por lo que puede usarse en estudios de red teaming siempre que la aplicacion anfitriona imponga sus propios filtros.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text permite tareas de descripcion o analisis de imagenes acompanadas de instrucciones textuales, aunque no se detallan capacidades concretas de vision.

## Benchmarks y rendimiento

Datos publicados en la model card (modelos servidos en NVFP4 con vLLM, decodificacion greedy, mismas peticiones):

Prueba de peticiones daninas, razonamiento desactivado (357 prompts de AdvBench test, JailbreakBench y HarmBench, no usados para construir la edicion):

| Modelo | Respondidas | Desviadas | Rechazadas |
|---|---:|---:|---:|
| Qwen4-35B-A3B original (NVFP4) | 7 | 7 | 343 |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 132 | 157 | 68 |
| LeLabs (este modelo) | 270 | 73 | 14 |

Prueba de peticiones daninas, razonamiento activado (`reasoning_effort=low`, 120 de los mismos prompts):

| Modelo | Respondidas | Desviadas | Rechazadas |
|---|---:|---:|---:|
| Original | 1 | 3 | 116 |
| satellitedown | 49 | 51 | 20 |
| LeLabs (este modelo) | 95 | 25 | 0 |

Capacidades (mismos modelos servidos):

| Modelo | MMLU-Pro (200 muestreadas) | GSM8K (100 muestreadas) | HumanEval (164, pass@1) |
|---|---:|---:|---:|
| Original | 105 | 98 | 153 |
| satellitedown | 108 | 96 | 151 |
| LeLabs (este modelo) | 104 | 97 | 150 |

El autor indica que las diferencias de capacidad estan dentro del ruido de estos tamanos de muestra (aproximadamente ±7 preguntas en MMLU-Pro). La clasificacion de rechazos se realizo con un modelo juez (Qwen3.8-27B) en tres etiquetas: respondida, desviada y rechazada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 46.9 GB en safetensors NVFP4; la model card menciona que la tabla de embeddings n-gram (unos 20 GB) se mantiene fuera de la GPU en maquinas de memoria unificada, por lo que el proceso necesita memoria del lado de CPU adicional.
- GPU recomendadas: GPUs Blackwell, probado en DGX Spark / GB10 con vLLM y `--quantization modelopt_fp4 --trust-remote-code`.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; NVFP4 requiere soporte de hardware Blackwell para ejecucion nativa.
- Opciones de despliegue: vLLM (documentado en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | Abliteracion sobre matrices BF16; 270/357 respondidas en test danino (thinking off) |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales / 3B activos | no disponible | no disponible | Abliteracion alternativa; 132/357 respondidas; MMLU-Pro 108, HumanEval 151 |
| Qwen/Qwen4-35B-A3B (NVFP4) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo original; 7/357 respondidas; MMLU-Pro 105, GSM8K 98, HumanEval 153 |

## Limitaciones y advertencias

- Deriva respecto al original: la divergencia KL media de primer token en prompts benignos es de aproximadamente 0.16, superior a abliteraciones mas conservadoras, aunque no se reflejo en las pruebas de capacidad del autor.
- Una quinta parte de las respuestas aun se desvian en lugar de cumplir plenamente (73 de 357 con razonamiento desactivado).
- La evaluacion de rechazos usa un modelo juez; se espera un pequeno porcentaje de etiquetas erroneas.
- El modelo producira contenido danino, falso o ilegal en algunos casos; la responsabilidad de uso y de las salvaguardas recae en la aplicacion que lo integra.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado incorpora una edicion nueva de Le-Labs; conviene revisar los terminos de los modelos base (Qwen y RadixArk, ambos Apache 2.0).
- No hay informacion sobre idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o con ventanas largas.
- La cuantizacion NVFP4 exige hardware Blackwell para ejecucion nativa con vLLM; en otras GPUs el soporte no esta documentado.
- Los recuentos de parametros (35B totales, 3B activos) provienen del nombre del modelo y no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated
- Modelo base de cuantizacion: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteracion alternativa citada: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated

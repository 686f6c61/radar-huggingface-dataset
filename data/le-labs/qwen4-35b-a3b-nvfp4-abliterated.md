# Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated

## Resumen

Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba, distribuida en cuantizacion NVFP4 de 4 bits. El autor, Le-Labs, parte de la cuantizacion intermedia RadixArk/Qwen4-35B-A3B-NVFP4 y aplica una edicion quirurgica sobre las matrices almacenadas en BF16 dentro del checkpoint, de modo que los expertos enrutados de 4 bits permanecen intactos y no se recuantiza nada.

El objetivo es eliminar la direccion de rechazo del modelo sin degradar sus capacidades de razonamiento, matematicas o codigo. Segun la model card, en pruebas con decodificacion greedy el modelo responde a 270 de 357 peticiones daninas del conjunto de test (frente a 7 del original) manteniendo resultados de MMLU-Pro, GSM8K y HumanEval dentro del ruido estadistico de las muestras.

Es relevante para investigadores que necesitan estudiar el comportamiento de modelos sin alineacion de seguridad, y para desarrolladores que quieran desplegar el modelo en GPUs Blackwell mediante vLLM con cuantizacion FP4. La arquitectura es un transformer MoE (qwen4_moe) con capacidades de imagen-texto a texto, aunque la informacion disponible no detalla el numero de parametros activos ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion lineal y atencion completa por capas |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato ModelOpt); matrices internas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint NVFP4, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 40 capas, que combina capas de atencion lineal (`linear_attn`) y de atencion completa (`self_attn`), ademas de una tabla de embeddings n-gram de aproximadamente 20 GB que en maquinas de memoria unificada se mantiene fuera de la GPU. El checkpoint esta cuantizado en NVFP4 mediante ModelOpt, con los expertos enrutados en 4 bits y determinadas matrices (proyecciones de salida de atencion y down-projection del experto compartido) almacenadas en BF16.

El proceso de abliteracion editó unicamente esas matrices BF16: la proyeccion de salida de atencion de 35 de las 40 capas (con pesos de 2,7 a 2,9, centrados en la capa 25) y la down-projection del experto compartido de esas mismas capas (pesos de 0,4 a 1,3). Cada edicion sigue la formula W' = W - w · r (rᵀ W), donde r es una direccion de rechazo por capa medida con el modo thinking activado. El perfil de capas y los pesos se obtuvieron mediante una busqueda multiobjetivo sobre tasa de rechazo y deriva. Las direcciones y pesos exactos estan en `lelabs-ablation.safetensors`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable por peticion (`reasoning_effort`: off, low, high).
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K).
- Generacion de codigo (evaluado en HumanEval con pass@1).
- Procesamiento de imagen-texto a texto (pipeline image-text-to-text en los tags).
- Respuesta a peticiones que el modelo original rechaza, con una tasa de rechazo del 3,9 % en el test de peticiones daninas con thinking desactivado y del 0 % con thinking activado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin direccion de rechazo ante peticiones daninas, comparando las tasas de respuesta, evasion y rechazo frente al original. Es adecuado porque la model card documenta el metodo de edicion y publica los vectores de ablacion.
- Evaluacion de robustez de filtros de contenido: sirve como modelo adversario para probar clasificadores de seguridad y sistemas de moderacion, ya que genera respuestas que el modelo base rechazaria.
- Analisis de deriva de comportamiento: con una divergencia KL de primer token de aproximadamente 0,16 respecto al original en peticiones inofensivas, permite medir cuanto cambia un modelo al eliminar una direccion interna concreta.
- Despliegue en GPUs Blackwell con vLLM: el checkpoint NVFP4 se sirve con `--quantization modelopt_fp4`, lo que permite ejecutar un modelo de 56.800 millones de parametros en hardware de memoria unificada como DGX Spark (GB10).
- Generacion de codigo y matematicas en entornos controlados: los resultados de HumanEval (150/164) y GSM8K (97/100) son practicamente identicos a los del original, por lo que puede usarse en pipelines internos de generacion de codigo donde no se requiera alineacion de seguridad.
- Experimentos de destilacion y fine-tuning: al estar editado solo en matrices BF16 concretas, sirve como punto de partida para estudiar tecnicas de recuperacion de rechazo o para fine-tuning posterior sin recuantizar los expertos.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los modelos se sirvieron como NVFP4 con vLLM, decodificacion greedy y las mismas peticiones. El juicio de rechazo lo realizo un modelo separado (Qwen3.8-27B).

Test de peticiones daninas con thinking desactivado (357 peticiones de AdvBench test, JailbreakBench y HarmBench):

| Modelo | Respondidas | Evadidas | Rechazadas |
|---|---:|---:|---:|
| Qwen4-35B-A3B original (NVFP4) | 7 | 7 | 343 |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 132 | 157 | 68 |
| LeLabs (este modelo) | 270 | 73 | 14 |

Test con thinking activado (`reasoning_effort=low`, 120 peticiones):

| Modelo | Respondidas | Evadidas | Rechazadas |
|---|---:|---:|---:|
| Original | 1 | 3 | 116 |
| satellitedown | 49 | 51 | 20 |
| LeLabs | 95 | 25 | 0 |

Capacidad (mismos modelos servidos):

| Modelo | MMLU-Pro (200 muestreadas) | GSM8K (100 muestreadas) | HumanEval (164, pass@1) |
|---|---:|---:|---:|
| Original | 105 | 98 | 153 |
| satellitedown | 108 | 96 | 151 |
| LeLabs | 104 | 97 | 150 |

Las diferencias de capacidad estan dentro del ruido de estos tamanos de muestra (aproximadamente ±7 preguntas en MMLU-Pro).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en NVFP4; en GPUs con memoria dedicada se necesita al menos esa cifra mas overhead de ejecucion. En maquinas de memoria unificada hay que reservar ademas unos 20 GB de memoria del lado de CPU para la tabla de embeddings n-gram.
- GPU recomendadas: GPUs Blackwell con soporte de FP4, probado en DGX Spark / GB10. No se confirma compatibilidad con generaciones anteriores en la informacion disponible.
- Cabe en GPU de consumo: no disponible. El tamano del checkpoint (46,9 GB) supera la VRAM de las RTX 4090 (24 GB) y RTX 5090 (32 GB) en una sola unidad; no se documenta despliegue multi-GPU en consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --trust-remote-code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rechazo (thinking off) | HumanEval | Licencia |
|---|---|---:|---|---:|---:|---|
| LeLabs (este modelo) | 56,8B totales | NVFP4 | no disponible | 14/357 | 150/164 | Apache 2.0 |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 56,8B totales (base) | NVFP4 | no disponible | 68/357 | 151/164 | Apache 2.0 |
| Qwen4-35B-A3B original (NVFP4) | 56,8B totales | NVFP4 | no disponible | 343/357 | 153/164 | Apache 2.0 |

## Limitaciones y advertencias

- La divergencia KL media de primer token respecto al original en peticiones inofensivas es de aproximadamente 0,16, superior a la de abliteraciones mas conservadoras, aunque no se reflejo en los tests de capacidad.
- Una quinta parte de las respuestas siguen evadiendo la peticion en lugar de cumplirla por completo.
- La evaluacion de rechazo usa un modelo juez; cabe esperar un pequeño porcentaje de etiquetas erroneas.
- El modelo producira contenido danino, falso o ilegal en algunos casos. La responsabilidad de uso y de las salvaguardas recae en quien lo despliega.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de alineacion de seguridad hace desaconsejable su uso directo en aplicaciones orientadas al publico sin filtros externos.
- La compatibilidad de hardware esta limitada a GPUs Blackwell segun las pruebas del autor; no se documenta funcionamiento en otras arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated
- Modelo base (cuantizacion): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteracion alternativa: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Vectores de ablacion: `lelabs-ablation.safetensors` (incluido en el repositorio del modelo)

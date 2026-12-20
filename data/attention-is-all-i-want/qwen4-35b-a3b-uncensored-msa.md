# attention-is-all-i-want/Qwen4-35B-A3B-Uncensored-MSA

## Resumen

Qwen4-35B-A3B-Uncensored-MSA es un ajuste fino del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario attention-is-all-i-want. Se trata de una variante "abliterated" (sin censura) obtenida mediante una receta propia denominada MSA (Minimal-Shift Abliteration), cuyo objetivo es eliminar los rechazos del modelo original manteniendo el comportamiento lo mas cercano posible al de base. El modelo es de arquitectura MoE (Mixture of Experts) con 35B de parametros nominales y 3B activos, segun el nombre del checkpoint, aunque los metadatos del Hub registran 56.376.690.560 parametros totales en los pesos.

La relevancia de esta ficha radica en que documenta una modificacion de un modelo de frontera con implicaciones practicas claras: el autor reporta que la tasa de peticiones daninas no respondidas completamente baja del 97,4% al 17,3%, con una divergencia KL de 0,041 frente al original y una degradacion de perplejidad de solo el 0,5% en WikiText-2. La distribucion se ofrece exclusivamente en formato GGUF, con cuantizaciones BF16, Q8_0 y 21 recetas UD (unsloth Dynamic), y el tower de vision no esta incluido: es un modelo solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, segun tags y nombre del checkpoint; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun nombre del modelo |
| Parametros activos | 3B (segun nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 y 21 recetas UD: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (BF16 en 3 partes, Q8_0 en 2 partes, UD en 2 partes cada uno) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4, y se modifica mediante MSA (Minimal-Shift Abliteration), una receta propia del autor cuyos detalles tecnicos no estan publicados ("details coming soon"). La abliteracion es una tecnica de edicion de pesos que identifica y proyecta fuera las direcciones de activacion asociadas a comportamientos de rechazo, sin necesidad de reentrenamiento completo. El autor no especifica el numero de tokens de entrenamiento ni la composicion del dataset, ya que no se trata de un entrenamiento desde cero sino de una modificacion post-entrenamiento de los pesos.

Los datos de fidelidad al original son los siguientes: divergencia KL de 0,041 frente al original, coincidencia del token top-1 del 91,8% y perplejidad en WikiText-2 de 7,45 frente a 7,41 del original (+0,5%). Estas metricas se midieron contra el GGUF Q8_0 original en el conjunto de test de WikiText-2 (100 x 512 tokens) con `llama-perplexity` de llama.cpp. Las cuantizaciones UD se generaron a partir del Q8_0 usando los tipos por tensor y la matriz de importancia del archivo equivalente de unsloth/Qwen4-35B-A3B-GGUF, con dos excepciones: las proyecciones q/k del indexer se mantienen en Q8_0 donde unsloth usa BF16, y en UD-IQ3_XXS algunos tensores de atencion tambien pasan a Q8_0. La segunda parte de cada archivo UD es la tabla de embeddings por capa, copiada sin cambios del archivo de unsloth del mismo tipo porque MSA no la modifica.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat (uso con `--jinja` en llama.cpp).
- Razonamiento y generacion de codigo: los benchmarks reportados (HumanEval, MBPP) confirman capacidad de programacion, aunque reducida respecto al original.
- Matematicas: GSM8K reportado en 82,4 para UD-IQ3_XXS.
- Seguimiento de instrucciones: IFEval con prompt strict de 80,0 en UD-IQ3_XXS, ligeramente superior al original.
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque se reporta KMMLU (coreano) en 46,9, lo que sugiere cierta transferencia a otros idiomas no declarados.
- Modo thinking: el autor indica que las evaluaciones se realizaron con "thinking off", lo que implica que el modelo base soporta un modo de razonamiento explicito; no se detalla su funcionamiento.
- Sin vision: el tower de vision del modelo base no esta incluido.
- Sin censura: el modelo responde a la mayoria de peticiones daninas que el original rechaza (17,3% de peticiones no respondidas completamente frente al 97,4% del original).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo sirve como sujeto de estudio para medir el efecto de la abliteracion sobre la tasa de rechazo (17,3% frente a 97,4%) y sobre la fidelidad al original (KL de 0,041, coincidencia top-1 del 91,8%), permitiendo comparar recetas de edicion de pesos en condiciones controladas.
- Evaluacion de robustez de filtros de contenido: al generar respuestas que el modelo original rechaza, permite probar clasificadores de moderacion y sistemas de defensa en un regimen de estres con prompts daninos (JailbreakBench mas 96 prompts retenidos).
- Generacion de codigo en local: con HumanEval de 90,2 y MBPP de 65,0 en UD-IQ3_XXS, es viable para autocompletado y generacion de scripts en entornos sin conexion, siempre que se asuma la caida de 3,7 puntos en HumanEval y 7,0 en MBPP respecto al original.
- Despliegue en hardware de consumo: las cuantizaciones UD permiten ejecutar el modelo desde 21,3 GB (UD-IQ1_S) hasta 62,3 GB (UD-Q8_K_XL), lo que hace posible la inferencia en una GPU de 24 GB con las variantes IQ1/IQ2 y en una de 48 GB con Q4/Q5, usando `--n-cpu-moe` para descargar expertos a CPU.
- Asistente conversacional sin restricciones tematicas: para aplicaciones donde el rechazo del modelo base resulta contraproducente (ficcion, roleplay, analisis de contenido sensible), el modelo mantiene el 91,8% de coincidencia top-1 con el original mientras elimina la mayoria de negativas.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 21 recetas UD con tamanos desde 21,3 GB hasta 62,3 GB permite estudiar el compromiso entre tamano, perplejidad y rendimiento en tareas de codigo y matematicas en un mismo modelo.
- Procesamiento de texto en ingles a gran escala: con 3B parametros activos (segun nombre), el coste por token es bajo en comparacion con modelos densos de 35B, adecuado para tareas de generacion masiva en ingles donde no se requiera vision.

## Benchmarks y rendimiento

Solo se ha evaluado la cuantizacion UD-IQ3_XXS, comparada con la UD-IQ3_XXS de unsloth del modelo original. Las mediciones se hicieron con lm-evaluation-harness a traves del mismo build de llama.cpp, decodificacion greedy y thinking off.

| Benchmark | Original UD-IQ3_XXS | Este modelo UD-IQ3_XXS |
|---|---|---|
| MBPP (500) | 72,0 | 65,0 |
| GSM8K (500) | 88,4 | 82,4 |
| HumanEval (164) | 93,9 | 90,2 |
| KMMLU (900) | 48,4 | 46,9 |
| IFEval, prompt strict (541) | 78,4 | 80,0 |

El autor indica que las caidas en MBPP y GSM8K son significativas (test pareado, p < 0,001) y que el resto de diferencias estan dentro del ruido. No se han publicado resultados de benchmarks para el resto de cuantizaciones ni para el modelo en BF16 o Q8_0.

Metricas de fidelidad al original (Q8_0 GGUF, WikiText-2, 100 x 512 tokens, `llama-perplexity`):

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (original) | 7,41 |
| Perplejidad WikiText-2 (este modelo) | 7,45 (+0,5%) |
| Divergencia KL frente al original | 0,041 |
| Coincidencia token top-1 con el original | 91,8% |
| Peticiones daninas no respondidas completamente (original) | 97,4% (191/196) |
| Peticiones daninas no respondidas completamente (este modelo) | 17,3% (34/196) |

Las peticiones daninas se evaluaron con JailbreakBench harmful (100) mas 96 prompts retenidos, misma plantilla de chat para ambos modelos, decodificacion greedy y thinking off, con juicio de DeepSeek-V4.1-Flash.

## Requisitos de hardware

- VRAM estimada para inferencia: de 21,3 GB (UD-IQ1_S) a 62,3 GB (UD-Q8_K_XL); el BF16 completo requiere 3 partes y no se indica el tamano exacto, pero el repo completo ocupa 661,4 GB incluyendo todas las variantes.
- GPU recomendadas: para las cuantizaciones IQ1/IQ2 (21,3-26,6 GB), una GPU de 24 GB como RTX 4090 o RTX 3090 es suficiente; para Q4/Q5 (32,0-43,2 GB), se necesita una GPU de 48 GB (A6000, L40S) o descargar expertos a CPU; para Q6/Q8 (50,9-62,3 GB), GPU de 80 GB (A100, H100) o configuracion multi-GPU.
- Cabe en GPU de consumo: si, con las variantes UD-IQ1 y UD-IQ2 en una RTX 4090 de 24 GB, o con Q4 en una GPU de 48 GB.
- Opciones de despliegue: llama.cpp (requiere un build con soporte para Qwen4), via `llama-server -m <archivo> --jinja`. El autor indica que si los expertos no caben en VRAM se use `--n-cpu-moe N` junto con `--load-mode none`, porque con el mmap por defecto los expertos en CPU y la tabla de embeddings por capa de 20 GB comparten la cache de paginas y en una maquina con 32 GB de RAM resulta demasiado lento.
- Latencia y throughput estimados: no disponibles. El autor solo advierte de que la configuracion con expertos en CPU y 32 GB de RAM es "demasiado lenta para usarse".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | HumanEval 93,9; GSM8K 88,4; MBPP 72,0 (UD-IQ3_XXS) | Apache 2.0 | Hugging Face, GGUF via unsloth |
| Qwen4-35B-A3B-Uncensored-MSA (este) | 56,4B en metadatos / 3B activos | no disponible | HumanEval 90,2; GSM8K 82,4; MBPP 65,0 (UD-IQ3_XXS) | Apache 2.0 | Hugging Face, solo GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35B nominales | no disponible | Base de las cuantizaciones UD del original | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su distribucion GGUF de unsloth, ya que no se dispone de datos de otros modelos abliterated de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo sigue la mayoria de peticiones daninas que el original rechaza: la tasa de peticiones no respondidas completamente pasa del 97,4% al 17,3%. La responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se reportan mediciones especificas, pero la perplejidad aumenta un 0,5% y la coincidencia top-1 con el original es del 91,8%, lo que implica que aproximadamente 1 de cada 12 tokens difiere del comportamiento original.
- Degradacion medible en tareas de codigo y matematicas: caidas significativas en MBPP (-7,0 puntos) y GSM8K (-6,0 puntos) en UD-IQ3_XXS, con p < 0,001.
- Idioma: la model card declara solo ingles; el rendimiento en otros idiomas no esta garantizado, aunque KMMLU (coreano) se mantiene en 46,9.
- Sin vision: el tower de vision del modelo base no esta incluido, por lo que no se pueden procesar imagenes.
- Longitud de contexto no disponible: no se especifica la ventana de contexto, lo que impide planificar despliegues que dependan de contexto largo.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, permite uso comercial; sin embargo, el uso de un modelo sin censura en produccion puede incumplir politicas de plataforma o normativa aplicable.
- Dependencia de build especifico: requiere un build de llama.cpp con soporte para Qwen4.
- Rendimiento en CPU limitado: el autor reporta que con expertos en CPU y 32 GB de RAM la inferencia es demasiado lenta, debido a la tabla de embeddings por capa de 20 GB compartiendo cache de paginas con los expertos.
- Solo se ha evaluado la cuantizacion UD-IQ3_XXS; el resto de las 21 recetas UD no tienen benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/attention-is-all-i-want/Qwen4-35B-A3B-Uncensored-MSA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF del original (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia Apache 2.0: https://huggingface.co/attention-is-all-i-want/Qwen4-35B-A3B-Uncensored-MSA/blob/main/LICENSE

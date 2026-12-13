# heyanzhuo/Legit-DiT

## Resumen

Legit-DiT es un modelo de difusion para generacion de imagenes desarrollado por el usuario heyanzhuo, especializado en la sintesis de retratos de 192 × 288 pixeles a partir de atributos de prendas, medias, calzado y pose. El modelo permite ademas guiar la pose mediante una silueta en escala de grises, lo que lo orienta a casos de uso de moda, e-commerce y previsualizacion de estilismos. Se distribuye en la libreria diffusers y el repositorio ocupa 9,2 GB, con 219 descargas y ningun "like" en el momento de la consulta.

El modelo se organiza en torno a dos familias de checkpoints: Willow y Aspen (la primera generacion) y Oleander y Vinca (la actual). Willow y Oleander actuan como profesores de 24 pasos, mientras que Aspen y Vinca son estudiantes densos obtenidos por poda basada en importancia y destilado, capaces de generar en 8 o 4 pasos. La arquitectura es un transformer de difusion (DiT) con bloques a resoluciones latentes de 18 × 12 y 9 × 6, y utiliza el VAE FLUX.2 Klein.

La relevancia actual del modelo radica en su enfoque de destilado agresivo: reduce un profesor de 126,7M o 182,1M de parametros a estudiantes de 61,1M o 76,8M con perdidas de calidad medidas en MSE latente, lo que abarata la inferencia. No se dispone de informacion sobre licencia, idiomas ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con bloques a resoluciones latentes 18 × 12 y 9 × 6 |
| Parametros totales | Willow 126,7M; Oleander 182,1M; Aspen 61,1M; Vinca 76,8M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el demo web LiteRT usa FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EMA) |
| Resolucion de salida | 192 × 288 pixeles |
| VAE | FLUX.2 Klein |
| Pasos de muestreo | 24 (profesores), 8 y 4 (estudiantes) |
| Coste computacional teorico | Willow 12,30 GMACs; Oleander 20,41 GMACs; Aspen 6,45 GMACs; Vinca 8,06 GMACs por forward |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) que opera sobre latentes del VAE FLUX.2 Klein. Oleander incorpora bloques DiT a dos resoluciones latentes (18 × 12 y 9 × 6), mientras que los estudiantes Aspen y Vinca son variantes densas obtenidas mediante poda basada en importancia seguida de recuperacion con EMA durante tres epocas completas y destilado sobre 65.536 trayectorias del profesor correspondiente. Willow EMA corresponde a la actualizacion 87.853 tras diez pasadas adicionales sobre 1.185.168 imagenes de ocho conjuntos de datos High; Oleander EMA corresponde a la actualizacion 116.600 con el mismo regimen de datos.

El entrenamiento se apoya en el dataset publico heyanzhuo/Legit-DiT-High. La destilacion se evalua mediante MSE latente en el endpoint sobre 768 condiciones fijas: Aspen 8 pasos alcanza 0,09880 y Aspen 4 pasos 0,10380 frente a la referencia Willow EMA de 24 pasos; Vinca 8 pasos logra 0,10468 y Vinca 4 pasos 0,10988 frente a Oleander de 24 pasos (mejorando los 0,19580 y 0,19473 de la version EMA anterior). Vinca incorpora CFG de atributos 3,0 y guia de pose 1,5 fijados en los pesos; Oleander acepta los parametros `--guidance` y `--pose-guidance` y usa 24 pasos Heun por defecto.

## Capacidades

- Generacion de retratos de 192 × 288 pixeles condicionada por atributos de prendas, medias, calzado y pose.
- Control de pose mediante silueta en escala de grises, incluyendo mascaras dibujadas a mano con bordes ligeramente difuminados (Mask Refine).
- Generacion solo a partir de atributos, sin mascara de pose (Aspen 4 lo demuestra).
- Dos regimenes de velocidad: 24 pasos (profesores Willow y Oleander) y 8 o 4 pasos (estudiantes Aspen y Vinca).
- Control de guia de atributos y de pose en Oleander; en Vinca ambos valores estan fijados en los pesos.
- Ejecucion en navegador mediante demo LiteRT WebGPU en FP32.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni audio.

## Casos de uso

- Previsualizacion de estilismos en e-commerce: dado un conjunto de atributos de prenda, media y calzado, el modelo genera un retrato coherente de 192 × 288 para mostrar combinaciones antes de producir fotografia real, usando Aspen 8 pasos para equilibrar calidad y coste.
- Diseno de moda asistido: con una silueta de pose dibujada a mano y atributos de prenda, el disenador obtiene una vista previa del outfit sobre la pose deseada gracias a Mask Refine y su tolerancia a mascaras rugosas.
- Catalogos de calceteria y calzado: Vinca 8 pasos permite generar variaciones de contorno de calcetin y detalle de zapato a partir de atributos, con guia fijada en pesos que simplifica el pipeline de produccion.
- Prototipado rapido en el navegador: el demo LiteRT WebGPU en FP32 permite probar condiciones sin infraestructura GPU dedicada, util para validacion temprana de atributos.
- Generacion por lotes a bajo coste: Aspen 4 pasos (61,1M de parametros, 6,45 GMACs por forward) es adecuado para barridos masivos de combinaciones de atributos donde el throughput prima sobre el detalle fino.
- Investigacion en destilado de difusion: los checkpoints profesor y estudiante con manifiestos, hashes y evaluaciones pareadas sirven como referencia reproducible para estudiar poda, recuperacion EMA y destilado a pocos pasos.
- Control de pose en flujos creativos: Oleander con `--pose-guidance` ajustable permite al usuario equilibrar la fidelidad a la silueta frente a la libertad creativa en la generacion del retrato.

## Benchmarks y rendimiento

| Modelo | Pasos | MSE latente endpoint (768 condiciones) | Referencia |
|---|---:|---:|---|
| Aspen | 8 | 0,09880 | Willow EMA 24 pasos |
| Aspen | 4 | 0,10380 | Willow EMA 24 pasos |
| Vinca (EMA actual) | 8 | 0,10468 | Oleander EMA 24 pasos (upd. 116.600) |
| Vinca (EMA actual) | 4 | 0,10988 | Oleander EMA 24 pasos (upd. 116.600) |
| Vinca (EMA anterior) | 8 | 0,19580 | Oleander EMA 24 pasos |
| Vinca (EMA anterior) | 4 | 0,19473 | Oleander EMA 24 pasos |

| Modelo | Parametros | GMACs por forward |
|---|---:|---:|
| Willow | 126,7M | 12,30 |
| Oleander | 182,1M | 20,41 |
| Aspen | 61,1M | 6,45 |
| Vinca | 76,8M | 8,06 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas reportadas son MSE latente interno y recuento de MACs teoricos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 61,1M a 182,1M de parametros, los pesos en FP32 ocupan aproximadamente entre 0,25 GB y 0,73 GB, a lo que se suma el VAE FLUX.2 Klein y los latentes.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) deberia poder alojar los pesos, aunque el VAE y el numero de pasos condicionan el rendimiento real.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros; no confirmado por el autor.
- Opciones de despliegue: script propio `python -m qwq_high.sample` incluido en el repositorio, con configuracion y cache de atributos por modelo; demo LiteRT WebGPU en FP32. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el autor solo reporta GMACs teoricos por forward, que dependen ademas del numero de pasos, la guia y el VAE.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | MSE latente | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Aspen (Legit-DiT) | 61,1M | 4 / 8 | 0,10380 / 0,09880 | no disponible | Hugging Face |
| Vinca (Legit-DiT) | 76,8M | 4 / 8 | 0,10988 / 0,10468 | no disponible | Hugging Face |
| Willow (Legit-DiT) | 126,7M | 24 | referencia | no disponible | Hugging Face |
| Oleander (Legit-DiT) | 182,1M | 24 | referencia | no disponible | Hugging Face |

No se dispone de informacion sobre modelos externos comparables de la misma categoria (generacion de retratos condicionada por atributos a 192 × 288) en los datos proporcionados; la comparativa se limita a los cuatro checkpoints de la propia familia.

## Limitaciones y advertencias

- Resolucion de salida fija de 192 × 288 pixeles; no apta para produccion de alta resolucion sin postprocesado o superresolucion externa.
- Dominio muy acotado: retratos con atributos de prendas, medias, calzado y pose; no es un modelo de generacion general.
- Licencia no declarada, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no declarados; el condicionamiento es por atributos e imagen, no por texto multilingue.
- Riesgo de sesgos en el dataset de entrenamiento (1.185.168 imagenes de ocho conjuntos High) no evaluado por el autor; posibles sesgos de genero, cuerpo o estetica en los retratos.
- Riesgo de alucinacion visual: detalles de calzado, dobladillos y contornos de calcetin varian entre checkpoints y condiciones, segun el propio autor.
- Los estudiantes de 4 pasos presentan mayor MSE latente que los de 8 pasos (0,10380 frente a 0,09880 en Aspen; 0,10988 frente a 0,10468 en Vinca), por lo que el ahorro de pasos implica perdida de fidelidad.
- Vinca fija CFG de atributos 3,0 y guia de pose 1,5 en los pesos, lo que limita el ajuste fino en produccion; para control ajustable debe usarse Oleander.
- No hay pipeline declarado en Hugging Face ni resultados de benchmarks estandar (FID, CLIP), lo que dificulta la comparacion objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/Legit-DiT
- Dataset de entrenamiento: https://huggingface.co/datasets/heyanzhuo/Legit-DiT-High
- Demo LiteRT WebGPU: https://legit-dit-litert.f-heyan-zhuo.workers.dev/
- Release anterior: https://huggingface.co/heyanzhuo/Legit-DiT/tree/801288cc14e089047d42eb5b723f692bf609b63b
- Manifiesto Mask Refine: mask-refine/manifest.json (en el repositorio)
- Desglose de computo: examples/oleander-vinca/compute.json (en el repositorio)
- Evaluacion pareada: examples/oleander-vinca/eval-10e.json (en el repositorio)
- Revision del codigo de inferencia: inference-source.json (en el repositorio)

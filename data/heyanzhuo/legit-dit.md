# heyanzhuo/Legit-DiT

## Resumen

Legit-DiT es una familia de modelos de difusion orientados a la generacion de retratos de 192 x 288 pixeles condicionados por atributos de prendas, calceteria, calzado y pose. Lo desarrolla el usuario heyanzhuo y se distribuye a traves de Hugging Face con la libreria diffusers y pesos en safetensors. El modelo resuelve un problema muy concreto: sintetizar imagenes de figura completa a partir de un conjunto de atributos estructurados y, opcionalmente, una silueta de pose en escala de grises que actua como mascara de control.

La familia incluye cuatro variantes con dos arquitecturas diferenciadas. Willow (126,7M parametros) y Aspen (61,1M) forman el par profesor-alumno de la primera generacion, mientras que Oleander (182,1M) y Vinca (76,8M) constituyen la generacion actual. Los profesores operan con 24 pasos de muestreo Heun y los alumnos estan destilados para 8 y 4 pasos, lo que reduce drasticamente el coste de inferencia manteniendo la fidelidad respecto a la referencia del profesor.

El interes actual del modelo reside en su enfoque de destilacion por pruning mas recuperacion con EMA y distillation sobre trayectorias del profesor, que permite obtener estudiantes densos de 4 pasos con un MSE de latentes final de 0,10380 frente a la referencia de 24 pasos. Ademas, incluye una demo LiteRT WebGPU en FP32 que permite ejecutar el modelo en el navegador, algo poco habitual en modelos de difusion de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con bloques a dos resoluciones latentes (18x12 y 9x6) en los profesores; VAE FLUX.2 Klein |
| Parametros totales | Willow: 126,7M; Oleander: 182,1M; Aspen: 61,1M; Vinca: 76,8M |
| Parametros activos | no disponible (modelos densos, no MoE) |
| Longitud de contexto | no aplica (modelo de difusion para imagenes) |
| Tipos de cuantizacion | no disponible; la demo web usa FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EMA inference weights) |

## Arquitectura y entrenamiento

Legit-DiT emplea una arquitectura de Diffusion Transformer con un denoiser enmascarado que procesa latentes a dos resoluciones (18x12 y 9x6) en los profesores Oleander y Willow. Los estudiantes Aspen y Vinca son modelos densos obtenidos mediante pruning basado en importancia a partir de los checkpoints de los profesores, seguidos de una fase de recuperacion de tres epocas completas con EMA y una destilacion sobre 65.536 trayectorias generadas por el profesor correspondiente. Todos los ficheros publicados contienen pesos de inferencia EMA.

El entrenamiento se realizo sobre el dataset heyanzhuo/Legit-DiT-High, con 1.185.168 imagenes repartidas en ocho subconjuntos High. El checkpoint de Willow EMA corresponde a la actualizacion 87.853 tras diez pasadas adicionales sobre el dataset, y el de Oleander EMA a la actualizacion 116.600 tras otras diez pasadas. La innovacion tecnica principal es la combinacion de pruning, recuperacion con EMA y destilacion de trayectorias para obtener estudiantes de 4 y 8 pasos con una fidelidad medible frente al profesor de 24 pasos, ademas del uso de una mascara de pose con bordes difuminados como senal de control.

## Capacidades

- Generacion de imagenes de retrato a 192 x 288 pixeles condicionadas por atributos de prendas, calceteria, calzado y pose.
- Control de pose mediante silueta en escala de grises con bordes difuminados, incluida mascara dibujada a mano.
- Generacion solo a partir de atributos, sin mascara de pose (variante Aspen 4 documentada).
- Muestreo rapido con estudiantes destilados a 4 y 8 pasos, y muestreo de mayor calidad con profesores a 24 pasos Heun.
- Guiado ajustable en Willow y Oleander mediante los parametros de guidance y pose-guidance; en Vinca el CFG de atributos (3.0) y el de pose (1.5) estan integrados en los pesos.
- Ejecucion en navegador mediante demo LiteRT WebGPU en FP32.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni audio.

## Casos de uso

- Prototipado de moda: generar variaciones de conjuntos completos (prenda, calceteria, calzado) sobre una pose fija para explorar combinaciones antes de producir muestras fisicas, usando Aspen 8 como equilibrio entre calidad y velocidad.
- Previsualizacion de catalogo de e-commerce: renderizar retratos de 192 x 288 con atributos concretos de producto para maquetas de fichas de tienda, aprovechando el bajo coste de los estudiantes de 4 pasos.
- Control de pose en ilustracion: partir de una silueta dibujada a mano con bordes difuminados y dejar que el modelo rellene prendas y calzado coherentes, gracias al modo Mask Refine disenado para mascaras toscas.
- Generacion en el navegador: integrar la demo LiteRT WebGPU en una herramienta web de diseno para que el usuario vea resultados sin enviar datos a un servidor, usando pesos FP32.
- Iteracion de diseno de calceteria y calzado: comparar Oleander a 24 pasos frente a Vinca a 8 y 4 pasos para evaluar cambios en detalles de zapatos, dobladillos y contornos de calcetines segun la condicion.
- Generacion de datasets sinteticos: producir pares atributo-imagen controlados por semilla para aumentar datos de entrenamiento de otros modelos de vision, con la ventaja de que la pose es reproducible mediante mascara.
- Investigacion en destilacion de difusion: reutilizar los pares profesor-alumno (Willow/Aspen y Oleander/Vinca) como referencia para estudiar pruning, recuperacion EMA y destilacion de trayectorias con metricas de MSE de latentes publicadas.

## Benchmarks y rendimiento

Los datos publicados son de MSE de latentes final sobre 768 condiciones fijas, no benchmarks estandar de generacion de imagenes.

| Modelo | Pasos | MSE de latentes final | Referencia |
|---|---:|---:|---|
| Aspen 8 | 8 | 0,09880 | Willow EMA 24 pasos |
| Aspen 4 | 4 | 0,10380 | Willow EMA 24 pasos |
| Vinca 8 (EMA actual) | 8 | 0,10468 | Oleander EMA 24 pasos (update 116.600) |
| Vinca 4 (EMA actual) | 4 | 0,10988 | Oleander EMA 24 pasos (update 116.600) |
| Vinca 8 (EMA anterior) | 8 | 0,19580 | Oleander EMA 24 pasos |
| Vinca 4 (EMA anterior) | 4 | 0,19473 | Oleander EMA 24 pasos |

| Modelo | Parametros | GMACs teoricos por forward (batch 1) |
|---|---:|---:|
| Willow | 126,7M | 12,30 |
| Oleander | 182,1M | 20,41 |
| Aspen | 61,1M | 6,45 |
| Vinca | 76,8M | 8,06 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos (61,1M a 182,1M parametros) el modelo cabe holgadamente en cualquier GPU consumer, incluso en FP32 (menos de 1 GB solo para el denoiser, mas el VAE FLUX.2 Klein).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; para la demo web se requiere un navegador con soporte WebGPU.
- Cabe en GPU consumer: si, en todas las gamas actuales, dado el reducido numero de parametros.
- Opciones de despliegue: script de inferencia incluido `qwq_high.sample` con configuracion y cache por modelo; demo LiteRT WebGPU en FP32; pesos compatibles con la libreria diffusers segun los tags del repositorio.
- Latencia y throughput: no disponibles de forma absoluta; el coste relativo por forward viene dado por los GMACs teoricos (Oleander 20,41, Willow 12,30, Vinca 8,06, Aspen 6,45), y la latencia real depende del numero de pasos, del guidance y del VAE.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | MSE de latentes | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Legit-DiT Willow | 126,7M | 24 (Heun) | referencia | no disponible | Hugging Face |
| Legit-DiT Oleander | 182,1M | 24 (Heun) | referencia | no disponible | Hugging Face |
| Legit-DiT Aspen | 61,1M | 8 / 4 | 0,09880 / 0,10380 | no disponible | Hugging Face |
| Legit-DiT Vinca | 76,8M | 8 / 4 | 0,10468 / 0,10988 | no disponible | Hugging Face |

No se dispone de informacion sobre modelos externos comparables de la misma categoria (generacion condicionada por atributos de moda a baja resolucion) en la informacion proporcionada.

## Limitaciones y advertencias

- La resolucion de salida esta fijada en 192 x 288 pixeles, insuficiente para produccion de imagen final; requiere upscaling posterior.
- El dominio esta restringido a retratos de figura completa con atributos de prendas, calceteria, calzado y pose; no es un modelo de generacion general.
- La licencia no esta especificada, por lo que no puede confirmarse el uso comercial; es un riesgo relevante para produccion.
- No se documentan sesgos demograficos ni de representacion del dataset de entrenamiento (1.185.168 imagenes en ocho subconjuntos High).
- El modo Mask Refine esta disenado para mascaras toscas con bordes difuminados; mascaras muy precisas o sin difuminado pueden degradar el resultado.
- Los estudiantes de 4 pasos presentan mayor MSE de latentes que los de 8 pasos (0,10380 frente a 0,09880 en Aspen; 0,10988 frente a 0,10468 en Vinca), lo que implica perdida de fidelidad frente al profesor.
- En Vinca el guidance esta integrado en los pesos, lo que impide ajustarlo en inferencia; para control fino debe usarse Oleander.
- No hay informacion sobre idiomas soportados ni sobre robustez ante atributos fuera de distribucion.
- La model card no documenta evaluaciones con metricas perceptuales estandar (FID, CLIP), solo MSE de latentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/Legit-DiT
- Dataset de entrenamiento: https://huggingface.co/datasets/heyanzhuo/Legit-DiT-High
- Demo LiteRT WebGPU: https://legit-dit.vercel.app/
- Release anterior del modelo: https://huggingface.co/heyanzhuo/Legit-DiT/tree/801288cc14e089047d42eb5b723f692bf609b63b

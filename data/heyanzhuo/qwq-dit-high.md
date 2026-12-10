# heyanzhuo/qwq-dit-high

## Resumen

Legit-DiT es un modelo de generacion de imagenes por difusion desarrollado por el usuario heyanzhuo, publicado en Hugging Face bajo el identificador `heyanzhuo/qwq-dit-high`. Se trata de un sistema especializado en la sintesis de retratos de 192 × 288 pixeles condicionados por atributos de prendas de vestir, medias, calzado y pose, con la posibilidad adicional de guiar la pose mediante una silueta en escala de grises. No es un modelo de lenguaje: pese al prefijo "qwq" en el identificador y en el modulo de inferencia (`qwq_high.sample`), la arquitectura es un Diffusion Transformer (DiT) orientado a generacion de imagen.

El modelo se distribuye en cuatro variantes con distintas relaciones calidad/velocidad: Willow (126,7M parametros, 24 pasos), Oleander (182,1M parametros, 24 pasos, con bloques DiT a dos resoluciones latentes), Aspen (61,1M parametros, estudiante denso destilado a 8 y 4 pasos) y Vinca (76,8M parametros, estudiante denso de Oleander a 8 y 4 pasos). Las variantes "Aspen" y "Vinca" son estudiantes podados por importancia y destilados a partir de sus respectivos profesores, lo que permite reducir el numero de pasos de muestreo de 24 a 8 o 4 con una perdida de calidad medida en MSE latente de punto final.

La relevancia actual del modelo reside en su enfoque de destilacion de pasos y poda sobre un DiT pequeno, con metricas de evaluacion publicadas (MSE latente sobre 768 condiciones fijas) y pesos EMA incluidos en todos los ficheros. El repositorio ocupa 9,2 GB e incluye pesos en safetensors, configuraciones, caches de atributos y un entrypoint de inferencia. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con VAE FLUX.2 Klein |
| Parametros totales | Willow: 126,7M; Oleander: 182,1M; Aspen: 61,1M; Vinca: 76,8M |
| Parametros activos | no aplica (modelos densos, no MoE) |
| Longitud de contexto | no aplica (modelo de difusion para imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; demo WebGPU en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EMA), con configuraciones JSON y caches de atributos |
| Resolucion de salida | 192 × 288 pixeles |
| Pasos de muestreo | 24 (profesores Willow/Oleander), 8 y 4 (estudiantes Aspen/Vinca) |
| GMACs por forward (batch 1) | Willow 12,30; Oleander 20,41; Aspen 6,45; Vinca 8,06 |

## Arquitectura y entrenamiento

Legit-DiT emplea una arquitectura de Diffusion Transformer. Oleander incorpora bloques DiT a dos resoluciones latentes (18 × 12 y 9 × 6), mientras que el resto de variantes usan una unica resolucion. Todos los modelos comparten la misma geometria de imagen (192 × 288) y el VAE FLUX.2 Klein para codificar y decodificar latentes. Los profesores (Willow y Oleander) se entrenan con 24 pasos de muestreo Heun; los estudiantes (Aspen y Vinca) se obtienen por poda basada en importancia, recuperacion durante tres epocas completas con EMA y destilacion sobre 65.536 trayectorias del profesor correspondiente.

El entrenamiento se realizo sobre el dataset `heyanzhuo/Legit-DiT-High`, con 1.185.168 imagenes repartidas en ocho subconjuntos "High". Willow EMA corresponde a la actualizacion 87.853 tras diez pasadas adicionales sobre ese corpus; Oleander EMA, a la actualizacion 116.600. La condicion de entrada combina atributos estructurados (prenda, medias, calzado, pose) con una mascara de silueta con bordes suavizados. Vinca lleva incorporados en los pesos el CFG de atributos (3,0) y la guia de pose (1,5); Oleander acepta `--guidance` y `--pose-guidance` en inferencia. No se documenta en la informacion disponible el uso de RLHF ni de DPO, algo esperable en un modelo de difusion.

## Capacidades

- Generacion de retratos de 192 × 288 pixeles condicionados por atributos de prenda, medias, calzado y pose.
- Guiado de pose mediante mascara de silueta en escala de grises, incluida una mascara dibujada a mano con bordes ligeramente difuminados (modo Mask Refine).
- Generacion solo a partir de atributos, sin mascara de pose (documentada para Aspen 4).
- Muestreo configurable en pasos: 24 (profesores), 8 y 4 (estudiantes), con distintos compromisos calidad/velocidad.
- Control de guia de atributos (CFG) y de guia de pose en Oleander; en Vinca ambos valores estan fijados en los pesos.
- Reproducibilidad mediante semilla (los ejemplos usan semilla 42).
- Ejecucion en navegador mediante demo LiteRT WebGPU en FP32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de imagen, no de texto.

## Casos de uso

- Generacion de catalogos de moda: dado un conjunto de atributos (tipo de prenda, medias, calzado) y una silueta de pose, el modelo produce un retrato coherente de 192 × 288, adecuado para previsualizaciones de producto antes de una sesion fotografica real.
- Previsualizacion de estilismos: un disenador introduce atributos de prenda y calzado y obtiene variantes con la misma semilla para comparar combinaciones sin coste de render 3D.
- Control de pose en ilustracion: la mascara de silueta permite fijar la postura del sujeto mientras el modelo rellena prendas y calzado, util para bocetos con pose definida a mano.
- Prototipado rapido con Aspen 4: al requerir solo 4 pasos y 6,45 GMACs por forward, es viable en entornos con recursos limitados para generar borradores en lote.
- Iteracion de alta calidad con Oleander: sus 24 pasos Heun y sus bloques a dos resoluciones latentes permiten obtener la referencia de maxima calidad para validar el resto de variantes frente a ella.
- Evaluacion comparativa de destilacion: el repositorio incluye metricas MSE sobre 768 condiciones fijas, lo que permite reproducir la comparacion entre profesor y estudiantes en un pipeline de investigacion.
- Demo web interactiva: la demo LiteRT WebGPU en FP32 permite probar el modelo en el navegador sin infraestructura de servidor, util para demostraciones a clientes.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de MSE latente de punto final sobre 768 condiciones fijas, medidas contra la referencia del profesor a 24 pasos (menor es mejor).

| Modelo | Pasos | MSE latente de punto final | Referencia |
|---|---|---|---|
| Aspen | 8 | 0,09880 | Willow EMA (24 pasos) |
| Aspen | 4 | 0,10380 | Willow EMA (24 pasos) |
| Vinca | 8 (EMA actual) | 0,10468 | Oleander EMA (24 pasos) |
| Vinca | 4 (EMA actual) | 0,10988 | Oleander EMA (24 pasos) |
| Vinca | 8 (EMA anterior) | 0,19580 | Oleander EMA (24 pasos) |
| Vinca | 4 (EMA anterior) | 0,19473 | Oleander EMA (24 pasos) |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 61,1M a 182,1M parametros y pesos EMA en safetensors, el peso del modelo es de decenas a cientos de MB, y el consumo dominante sera el del VAE FLUX.2 Klein y los tensores de activacion.
- GPU recomendadas: no especificadas. Cualquier GPU consumer moderna (RTX 3060 en adelante) deberia acomodar los modelos por tamano; la demo WebGPU en FP32 sugiere que el modelo corre incluso en navegador.
- Cabe en GPU consumer: si, por el reducido numero de parametros (maximo 182,1M en Oleander).
- Opciones de despliegue: entrypoint propio `python -m qwq_high.sample` con `--config`, `--checkpoint`, `--cache`, `--attributes`, `--pose-mask`, `--seed` y `--output`; demo LiteRT WebGPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. El coste teorico por forward se publica en GMACs (Willow 12,30; Oleander 20,41; Aspen 6,45; Vinca 8,06 a batch 1), pero la latencia real depende del numero de pasos, la guia y el VAE.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | MSE latente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Willow | 126,7M | 24 | referencia | no disponible | Hugging Face |
| Oleander | 182,1M | 24 | referencia | no disponible | Hugging Face |
| Aspen | 61,1M | 8 / 4 | 0,09880 / 0,10380 | no disponible | Hugging Face |
| Vinca | 76,8M | 8 / 4 | 0,10468 / 0,10988 | no disponible | Hugging Face |

No se dispone de informacion sobre modelos externos comparables (mismo tamano o misma tarea) en la documentacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera retratos de 192 × 288 pixeles condicionados por atributos de moda; no es un modelo de proposito general.
- No es un modelo de lenguaje: pese al prefijo "qwq" del identificador y del modulo de inferencia, no realiza tareas de texto, razonamiento ni codigo.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no declarados: irrelevante para la tarea, pero la ficha no puede afirmar soporte multilingue.
- Riesgo de artefactos en detalles finos: la propia model card indica que los checkpoints nuevos alteran detalles de calzado, bajos de prendas y contornos de calcetines, con efecto variable segun la condicion.
- Dependencia de la mascara de pose: el modo Mask Refine esta disenado para siluetas aproximadas con bordes difuminados; mascaras muy precisas o muy ruidosas pueden degradar el resultado.
- Los estudiantes de 4 pasos (Aspen 4, Vinca 4) presentan mayor MSE que sus equivalentes de 8 pasos, por lo que no son adecuados cuando se exige maxima fidelidad.
- Vinca tiene los valores de guia fijados en los pesos (CFG 3,0 y pose 1,5), lo que limita el ajuste fino en inferencia frente a Oleander.
- No se han publicado resultados de benchmarks estandar (FID, CLIP) ni evaluaciones de sesgo; no se puede evaluar el riesgo de sesgos demograficos con los datos disponibles.
- El repositorio ocupa 9,2 GB e incluye pesos, caches y ejemplos; conviene descargar solo las variantes necesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/qwq-dit-high
- Dataset de entrenamiento: https://huggingface.co/datasets/heyanzhuo/Legit-DiT-High
- Demo LiteRT WebGPU: https://legit-dit.vercel.app/
- Release anterior de Legit-DiT: https://huggingface.co/heyanzhuo/Legit-DiT/tree/801288cc14e089047d42eb5b723f692bf609b63b
- Manifiesto de Mask Refine: `mask-refine/manifest.json` (dentro del repositorio)
- Desglose de computo: `examples/oleander-vinca/compute.json` (dentro del repositorio)
- Evaluacion emparejada: `examples/oleander-vinca/eval-10e.json` (dentro del repositorio)
- Revision del codigo de inferencia: `inference-source.json` (dentro del repositorio)

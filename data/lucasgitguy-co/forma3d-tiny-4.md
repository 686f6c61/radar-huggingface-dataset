# Lucasgitguy-co/forma3d-tiny-4

## Resumen

Forma3D Tiny 4 es un modelo de investigacion de imagen a 3D desarrollado por el usuario Lucasgitguy-co. Convierte una imagen de entrada en una representacion de nubes de puntos gaussianas (Gaussian splatting) mediante una arquitectura de rejilla tridimensional de 16³, anchura 64 y un maximo de 4.096 slots gaussianos. Es un ajuste fino (finetune) de Forma3D Tiny 3, entrenado sobre el conjunto de datos codepawl/abo-glb.

El modelo es un prototipo de investigacion con un tamano muy reducido: la model card declara 306.321 parametros, aunque los metadatos del Hub registran 429.201 parametros en los pesos. Fue entrenado localmente en un MacBook Air M4 con 16 GB de memoria unificada usando PyTorch MPS, float32 y tamano de lote 8. Su relevancia es limitada: se trata de una prueba de concepto de reconstruccion 3D ligera, no de un modelo de produccion.

La salida es un archivo PLY de gaussianas, no una malla texturizada, y no admite prompting por texto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rejilla 3D de 16³, anchura 64, hasta 4.096 slots gaussianos (Gaussian splatting) |
| Parametros totales | 306.321 segun la model card; 429.201 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | No disponible; entrenamiento e inferencia en float32 |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | model.pt (PyTorch), model.safetensors, repeat/model.pt, repeat/model.safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo de prediccion de gaussianas sobre una rejilla tridimensional de 16³ con anchura 64 y un maximo de 4.096 slots gaussianos. La salida es un conjunto de gaussianas en formato PLY. El modelo parte del checkpoint de Forma3D Tiny 3 (commit 3469f527c5f6833d654f62653ee92e0f73854b33) y se ajusta con supervisión de malla proxy (mesh-proxy-supervision) sobre el dataset codepawl/abo-glb.

El entrenamiento usa 677 objetos con 12 vistas cada uno (8.124 entradas): cuatro azimuts y tres elevaciones. El conjunto de validacion comun tiene 87 objetos / 348 vistas, y se reservan 100 objetos / 400 vistas para confirmacion final. Se entrenaron tres variantes desde el mismo checkpoint v3 (datos originales, datos de 12 vistas y datos con objetos ampliados), cada una con 6.000 pasos de AdamW a tasa de aprendizaje 5e-5. La variante con objetos ampliados fue la seleccionada. La seleccion maximiza el IoU de silueta en validacion sujeto a no empeorar el IoU de ocupacion y la distancia Chamfer, con umbrales 0.3, 0.4, 0.5 y 0.6. El modelo publicado (model.pt) corresponde a la semilla 44, paso 6000; repeat/model.pt es una confirmacion independiente con semilla 45.

## Capacidades

- Generacion de representaciones 3D en forma de nubes de puntos gaussianas (Gaussian splatting) a partir de una imagen.
- Salida en formato PLY de gaussianas, no malla texturizada.
- Inferencia en CPU o en GPU con Metal (MPS).
- Carga de pesos sin pickle mediante safetensors.
- No soporta prompting por texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de pensamiento (thinking), vision general ni audio.

## Casos de uso

- Prototipado de investigacion en reconstruccion 3D monocular: el modelo sirve para experimentar con prediccion de gaussianas sobre imagenes de silueta ortografica en negro, dado su tamano minimo y su entrenamiento ligero en un portatil.
- Evaluacion de pipelines de Gaussian splatting: permite generar nubes de gaussianas rapidamente para probar visores, renderizadores o metricas de comparacion antes de pasar a modelos mayores.
- Docencia y aprendizaje: su reducido numero de parametros y su codigo de inferencia sencillo lo hacen util para explicar arquitecturas de prediccion de gaussianas y supervision con malla proxy.
- Generacion de activos 3D aproximados para maquetas internas: a partir de renders de silueta de objetos del catalogo ABO se obtienen representaciones 3D basicas para pruebas de concepto.
- Benchmarking interno de metricas 3D: el modelo viene acompanado de evaluation.json y splits que permiten reproducir comparaciones de IoU de silueta, IoU de ocupacion y distancia Chamfer.
- Pruebas de despliegue en hardware modesto: al ejecutarse en CPU o MPS con un consumo de memoria bajo (unos 496 MiB de RSS pico en entrenamiento), sirve para validar flujos de inferencia en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de confirmacion en 100 objetos retenidos / 400 vistas proxy. Mayor IoU y menor distancia Chamfer son mejores.

| Checkpoint | Umbral | Silhouette IoU | Occupancy IoU | Chamfer distance |
|---|---:|---:|---:|---:|
| v3 original | 0.5 | 0.463688 | 0.337398 | 0.069585 |
| Tiny 4, semilla 44 | 0.5 | 0.512971 | 0.424836 | 0.053612 |
| Tiny 4, semilla 44 (recomendado) | 0.6 | 0.540550 | 0.434657 | 0.052380 |
| Tiny 4, semilla 45 (repeticion) | 0.6 | 0.546573 | 0.412526 | 0.054105 |

Intervalos de confianza bootstrap pareados al 95% (2.000 remuestreos) para semilla 44 recomendada frente a v3 original a 0.5: silhouette IoU +0.07686 [0.06621, 0.08926], occupancy IoU +0.09726 [0.07289, 0.12272], Chamfer −0.01721 [−0.03762, −0.00622].

Rendimiento de entrenamiento: benchmark de 15 minutos con lote 8 midio 650,02 muestras/s (excluyendo preparacion y validacion), con unos 496 MiB de RSS pico de proceso y 141 MiB de asignacion del driver MPS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene unos 306.321 parametros en float32, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple Silicon con Metal (MPS). Cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: CLI `image3d` del paquete incluido en el repositorio, con `--device mps` o `--device cpu`; carga directa de safetensors con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponible para inferencia; en entrenamiento se midieron 650,02 muestras/s con lote 8 en M4.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Entradas restringidas: solo se han validado renders ortograficos de proxy gaussiano sobre fondo negro; fotografias naturales, renderizado fotorrealista, puntos de vista arbitrarios, estructuras finas y superficies ocultas no estan validados. Centrar una foto comun no la convierte en una entrada valida.
- La salida es un PLY de gaussianas, no una malla texturizada.
- No admite prompting por texto.
- La distancia Chamfer mide la distancia euclidea media simetrica entre centros gaussianos predichos y muestras de superficie de malla en coordenadas normalizadas, no la calidad de la malla reconstruida.
- Las siluetas de referencia son siluetas, no renderizados fotorrealistas.
- Los ejemplos mostrados no son muestras aleatorias: incluyen las dos vistas de menor, dos de mediana y dos de mayor IoU de silueta del conjunto de confirmacion.
- El umbral recomendado es 0.6; el CLI heredado usa 0.5 por defecto, por lo que hay que pasar la bandera explicitamente.
- `generation_config.json` es informativo y no lo lee automaticamente el CLI.
- El comando `image3d` sigue leyendo `model.pt`, no `model.safetensors`.
- Es un prototipo de investigacion con solo 55 descargas y 0 likes; no hay evidencia de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un prototipo sin garantias de calidad.
- Riesgo de alucinacion en el sentido de generar geometria plausible pero incorrecta fuera del dominio de entrenamiento; no hay evaluacion de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-3 (modelo base)
- Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-4
- Dataset: codepawl/abo-glb (referenciado en la model card; no se proporciona URL directa)

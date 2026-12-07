# Lucasgitguy-co/forma3d-tiny-4

## Resumen

Forma3D Tiny 4 es un modelo de investigación image-to-3D desarrollado por Lucasgitguy-co que predice representaciones Gaussianas 3D (Gaussian splatting) a partir de una imagen de entrada. Se trata de un fine-tuning de Forma3D Tiny 3 y constituye un prototipo de investigación con un tamaño extremadamente reducido: 306.321 parámetros. La arquitectura mantiene una rejilla de 16³ con anchura 64 y un máximo de 4.096 slots Gaussianos.

El modelo resuelve el problema de reconstrucción 3D a partir de una única imagen, pero con un alcance deliberadamente limitado y validado: entradas que son renders ortográficos de Gaussianas sobre fondo negro, no fotografías naturales. La supervisión se realiza mediante mallas proxy (mesh-proxy supervision) y el resultado es un fichero PLY de Gaussianas, no una malla texturizada.

Es relevante como ejemplo de iteración metodológica rigurosa: el autor documenta selección de variantes, intervalos de confianza bootstrap y resultados en un conjunto de confirmación held-out de 100 objetos. Entrenado localmente en un MacBook Air M4 con 16 GB de memoria unificada, demuestra que es posible hacer investigación reproducible de reconstrucción 3D con recursos de consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red con rejilla 16³, anchura 64, hasta 4.096 slots Gaussianos (image-to-Gaussian) |
| Parametros totales | 306.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (entrenado en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no soporta prompting de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`); salida en PLY de Gaussianas |

## Arquitectura y entrenamiento

La arquitectura es una red image-to-Gaussian que opera sobre una rejilla de 16³ con anchura 64 y un máximo de 4.096 slots Gaussianos. El modelo parte del checkpoint de Forma3D Tiny 3 (`3469f527c5f6833d654f62653ee92e0f73854b33`) y se entrena con supervisión de mallas proxy. El entrenamiento se realizó localmente en un MacBook Air M4 con 16 GB de memoria unificada, usando PyTorch MPS, float32 y batch size 8.

El dataset expandido contiene 1.024 objetos de ABO (Amazon Berkeley Objects) en todos los splits. El entrenamiento usa 677 objetos con 12 vistas cada uno (8.124 entradas): cuatro azimuts en tres elevaciones. Se preservan las asignaciones originales de los 512 objetos y se agrupan identidades duplicadas antes de asignar nuevos objetos. El conjunto de validación común tiene 87 objetos / 348 vistas, y 100 objetos / 400 vistas se reservan para confirmación final. Se entrenaron tres variantes desde el mismo checkpoint v3 (datos originales, datos de 12 vistas y datos de objetos expandidos), cada una con 6.000 pasos AdamW a learning rate 5e-5. La selección maximiza el IoU de silueta en validación sujeto a no empeorar el IoU de ocupación ni la distancia Chamfer, con umbrales 0,3, 0,4, 0,5 y 0,6 ajustados en validación. Ganó la variante de objetos expandidos. `model.pt` es la semilla 44, paso 6000; `repeat/model.pt` es su confirmación independiente con semilla 45.

## Capacidades

- Generación de representaciones 3D Gaussianas a partir de una imagen de entrada (render ortográfico de Gaussianas sobre fondo negro).
- Predicción de hasta 4.096 slots Gaussianos organizados sobre una rejilla 16³.
- Salida en formato PLY de Gaussianas (no malla texturizada).
- CLI incluida para generación (`image3d generate`) y previsualización (`image3d preview`).
- Ejecución en dispositivos MPS (Metal) o CPU.
- No soporta prompting de texto.
- No soporta tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (no procesa texto).

## Casos de uso

- Investigación en reconstrucción 3D monocular: sirve como baseline reproducible y de bajo coste para experimentos de image-to-3D con supervisión de mallas proxy, gracias a su tamaño de 306.321 parámetros y a su receta de entrenamiento documentada.
- Prototipado rápido en hardware de consumidor: al entrenar e inferir en un MacBook Air M4 con 16 GB, permite iterar sobre arquitecturas image-to-Gaussian sin acceso a clústeres GPU.
- Evaluación de metodologías de selección de checkpoints: el modelo documenta selección por IoU de silueta con restricciones de ocupación y Chamfer, útil como referencia para diseñar protocolos de validación.
- Generación de activos 3D preliminares a partir de renders sintéticos: para pipelines internos que ya trabajan con renders ortográficos sobre fondo negro, el modelo produce PLY de Gaussianas utilizable como aproximación inicial.
- Docencia y divulgación: ejemplo completo de extremo a extremo (dataset, entrenamiento, evaluación con bootstrap, CLI) para explicar reconstrucción 3D con Gaussian splatting.
- Benchmarking de infraestructura: su benchmark de entrenamiento (650,02 muestras/s en batch 8, ~496 MiB de RSS pico y 141 MiB de asignación del driver MPS) sirve para medir rendimiento de PyTorch MPS en Apple Silicon.

## Benchmarks y rendimiento

Resultados en el conjunto de confirmación held-out de 100 objetos / 400 vistas proxy. Mayor IoU y menor Chamfer son mejores.

| Checkpoint | Umbral | Silhouette IoU | Occupancy IoU | Chamfer distance |
|---|---:|---:|---:|---:|
| v3 original | 0,5 | 0,463688 | 0,337398 | 0,069585 |
| Tiny 4, semilla 44 | 0,5 | 0,512971 | 0,424836 | 0,053612 |
| Tiny 4, semilla 44 (recomendado) | 0,6 | 0,540550 | 0,434657 | 0,052380 |
| Tiny 4, semilla 45 (repetición) | 0,6 | 0,546573 | 0,412526 | 0,054105 |

Intervalos bootstrap del 95 % (2.000 remuestreos, agrupados por objeto) para semilla 44 recomendado frente a v3 original en 0,5: Silhouette IoU +0,07686 [0,06621, 0,08926], Occupancy IoU +0,09726 [0,07289, 0,12272] y Chamfer −0,01721 [−0,03762, −0,00622]. Los intervalos de la segunda semilla también excluyen el cero en la dirección favorable para las tres métricas.

Benchmark de entrenamiento (lote de 8, 15 minutos): 650,02 muestras/s, excluyendo preparación y validación; ~496 MiB de RSS pico del proceso y 141 MiB de asignación del driver MPS (solapados en memoria unificada). La paridad de pérdida y gradiente entre CPU y MPS pasó.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 306.321 parámetros en float32 (~1,2 MB de pesos), por lo que cabe holgadamente en cualquier GPU de consumidor.
- GPU recomendadas: cualquier GPU con soporte Metal (MPS) en Apple Silicon; también funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumidor: sí, en cualquier GPU moderna; el cuello de botella es el renderizado de Gaussianas, no los pesos.
- Opciones de despliegue: CLI propia (`image3d generate` / `image3d preview`) con PyTorch; dispositivos `mps` o `cpu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: entrenamiento medido a 650,02 muestras/s en batch 8 sobre M4 con MPS; no se documenta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forma3D Tiny 4 | 306.321 | Imagen (render ortográfico de Gaussianas) | PLY de Gaussianas | Apache 2.0 | Hugging Face |
| Forma3D Tiny 3 | no disponible | Imagen | PLY de Gaussianas | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de terceros en la información proporcionada. La comparación directa con modelos image-to-3D de mayor escala no está disponible en esta ficha.

## Limitaciones y advertencias

- Entradas fuera de dominio no validadas: fotografías naturales, renderizado fotorrealista, puntos de vista arbitrarios, estructuras finas y superficies ocultas no están validados. Centrar una foto ordinaria no la convierte en una entrada válida.
- La entrada debe ser un render ortográfico de Gaussianas sobre fondo negro; el modelo no acepta imágenes genéricas.
- La salida es un PLY de Gaussianas, no una malla texturizada; no se debe esperar calidad de malla reconstruida.
- Chamfer mide la distancia euclídea media simétrica entre centros de Gaussianas predichos y muestras de superficie de malla en coordenadas normalizadas, no la calidad de la malla reconstruida.
- Las siluetas comparan rasterización de splats con alpha ≥ 0,5 frente a rasterización de triángulos a 96 píxeles desde cuatro puntos de vista fijos no vistos.
- Pueden quedar casi duplicados en el dataset; la exposición de entrenamiento de los ancestros no se conoce por completo.
- Las mediciones no establecen calidad de reconstrucción en el mundo real a escala general.
- No soporta prompting de texto.
- El umbral recomendado es 0,6; el CLI heredado usa 0,5 por defecto, por lo que hay que pasar `--threshold 0.6` explícitamente.
- `generation_config.json` es informativo y el CLI no lo lee automáticamente.
- Licencia Apache 2.0: se debe conservar LICENSE, NOTICE y THIRD_PARTY.md. Los activos ABO y las imágenes derivadas se atribuyen a Amazon.com y a los contribuidores de Amazon Berkeley Objects bajo CC BY 4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-4
- Modelo base Forma3D Tiny 3: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-3
- Dataset codepawl/abo-glb: https://huggingface.co/datasets/codepawl/abo-glb
- Amazon Berkeley Objects (ABO): https://amazon-berkeley-objects.s3.amazonaws.com/index.html

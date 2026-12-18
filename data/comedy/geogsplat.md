# Comedy/GeoGSplat

## Resumen

GeoGSplat es un modelo de reconstruccion 3D basado en Gaussian Splatting desarrollado por Jiale Wang, Chen Zhao, Haoyang Zhang y colaboradores, presentado en ICLR 2027. A diferencia de los modelos de lenguaje, GeoGSplat resuelve un problema de vision por computador: reconstruir nubes de puntos densas y un conjunto de 65.536 Gaussianos a partir de imagenes con pose conocida (posed images) en un unico pase forward, utilizando anclas (Anchors) y caracteristicas de triplano (Triplane features).

El modelo emplea una parametrizacion de Gaussianos no alineada con pixeles (non-pixel-aligned), lo que le permite desacoplarse de la rejilla de la imagen de entrada y mejorar la fidelidad geometrica de la reconstruccion. Soporta tanto entradas a nivel de objeto como a nivel de escena, lo que lo hace util para pipelines de reconstruccion 3D, generacion de activos y digitalizacion.

Es relevante ahora porque propone un enfoque feed-forward (un solo pase) frente a los metodos tradicionales de optimizacion por escena de Gaussian Splatting, que requieren minutos u horas por escena. El checkpoint publicado corresponde a un modelo entrenado durante 320.000 pasos y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward con anclas y caracteristicas de triplano para parametrizacion de Gaussianos no alineada con pixeles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagenes con pose) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`geogsplat.safetensors`) |

## Arquitectura y entrenamiento

GeoGSplat reconstruye puntos densos y 65.536 Gaussianos en un unico pase forward a partir de imagenes con pose. La arquitectura se apoya en dos componentes clave: un conjunto de anclas (Anchors) que estructuran la representacion espacial y caracteristicas de triplano (Triplane features) que codifican la informacion volumetrica de forma compacta. La parametrizacion de Gaussianos es no alineada con pixeles, es decir, los Gaussianos no se anclan a la rejilla de la imagen de entrada, lo que evita las limitaciones de los enfoques pixel-aligned y mejora la cobertura geometrica.

El checkpoint publicado corresponde a un modelo entrenado durante 320.000 pasos. No se dispone en la informacion proporcionada del numero de tokens, la composicion del dataset de entrenamiento ni de si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). El modelo soporta entradas tanto a nivel de objeto como a nivel de escena, y el repositorio incluye ejemplos pre-normalizados de ambos tipos.

## Capacidades

- Reconstruccion 3D feed-forward: genera nubes de puntos densas y 65.536 Gaussianos en un solo pase forward a partir de imagenes con pose.
- Parametrizacion de Gaussianos no alineada con pixeles mediante anclas y caracteristicas de triplano.
- Soporte de entradas a nivel de objeto (object-level) y a nivel de escena (scene-level).
- Generacion de representaciones 3D compatibles con pipelines de Gaussian Splatting.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), vision por lenguaje ni audio.

## Casos de uso

- Digitalizacion de objetos 3D: a partir de un conjunto de imagenes con pose de un objeto, GeoGSplat reconstruye en un unico pase forward una nube de puntos densa y 65.536 Gaussianos, lo que permite generar activos 3D para comercio electronico o catalogos sin optimizacion por escena.
- Reconstruccion de escenas para realidad aumentada y virtual: el soporte scene-level permite reconstruir entornos completos a partir de capturas con pose, adecuado para generar representaciones 3D ligeras que se renderizan en tiempo real con Gaussian Splatting.
- Pipelines de captura movil: al ser feed-forward, el modelo puede integrarse en flujos donde el usuario captura fotos con un movil y obtiene una representacion 3D en segundos, en lugar de esperar la optimizacion clasica de minutos u horas.
- Generacion de activos para videojuegos y simulacion: los Gaussianos reconstruidos pueden exportarse e integrarse en motores de renderizado que soporten Gaussian Splatting, acelerando la creacion de props y escenarios.
- Investigacion en vision 3D: el modelo sirve como baseline feed-forward para comparar frente a metodos de optimizacion por escena y para estudiar parametrizaciones no alineadas con pixeles.
- Reconstruccion para robotica y navegacion: la representacion geometrica densa obtenida en un solo pase puede alimentar modulos de planificacion y evitacion de obstaculos en entornos controlados.
- Demo interactiva: el repositorio incluye `demo.py` con servidor web en el puerto 8080, util para visualizar reconstrucciones en un navegador durante evaluacion o presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria para inferencia (indicado explicitamente en la model card).
- Entorno probado: Linux, Python 3.11, PyTorch 2.8.0 y CUDA 12.8.
- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint ocupa parte de un repositorio de 1,4 GB, pero no se detalla el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al requerir CUDA y PyTorch 2.8.0, se recomienda una GPU NVIDIA con soporte para CUDA 12.8; no se especifica un modelo concreto (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia via scripts del repositorio GitHub (`infer.py`, `demo.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia) para establecer una comparativa rigurosa. La model card cita el paper arXiv:2610.36760 como referencia, pero no incluye tablas comparativas con alternativas.

## Limitaciones y advertencias

- Requiere imagenes con pose conocida (posed images) como entrada; no reconstruye a partir de imagenes sin calibracion de camara.
- Requiere GPU NVIDIA con CUDA 12.8; no se documenta soporte para CPU ni para otros backends.
- El numero de Gaussianos generados esta fijado en 65.536 por pase forward, lo que puede limitar el nivel de detalle en escenas muy complejas.
- No es un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, codigo o razonamiento.
- No se dispone de informacion sobre sesgos, calidad de reconstruccion en dominios fuera de los ejemplos incluidos ni sobre robustez ante poses ruidosas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del repositorio GitHub y del paper para atribucion.
- El modelo fue entrenado con datos no especificados en la model card; no se detalla la composicion del dataset ni posibles sesgos de dominio.
- La fecha de creacion del repositorio (2026-12-17) y la referencia a ICLR 2027 son datos de la model card; verificar disponibilidad y vigencia del checkpoint antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Comedy/GeoGSplat
- GitHub: https://github.com/comedy0913/GeoGSplat
- Project Page: https://comedy0913.github.io/projects/geogsplat
- Paper (arXiv): https://arxiv.org/abs/2610.36760

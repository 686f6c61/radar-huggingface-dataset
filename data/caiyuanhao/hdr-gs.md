# CaiYuanhao/HDR-GS

## Resumen

HDR-GS es un metodo de reconstruccion y sintesis de vistas novedosas (novel view synthesis) en alto rango dinamico (HDR) basado en Gaussian Splatting, presentado en NeurIPS 2024 por Cai Yuanhao y colaboradores. A diferencia de los modelos de lenguaje, se trata de un modelo de vision por computador que reconstruye escenas 3D a partir de imagenes LDR con diferentes exposiciones y permite renderizar vistas nuevas con control de exposicion y salida HDR, todo a una velocidad aproximadamente 1000 veces superior a los enfoques previos basados en NeRF.

El repositorio de Hugging Face (CaiYuanhao/HDR-GS) contiene los pesos y artefactos del metodo en formato PyTorch, con un tamano de 3.2 GB, y se acompana de un dataset propio (CaiYuanhao/HDR-GS) y una demo online en Gradio con 12 escenas. La relevancia actual radica en que combina representacion 3D explicita (gaussianas) con modelado fisico de la exposicion, lo que permite sintetizar imagenes HDR coherentes sin necesidad de capturas HDR reales.

No es un modelo de lenguaje: no tiene parametros en el sentido de un transformer, ni ventana de contexto, ni capacidades de generacion de texto. Las filas de la tabla de especificaciones que no aplican se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian Splatting 3D con modelado de exposicion y tone mapping para HDR |
| Parametros totales | no disponible (representacion por gaussianas, no red neuronal con parametros fijos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos PyTorch; salidas en PLY (gaussianas) con tone mapper asociado |

## Arquitectura y entrenamiento

HDR-GS emplea una representacion de Gaussian Splatting 3D en la que cada escena se modela mediante un conjunto de gaussianas con atributos de color y opacidad, extendidas para incorporar un modelo de exposicion y tone mapping que relaciona la radiancia HDR con las observaciones LDR de entrada. El metodo reconstruye la escena a partir de imagenes LDR tomadas con distintas exposiciones y aprende a mapear la radiancia HDR subyacente a imagenes LDR con exposicion controlable, permitiendo renderizar tanto salidas HDR como LDR con exposicion ajustable.

El entrenamiento se realiza sobre el dataset publicado por los autores (CaiYuanhao/HDR-GS), que incluye escenas con pares LDR/HDR y variaciones de exposicion. No se dispone en la informacion proporcionada de detalles sobre numero de tokens, composicion exacta del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la combinacion de Gaussian Splatting con un modulo de control de exposicion que logra sintesis HDR a alta velocidad (aproximadamente 1000x respecto a metodos previos segun el titulo del paper).

## Capacidades

- Sintesis de vistas novedosas (novel view synthesis) en HDR y LDR.
- Control de exposicion en el renderizado, permitiendo ajustar la exposicion de la salida.
- Reconstruccion 3D de escenas a partir de imagenes LDR con multiples exposiciones.
- Generacion de nubes de puntos de gaussianas interactivas (PLY) para visualizacion.
- Renderizado rapido (aproximadamente 1000x mas rapido que enfoques previos segun el paper).
- Soporte de tone mapping asociado a cada escena para convertir HDR a LDR.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Reconstruccion 3D de interiores y objetos: a partir de fotografias LDR con distintas exposiciones, HDR-GS reconstruye la escena y permite renderizar vistas nuevas con rango dinamico completo, util para arquitectura, inmobiliaria y diseno de interiores.
- Efectos visuales y postproduccion: el control de exposicion permite generar placas HDR y LDR coherentes desde un mismo modelo, facilitando la integracion en pipelines de VFX donde se necesita ajustar la exposicion por plano.
- Gemelos digitales y escaneo 3D: la representacion por gaussianas en PLY es ligera e interactiva, adecuada para visores web y aplicaciones de realidad aumentada o virtual.
- Robótica y conduccion autonoma (simulacion): la sintesis rapida de vistas con HDR permite generar datos sinteticos con condiciones de iluminacion variadas para entrenar perceptores.
- E-commerce y visualizacion de producto: renderizado de vistas nuevas de productos con control de iluminacion y exposicion para catalogos y configuradores 3D.
- Investigacion en vision por computador: base reproducible (licencia Apache 2.0, codigo en GitHub) para experimentar con Gaussian Splatting y HDR, con demo online y dataset publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper (arXiv:2405.15125) y la model card mencionan una mejora de velocidad de aproximadamente 1000x respecto a metodos previos, pero no se proporcionan tablas numericas de PSNR, SSIM u otras metricas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del numero de gaussianas por escena y de la resolucion de renderizado.
- GPU recomendadas: no disponible; el metodo esta implementado en PyTorch y se beneficia de GPU con soporte CUDA, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; el repo ocupa 3.2 GB, lo que sugiere que los artefactos pueden cargarse en GPUs consumer con suficiente VRAM, pero no se confirma.
- Opciones de despliegue: PyTorch (libreria declarada), demo online en Hugging Face Spaces (Gradio); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible; la model card cita aproximadamente 1000x de aceleracion frente a metodos previos, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HDR-GS | Gaussian Splatting HDR | no disponible (representacion por gaussianas) | no aplica | Apache 2.0 | Hugging Face, GitHub, demo Gradio |
| NeRF / HDR-NeRF | NeRF HDR | no disponible | no aplica | variable | no disponible en esta ficha |
| 3D Gaussian Splatting (original) | Gaussian Splatting LDR | no disponible | no aplica | variable | no disponible en esta ficha |

No se dispone de datos comparativos numericos en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en ese sentido es inadecuado.
- Requiere imagenes LDR con multiples exposiciones para reconstruir escenas HDR; no funciona con una unica imagen de exposicion fija.
- La calidad del renderizado depende de la cobertura de vistas y de la calibracion de las exposiciones de entrada.
- Riesgo de artefactos en zonas con geometria compleja, superficies especulares o movimiento, tipico de Gaussian Splatting.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del dataset y del codigo asociado en GitHub.
- No se dispone de informacion sobre sesgos, alucinacion (no aplica) ni limitaciones de idioma (no aplica).
- El tamano del repo (3.2 GB) y la dependencia de PyTorch/CUDA implican requisitos de infraestructura no triviales para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/HDR-GS
- Dataset: https://huggingface.co/datasets/CaiYuanhao/HDR-GS
- Demo online: https://huggingface.co/spaces/CaiYuanhao/HDR-GS
- GitHub: https://github.com/caiyuanhao1998/HDR-GS
- Paper (arXiv): https://arxiv.org/abs/2405.15125
- Project page: https://caiyuanhao1998.github.io/project/HDR-GS/
- Video: https://www.youtube.com/watch?v=wtU7Kcwe7ck
- Articulo en Zhihu: https://zhuanlan.zhihu.com/p/10016024329
- Publicacion en X (AK): https://x.com/_akhaliq/status/1794921228462923925

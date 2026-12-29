# Hearmeman/Magi2-ComfyUI-HmAI

## Resumen

Magi2-ComfyUI-HmAI es un paquete de nodos para ComfyUI desarrollado por Hearmeman que permite ejecutar MAGI-2, el modelo de generacion de video con audio de Sand AI (482B parametros), sobre una unica GPU. El repositorio no contiene pesos propios: proporciona la integracion, los workflows y un script de descarga que utiliza los pesos cuantizados INT4-ConvRot publicados por mesmertech, derivados del modelo original.

La propuesta de valor es el rendimiento: segun el autor, su implementacion es 2,6 veces mas rapida que el wrapper de ComfyUI sobre el que esta construida (6,0 s por paso frente a 15,9 s en una RTX PRO 6000 a 848x480 y 12,5 fps, con 16 pasos por clip). Para ello decodifica los pesos expertos de 4 bits dentro de la propia multiplicacion, ejecuta los tokens de video en INT8, fusiona operaciones pequeñas en kernels Triton personalizados y precarga los pesos siguientes mientras la GPU trabaja.

El proyecto esta en estado alpha, es solo para uso no comercial bajo la MAGI Model Community License v1.0 y requiere hardware exigente: se recomiendan 256 GB de RAM y unos 305 GB de disco para velocidad completa, aunque puede ejecutarse con menos memoria a costa de leer pesos desde SSD en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAGI-2 (modelo base de Sand AI; detalles de arquitectura interna no disponibles en la informacion proporcionada) |
| Parametros totales | 482B (modelo base MAGI-2); pesos expertos INT4 de 219 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4-ConvRot para pesos expertos; tokens de video en INT8; audio y texto en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License v1.0 (uso no comercial; uso comercial requiere permiso escrito de Sand AI) |
| Formato de pesos | no especificado en la model card (pesos INT4-ConvRot de mesmertech/MAGI-2-INT4-ConvRot) |

## Arquitectura y entrenamiento

El paquete envuelve MAGI-2, un modelo de Sand AI de 482B parametros que genera video con audio sincronizado a partir de texto o de una imagen (text-to-video e image-to-video). La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento, por lo que esos datos se consideran no disponibles.

La contribucion tecnica del paquete es de inferencia: decodificacion de pesos de 4 bits integrada en la multiplicacion sin paso previo de desempaquetado, ejecucion de video en INT8 con audio y texto en 16 bits, fusion de operaciones en kernels Triton, solapamiento de la carga de pesos con el computo y persistencia de pesos en RAM entre clips. El autor reporta que un paso difiere un 3,3% respecto a aritmetica completa en 16 bits, frente al 3,4% del codigo INT4 original. El paquete tambien integra soporte opcional para SageAttention.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), con soporte de imagen inicial y de imagenes de referencia.
- Generacion de audio junto con el video: los clips incluyen sonido.
- Integracion nativa en ComfyUI mediante nodos y workflows.
- Ejecucion en una unica GPU con aceleraciones opcionales (SageAttention, kernels Triton propios).
- Clips de 5 segundos en 16 pasos; resoluciones probadas de 848x480 a 12,5 fps y 896x512 a 25 fps.
- No se indica soporte de tool calling, agentes ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Prototipado rapido de clips publicitarios cortos: el modelo genera clips de 5 segundos con audio sincronizado a partir de un prompt o una imagen en una sesion de ComfyUI, util para iterar variantes creativas con el mismo seed y configuracion.
- Conversion de storyboards a video: a partir de una imagen inicial (image-to-video), se pueden animar ilustraciones o fotogramas clave de un guion manteniendo la composicion de referencia.
- Generacion de video con voz o ambiente para previsualizaciones de postproduccion: al producir audio junto al video, el modelo sirve para maquetas de escenas con sonido sin un pipeline separado de TTS o foley.
- Aplicaciones de investigacion sobre generacion conjunta de video y audio: el entorno ComfyUI facilita experimentar con prompts, seeds y pasos de muestreo en un marco reproducible.
- Animacion de imagenes fijas para redes sociales: clips cortos de 848x480 a 12,5 fps generados en unos 105 segundos en una RTX PRO 6000, adecuados para pruebas de concepto.
- Evaluacion de aceleraciones de inferencia: el paquete expone metricas de tiempo por paso y permite comparar configuraciones (con y sin SageAttention, distintos niveles de RAM) para estudios de rendimiento en modelos de difusion de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye datos de rendimiento de inferencia:

| GPU | Configuracion | Resolucion | Segundos por paso | Aceleracion |
|---|---|---:|---:|---:|
| RTX PRO 6000 | Wrapper original | 848x480, 12,5 fps | 15,9 | 1x |
| RTX PRO 6000 | Wrapper + parche PRO 6000 + SageAttention | 848x480, 12,5 fps | 13,7 | 1,2x |
| RTX PRO 6000 | Paquete de nodos, sin SageAttention | 848x480, 12,5 fps | 7,5 | 2,1x |
| RTX PRO 6000 | Paquete de nodos + SageAttention | 848x480, 12,5 fps | 6,0 | 2,6x |
| RTX PRO 6000 | Wrapper + parche + SageAttention (fuera de ComfyUI) | 896x512, 25 fps | 28,7 | 1x |
| RTX PRO 6000 | Paquete de nodos + SageAttention | 896x512, 25 fps | 15,8 | 1,8x |

Efecto de la RAM en tarjetas menores:

| Tarjeta | RAM | 848x480, 12,5 fps | 896x512, 25 fps |
|---|---:|---:|---:|
| RTX PRO 6000 (96 GB) | 264 GB | 6,0 s/paso | 15,8 s/paso |
| Tarjeta de 32 GB simulada en RTX PRO 6000 | 251 GB | 6,0 s/paso | 16,1 s/paso |
| RTX 5090 (32 GB), SSD de 7 GB/s | 60 GB | 27 s/paso | 28,8 s/paso |

Un clip completo de 848x480 tarda 105 s, o 145 s en una instancia nueva de ComfyUI.

## Requisitos de hardware

- GPU NVIDIA obligatoria. Probado en RTX PRO 6000 (96 GB) y RTX 5090 (32 GB).
- Pesos expertos de 219 GiB: lo que no cabe en VRAM y RAM se lee de disco en cada paso.
- Unos 305 GB de espacio en disco.
- 256 GB de RAM para velocidad completa; con 60 GB la velocidad la limita el SSD (27 s/paso frente a 6,0 s/paso en 848x480).
- Sistema operativo Linux; probado con Python 3.12, PyTorch 2.11 (CUDA 13.0) y Triton 3.6. Windows no esta probado.
- SageAttention es una instalacion aparte que requiere el CUDA toolkit; sin ella, un paso tarda 7,5 s en lugar de 6,0 s.
- Despliegue: nodos de ComfyUI con workflows y script de descarga desde el repositorio GitHub del autor.
- El primer paso de cada sesion es lento porque los pesos se leen de disco.
- Solo funcionan los pesos INT4-ConvRot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magi2-ComfyUI-HmAI (sobre MAGI-2 INT4-ConvRot) | 482B (base MAGI-2) | no disponible | 6,0 s/paso en RTX PRO 6000 a 848x480 (16 pasos por clip) | MAGI Model Community License v1.0 (no comercial) | Hugging Face y GitHub |
| Wrapper original de ComfyUI para MAGI-2 | 482B (base MAGI-2) | no disponible | 15,9 s/paso en RTX PRO 6000 a 848x480 | mismo modelo base | GitHub (ComfyUI-MAGI2Wrapper) |
| Otros modelos de video con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado alpha: se deben esperar errores y cambios en nodos y workflows.
- Uso no comercial exclusivamente: la MAGI Model Community License v1.0 incluye su Politica de Uso Aceptable; el uso comercial requiere permiso escrito de Sand AI (opensource@sand.ai).
- Con pocos pasos (2 a 4) los clips salen borrosos y emborronados; se recomienda usar 16 pasos.
- Fotogramas finales "quemados" con imagen inicial o imagenes de referencia: el problema se corrigio en la version 0.1.1 del paquete, pero persistia en el wrapper original.
- Con poca RAM la velocidad la limita el SSD, no la GPU; el primer paso de cada sesion es lento por la lectura de pesos desde disco.
- Solo funcionan los pesos INT4-ConvRot.
- Windows no esta probado.
- SageAttention requiere instalacion separada y el CUDA toolkit.
- El paquete esta modificado a partir de MAGI-2 y no esta afiliado ni respaldado por Sand AI.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados.

## Enlaces

- [Hugging Face: Hearmeman/Magi2-ComfyUI-HmAI](https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI)
- [Repositorio GitHub del paquete de nodos](https://github.com/Hearmeman24/Magi2-ComfyUI-HmAI)
- [Modelo base: sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2)
- [Pesos INT4: mesmertech/MAGI-2-INT4-ConvRot](https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot)
- [Wrapper de ComfyUI de mesmerlord](https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper)
- [Repositorio de SageAttention (THU-ML)](https://github.com/thu-ml/SageAttention)
- [Repositorio de FlashInfer](https://github.com/flashinfer-ai/flashinfer)
- [Issues del paquete en GitHub](https://github.com/Hearmeman24/Magi2-ComfyUI-HmAI/issues)

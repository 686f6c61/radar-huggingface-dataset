# Hearmeman/Magi2-ComfyUI-HmAI

## Resumen
Magi2-ComfyUI-HmAI es un node pack de ComfyUI, distribuido como repositorio de Hugging Face por Hearmeman (HearmemanAI), que permite ejecutar el modelo de generacion de video con audio MAGI-2 de Sand AI en una unica GPU NVIDIA. No es un modelo de pesos en sentido estricto: es una integracion y optimizacion de inferencia construida sobre el wrapper de ComfyUI de mesmerlord y sobre los pesos cuantizados INT4-ConvRot de mesmertech (MAGI-2-INT4-ConvRot), que a su vez derivan del modelo base MAGI-2.

El valor principal del proyecto es el rendimiento: con los mismos pesos INT4 y la misma configuracion en una RTX PRO 6000, reduce el tiempo por paso de 15,9 s (wrapper original) a 6,0 s con SageAttention, un factor de 2,6x en clips de 5 segundos a 848x480 y 12,5 fps. Para 896x512 a 25 fps la mejora es de 28,7 s a 15,8 s por paso (1,8x). MAGI-2, el modelo subyacente, es un modelo de 482B parametros que genera video con sonido sincronizado a partir de texto o imagen.

Es relevante ahora porque demuestra que un modelo de 482B con pesos de experto de 219 GiB puede ejecutarse de forma practica en una sola GPU combinando cuantizacion INT4, descarga de pesos por capas desde RAM y disco, kernels Triton personalizados y atencion optimizada. El proyecto esta en estado alpha y la licencia restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada; el modelo base MAGI-2 tiene 482B parametros y pesos de experto de 219 GiB, lo que sugiere arquitectura con mezcla de expertos) |
| Parametros totales | 482B (modelo base MAGI-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4-ConvRot para pesos de experto; tokens de video en INT8; audio y texto en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License v1.0 (solo uso no comercial, incluye Acceptable Use Policy) |
| Formato de pesos | no disponible (el repo ocupa 0,0 GB, por lo que los pesos no se alojan en este repositorio) |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo entrenado, sino una capa de ejecucion para ComfyUI sobre MAGI-2 de Sand AI. El modelo base tiene 482B parametros y genera video con audio; la informacion disponible no detalla la arquitectura interna (transformer, MoE o hibrida), los datos de entrenamiento ni si se aplico RLHF o DPO.

Las optimizaciones tecnicas documentadas son las siguientes: los pesos de experto en 4 bits se decodifican dentro de la propia multiplicacion, eliminando la etapa de desempaquetado; los tokens de video se procesan en INT8 mientras audio y texto permanecen en 16 bits; se fusionan operaciones pequenas de GPU en un numero reducido de kernels Triton personalizados (con un layout de memoria tomado de FlashInfer); se solapan la copia de los siguientes pesos con el calculo de los actuales; y los pesos se mantienen en RAM entre clips. Con SageAttention como dependencia opcional, el precio por paso baja de 7,5 s a 6,0 s en la RTX PRO 6000.

En cuanto a fidelidad numerica, un paso con este node pack difiere en un 3,3 % del calculo completo en 16 bits para video, frente al 3,4 % del codigo INT4 original. Una generacion completa a 848x480 requiere 16 pasos y tarda 105 s en una RTX PRO 6000, o 145 s en una instancia fresca de ComfyUI.

## Capacidades
- Generacion de video a partir de texto (text-to-video), con clips de hasta 5 segundos, la duracion maxima probada.
- Generacion de video a partir de imagen (image-to-video).
- Generacion conjunta de audio sincronizado con el video.
- Integracion nativa en ComfyUI mediante nodos y flujos de trabajo (workflows).
- Aceleracion opcional con SageAttention (requiere CUDA toolkit).
- Ejecucion en una sola GPU NVIDIA con pesos cuantizados INT4-ConvRot.
- Soporte de resoluciones de 848x480 a 12,5 fps, 896x512 a 25 fps y 1280x720 a 25 fps.
- No se documentan capacidades de razonamiento, codigo, tool calling, agentes ni multilingues, ya que el proyecto es una herramienta de generacion de video.

## Casos de uso
- Generacion rapida de prototipos de video: un equipo de diseno puede producir clips de 5 segundos a 848x480 en unos 105 s en una RTX PRO 6000 con 264 GB de RAM, lo que permite iterar sobre prompts y semillas en una sola maquina en lugar de esperar a un cluster.
- Creacion de videos a partir de storyboard o fotograma clave: para image-to-video a 896x512 y 25 fps, el flujo de ComfyUI permite subir una imagen de referencia y obtener un plano animado con audio, util en previsualizacion de anuncios o contenido para redes.
- Evaluacion e investigacion sobre modelos de video de gran escala: investigadores pueden ejecutar un modelo de 482B en una GPU unica con cuantizacion INT4, lo que resulta adecuado para estudiar efectos de cuantizacion, atencion y estrategias de descarga de pesos sin acceso a hardware de multiples nodos.
- Automatizacion de pipelines de contenido audiovisual: al estar integrado en ComfyUI, el node pack se puede encadenar con nodos de composicion, edicion y postproceso para generar variantes de clips desde una lista de prompts dentro de un flujo automatizado.
- Benchmarking de hardware de inferencia: las tablas publicadas de segundos por paso segun GPU y RAM permiten comparar configuraciones (RTX PRO 6000 con 264 GB, RTX 5090 con 60 GB o 256 GB simulados) y decidir la compra o el ridelo de maquinas, con datos medidos por el autor.
- Docencia y demostraciones tecnicas: el repositorio incluye videos de ejemplo y una comparativa lado a lado entre el wrapper original y el node pack, util para explicar tecnicas de fusion de kernels, cuantizacion y solapamiento de copias de pesos en un entorno de ComfyUI.
- Pruebas exploratorias en tarjetas de consumo: aunque es lento, un usuario con RTX 5090 de 32 GB y 60 GB de RAM puede generar un clip de 848x480 en unos 8 minutos, suficiente para validar ideas sin cluster.

## Benchmarks y rendimiento

El autor publica tiempos de inferencia, no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Se reproduce la tabla de rendimiento medida con pesos INT4-ConvRot, clips de 5 segundos con sonido y 16 pasos.

| GPU | Configuracion | Resolucion | Segundos por paso | Aceleracion |
|---|---|---|---|---|
| RTX PRO 6000 | Wrapper original | 848x480, 12,5 fps | 15,9 | 1x |
| RTX PRO 6000 | Wrapper + parche PRO 6000 + SageAttention | 848x480, 12,5 fps | 13,7 | 1,2x |
| RTX PRO 6000 | Node pack sin SageAttention | 848x480, 12,5 fps | 7,5 | 2,1x |
| RTX PRO 6000 | Node pack + SageAttention | 848x480, 12,5 fps | 6,0 | 2,6x |
| RTX PRO 6000 | Wrapper + parche + SageAttention (fuera de ComfyUI) | 896x512, 25 fps | 28,7 | 1x |
| RTX PRO 6000 | Node pack + SageAttention | 896x512, 25 fps | 15,8 | 1,8x |
| RTX PRO 6000 (96 GB) | Node pack + SageAttention | 1280x720, 25 fps | 43 (version 0.1.1) | no disponible |
| RTX 5090 (32 GB), PCIe 5.0 x8 | Node pack, 256 GB de RAM sin verificar (simulados) | 848x480, 12,5 fps | 8,7 | no disponible |
| RTX 5090 (32 GB), PCIe 5.0 x8 | Node pack, 256 GB de RAM sin verificar (simulados) | 896x512, 25 fps | 17 | no disponible |
| RTX 5090 (32 GB), PCIe 5.0 x8 | Node pack, 256 GB de RAM sin verificar (simulados) | 1280x720, 25 fps | 47 | no disponible |
| RTX 5090 (32 GB), SSD de 7 GB/s | Node pack, 60 GB de RAM | 848x480, 12,5 fps | 27 | no disponible |
| RTX 5090 (32 GB), SSD de 7 GB/s | Node pack, 60 GB de RAM | 896x512, 25 fps | 28 | no disponible |
| RTX 5090 (32 GB), SSD de 7 GB/s | Node pack, 60 GB de RAM | 1280x720, 25 fps | 53 | no disponible |

Otras cifras publicadas: un clip completo a 848x480 tarda 105 s en la RTX PRO 6000 (145 s en una instancia fresca de ComfyUI) y unos 8 minutos en una RTX 5090 con 60 GB de RAM. La diferencia numerica respecto al calculo en 16 bits es del 3,3 % por paso para video, ligeramente mejor que el 3,4 % del codigo INT4 original.

## Requisitos de hardware
- GPU NVIDIA obligatoria. Probado en RTX PRO 6000 (96 GB) y RTX 5090 (32 GB). No se ha probado en otras GPU ni en Windows.
- Espacio en disco: aproximadamente 305 GB.
- Memoria RAM: 256 GB para velocidad maxima. Con menos RAM funciona, pero la velocidad la limita el SSD: con 60 GB en una RTX 5090, el tiempo por paso pasa de 8,7 s a 27 s en 848x480.
- Comportamiento de memoria: los pesos de experto ocupan 219 GiB; lo que no cabe en VRAM ni en RAM se lee de disco en cada paso. El primer paso de cada sesion es lento porque los pesos se leen del disco.
- VRAM para 1280x720 a 25 fps: 28 GB libres; la version 0.1.2 corrige un agotamiento de VRAM en tarjetas de 32 GB.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, con la penalizacion de velocidad indicada (clip de 848x480 en unos 8 minutos con 60 GB de RAM).
- Despliegue: integrado en ComfyUI mediante node pack; no se mencionan vLLM, llama.cpp, Ollama ni TGI. SageAttention es una instalacion independiente que requiere CUDA toolkit.
- Entorno probado: Linux, Python 3.12, PyTorch 2.11 con CUDA 13.0 y Triton 3.6.

## Comparativa con modelos similares

| Modelo / solucion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magi2-ComfyUI-HmAI (node pack sobre MAGI-2 INT4) | 482B base; expertos de 219 GiB en INT4 | no disponible | 6,0 s/paso en RTX PRO 6000 a 848x480 | MAGI Model Community License v1.0 (solo no comercial) | Hugging Face y GitHub |
| ComfyUI-MAGI2Wrapper de mesmerlord (wrapper original) | 482B base | no disponible | 15,9 s/paso con parche y SageAttention: 13,7 s/paso | no disponible | GitHub |
| MAGI-2 de Sand AI (modelo base) | 482B | no disponible | no disponible | no disponible | Hugging Face (sand-ai/MAGI-2) |
| Magi2 + parche PRO 6000 de hibalos | 482B base | no disponible | 13,7 s/paso con SageAttention en RTX PRO 6000 a 848x480 | no disponible | GitHub |

No se dispone de informacion sobre modelos comparables de la misma categoria (generacion de video con audio de 482B) en la documentacion proporcionada, mas alla de las componentes del propio ecosistema de MAGI-2 y su wrapper original.

## Limitaciones y advertencias
- Licencia restrictiva: la MAGI Model Community License v1.0 permite solo uso no comercial e incluye una Acceptable Use Policy. El uso comercial requiere otro acuerdo no detallado en la informacion disponible.
- Estado alpha: el autor advierte de errores y cambios frecuentes.
- Duracion maxima probada: 5 segundos. No hay datos sobre clips mas largos.
- Solo funcionan los pesos INT4-ConvRot. Otras cuantizaciones o los pesos en 16 bits no estan soportados por este node pack.
- Fidelidad numerica: sesgo de cuantizacion de aproximadamente 3,3 % por paso frente al calculo en 16 bits para video.
- Pies de fotograma quemados: con imagen inicial o imagenes de referencia, los ultimos fotogramas podian saltar a esa imagen; el autor indica que esta corregido en la version 0.1.1. Afecta tambien al wrapper original.
- Agotamiento de VRAM a 1280x720 y 25 fps en tarjetas de 32 GB: corregido en la version 0.1.2.
- Pasos insuficientes producen imagenes borrosas o arrastradas: con 2 a 4 pasos los clips son blandos; se recomienda 16.
- Consumo de disco y RAM muy alto (unos 305 GB de disco y 256 GB de RAM recomendados); con 60 GB de RAM el SSD es el cuello de botella, no la GPU.
- El primer paso de cada sesion es lento por lectura de pesos desde disco.
- SageAttention es opcional pero requiere CUDA toolkit y una instalacion aparte; sin ella el paso tarda 7,5 s en lugar de 6,0 s.
- Windows no esta probado.
- La calidad del video y del audio generados no se puede evaluar con metricas objetivas en la informacion disponible; los riesgos de alucinacion visual o de audio sincronizado no estan documentados.
- No se detallan sesgos conocidos ni idiomas soportados para el audio.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI
- Node pack en GitHub: https://github.com/Hearmeman24/Magi2-ComfyUI-HmAI
- Instalacion y workflows: https://github.com/Hearmeman24/Magi2-ComfyUI-HmAI#install
- Issues del node pack: https://github.com/Hearmeman24/Magi2-ComfyUI-HmAI/issues
- Modelo base MAGI-2 de Sand AI: https://huggingface.co/sand-ai/MAGI-2
- Pesos INT4-ConvRot de mesmertech: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot
- Wrapper de ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Parche PRO 6000 y benchmark en GPU unica: https://github.com/hibalos/magi2-single-gpu-bench
- SageAttention: https://github.com/thu-ml/SageAttention
- FlashInfer (layout de kernels): https://github.com/flashinfer-ai/flashinfer
- Licencia: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI/blob/main/LICENSE
- Ejemplo comparativo lado a lado: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI/resolve/main/videos/side_by_side.mp4
- Ejemplo text-to-video 1: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI/resolve/main/videos/text_to_video_1.mp4
- Ejemplo text-to-video 2: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI/resolve/main/videos/text_to_video_2.mp4
- Ejemplo image-to-video a 896x512: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI/resolve/main/videos/image_to_video_896x512.mp4
- Ejemplo image-to-video a 848x480: https://huggingface.co/Hearmeman/Magi2-ComfyUI-HmAI/resolve/main/videos/image_to_video_848x480.mp4

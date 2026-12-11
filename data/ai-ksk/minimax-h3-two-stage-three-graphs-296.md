# AI-KSK/minimax-h3-two-stage-three-graphs-296

## Resumen

Este repositorio no contiene un modelo de IA en el sentido habitual, sino un paquete de tres flujos de trabajo (workflows) de ComfyUI exportados para el modelo de generacion de video y audio MiniMax H3. El autor, AI-KSK, los publica como material complementario del episodio 296 de su tutorial en video. Los tres grafos comparten una misma estructura de dos pasadas: una primera inferencia a baja resolucion, un upscaling latente 3D aprendido, la reconstruccion del condicionamiento en alta resolucion y una pasada final de refinamiento con bajo nivel de ruido.

El repositorio tiene 0 GB de tamano, cero descargas y cero likes en el momento de la consulta, y no incluye pesos del modelo, ficheros LoRA ni medios de entrada: solo los JSON de los grafos, tres imagenes promocionales y un manifiesto SHA256. El autor indica explicitamente que no se ha ejecutado ninguna inferencia para este paquete, por lo que no hay tiempos, cifras de VRAM ni comparativas de calidad visual.

La relevancia es, por tanto, documental y practica para quien ya disponga de MiniMax H3 en ComfyUI: los grafos muestran cadenas de samplers personalizados, valores concretos de sigma shift, tamanos de lienzo y referencias a nodos custom que no aparecen en los ejemplos habituales. No es un modelo descargable ni evaluable de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene grafos de ComfyUI para MiniMax H3, no pesos del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | los grafos referencian pesos int8 (convrot), nvfp4_awq, fp16 y fp32, pero no se incluyen en el repositorio |
| Idiomas soportados | no disponible (los nombres de fichero estan en chino e ingles) |
| Licencia | no disponible |
| Formato de pesos | no se incluyen pesos; los grafos son ficheros JSON de ComfyUI |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura ni entrenamiento del modelo subyacente, porque el repositorio no contiene el modelo. Lo que si se documenta es la topologia de los grafos: los tres usan `SamplerCustomAdvanced` con `KSamplerSelect` en modo `euler`, `BasicScheduler` en modo `simple` y `SplitSigmas`, en lugar de un KSampler estandar. El grafo 01 emplea 8 pasos con denoise 1 y particion de sigmas en el paso 4; el grafo 02 usa 4 pasos con denoise 0,65 y un `H3SigmaRefiner` con `extra_steps=1`, inicio 0,7, fin 0 y programacion coseno; el grafo 03 vuelve a 8 pasos con denoise 1 y particion en el paso 4.

Los grafos referencian un text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, VAE de video y audio separados, y un upscaler latente 3D aprendido con escala 2 en fp16 sobre CUDA. El sigma shift configurado es 12 para video y 3 para audio. Los nodos custom requeridos incluyen `MiniMaxH3ImageToVideo`, `MiniMaxH3ReferenceToVideo`, `MiniMaxH3SigmaShift`, `H3SigmaRefiner`, `MinimaxH3LatentUpscalerNode3D`, `H3InjectVideoLatent` y `MiniMaxH3NativeAudioLock`. El autor advierte que la mera referencia a estos nodos no garantiza versiones instaladas, hashes, licencias ni soporte de GPU.

## Capacidades

- Generacion de video a partir de texto, con control opcional de primer fotograma, ultimo fotograma o ambos (grafo 01, FL2VA).
- Repintado (repaint) de video existente en dos etapas hasta alta definicion, preservando movimiento, identidad, composicion y movimiento de camara segun el prompt guardado (grafo 02).
- Generacion de video con multiples imagenes de referencia: el grafo 03 conecta cinco imagenes a `ref_image_0..4`, con un sexto hueco presente pero sin conectar.
- Generacion de audio nativo sincronizado, con bloqueo de audio original mediante `MiniMaxH3NativeAudioLock` en el grafo de repintado.
- Upscaling latente 3D aprendido con factor 2 para pasar de la etapa 1 a la etapa 2.
- Salida de video a 24 fps en formato mp4 h264 con crf 19 en el grafo 02.
- No hay evidencia de soporte de tool calling, agentes ni razonamiento multi-paso: son grafos de generacion multimedia, no de lenguaje.

## Casos de uso

- Prototipado de pipelines texto-a-video con control de primer y ultimo fotograma: el grafo 01 permite desconectar ambas entradas para texto-a-video puro, mantener una para image-to-video o ambas para FL2VA, con lienzo de etapa 1 de 544x960 y etapa 2 de 1088x1920 en formato 9:16.
- Restauracion o mejora de clips existentes: el grafo 02 toma un clip fuente de 0 a 5 segundos a 24 fps, lo procesa sobre un lienzo base de 1344x768 y 124 fotogramas, y produce un mp4 con el audio original preservado.
- Generacion de video con consistencia de personaje o producto: el grafo 03 acepta hasta cinco imagenes de referencia simultaneas, util para mantener identidad visual en anuncios o contenido de marca.
- Creacion de contenido vertical para redes: la seleccion de resolucion 9:16 a 0,5 MP con multiplo de 32 esta preconfigurada para formatos de movil.
- Integracion de audio sincronizado en produccion de video corto: el bloqueo de audio nativo evita desincronizacion al repintar el video.
- Base de aprendizaje para disenar grafos propios en ComfyUI: los valores de sigma shift (12/3), las cadenas de sampler y los nodos custom documentados sirven como referencia para quien construya sus propios flujos sobre MiniMax H3.
- Automatizacion por lotes de repintado: al ser JSON, los grafos se pueden versionar y parametrizar en scripts, aunque el autor no aporta utilidades para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se ejecuto ninguna inferencia para este paquete: no hay render, ni tiempos, ni cifras de VRAM, ni comparacion de calidad visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no aporta cifras y no se ejecuto ninguna prueba.
- GPU recomendadas: no disponible. Los grafos usan fp16 sobre CUDA para el upscaler latente y referencian pesos en int8, nvfp4_awq, fp16 y fp32, lo que sugiere requisitos elevados, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada. El text encoder referenciado es de 32B en nvfp4_awq, lo que en la practica exige memoria muy superior a la de una GPU de consumo tipica, pero es una inferencia, no un dato del repositorio.
- Opciones de despliegue: ComfyUI con los nodos custom listados (`MiniMaxH3ImageToVideo`, `MiniMaxH3ReferenceToVideo`, `MiniMaxH3SigmaShift`, `H3SigmaRefiner`, `MinimaxH3LatentUpscalerNode3D`, `H3InjectVideoLatent`, `MiniMaxH3NativeAudioLock`, ademas de `SamplerCustomAdvanced`, `KSamplerSelect`, `BasicScheduler` y `SplitSigmas`). No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/minimax-h3-two-stage-three-graphs-296 | no disponible (no incluye pesos) | no disponible | sin benchmarks | no disponible | repositorio de grafos, 0 descargas |
| MiniMax H3 (modelo base) | no disponible en esta informacion | no disponible | no disponible | no disponible | referenciado por los grafos, no incluido |
| Alternativas de generacion de video texto-a-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos, LoRA ni medios de entrada: es solo un paquete de grafos y portadas.
- No se ha ejecutado inferencia alguna, por lo que no hay evidencia de que los grafos funcionen tal cual en un entorno distinto al del autor.
- Las dependencias de nodos custom no estan fijadas en version ni hash; pueden romperse o comportarse distinto segun la instalacion.
- El grafo 02 tiene un prefijo de fichero de salida que aun dice FL2VA, un resto de nomenclatura que no implica que sea un generador de primer/ultimo fotograma.
- El grafo 03 tiene una nota interna que nombra un modelo base y un LoRA de 4 pasos distintos de los que realmente cargan los nodos; el README prioriza el estado guardado, pero conviene revisarlo antes de usar.
- Los metadatos de previsualizacion VHS incrustados en el grafo 02 apuntan a una ejecucion historica en la nube del autor; no tienen efecto en tiempo de ejecucion ni son credenciales, pero conviene eliminarlos antes de publicar derivados.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial es posible.
- Los prompts e imagenes de ejemplo son contenido de demostracion, no resultados medidos.
- Las notas Markdown internas de los grafos describen comportamientos de aceleracion previstos; deben tratarse como notas del autor, no como resultados verificados.
- No hay informacion sobre sesgos, alucinacion o limitaciones linguisticas del modelo subyacente en la documentacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-two-stage-three-graphs-296
- Tutorial en YouTube: https://youtu.be/WKGrtR3p_0U
- Version en Bilibili: https://www.bilibili.com/video/BV1Bw8w6yEko/

# apple/FastFrames-L

## Resumen

FastFrames-L es un modelo de generacion de video texto-a-video desarrollado por Apple, presentado en el articulo *FastFrames: Video Generation at Interactive Latency* (arXiv:2611.23226). Se trata de un modelo de difusion de video autorregresivo y de dos pasos que genera video a 480p con latencia interactiva, es decir, con tiempos de inferencia del orden de decenas de milisegundos por fotograma en lugar de los segundos o minutos habituales en los modelos de difusion de video convencionales.

La version L parte del modelo Wan2.1-14B, con 14.000 millones de parametros, que se destila primero en un modelo causal de dos pasos siguiendo la receta Causal Forcing++, y despues se le anaden un decodificador de pixeles y una red de refinamiento de KV cache. Apple libera tambien una version menor, FastFrames-S (1,3B), basada en Causal Forcing++, y una version optimizada de LingBot 1,3B para control de camara condicionado.

El modelo es relevante porque ataca uno de los cuellos de botella practicos de la generacion de video: la latencia. Al reducir la generacion a dos evaluaciones del DiT por fotograma y mantener una cache KV autoregresiva, permite casos de uso interactivos (control de camara, previsualizacion en tiempo real) que los modelos de difusion tradicionales no pueden ofrecer. La licencia es Apple AMLR, con componentes de LingBot bajo CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video autorregresiva causal con DiT de dos pasos, decodificador de pixeles y red de refinamiento de KV |
| Parametros totales | 14B (heredados de Wan2.1-14B, con cabezas adicionales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (genera 81 fotogramas por secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las prompts de ejemplo estan en ingles) |
| Licencia | apple-amlr (componentes LingBot bajo CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors |
| Resolucion de salida | 832 × 480, 81 fotogramas a 16 fps |
| Modelo base | Wan-AI/Wan2.1-T2V-14B |
| Tamano del repositorio | 173,5 GB |

## Arquitectura y entrenamiento

FastFrames-L es un modelo de difusion de video autorregresivo que genera fotogramas de forma causal, manteniendo una cache KV entre fotogramas. La innovacion central es la reduccion a dos pasos de difusion por fotograma (evaluaciones del DiT en t=1000 y t=833), lo que rebaja drasticamente el coste computacional frente a los 20-50 pasos tipicos de los modelos de difusion de video. A esto se suman un decodificador de pixeles rapido (0,9 ms por llamada en FastFrames-S) y una red de refinamiento de KV (2,2 ms) que mantiene la coherencia temporal.

El entrenamiento parte de Wan2.1-14B. Primero se destila en un modelo causal de dos pasos siguiendo la receta Causal Forcing++, que produce un profesor causal entrenado sobre latentes generados por Wan2.1-14B. Despues se aplica destilacion por consistencia y destilacion DMD, y finalmente se entrenan el decodificador de pixeles y la red de refinamiento de KV. Apple libera todos los checkpoints intermedios: profesor causal, modelo destilado por consistencia, modelo destilado por DMD y generador final con sus modulos auxiliares. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de video texto-a-video a 832 × 480 y 81 fotogramas a 16 fps.
- Generacion autorregresiva con cache KV, lo que permite coherencia temporal entre fotogramas.
- Generacion en dos pasos de difusion, con latencia interactiva (del orden de decenas de milisegundos por fotograma en la version S).
- Integracion con LingBot 1,3B optimizado para control de camara condicionado y demo interactiva.
- Soporte de semilla fija para reproducibilidad (`--seed`).
- Generacion por lotes de conjuntos de videos (script `generate_project_page.py`).
- Evaluacion reproducible en VBench (Quality / Semantic / Total).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Previsualizacion interactiva de video: gracias a la generacion en dos pasos y a la cache KV, el modelo permite iterar sobre prompts y semillas con una latencia compatible con flujos de trabajo interactivos, algo inviable con difusion de 20-50 pasos.
- Control de camara en tiempo real: la integracion con LingBot 1,3B optimizado (16x mas rapido que el oficial) permite demos de camara condicionada fluidas, utiles para prototipado de planos en preproduccion audiovisual.
- Generacion de clips de storyboard: con salidas de 81 fotogramas a 16 fps (unos 5 segundos), el modelo sirve para producir borradores de escenas a partir de descripciones textuales en pipelines de previsualizacion.
- Investigacion en destilacion de modelos de difusion: al liberar los checkpoints intermedios (profesor causal, consistencia, DMD), el modelo es una base para estudiar tecnicas de aceleracion y destilacion en video.
- Evaluacion comparativa en VBench: los scripts de evaluacion permiten reproducir las puntuaciones Quality/Semantic/Total y comparar con otros generadores de video.
- Generacion por lotes de material de demostracion: el script `generate_project_page.py` permite producir conjuntos de mas de 20 videos de forma automatizada para catalogos o paginas de proyecto.
- Prototipado de efectos visuales: la baja latencia facilita la exploracion de variaciones de un plano antes de renderizar la version final con un modelo de mayor calidad.

## Benchmarks y rendimiento

La model card no incluye una tabla de resultados numericos de benchmarks en la informacion proporcionada, aunque remite a la Tabla 1 del articulo para las puntuaciones de VBench (Quality / Semantic / Total) y ofrece un perfilado de latencia para FastFrames-S:

| Componente (FastFrames-S, 1 GPU, 480p) | Llamadas | Latencia por llamada | Latencia total |
|---|---:|---:|---:|
| Evaluacion DiT, t=1000 | 1 | 16,1 ms | 16,1 ms |
| Evaluacion DiT, t=833 | 1 | 16,2 ms | 16,2 ms |
| Refinamiento KV | 1 | 2,2 ms | 2,2 ms |
| Decodificador de pixeles | 1 | 0,9 ms | 0,9 ms |
| **Total** | | | **35,4 ms** (articulo: 36 ms) |

No se han publicado en la informacion disponible resultados numericos de VBench ni de otros benchmarks para FastFrames-L.

## Requisitos de hardware

- Entorno: Linux x86-64 con GPU NVIDIA y driver compatible con CUDA 12.8.
- El repositorio ocupa 173,5 GB, por lo que se necesita espacio en disco suficiente para los pesos y los checkpoints intermedios.
- Para FastFrames-S el perfilado se hace con 1 GPU; para FastFrames-L el script de benchmark usa `--gpus 8`, lo que sugiere que la version de 14B requiere multiples GPU para inferencia comoda.
- No se especifica la VRAM exacta necesaria para FastFrames-L; dado el tamano (14B) y el formato safetensors, es previsible que no quepa en GPU de consumo en precision completa.
- Opciones de despliegue: el repositorio oficial usa `uv sync` y scripts propios (`scripts/generate.py`, `evaluation/latency/benchmark.py`, `apps/lingbot/demo.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: para FastFrames-S se reportan 35,4 ms totales por fotograma con cache KV completa en 1 GPU; no se proporcionan cifras de throughput para FastFrames-L.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / salida | Enfoque | Licencia |
|---|---|---|---|---|
| FastFrames-L | 14B | 832 × 480, 81 frames, 16 fps | Difusion causal de dos pasos, autorregresiva | apple-amlr |
| FastFrames-S | 1,3B | 480p | Difusion causal de dos pasos sobre Causal Forcing++ | apple-amlr |
| Wan2.1-T2V-14B | 14B | no disponible en la informacion | Difusion texto-a-video (modelo base) | no disponible en la informacion |

La informacion disponible no permite comparar rendimiento numerico con alternativas como Wan2.1 original u otros generadores de video; solo se indica que FastFrames-L se destila a partir de Wan2.1-14B y que la version S alcanza 36 ms por fotograma.

## Limitaciones y advertencias

- La licencia apple-amlr no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Los componentes derivados de LingBot-World v2 (codigo y pesos) estan bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esas partes.
- No se documentan los idiomas soportados; los ejemplos de la model card estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- No se publican datos sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento.
- Como todo modelo generativo, existe riesgo de alucinacion visual y de artefactos en escenas complejas; la generacion en solo dos pasos de difusion puede reducir la calidad frente a modelos con mas pasos.
- La ventana de generacion es fija (81 fotogramas a 16 fps, unos 5 segundos); no se documenta soporte para videos mas largos.
- El requisito de CUDA 12.8 y de multiples GPU para la version L limita su despliegue en entornos sin hardware NVIDIA reciente.
- No se documentan cuantizaciones oficiales, lo que dificulta el despliegue en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apple/FastFrames-L
- Modelo FastFrames-S: https://huggingface.co/apple/FastFrames-S
- Pagina del proyecto: https://apple-aiml-research.github.io/ml-fastframes/
- Articulo arXiv: https://arxiv.org/abs/2611.23226
- Demo comunitaria en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/FastFrames-L
- Repositorio de codigo: https://github.com/apple-aiml-research/ml-fastframes
- Guia de instalacion y checkpoints: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/installation.md#checkpoints
- Guia de inferencia y perfilado: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/inference.md
- Guia de LingBot: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/lingbot.md
- Guia de entrenamiento: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/training.md
- Licencia Apple Sample Code: https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE
- Licencia LingBot: https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE_LINGBOT
- Agradecimientos: https://github.com/apple-aiml-research/ml-fastframes/blob/main/ACKNOWLEDGEMENTS
- Wan2.1: https://github.com/Wan-Video/Wan2.1
- Self-Forcing: https://github.com/guandeh17/Self-Forcing
- Causal Forcing++: https://github.com/thu-ml/Causal-Forcing

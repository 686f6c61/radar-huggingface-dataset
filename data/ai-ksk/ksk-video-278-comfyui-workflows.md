# AI-KSK/ksk-video-278-comfyui-workflows

## Resumen

AI-KSK/ksk-video-278-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI correspondiente al episodio 278 de la serie AI-KSK. No contiene un modelo entrenado ni pesos propios: redistribuye dos grafos JSON de 12 nodos cada uno para generacion text-to-image con los modelos Ideogram 4 (variantes FAST e Instant) en cuantizacion INT8, junto con seis imagenes de portada generadas en la ejecucion registrada.

El repositorio resuelve un problema de reproducibilidad en pipelines de generacion de imagen: documenta la configuracion exacta (nodos, sampler, pasos, CFG, resolucion) que el autor ejecuto realmente, incluyendo los ajustes que fallaron, en lugar de presentar un grafo "limpio" reconstruido. Es relevante para desarrolladores que integran ComfyUI con modelos de tercera parte y necesitan una referencia funcional de cableado para Ideogram 4 con cuantizacion INT8.

Los grafos emplean `qwen3vl_8b_fp8_scaled` como codificador de texto (tipo `ideogram4`), `flux2-vae` como VAE, sampler `euler` con scheduler `normal`, CFG 1, latente `EmptySD3LatentImage` de 2048x880 y el nodo `Ideogram4PromptBuilderKJ` habilitado. La variante FAST usa `Ideogram4-fast_int8-convrot-simple` a 20 pasos; la variante Instant usa el checkpoint equivalente `Ideogram4-instant_int8-convrot-simple`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows; los modelos referenciados son de tercera parte) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (checkpoints referenciados con sufijo `int8-convrot-simple`); FP8 escalado en el codificador de texto `qwen3vl_8b_fp8_scaled` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` en los metadatos de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0 segun la model card |
| Formato de pesos | No aplica (el repositorio no incluye pesos); los grafos referencian archivos `.safetensors` externos |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado. Su contenido son dos grafos de ComfyUI exportados en JSON, con 12 nodos cada uno, que cablean modelos de imagen de tercera parte: Ideogram 4 (variantes FAST e Instant), FLUX VAE y Qwen3-VL 8B en FP8 escalado como codificador de texto. La model card indica explicitamente que AI-KSK no entreno los modelos, no redistribuye sus pesos y no reclama autoria sobre ellos; lo que aporta el repositorio es el cableado, los ajustes y el registro de lo que fallo.

La composicion de nodos de los grafos analizados es: `CLIPTextEncode` x4, `CLIPLoader` x2, `VAELoader` x2, `VAEDecode` x2, `SaveImage` x2 y `EmptySD3LatentImage` x2. Ambos grafos comparten configuracion: sampler `euler`, scheduler `normal`, CFG 1, resolucion de latente 2048x880 y el nodo `Ideogram4PromptBuilderKJ` habilitado. La diferencia entre las dos variantes es el checkpoint de Ideogram 4 empleado (FAST a 20 pasos frente a Instant) y el archivo de grafo correspondiente (`KJ结构化提示_FAST单模型.json` y `KJ结构化提示_Instant单模型.json`).

## Capacidades

- Generacion text-to-image con los modelos Ideogram 4 en cuantizacion INT8, en resolucion 2048x880.
- Construccion de prompts estructurados mediante el nodo `Ideogram4PromptBuilderKJ` de ComfyUI-KJNodes.
- Dos rutas de inferencia alternativas: FAST (20 pasos) e Instant, cada una con su propio grafo.
- Salida en imagenes PNG mediante nodos `SaveImage`.
- Ejecucion reproducible de una configuracion concreta: los grafos conservan el layout original de nodos y los ajustes tal como se ejecutaron.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio propias; el codificador de texto Qwen3-VL se usa unicamente como encoder de prompts dentro del grafo de imagen.

## Casos de uso

- Generacion de imagenes con Ideogram 4 en local: cargar el grafo FAST o Instant en ComfyUI, apuntar los loaders a los checkpoints INT8 y ejecutar para obtener imagenes de 2048x880 con prompts estructurados.
- Reproduccion de resultados publicados: los seis archivos de portada del repositorio son frames de la ejecucion registrada, de modo que un desarrollador puede fijar la misma semilla y configuracion para comparar su salida con la del autor.
- Base para pipelines de imagen por lotes: los grafos de 12 nodos son una referencia de cableado minima (un solo modelo, sin pares HIGH/LOW) que se puede integrar en scripts de ComfyUI o en colas de trabajo automatizadas.
- Depuracion de entornos ComfyUI: el repositorio documenta el fallo mas comun (loaders que resuelven pesos por nombre de archivo exacto) y sirve como caso de prueba para validar instalaciones de ComfyUI-KJNodes y versiones de ComfyUI.
- Evaluacion comparativa de cuantizacion INT8: al disponer de dos variantes (FAST e Instant) con la misma configuracion base, permite comparar calidad y coste de pasos en un mismo entorno.
- Punto de partida para prompts estructurados con `Ideogram4PromptBuilderKJ`: util para equipos que quieran adoptar la construccion de prompts por campos en lugar de texto libre en flujos text-to-image.
- Ejecucion en la nube sin instalacion local: las copias en RunningHub enlazadas en la model card permiten lanzar el mismo grafo sin montar ComfyUI ni descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los grafos referencian un codificador de texto Qwen3-VL 8B en FP8 escalado y checkpoints de Ideogram 4 en INT8, pero el repositorio no publica medidas de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. La resolucion de trabajo (2048x880) y el codificador de 8B sugieren requisitos elevados, pero no hay datos confirmados en el repositorio.
- Opciones de despliegue: ComfyUI (build reciente) con la extension ComfyUI-KJNodes; tambien ejecutable en RunningHub mediante las copias enlazadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de grafo.
- Latencia y throughput: no disponibles; la model card declina publicar cifras sin parametros de hardware y ajustes.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un conjunto de workflows para Ideogram 4 y FLUX; no se proporcionan datos de modelos comparables ni metricas que permitan una comparativa con alternativas.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto: si los archivos locales se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es el motivo de fallo mas frecuente segun la model card.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados (Ideogram 4, FLUX VAE, Qwen3-VL) son de tercera parte y se rigen por sus propias licencias, que deben revisarse antes de uso comercial.
- La licencia declarada en Hugging Face es `other`, mientras que la model card atribuye Apache-2.0 solo al contenido del repositorio (grafos y notas); conviene verificar los terminos aplicables a cada componente.
- El repositorio esta orientado a un unico idioma (`en`) y a un caso de uso concreto (text-to-image con prompts estructurados); no cubre otras modalidades.
- No hay benchmarks ni cifras de rendimiento publicadas, por lo que no es posible estimar coste o latencia sin medir en el entorno propio.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte del contenido tecnico del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-278-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-278-comfyui-workflows
- Civitai, KJ Structured Prompt FAST Single Model (Episode 278): https://civitai.com/models/3051744
- Civitai, KJ Structured Prompt Instant Single Model (Episode 278): https://civitai.com/models/3051746
- RunningHub, copia ejecutable 1: https://www.runninghub.ai/post/2078109820451917826?inviteCode=rh-v1111
- RunningHub, copia ejecutable 2: https://www.runninghub.ai/post/2078111827801100289?inviteCode=rh-v1111
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1BJNd6vE27/
- Tutorial en YouTube: https://www.youtube.com/watch?v=g7HXab6m4Ys

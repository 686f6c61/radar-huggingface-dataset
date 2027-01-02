# BobSomebody/PatchedLoras

## Resumen
PatchedLoras es un repositorio de adaptadores LoRA parcheados para funcionar como MLP energy patches sobre el modelo base TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches. Lo publica el usuario BobSomebody en Hugging Face y se distribuye bajo licencia WTFPL, con la librería diffusers y un pipeline de image-text-to-video. El repositorio ocupa 2,2 GB y agrupa decenas de LoRAs procedentes de Civitai/CivArchive, reempaquetados mediante el script resize_lora.py indicado por el autor del modelo base.

El propósito declarado es que estos LoRAs funcionen como parches de energía en las capas MLP del modelo base, de modo que puedan aplicarse sobre un pipeline de generación de vídeo a partir de imagen y texto. No es un modelo generativo independiente, sino un conjunto de adaptadores que modifican el comportamiento de un modelo subyacente. El repositorio está marcado como no apto para todo público y contiene material NSFW, por lo que su uso queda restringido a adultos.

Su relevancia actual es acotada: no hay datos de arquitectura del modelo base, ni de parámetros, ni de evaluación de calidad. Además, la ficha se publica en 2026 con cero descargas y ocho likes, lo que indica un proyecto de nicho con poca validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (LoRA sobre modelo base TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches; arquitectura del base no disponible) |
| Parámetros totales | no disponible (tamaño del repo: 2,2 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | WTFPL |
| Formato de pesos | no disponible (librería declarada: diffusers) |

## Arquitectura y entrenamiento
No hay información pública sobre la arquitectura del modelo base ni sobre el proceso de entrenamiento de los LoRAs. El autor indica que los adaptadores fueron «patcheados» con el script resize_lora.py publicado en la página del modelo base, con el objetivo de que operen como MLP energy patches. No se especifica si los LoRAs originales provienen de modelos de difusión para imagen, vídeo o audio, ni se detalla el rango, el tamaño de las matrices LoRA o las capas objetivo tras el redimensionado.

Tampoco consta el dataset de entrenamiento de cada LoRA, número de tokens o pasos, ni si hubo técnicas de alineado como RLHF o DPO. La única referencia operativa es la lista de LoRAs incluidos, cada uno con su enlace a Civitai o CivArchive y el nombre de archivo correspondiente.

## Capacidades
- Generación de vídeo condicionada por imagen y texto mediante pipelines diffusers (pipeline declarado: image-text-to-video).
- Aplicación de parches de energía en capas MLP sobre el modelo base, según la descripción del autor.
- Combinación de LoRAs individuales para modificar estilo, movimiento, expresiones o contenido del vídeo.
- Compatibilidad declarada con el conjunto de energía MMH3_Sulphur3Eros tras el redimensionado con resize_lora.py.
- Contenido orientado a adultos (NSFW), incluido contenido explícito.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible.
- Capacidades de visión o audio: no documentadas de forma independiente; el pipeline es image-text-to-video.

## Casos de uso
- Investigación sobre LoRA patching: estudiar cómo el redimensionado de adaptadores cambia su efecto cuando se usan como parches de energía en capas MLP, comparando resultados con los LoRAs originales.
- Evaluación de pipelines image-text-to-video: probar combinaciones de adaptadores sobre el modelo base para medir estabilidad, coherencia temporal y fidelidad a la imagen de referencia.
- Reproducción de estilos de creadores: aplicar LoRAs concretos (por ejemplo, los de estilo fotorrealista tipo «InstaPic Ultrareal») para replicar una estética determinada en vídeo generado.
- Control de movimiento: usar adaptadores orientados a movimiento (por ejemplo, «Better Human Motion H3» o «HotDanceLora») para dirigir la cinemática de un clip generado.
- Desarrollo de herramientas de gestión de LoRAs: indexar y comprobar la compatibilidad de decenas de adaptadores reunidos en un solo repositorio de 2,2 GB.
- Documentación de artefactos de terceros: mantener trazabilidad entre cada archivo del repositorio y su página original en Civitai/CivArchive.
- Prototipado de contenido para adultos: generación de vídeo NSFW en entornos controlados y con verificación de edad, conforme a la advertencia del propio repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio solo ocupa 2,2 GB de puntuación de LoRAs; el pico de memoria lo determina el modelo base, cuyas especificaciones no se han publicado.
- GPU recomendadas: no disponible. Dependerá del modelo base y de la resolución y duración del vídeo generado.
- Encaje en GPU de consumo: no se puede confirmar sin datos del modelo base; los adaptadores por sí solos (2,2 GB) no requieren VRAM significativa adicional.
- Opciones de despliegue: librería diffusers (declarada por el autor). No consta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BobSomebody/PatchedLoras | Colección de LoRAs para image-text-to-video | 2,2 GB (repo) | no disponible | WTFPL | Hugging Face, 0 descargas |
| TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches | Modelo base con parches de energía | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros repositorios de adaptadores patcheados directamente comparables.

## Limitaciones y advertencias
- Contenido NSFW: el repositorio está etiquetado como no apto para todo público y exige mayoría de edad; su descarga o uso quedan bajo responsabilidad del usuario.
- Licencia WTFPL: permite prácticamente cualquier uso, pero no ofrece garantías; conviene revisar las condiciones de las obras originales en Civitai/CArchivade antes de redistribuir.
- Procedencia de terceros: los LoRAs provienen de páginas externas de Civitai/CArchivade; sus licencias y condiciones individuales no se detallan en el repositorio.
- Falta de especificaciones: no hay datos de arquitectura, parámetros ni contexto del modelo base, lo que dificulta la reproducibilidad.
- Riesgo de compatibilidad: los parches dependen del script resize_lora.py y del modelo base; cambios de versión en el base pueden invalidar los adaptadores.
- Evaluación inexistente: cero descargas y sin benchmarks publicados; no hay evidencia independiente de calidad o estabilidad.
- Idioma: solo inglés declarado en metadatos.
- Alucinación y sesgos: no hay información sobre evaluación de sesgos ni de calidad de generación para este repositorio.

## Enlaces
- https://huggingface.co/BobSomebody/PatchedLoras
- https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- https://civitai.red/models/2993800/ahegao-precision-minimax-h3-ref2va
- https://civitai.red/models/3031553/anal-minimax
- https://civitai.red/models/1452829/bbc-ride
- https://civitai.red/models/3076698/bbc-snowbunny-minimax-h3
- https://civitai.red/models/2829335/beanflk-masturbation-and-finger-insertion-audio
- https://civitai.red/models/3087830/better-blowjob-audio-minimax-h3
- https://civitai.com/models/2734359/better-human-motion-h3ltx-25
- https://civitai.red/models/2905434/blackedraw-style-doggystyle-pronebone-minimax-h3-ref2va
- https://civitai.red/models/2938209/blacked-style-cowgirl-pose-minimax-h3-ref2va
- https://civitai.red/models/3045872/blowjob-ass-up-101-h3
- https://civitai.red/models/3065575/blowjob-face-mossminimax
- https://civitai.red/models/2893432/blowjob-wearing-thong-h3
- https://civitai.red/models/1494990/blowjobs-bbc
- https://civitai.red/models/2891879/climax-loras-pack-h3-minimax
- https://civitai.red/models/3031433/cum-slut-minimax
- https://civitai.red/models/2909696/double-penetration-by-funphantom
- https://civitai.red/models/2999645/down-blouse-101-h3
- https://civitai.red/models/1811313/dr34ml4y-all-in-one-nsfw-h3wanltx2
- https://civitai.red/models/3045690/expressionsxref2va
- https://civitai.red/models/2997416/extreme-close-up-anal-and-vaginal-minimaxh3
- https://civitai.red/models/1667001/front-doggystyle
- https://civitai.red/models/1406452/groping-loras-pack-il-or-shrekman-hentai-loras
- https://civitai.red/models/2902567/h3-jiggle-walk
- https://civitai.red/models/3018036/hair-pulling-h3-101
- https://civitai.red/models/3060078/hip-grinding-h3
- https://civitai.red/models/2834417/hmnsfw-aio-sex-lora
- https://civitai.red/models/2964434/hotdancelora-h3-t2vai2varef2va
- https://civitai.red/models/2836640/icy-twerk-pro-max
- https://civitai.com/models/2168120/instapic-ultrareal-the-authentic-social-media-lora-igtiktok-or-realism-flux-or-zit-or-flux-2-klein-or-krea2-or-minimax
- https://civitai.red/models/2909163/minimax-cumshot
- https://civitai.com/models/2890588/minimax-h3-cinematic-v2
- https://civitai.red/models/3054468/minimax-h3-image-real-pussy
- https://civitai.red/models/2814217/minimax-h3-ltx-23-misticnsfw-aio-10eros
- https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- https://civitai.red/models/2904444/minimax-h3-thumbinbutt-i2v
- https://civitai.red/models/3100087/minimax-h3-ultimate-xxx-spoona
- https://civitai.com/models/3014078/mmh3-realism-slider
- https://civitai.red/models/3055079/mmh3-st-real-big-penis
- https://civitai.red/models/2856

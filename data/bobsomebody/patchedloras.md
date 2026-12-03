# BobSomebody/PatchedLoras

## Resumen

PatchedLoras es una colección de adaptadores LoRA publicada por el usuario BobSomebody en Hugging Face, pensada para funcionar como "MLP Energy Patches" sobre el modelo base TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches. No se trata de un modelo de lenguaje entrenado desde cero, sino de un conjunto de parches de bajo rango que modifican el comportamiento del modelo base al que acompañan. El repositorio ocupa 0,6 GB y está etiquetado únicamente en inglés.

La relevancia de esta publicación es acotada y muy específica: los LoRA han sido reajustados con el script `resize_lora.py` proporcionado por TenStrip para que encajen en la arquitectura del modelo base MMH3_Sulphur3Eros. El autor indica que los adaptadores provienen de modelos publicados en Civitai (mayoritariamente contenido para generación de imagen o vídeo) y que su función es ampliar las capacidades del modelo base, no sustituirlo.

La model card incluye un aviso explícito de contenido NSFW y restringe el uso a personas mayores de edad. No se documentan parámetros, contexto, datos de entrenamiento ni benchmarks, por lo que la ficha se limita a reflejar lo que el autor declara y marca como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptadores LoRA sobre modelo base; arquitectura del base no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | WTFPL |
| Formato de pesos | no disponible (repo de 0,6 GB; el autor no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ni de los adaptadores. Por la naturaleza declarada (LoRA como "MLP Energy Patches") y por el uso del script `resize_lora.py`, se trata de adaptadores de bajo rango que han sido redimensionados para coincidir con las dimensiones de las capas del modelo base TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches. El autor no indica rango, alpha, capas objetivo ni hiperparámetros de entrenamiento.

No hay información sobre el dataset de entrenamiento, el número de tokens, ni sobre procesos de RLHF, DPO o ajuste supervisado. Los LoRA originales proceden de publicaciones de Civitai (packs de estilo y contenido para generación visual), y el trabajo de BobSomebody consiste en parchearlos para que sean compatibles con el modelo base citado. No se documenta ninguna innovación técnica adicional.

## Capacidades

- Modificación del comportamiento del modelo base MMH3_Sulphur3Eros mediante parches LoRA de tipo MLP energy.
- Aplicación de estilos y conceptos heredados de los LoRA originales de Civitai listados en la model card.
- Compatibilidad declarada exclusivamente con el modelo base TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Ajuste de estilo sobre el modelo base: aplicar los parches LoRA para reproducir los estilos visuales o conceptuales de los packs originales de Civitai sobre MMH3_Sulphur3Eros, sin reentrenar el modelo completo.
- Experimentación con parches MLP energy: investigadores que trabajen con la técnica de energy patches pueden usar este repo como ejemplo de adaptadores redimensionados con `resize_lora.py`.
- Reproducción de resultados de la comunidad: usuarios que ya trabajan con el modelo base de TenStrip pueden incorporar estos LoRA para replicar configuraciones publicadas en Civitai.
- Composición de múltiples LoRA: al ser adaptadores independientes, permiten combinar varios estilos sobre el mismo modelo base, siempre que la VRAM lo permita.
- Pruebas de compatibilidad de LoRA: útil para verificar el comportamiento de adaptadores redimensionados frente a los originales en un pipeline de inferencia.
- Investigación sobre contenido NSFW controlado: en entornos de investigación con acceso restringido y verificación de edad, para estudiar el efecto de adaptadores de bajo rango en la generación de contenido para adultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende enteramente del modelo base, que no está caracterizado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el autor no menciona vLLM, llama.cpp, Ollama, TGI ni Diffusers).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BobSomebody/PatchedLoras | Colección de LoRA | no disponible | no disponible | WTFPL | Hugging Face |
| TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches | Modelo base con parches | no disponible | no disponible | no disponible | Hugging Face |
| LoRA originales de Civitai (Climax, SexGod, etc.) | Adaptadores LoRA | no disponible | no disponible | según autor original | Civitai |

No se dispone de datos de rendimiento ni de especificaciones técnicas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW explícito: la model card advierte de material para adultos y exige que el usuario sea mayor de edad.
- Uso restringido al modelo base: el autor indica explícitamente que no está pensado para usarse con ningún otro modelo.
- Licencia WTFPL: permite uso, copia y modificación sin restricciones, pero no ofrece garantías ni cláusulas de responsabilidad; el autor declina toda responsabilidad legal sobre descargas y uso.
- Idiomas: solo se declara inglés.
- Sin documentación técnica: no hay datos de arquitectura, entrenamiento, parámetros ni benchmarks, lo que impide evaluar su comportamiento de forma rigurosa.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- Procedencia de los LoRA originales: provienen de Civitai y pueden arrastrar sesgos o estilos muy específicos; conviene revisar las licencias de cada modelo original antes de un uso comercial.
- Sin soporte de la comunidad: 0 descargas y 2 likes en el momento de la consulta, lo que reduce la validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/BobSomebody/PatchedLoras
- Modelo base: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Climax Loras Pack - H3 Minimax: https://civitai.red/models/2891879/climax-loras-pack-h3-minimax
- SexGod After Midnight: https://civitai.red/models/2867841/sexgod-after-midnight-mm-h3-ref2va
- Extreme Close-up (Anal & Vaginal) MinimaxH3: https://civitai.red/models/2997416/extreme-close-up-anal-and-vaginal-minimaxh3
- BBC Ride: https://civitai.red/models/1452829/bbc-ride
- Icy Twerk Pro MAX: https://civitai.red/models/2836640/icy-twerk-pro-max
- H3 JIGGLE WALK: https://civitai.red/models/2902567/h3-jiggle-walk
- MiniMax H3 NSFW Unlocked: https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- TADA - Cum Swallow LoRA: https://civitai.red/models/2868961/tada-cum-swallow-lora
- MiniMax H3 Image - Real Pussy: https://civitai.red/models/3054468/minimax-h3-image-real-pussy
- Nipple Play - MiniMax H3: https://civitai.red/models/2888071/nipple-play-minimax-h3
- Self Anal Finger: https://civitai.red/models/2988249/self-anal-finger
- Anal - MiniMax: https://civitai.red/models/3031553/anal-minimax
- Minimax H3 - LTX 2.3 MisticNSFW AIO 10eros: https://civitai.red/models/2814217/minimax-h3-ltx-23-misticnsfw-aio-10eros
- Perfect ASSets: Baby Got Back Minimax H3: https://civitai.red/models/2968985/perfect-assets-baby-got-back-minimax-h3

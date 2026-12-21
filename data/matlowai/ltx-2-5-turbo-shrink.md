# MATLOWAI/ltx-2.5-turbo-shrink

## Resumen

LTX-2.5 Turbo Shrink es un conjunto de adaptadores LoRA y "basins" esparsos publicados por MATLOWAI sobre el modelo base LTX-2.5 (22B, audio-visual) de Lightricks, orientado a generación de vídeo con audio sincronizado en ComfyUI. No es un modelo fundacional nuevo: es una colección de ficheros de pesos de pequeño tamaño (4,78 MiB por atlas espacial y 144,7 KiB para el dial acústico) que modifican el comportamiento de inferencia del modelo base en puntos concretos de su pila de bloques.

La propuesta técnica se centra en tres ideas: aplicar los adaptadores antes del "cliff" de rango espectral que el autor sitúa en torno al bloque 26 (donde la precisión efectiva de la destilación AV cae de PR 117,8 a 17,6), separar la dirección espacial del vídeo de la dirección acústica del audio mediante el dial de 148 KB, y usar DeRoPE para extender la generación conjunta de audio y vídeo hasta 14,8 s en HD 1280×768 con 2× de reescalado.

Es relevante ahora porque demuestra que se puede intervenir sobre modelos de vídeo-audio de 22B con adaptadores de menos de 5 MB, sin reentrenar, y porque publica pesos, workflows JSON y una Space interactiva de comparación A/B. La contrapartida es que el repositorio tiene 0 descargas y 0 likes, el tamaño declarado del repo es 0,0 GB y toda la evidencia de rendimiento procede del propio autor, sin benchmarks de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / "basin" esparsos sobre el modelo base LTX-2.5 (22B, audio-visual); no se especifica la arquitectura interna del base en la información disponible |
| Parametros totales | No disponible para el adaptador; el modelo base se describe como 22B |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible (en vídeo, el autor reporta generación conjunta AV de 14,8 s en HD 1280×768 y una secuencia de 49f→585f) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other — `inherits-upstream-base-and-adapter-license` (hereda la licencia del modelo base y del adaptador upstream) |
| Formato de pesos | safetensors (`.basin.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino tres ficheros de adaptación: dos atlas espaciales (`ltx25_early_b10_16_22_spatial.basin.safetensors` y `ltx25_b32_36_40_spatial.basin.safetensors`, 4,78 MiB cada uno) y un dial acústico (`ltx25_audio_b36_40_44.basin.safetensors`, 144,7 KiB). Los nombres indican que los adaptadores se insertan en bloques concretos de la pila del transformer de LTX-2.5: bloques 10, 16 y 22 para el atlas pre-cliff, bloques 32, 36 y 40 para el atlas tardío de detalle e iluminación, y bloques 36, 40 y 44 del flujo de audio para el dial acústico.

El autor describe un hallazgo de "spectral plunge" en la destilación AV de LTX-2.5: el rango efectivo (PR) cae de 117,8 a 17,6 a partir del bloque 26, y en audio entre los bloques 42 y 47. Colocar el basin espacial antes de ese punto de caída (bloques 10/16/22) es lo que, según el autor, produce la mejora de +6,9 % en DINO sobre un conjunto OOD de 12 clips no vistos. El dial acústico permite variar timbre y ambiente de audio con semilla congelada (3,52 dB de dispersión espectral) manteniendo la nitidez de vídeo. La extensión temporal y el reescalado 2× en HD se atribuyen a DeRoPE, con una ganancia reportada de tCos +0,075 y supresión de shimmer en HD. No se detallan en la información disponible el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`) sobre el modelo base LTX-2.5.
- Generación conjunta de audio y vídeo sincronizados, con control independiente del timbre y el ambiente mediante el dial acústico de 148 KB.
- Control de la dirección espacial (detalle, iluminación, profundidad) mediante atlas de basins aplicados en bloques tempranos y tardíos.
- Extensión temporal mediante DeRoPE: el autor reporta clips conjuntos AV de 14,8 s en 1280×768 y una secuencia de 49 a 585 fotogramas.
- Integración con ComfyUI mediante los nodos `MAIDialBasinRack` y `MAIDialTurboUnclamp` (requiere `ComfyUI-Dials` y `ComfyUI-MAINodes`); los ficheros de menos de 1 MB y los "micro-turbo" también cargan en `LoraLoaderModelOnly` sin nodos personalizados.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni multilingüismo de texto; el pipeline es exclusivamente de vídeo.

## Casos de uso

- Prototipado rápido de clips AV en ComfyUI: cargar el atlas pre-cliff con `MAIDialBasinRack` (`space=spatial`, `strength=1.5`, `gate_steps=1`) para obtener clips de 3,08 s por clip con mejor separación de semilla y DINO reportado de 26,06 sobre OOD12.
- Ajuste de ambiente sonoro sin regenerar el vídeo: usar el dial acústico sobre una semilla congelada para variar timbre y reverberación (3,52 dB de dispersión espectral) manteniendo el plano visual intacto, útil en doblaje y sound design iterativo.
- Extensión a HD 1280×768 con audio: aplicar DeRoPE para generar clips conjuntos de 14,8 s y evitar el parpadeo (shimmer) típico del reescalado, según la comparación del autor frente a MiniMax-H3 HD DeRoPE (10× más rápido).
- Rejillas de profundidad de vídeo 2D: apilar el atlas tardío `B32+36+40` después del pre-cliff (`strength=1.2`) para tareas de depth/estructura, donde el autor reporta TOP CLIP 29,51.
- Investigación sobre intervención de modelos de difusión: usar los basins como caso de estudio de edición de pesos por bloques y validar la hipótesis del "cliff" de rango espectral en la pila de LTX-2.5.
- Evaluación comparativa A/B de variantes: la Space interactiva del autor permite inspeccionar píxeles con sliders de comparación antes de descargar los pesos, lo que sirve como banco de pruebas para decidir qué atlas aplicar en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas presentes son las reportadas por el propio autor en la model card, sin comparación con evaluaciones independientes:

| Metrica | Valor reportado | Contexto |
|---|---|---|
| DINO OOD12 | 26,06 (+6,9 %) | Atlas espacial pre-cliff B10/16/22, 12 clips no vistos |
| TOP CLIP | 29,51 | Atlas pre-cliff + tardío en rejilla de profundidad 2D |
| tCos | 0,9250 | Atlas pre-cliff |
| Tiempo por clip | 3,08 s/clip | Atlas pre-cliff |
| Dispersión espectral de audio | 3,52 dB (SpecDiv 11,85) | Dial acústico B36/40/44 con semilla congelada |
| TOP lap (vídeo) | 11,96 | Dial acústico activo |
| tCos en HD DeRoPE | +0,075 | Clip conjunto AV 1280×768 de 14,8 s |
| Separación de semilla en HD | DINO 1,051×, PatD 1,125× | DeRoPE 2× HD |
| Caída de rango espectral | PR 117,8 → 17,6 | Destilación AV de LTX-2.5 a partir de B26 (audio B42–47) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Los adaptadores ocupan menos de 10 MiB en total, pero la inferencia depende del modelo base LTX-2.5 de 22B, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible. El autor no especifica GPU ni configuración de memoria para los tiempos reportados (3,08 s/clip y 14,8 s para HD).
- Cabe en GPU de consumo: no disponible; no se indica si el base de 22B cabe en tarjetas como RTX 4090 con cuantización.
- Opciones de despliegue: ComfyUI con `ComfyUI-Dials` y `ComfyUI-MAINodes` (nodos `MAIDialBasinRack`, `MAIDialTurboUnclamp`); carga directa en `LoraLoaderModelOnly` para los ficheros de menos de 1 MB. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de vídeo.
- Latencia y throughput: 3,08 s/clip para el atlas pre-cliff y 14,8 s para el clip conjunto AV HD 1280×768 con DeRoPE, ambos reportados por el autor sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 Turbo Shrink (este repo) | Adaptadores de 4,78 MiB y 144,7 KiB sobre base de 22B | 14,8 s AV en HD 1280×768 (DeRoPE) | DINO OOD12 26,06; TOP CLIP 29,51 (autor) | Other, hereda licencia upstream | Hugging Face, 0 descargas, 0 likes |
| MiniMax-H3 Turbo Shrink (mismo autor) | Adaptadores de 3,91–21,4 MB sobre base de 22B vídeo+imagen | 55–58 s rápido, 70 s HD anime | +15 % a +47 % de nitidez frente a base (autor) | Other, hereda licencia upstream | Hugging Face |
| LTX-2.5 base (Lightricks) | 22B audio-visual | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros no está disponible: la información proporcionada solo incluye otros repositorios de la misma colección Turbo Shrink del mismo autor, por lo que no hay una referencia independiente de parámetros, contexto o licencia para alternativas equivalentes.

## Limitaciones y advertencias

- Evidencia exclusivamente autoinformada: todas las métricas (DINO, CLIP, tCos, tiempos) proceden de la model card del autor, sin evaluación independiente ni comparación con el modelo base en las mismas condiciones.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, con tamaño de repo declarado de 0,0 GB, lo que impide verificar los ficheros desde los metadatos.
- Licencia ambigua: `other` con nombre `inherits-upstream-base-and-adapter-license`; el uso comercial depende de las condiciones del modelo base LTX-2.5 y del adaptador upstream, que no se detallan, por lo que hay que revisarlas antes de producción.
- Dependencia de nodos personalizados: los workflows requieren `ComfyUI-Dials` y `ComfyUI-MAINodes`; solo los ficheros de menos de 1 MB y los micro-turbo funcionan en `LoraLoaderModelOnly` estándar.
- Riesgo de sobreajuste a la semilla y al conjunto de evaluación: las mejoras se miden sobre 12 clips OOD y semillas concretas; no hay garantía de generalización a otros dominios, resoluciones o duraciones.
- Sin información sobre sesgos, idiomas, cuantización ni requisitos de VRAM del base de 22B, lo que limita la planificación de despliegue.
- Los términos "cliff", "basin" y "DeRoPE" son terminología propia del autor; conviene contrastar la metodología en el repositorio DeTangle antes de asumir que los efectos son reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Space interactiva Turbo Shrink (comparación A/B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología completa: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- Demo DeRoPE HD 1280×768: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=ltx25hd
- Demo DeRoPE 49f→585f: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=ltx25
- Suite OOD12 AV: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ltx25_exp44b_ood12
- Rejilla 4×4 de profundidad de vídeo 2D: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ltx25_exp44a_2d_grid
- Nodos ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Repositorio hermano MiniMax-H3 Turbo Shrink: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink

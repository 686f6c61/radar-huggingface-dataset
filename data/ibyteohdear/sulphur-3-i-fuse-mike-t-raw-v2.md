# ibyteohdear/Sulphur-3-I-fuse-mike-t-raw-v2

## Resumen

Sulphur-3-I-fuse-mike-t-raw-v2 es un modelo de difusion para generacion de video a partir de texto e imagen, publicado por el usuario ibyteohdear en Hugging Face. Se trata de un fine-tune (fuse) del modelo base multimodalart/MiniMax-H3-Pruned, una version podada de la familia MiniMax-H3 orientada a text-to-video, image-to-video y generacion conjunta de audio y video. El repositorio se distribuye en formato diffusers con pesos safetensors y un total de 20.111.462.920 parametros, con un tamano de repositorio de 80,5 GB.

El modelo incorpora en su model card un script de inferencia completo que orquesta componentes de la libreria diffusers (AutoencoderKLMiniMaxH3, AutoencoderKLMiniMaxH3Audio, pipelines modulares minimax_h3) junto con un codificador de texto basado en Qwen3-VL (32B en cuantizacion NF4 en la configuracion por defecto, con variantes de 8B y 4B abliteradas). Su relevancia actual reside en que permite generar clips de video con audio sincronizado en pipelines de difusion modulares, aunque su naturaleza experimental y su etiquetado como not-for-all-audiences limitan su uso en produccion.

La ficha se redacta a partir de la informacion disponible en el Hub; no se dispone de model card narrativa ni de documentacion tecnica detallada del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (pipeline modular MiniMax-H3, con VAE de video y VAE de audio) |
| Parametros totales | 20.111.462.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el script de ejemplo usa Int8WeightOnlyConfig y Float8WeightOnlyConfig de torchao para el codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del pipeline MiniMax-H3 en diffusers, un sistema de difusion modular para generacion de video. El script de inferencia incluido en la model card muestra los bloques principales: MiniMaxH3SetupStep, MiniMaxH3TextEncoderStep, MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep, MiniMaxH3SetTimestepsStep, MiniMaxH3DenoiseStep, MiniMaxH3AutoKeyframeVaeEncoderStep y MiniMaxH3DecodeStep. El codificador de texto es un Qwen3-VL (variante de 32B cuantizada en NF4 por defecto, con opciones de 8B y 4B abliteradas), y la decodificacion emplea dos autoencoders: AutoencoderKLMiniMaxH3 para video y AutoencoderKLMiniMaxH3Audio para audio.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo indica que es un "fuse" (fusion de pesos) sobre el modelo base multimodalart/MiniMax-H3-Pruned, pero no se detalla la receta de fusion ni el proceso de fine-tuning.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), que es el pipeline declarado en el Hub.
- Generacion conjunta de audio y video (audio-video).
- Codificacion de texto mediante Qwen3-VL, lo que aporta comprension multimodal de la entrada de texto e imagen.
- Soporte de keyframes mediante MiniMaxH3AutoKeyframeVaeEncoderStep.
- Soporte de cuantizacion en tiempo de ejecucion con torchao (Int8 y Float8 weight-only) para el codificador de texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Generacion de clips publicitarios cortos: a partir de un prompt de texto o una imagen de producto, el pipeline text-to-video/image-to-video produce un video con audio sincronizado, adecuado para prototipado rapido de creatividades.
- Animacion de imagenes fijas (image-to-video): convertir fotografias o ilustraciones en clips animados usando el pipeline declarado en el Hub, aprovechando el codificador Qwen3-VL para interpretar la imagen de entrada.
- Prototipado de escenas con audio: el bloque AutoencoderKLMiniMaxH3Audio permite generar pistas de audio junto al video, util para demos de doblaje o ambientes sonoros.
- Investigacion en difusion de video: el pipeline modular de diffusers facilita experimentar con cada etapa (preparacion de latentes, timesteps, denoise, decodificacion) de forma aislada.
- Generacion de keyframes intermedios: el paso MiniMaxH3AutoKeyframeVaeEncoderStep permite condicionar la generacion con fotogramas clave, util en animacion y storyboarding.
- Evaluacion de tecnicas de cuantizacion: el script integra torchao con configuraciones Int8 y Float8 weight-only, lo que permite medir el impacto de la cuantizacion del codificador de texto en la calidad del video generado.
- Despliegue en Hugging Face Spaces: el codigo detecta la variable SPACES_ZERO_GPU y usa /dev/shm como directorio base, lo que facilita ejecutar demos en Spaces con GPU zero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20.111.462.920 parametros en safetensors y un repositorio de 80,5 GB, la inferencia en precision completa requiere del orden de 40-80 GB de VRAM, ademas de la memoria del codificador de texto Qwen3-VL (32B en NF4 o variantes de 8B/4B).
- GPU recomendadas: no disponible. Por el volumen de pesos, se necesitan GPU de clase数据中心 (A100 80GB, H100) o configuraciones multi-GPU; el script incluye soporte para cuantizacion con torchao que reduce los requisitos del codificador de texto.
- Cabe en consumer GPU: no disponible; el tamano de pesos y el repositorio de 80,5 GB hacen improbable su ejecucion en GPU de consumo sin cuantizacion agresiva y offloading.
- Opciones de despliegue: diffusers (pipeline modular minimax_h3), Hugging Face Spaces (el script detecta SPACES_ZERO_GPU) y Gradio como interfaz. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-I-fuse-mike-t-raw-v2 | 20.111.462.920 | no disponible | no disponible | no disponible | Hugging Face (diffusers) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de difusion de video de la familia MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card incluye la etiqueta not-for-all-audiences, lo que indica contenido potencialmente sensible o para adultos; no es apto para uso general sin revision.
- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificacion o redistribucion.
- El modelo es un fine-tune experimental ("fuse") de un modelo podado, sin documentacion de receta de entrenamiento ni evaluacion de calidad.
- Riesgo de alucinacion y artefactos propios de los modelos de difusion de video: incoherencias temporales, morphing y desalineacion entre audio y video.
- El codificador de texto por defecto es un Qwen3-VL de 32B cuantizado en NF4, lo que incrementa los requisitos de memoria y puede degradar la fidelidad del prompt respecto a la version sin cuantizar.
- No se documentan idiomas soportados; el comportamiento multilingue no esta garantizado.
- El script de inferencia depende de un repositorio externo (ibyteohdear/diffusers) con un fork de diffusers que incluye los pipelines minimax_h3, lo que anade una dependencia no estandar y riesgo de reproducibilidad.
- El repositorio ocupa 80,5 GB, lo que dificulta su descarga y almacenamiento en entornos con recursos limitados.
- No hay benchmarks publicados que respalden el rendimiento del modelo frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-I-fuse-mike-t-raw-v2
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Fork de diffusers usado en el script: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Variante de codificador de texto (8B abliterada): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Variante de codificador de texto (4B abliterada): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2

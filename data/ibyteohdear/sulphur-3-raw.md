# ibyteohdear/Sulphur-3-raw

## Resumen

Sulphur-3-raw es un modelo de generacion de video (texto a video, imagen a video y audio-video) publicado en Hugging Face por el usuario ibyteohdear el 14 de diciembre de 2026. Se trata de un ajuste fino del modelo base multimodalart/MiniMax-H3-Pruned, orientado a la generacion de video con audio sincronizado y etiquetado como contenido para adultos (not-for-all-audiences y 10eros).

El repositorio declara la libreria diffusers y utiliza pesos en safetensors con un total de 20.111.462.920 parametros (unos 20,1 mil millones) y un tamano de repositorio de 40,2 GB. La model card no contiene descripcion narrativa del modelo ni de su proceso de entrenamiento; en su lugar incluye un script de inferencia en Python que revela detalles de su arquitectura de ejecucion.

Por su relevancia actual, destaca el uso de una arquitectura modular de pipelines de diffusers especifica para MiniMax-H3, con codificadores de texto basados en Qwen3-VL (32B en la configuracion por defecto, con variantes de 4B y 8B en el codigo), cuantizacion mediante torchao (Int8WeightOnly y Float8WeightOnly) y un VAE de video y otro de audio dedicados. El modelo cuenta con 276 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo difusor multimodal (video + audio) sobre MiniMax-H3, con pipeline modular de diffusers y codificador de texto Qwen3-VL |
| Parametros totales | 20.111.462.920 (~20,1B) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Soportada cuantizacion con torchao: Int8WeightOnlyConfig y Float8WeightOnlyConfig; el codificador de texto por defecto es Qwen3-VL 32B en BnB NF4 (ibyteohdear/qwen3_vl_32b_bnb_nf4_v2) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de multimodalart/MiniMax-H3-Pruned, un modelo de generacion de video de MiniMax. Las etiquetas del repositorio indican capacidades de text-to-video, image-to-video y audio-video. El codigo incluido en la model card muestra una arquitectura de difusion con pipeline modular compuesta por bloques secuenciales: MiniMaxH3SetupStep, MiniMaxH3TextEncoderStep, MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep, MiniMaxH3SetTimestepsStep, MiniMaxH3DenoiseStep, MiniMaxH3AutoKeyframeVaeEncoderStep y MiniMaxH3DecodeStep. Se emplean dos autoencoders distintos: AutoencoderKLMiniMaxH3 para el video y AutoencoderKLMiniMaxH3Audio para el audio, lo que confirma la generacion conjunta de video y pista sonora.

El codificador de texto es Qwen3-VL (Qwen3VLForConditionalGeneration), disponible en tres configuraciones en el codigo: Qwen3-VL 32B cuantizado a NF4 por defecto, y variantes de 4B y 8B abliterated de prithivMLmods. El script permite intercambiar el codificador y aplicar cuantizacion de pesos con torchao, lo que sugiere una orientacion a reducir requisitos de VRAM. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco hay detalle sobre si se empleo decodificacion especulativa u otras tecnicas de aceleracion mas alla de las opciones de cuantizacion mencionadas.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de una imagen (image-to-video), con codificacion automatica de keyframes mediante el VAE especifico.
- Generacion conjunta de video y audio sincronizado (audio-video), con VAE de audio dedicado.
- Control fino mediante pipeline modular de diffusers, con etapas separadas de preparacion de latentes, layout, timesteps, denoising y decodificacion.
- Opciones de cuantizacion de pesos para inferencia con menor huella de VRAM (Int8 y Float8 con torchao).
- Soporte de intercambio de codificador de texto basado en vision-lenguaje (Qwen3-VL), lo que podria habilitar generacion condicionada por imagen ademas del prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y agentes: no disponibles; es un modelo de generacion de medios, no de texto conversacional.

## Casos de uso

- Generacion de clips cortos para redes sociales: el modelo puede crear videos a partir de una descripcion textual, lo que permite producir piezas breves de forma automatizada.
- Prototipado de storyboards animados: usando image-to-video a partir de ilustraciones o fotogramas clave, se pueden animar secuencias antes de pasar a produccion.
- Creacion de contenido audiovisual con audio integrado: la generacion conjunta de video y audio reduce el trabajo de sincronizacion posterior en materiales promotionales.
- Investigacion en modelos de difusion multimodal: al tratarse de un fine-tune abierto con pipeline modular de diffusers, es util para experimentar con tecnicas de cuantizacion y codificadores alternativos.
- Pruebas de concepto de moderacion y filtrado de contenido: el etiquetado not-for-all-audiences y las variantes abliterated lo hacen relevante para estudiar politicas de seguridad en generacion de video.
- Evaluacion comparativa de eficiencia de inferencia: las opciones Int8 y Float8 de torchao permiten medir el compromiso entre calidad y VRAM en GPUs consumer.
- Generacion de material para videojuegos o animatica independiente: la combinacion de texto a video e imagen a video puede acelerar la iteracion sobre assets cinematograficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20,1B parametros en safetensors, la carga completa en precision de 16 bits requeriria aproximadamente 40 GB de VRAM; el uso de cuantizacion Int8 o Float8 (torchao) y de un codificador de texto en NF4 sugiere que puede ejecutarse en configuraciones de 24 GB o superiores, aunque no se especifican cifras definitivas.
- GPU recomendadas: no disponibles. Por tamano de pesos, GPUs con 40-80 GB (A100 40/80 GB, H100, A6000) son las mas plausibles si no se cuantiza; con cuantizacion podria ser viable en RTX 4090 (24 GB), aunque requeriria verificacion.
- Compatibilidad con GPU consumer: el codigo incluye rutas especificas para Hugging Face Spaces con SPACES_ZERO_GPU, lo que indica un diseno para entornos con recursos limitados, pero no se confirma el encaje exacto en GPUs consumer.
- Opciones de despliegue: diffusers (pipeline modular minimax_h3), Hugging Face Spaces (soporte de gradio y spaces), y codigos especificos de torchao y transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo difusor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni resultados de benchmarks que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta marcado con not-for-all-audiences y 10eros, lo que implica restricciones de uso y la necesidad de politicas de moderacion si se integra en productos.
- Licencia no disponible: al no especificarse la licencia, no se puede confirmar el uso comercial ni las obligaciones de atribucion o redistribucion; se recomienda consultar al autor antes de cualquier despliegue productivo.
- Codificador de texto por defecto cuantizado (Qwen3-VL 32B en NF4) y variantes abliterated disponibles: esto puede introducir diferencias en calidad y seguridad frente al modelo sin modificar.
- Alucinacion y fidelidad al prompt: como modelo difusor de video no se documentan metricas de adherencia al prompt ni de coherencia temporal; es esperable cierta variabilidad en generaciones complejas.
- Idioma y contexto: no se especifican los idiomas soportados ni la longitud de contexto del codificador de texto; el soporte multilingue no esta verificado.
- Dependencia de codigo personalizado: el repositorio tiene la etiqueta custom_code y el script descarga un fork propio de diffusers (ibyteohdear/diffusers), lo que introduce riesgo de replica si ese repositorio cambia o desaparece.
- Script de inferencia extenso y orientado a espacios: la model card no incluye documentacion narrativa, parametros de generacion recomendados ni ejemplos de uso fuera del script, lo que limita la reproducibilidad.
- Sesgo y filtrado: no hay informacion sobre sesgos conocidos ni sobre procesos de filtrado en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Fork de diffusers utilizado: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto (Qwen3-VL 32B NF4): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Variante de codificador abliterated 4B: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Variante de codificador abliterated 8B: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Papers, blogs, repos adicionales y demos: no disponibles en la informacion proporcionada.

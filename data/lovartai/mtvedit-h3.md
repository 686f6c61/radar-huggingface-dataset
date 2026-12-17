# lovartai/MTVEdit-H3

## Resumen

MTVEdit-H3 es un adaptador LoRA para edición de vídeo multi-turno construido sobre el modelo base MiniMax-H3, desarrollado por lovartai. Su función es mantener la coherencia visual y de audio a lo largo de varias rondas de edición encadenadas, donde cada clip editado se convierte en la entrada de la siguiente ronda. Resuelve un problema concreto de los pipelines de edición generativa: la degradación acumulada de calidad cuando se aplican instrucciones sucesivas sobre un mismo material.

El adaptador se distribuye como pesos LoRA en formato diffusers, con un tamaño de repositorio de 0,6 GB, lo que indica que solo contiene los pesos del adaptador y no el modelo base completo. Se apoya en los VAE de vídeo y audio originales de MiniMax-H3 y en una rama de condicionamiento Qwen-VL que lee fotogramas decodificados en uint8. La evaluación publicada compara H3 frente a H3 + MTVEdit-H3 a lo largo de cinco turnos de edición con 20 pasos de muestreo Euler y semillas idénticas.

La relevancia actual radica en que la edición de vídeo multi-turno con preservación de audio es una capacidad poco cubierta por los adaptadores existentes, y este trabajo viene acompañado de un benchmark específico (MTVEdit-Bench-H3) y de un VAE dedicado (H3-VAE-MT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión MiniMax-H3 |
| Parametros totales | no disponible (pesos del adaptador: 0,6 GB en repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | diffusers (LoRA) |

## Arquitectura y entrenamiento

MTVEdit-H3 es un adaptador LoRA acoplado al modelo base MiniMax-H3, que combina generación de vídeo y audio. El pipeline emplea los VAE de vídeo y audio originales de H3, un muestreador Euler de 20 pasos y una rama de condicionamiento basada en Qwen-VL que consume fotogramas decodificados en uint8. Los latentes de vídeo y audio pasan directamente entre turnos sin re-codificación por los VAE, lo que evita la pérdida acumulada de información que introduciría un ciclo de decodificación y nueva codificación en cada ronda.

El entrenamiento está orientado específicamente a la preservación de calidad visual y sonora cuando la salida de un turno se reutiliza como entrada del siguiente. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco se documenta el rango del LoRA ni los módulos concretos a los que se aplica.

## Capacidades

- Edición de vídeo a partir de instrucciones en lenguaje natural (tarea video-to-video).
- Edición multi-turno encadenada: cada clip editado sirve como entrada del turno siguiente.
- Generación y preservación de audio junto con el vídeo (audio-video generation).
- Mantenimiento de coherencia visual y de audio a lo largo de cinco turnos de edición en los ejemplos publicados.
- Edición de atributos de sujetos: cambio de vestuario, adición y eliminación de objetos (sombrero, gafas de sol) y modificaciones de apariencia.
- Integración con la rama de condicionamiento Qwen-VL del modelo base para interpretar instrucciones sobre fotogramas decodificados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Postproducción de vídeo publicitario: aplicar cambios sucesivos de vestuario, atrezo y accesorios sobre un plano sin regenerar el clip desde cero en cada iteración, aprovechando el paso directo de latentes entre turnos.
- Edición iterativa de contenido para redes sociales: un editor aplica varias instrucciones encadenadas (cambiar color de ropa, añadir o quitar accesorios) y el adaptador preserva la identidad del sujeto y la calidad del audio entre rondas.
- Flujos de trabajo de VFX y previsualización: modificar elementos de una escena de forma acumulativa antes de pasar a producción, reduciendo el número de regeneraciones completas necesarias.
- Creación de variantes de un mismo material: generar versiones alternativas de un clip mediante instrucciones secuenciales manteniendo la continuidad visual y sonora.
- Investigación en edición generativa de vídeo: utilizar el adaptador junto con MTVEdit-Bench-H3 como línea base reproducible para evaluar métodos de edición multi-turno con 20 pasos Euler y semillas fijas.
- Doblaje y localización con edición de audio: modificar atributos visuales de un clip manteniendo la pista de audio original gracias al manejo conjunto de latentes de vídeo y audio.
- Prototipado de herramientas de edición conversacional: integrar el adaptador en una interfaz donde el usuario encadena instrucciones sobre el mismo vídeo y el sistema conserva el estado entre turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comparativas cualitativas (ejemplos de cinco turnos comparando H3 frente a H3 + MTVEdit-H3) y hace referencia a un paper y a un benchmark propio (MTVEdit-Bench-H3), pero no se proporcionan métricas numéricas en la información suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,6 GB, pero la inferencia requiere además cargar el modelo base MiniMax-H3, sus VAE de vídeo y audio y la rama de condicionamiento Qwen-VL.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es diffusers; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput estimados: no disponible. El único dato operativo es que la evaluación emplea 20 pasos de muestreo Euler.

## Comparativa con modelos similares

No se dispone de datos comparativos numéricos en la información proporcionada. La única comparación documentada es cualitativa, entre el modelo base H3 y H3 + MTVEdit-H3 a lo largo de cinco turnos de edición con los mismos prompts y semillas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTVEdit-H3 | Adaptador LoRA de 0,6 GB sobre MiniMax-H3 | no disponible | Sin métricas publicadas | minimax-h3-community-license-agreement | Hugging Face (lovartai/MTVEdit-H3) |
| MiniMax-H3 (base) | no disponible | no disponible | Línea base cualitativa en la model card | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Alternativas de edición de vídeo multi-turno | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al tratarse de un modelo generativo de vídeo y audio, existe riesgo de deriva de identidad y de artefactos en ediciones encadenadas, aunque el adaptador está entrenado precisamente para mitigarlo.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud de contexto; las instrucciones de los ejemplos están en inglés.
- Restricciones de licencia: la licencia es "minimax-h3-community-license-agreement", una licencia "other" cuyo texto está en el repositorio de MiniMax-H3. Es imprescindible revisar sus términos antes de cualquier uso comercial, ya que las licencias comunitarias de este tipo suelen incluir restricciones de uso y umbrales de facturación.
- Dependencia del modelo base: el adaptador no es autónomo; requiere MiniMax-H3, sus VAE y la rama Qwen-VL, con los requisitos de hardware asociados.
- Los ejemplos cualitativos de la model card se exportan a MP4 con cuantización uint8 y H.264/AAC, pero esos archivos exportados nunca se realimentan al modelo; en producción, realimentar vídeo re-codificado introduciría pérdidas no evaluadas.
- No se documentan pasos de destilación few-step en la evaluación; el rendimiento con adaptadores de destilación no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/lovartai/MTVEdit-H3
- Página del proyecto: https://mtvedit-bench.github.io/
- Paper: https://arxiv.org/abs/2612.20174
- Dataset MTVEdit-Bench: https://huggingface.co/datasets/lovartai/MTVEdit-Bench
- Dataset MTVEdit-Bench-H3: https://huggingface.co/datasets/lovartai/MTVEdit-Bench-H3
- VAE H3-VAE-MT: https://huggingface.co/lovartai/H3-VAE-MT
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

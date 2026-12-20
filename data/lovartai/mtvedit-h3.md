# lovartai/MTVEdit-H3

## Resumen

MTVEdit-H3 es un adaptador LoRA para edición de vídeo multi-turno construido sobre el modelo base MiniMaxAI/MiniMax-H3. Lo desarrolla lovartai y está publicado en Hugging Face bajo la librería diffusers, con un tamaño de repositorio de 0,6 GB, lo que corresponde a los pesos del adaptador y no al modelo completo. Su propósito es mantener la coherencia visual y de audio cuando cada clip editado se convierte en la entrada del turno siguiente, un escenario en el que los modelos de edición de vídeo suelen degradar la calidad acumulativamente.

El adaptador se acompaña de un conjunto de evaluación propio, MTVEdit-Bench-H3, y de un artículo asociado (arXiv 2612.20174). La model card documenta comparativas cualitativas de cinco turnos consecutivos entre H3 sin adaptador y H3 con MTVEdit-H3, usando los VAE de vídeo y audio originales, muestreo Euler de 20 pasos y las mismas semillas y prompts en ambos casos. La relevancia actual reside en que la edición de vídeo multi-turno con preservación de audio es una tarea poco cubierta por adaptadores públicos y con benchmarks específicos.

No se dispone de información sobre arquitectura interna del adaptador, número de parámetros, longitud de contexto ni idiomas soportados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre MiniMax-H3 (modelo de difusión de vídeo y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | diffusers (tamaño de repositorio 0,6 GB) |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Relación con el modelo base | adapter |
| Categoría de tarea | video-to-video |
| Dataset asociado | lovartai/MTVEdit-Bench-H3 |
| Artículo | arXiv:2612.20174 |

## Arquitectura y entrenamiento

MTVEdit-H3 es un adaptador LoRA, no un modelo completo. Se aplica sobre MiniMax-H3, un modelo de difusión que genera y edita vídeo y audio de forma conjunta. La model card describe que el adaptador está entrenado para preservar la calidad visual y de audio a medida que cada clip editado se convierte en la entrada del turno siguiente, es decir, para edición iterativa multi-turno.

El procedimiento de evaluación documentado utiliza los VAE de vídeo y audio originales de H3, muestreo Euler de 20 pasos, prompts y semillas idénticos entre variantes, y no emplea adaptadores de destilación de pocos pasos. Los latentes de vídeo y audio pasan directamente entre turnos; la rama de condicionamiento Qwen-VL lee fotogramas decodificados en uint8, pero los VAE no los recodifican. Cada vista previa MP4 incluye una cuantización final a uint8 y exportación H.264/AAC, y los archivos exportados nunca se realimentan al modelo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Edición de vídeo multi-turno: el adaptador está diseñado para encadenar ediciones sucesivas sobre el mismo clip manteniendo coherencia entre turnos.
- Preservación conjunta de vídeo y audio: la model card indica que el adaptador se entrena para preservar la calidad visual y de audio en cada turno.
- Edición guiada por instrucciones en lenguaje natural: los ejemplos de la model card incluyen instrucciones como cambiar el color de una prenda, añadir o quitar un sombrero o colocar gafas de sol.
- Integración con diffusers: el repositorio declara `library_name: diffusers`.
- Condicionamiento multimodal mediante la rama Qwen-VL del modelo base, según la descripción del setup de evaluación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso textual ni soporte multilingüe explícito.

## Casos de uso

- Edición iterativa de vídeo publicitario: un equipo puede aplicar varios cambios sucesivos (vestuario, atrezo, iluminación) sobre el mismo clip sin regenerar desde cero, aprovechando que el adaptador está entrenado para que el clip editado sirva de entrada al turno siguiente.
- Posproducción de vídeo con audio sincronizado: al preservar la calidad de audio junto con la de vídeo, el adaptador es adecuado para retoques que no deben romper la pista sonora original.
- Prototipado rápido de variantes creativas: generar varias versiones de una escena encadenando instrucciones sobre el mismo material fuente, usando el muestreo Euler de 20 pasos documentado en la model card.
- Evaluación comparativa de modelos de edición de vídeo: el dataset MTVEdit-Bench-H3 y el protocolo de cinco turnos permiten medir la degradación acumulativa de un modelo frente a otro en condiciones controladas.
- Flujos de trabajo con diffusers: al publicarse como adaptador diffusers sobre MiniMax-H3, puede cargarse en pipelines existentes del modelo base sin sustituir los VAE originales.
- Investigación en edición multi-turno: el artículo arXiv:2612.20174 y el benchmark asociado sirven como referencia para estudiar la preservación de calidad en cadenas largas de ediciones.
- Aplicaciones de contenido para redes sociales: ajustes sucesivos de vestuario o accesorios sobre clips cortos, un caso reflejado directamente en los ejemplos de la model card (cambio de vestido, camisa, sombrero y gafas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comparativas cualitativas de cinco turnos entre H3 y H3 + MTVEdit-H3, pero no tablas con métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base MiniMax-H3 completo, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integración mediante la librería diffusers; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card menciona muestreo Euler de 20 pasos y exportación H.264/AAC, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTVEdit-H3 | Adaptador LoRA sobre MiniMax-H3 | no disponible (repo de 0,6 GB) | no disponible | minimax-h3-community-license-agreement | Hugging Face (lovartai/MTVEdit-H3) |
| MiniMax-H3 (base) | Modelo de difusión de vídeo y audio | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI/MiniMax-H3) |
| H3-VAE-MT | VAE asociado | no disponible | no disponible | no disponible | Hugging Face (lovartai/H3-VAE-MT) |

No se dispone de información sobre otros adaptadores de edición de vídeo multi-turno comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia es minimax-h3-community-license-agreement, no una licencia estándar de código abierto; es necesario revisar sus términos antes de cualquier uso comercial.
- El adaptador depende del modelo base MiniMax-H3 y de sus VAE originales; no es un modelo autónomo.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma.
- Los ejemplos cualitativos de la model card emplean una cuantización final a uint8 y exportación H.264/AAC; los archivos exportados no se realimentan al modelo, por lo que el comportamiento en cadenas más largas o con realimentación de ficheros comprimidos no está documentado.
- No se especifican requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en producción.
- El número de parámetros del adaptador y del modelo base no está disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovartai/MTVEdit-H3
- Página del proyecto: https://mtvedit-bench.github.io/
- Artículo: https://arxiv.org/abs/2612.20174
- Dataset MTVEdit-Bench: https://huggingface.co/datasets/lovartai/MTVEdit-Bench
- Dataset MTVEdit-Bench-H3: https://huggingface.co/datasets/lovartai/MTVEdit-Bench-H3
- VAE asociado H3-VAE-MT: https://huggingface.co/lovartai/H3-VAE-MT
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE

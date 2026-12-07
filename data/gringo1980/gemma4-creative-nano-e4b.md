# gringo1980/gemma4-creative-nano-e4b

## Resumen

Gemma4 Creative Nano E4B es un ajuste fino publicado por el usuario gringo1980 sobre el modelo base google/gemma-4-E4B-it de Google. No es un modelo generativo de imágenes ni de vídeo, sino un asistente especializado en ingeniería de prompts creativos: convierte una idea breve en un prompt técnicamente detallado para modelos externos de generación visual (ComfyUI, FLUX, Z-Image, modelos de vídeo), y también analiza imágenes de referencia para reconstruir o editar prompts. Se distribuye como paquete de Ollama con pesos cuantizados QAT Q4_K_M (unos 6,3 GB de descarga), pensado para GPUs de gama media de 8-12 GB.

La edición Nano replica el prompt de sistema y las doce categorías creativas de la edición insignia gemma4-creative-26b, pero con un modelo subyacente mucho menor. Según la model card, mantiene el mismo flujo de trabajo y la misma disciplina de análisis con visión, aunque el autor advierte explícitamente de que la calidad creativa y el seguimiento de instrucciones pueden diferir respecto a la versión de 26B y no debe asumirse como un reemplazo equivalente.

El modelo incorpora reconocimiento automático de intención creativa, de modo que clasifica cada petición (texto a imagen, imagen a imagen, texto a vídeo, análisis de referencia, reconstrucción de prompt, edición de imagen u optimización específica de modelo) y aplica la guía correspondiente sin que el usuario tenga que elegir modo. Está etiquetado como "abliterated", lo que implica que se han eliminado o atenuado las capas de rechazo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B "elastic"), con proyector CLIP de 478 M de parámetros para visión |
| Parametros totales | no disponible (modelo base E4B; pesos QAT Q4_K_M de ~6,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65 536 tokens (medido a ctx 65536 con ~5,7 GB de VRAM) |
| Tipos de cuantizacion | QAT Q4_K_M (GGUF para Ollama); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / paquete Ollama (Modelfile + pesos base descargados aparte) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura "elastic" de Gemma 4 en su variante E4B, un transformer multimodal que combina un decodificador de texto con un proyector CLIP de 478 M de parámetros para el procesamiento de imágenes. La cuantización empleada es QAT (quantization-aware training) en formato Q4_K_M, lo que permite ejecutar el modelo en GPUs de consumo con una pérdida de calidad controlada respecto a los pesos completos. El ajuste fino añade un prompt de sistema creativo byte-idéntico al de la edición de 26B y un conjunto de parámetros de muestreo propios (temperatura por defecto de 0,7, frente a 1 en la versión insignia).

La model card no detalla el volumen ni la composición del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación específicas más allá de las propias del modelo base. La etiqueta "abliterated" indica que se ha modificado el comportamiento de rechazo del modelo original, un procedimiento que habitualmente consiste en intervenir sobre las direcciones de activación asociadas a la negativa a responder.

## Capacidades

- Expansión detallada de prompts creativos para texto a imagen, con descripción técnica de composición, iluminación, estilo y materiales.
- Generación de prompts de texto a vídeo e imagen a vídeo con indicación explícita de movimiento de cámara.
- Análisis de imágenes de referencia y reconstrucción de prompts a partir de ellas (visión).
- Generación de instrucciones de edición de imagen que preservan los elementos que no deben cambiar.
- Optimización de prompts específica por modelo, incluidos bloques de etiquetas para ComfyUI.
- Generación de prompts negativos, solo cuando se solicitan.
- Reconocimiento automático de la intención creativa de cada petición y aplicación de la guía correspondiente sin selección manual de modo.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Generación de prompts para ComfyUI: el modelo recibe una idea corta y devuelve un prompt estructurado con bloques de etiquetas compatibles con el nodo de texto de ComfyUI, lo que agiliza la iteración en flujos de trabajo de difusión ya montados.
- Preproducción de vídeo con IA: a partir de una descripción de escena, genera prompts de texto a vídeo con movimiento de cámara explícito, adecuados para modelos de vídeo que requieren indicaciones de desplazamiento, óptica y ritmo.
- Reconstrucción de prompts a partir de referencias: dado un moodboard o una imagen de estilo, el modelo analiza la composición y devuelve un prompt que reproduce sus rasgos, útil para equipos de diseño que parten de referencias visuales.
- Edición de imagen guiada: el modelo produce instrucciones de edición que especifican qué modificar y qué conservar, lo que reduce el riesgo de alteraciones no deseadas en pipelines de imagen a imagen.
- Asistente creativo en local para estaciones de trabajo modestas: con unos 3,2 GB de VRAM en texto a contexto 8192 y unos 4,8 GB con imagen de referencia, cabe en GPUs de 8 GB, lo que permite desplegarlo en equipos de diseño sin acceso a la nube.
- Integración en Open WebUI: la model card documenta la integración con Open WebUI, de modo que un equipo puede ofrecer el asistente como interfaz conversacional interna para redactar y refinar prompts.
- Exploración rápida de conceptos: con velocidades de 121-134 tok/s en una RTX 3090 Ti y tiempos de 0,5-5,0 s por categoría del showcase, sirve para generar y comparar variantes de prompt en sesiones de brainstorming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no reclama métricas de calidad (`metrics: []`). Los únicos datos medidos son de rendimiento en inferencia:

| Metrica | Valor medido (RTX 3090 Ti, offload completo) |
|---|---|
| VRAM de modelo, texto a ctx 4096 | 3072 MiB |
| VRAM de modelo, texto a ctx 8192 | 3203 MiB |
| VRAM de modelo, texto a ctx 65536 | ~5,7 GB |
| VRAM con entrada de visión a ctx 8192 | 4778 MiB (incluye proyector CLIP de 478 M) |
| Carga en frío | ~2,5 s |
| Velocidad de generación en caliente | 121-134 tok/s |
| Tiempo por categoría del showcase | 0,5-5,0 s |

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,2 GB en texto a contexto 8192; ~4,8 GB con imagen de referencia; ~5,7 GB a contexto 65536.
- GPU recomendadas: RTX 3090 Ti (medido); compatibilidad con GPUs de 8 GB y 12 GB estimada a partir de la memoria medida, no probada según el autor.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más; las de 12 GB van holgadas incluso con visión y otros modelos co-residentes.
- Opciones de despliegue: Ollama (`ollama pull gringo1980/gemma4-creative:e4b` o creación local desde el Modelfile), Open WebUI documentado en docs/INSTALL.md. Otros motores (vLLM, llama.cpp, TGI) no están documentados en la información disponible.
- Latencia y throughput: carga en frío ~2,5 s; 121-134 tok/s en caliente; descarga de pesos upstream de ~6,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto @ 8192 | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma4 Creative Nano E4B | base E4B (Q4_K_M ~6,3 GB) | hasta 65 536 | 3203 MiB | 121-134 tok/s | Apache 2.0 | Ollama y Hugging Face |
| Gemma4 Creative 26B | 26B | no disponible | ~16,3 GiB | 129,5-133,7 tok/s | no disponible | Ollama y Hugging Face |
| google/gemma-4-E4B-it | E4B | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparación con alternativas de la misma categoría (asistentes de prompt engineering) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que la calidad creativa y el seguimiento de instrucciones pueden diferir respecto a la edición de 26B; no debe asumirse como un reemplazo de calidad equivalente.
- Modelo etiquetado como "abliterated": la atenuación de los mecanismos de rechazo puede traducirse en respuestas menos filtradas ante peticiones sensibles, lo que exige revisión en despliegues de producción.
- Idiomas: solo inglés según la model card, lo que limita su uso directo en castellano.
- Riesgo de alucinación: no documentado en la información disponible, pero aplicable a cualquier modelo de este tamaño en tareas de análisis de imagen.
- La compatibilidad con GPUs de 8 y 12 GB es una estimación del autor a partir de mediciones en una RTX 3090 Ti, no una prueba verificada.
- No se han publicado métricas de calidad ni resultados de benchmarks, por lo que la evaluación del rendimiento creativo depende de la comparación cualitativa del showcase.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it, cuyos términos propios no se detallan en la información disponible.
- El repositorio de Hugging Face contiene principalmente configuración y punteros (menos de 200 KiB); los pesos se descargan desde el paquete de Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gringo1980/gemma4-creative-nano-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Edición insignia 26B: https://huggingface.co/gringo1980/gemma4-creative-26b
- Página de Ollama (Nano E4B): https://ollama.com/gringo1980/gemma4-creative:e4b
- Página de Ollama (26B): https://ollama.com/gringo1980/gemma4-creative:26b
- Instalación y solución de problemas: docs/INSTALL.md (en el repositorio)
- Rendimiento medido: docs/PERFORMANCE.md (en el repositorio)
- Comparación con la edición 26B: docs/COMPARISON.md (en el repositorio)
- Showcase de doce categorías: showcase-prompts/SHOWCASE.md (en el repositorio)

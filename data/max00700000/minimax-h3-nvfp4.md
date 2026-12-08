# max00700000/MiniMax-H3-NVFP4

## Resumen

MiniMax-H3-NVFP4 es una versión cuantizada en formato NVFP4 del modelo MiniMax-H3 de MiniMax, un sistema generativo omni-modal que produce vídeo con audio estéreo nativo a partir de texto. La cuantización la ha realizado el usuario max00700000 utilizando NVIDIA Model Optimizer, y el repositorio contiene únicamente la pipeline de texto-a-vídeo-y-audio (T2VA) en formato Diffusers, con el transformador H3-Omni-Transformer cuantizado a NVFP4. El resto de componentes (codificador de texto, VAE de vídeo, VAE de audio y schedulers) son idénticos al repositorio original.

El modelo base emplea una arquitectura transformer denominada H3-Omni-Transformer con 33.000 millones de parámetros, de los cuales aproximadamente 13.000 millones corresponden a las ramas AdaLN. El codificador de texto reutiliza los pesos preentrenados de Qwen3-VL-32B. La generación produce clips de 4 a 15 segundos a 24 FPS, con el lado corto a 768 píxeles por defecto y audio estéreo a 32 kHz.

La relevancia de esta ficha radica en que se trata de una cuantización de precisión reducida (FP4) pensada para despliegue en hardware NVIDIA Blackwell (B300, GB300) mediante TensorRT-LLM, lo que reduce los requisitos de memoria frente al modelo en BF16. El repositorio ocupa 120,7 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (H3-Omni-Transformer); codificador de texto Qwen3-VL-32B |
| Parametros totales | 33B (aproximadamente 13B en ramas AdaLN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (transformador); resto de componentes sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (con licencia adicional MiniMax H3 Community License) |
| Formato de pesos | safetensors (Diffusers); cuantizado con nvidia-modelopt v0.49.0rc0 |

## Arquitectura y entrenamiento

El modelo se basa en el H3-Omni-Transformer de MiniMax-H3, un transformer de 33.000 millones de parámetros con ramas AdaLN que suman aproximadamente 13.000 millones. El codificador de texto emplea los pesos preentrenados de Qwen3-VL-32B. Esta variante cuantizada sustituye el transformador original por una versión en NVFP4 generada con NVIDIA Model Optimizer, mientras que el VAE de vídeo, el VAE de audio, el codificador de texto y los schedulers permanecen en su precisión original. Las variantes FL2VA y Ref2VA del modelo base no están incluidas en este repositorio.

El proceso de calibración utilizó el dataset VideoUFO, que contiene más de un millón de clips de vídeo con leyendas textuales. Solo se emplearon las leyendas: 64 de ellas se reescribieron mediante un LLM al formato de prompt estructurado de MiniMax-H3, se generaron clips de 5 segundos con el modelo en BF16 y se capturaron las entradas del transformador en 8 niveles de ruido distribuidos a lo largo del esquema de muestreo de 50 pasos, lo que suma 512 pasadas del transformador. Los detalles sobre el dataset de entrenamiento original (modalidades, tamaño y métodos de recopilación y etiquetado) figuran como no divulgados en la model card.

## Capacidades

- Generación de vídeo a partir de texto con audio estéreo nativo sincronizado (text-to-video-and-audio).
- Producción de clips de 4 a 15 segundos a 24 FPS, con lado corto de 768 píxeles por defecto.
- Generación de audio estéreo a 32 kHz asociado a la escena descrita.
- Soporte de prompts estructurados que describen escena, sonido y música (existe una guía de redacción de prompts en el directorio `docs/`).
- Salida en formato MP4 para vídeo y WAV para audio.
- Integración con la librería Diffusers y con TensorRT-LLM como motor de ejecución.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Previsualización de vídeo publicitario: el modelo genera clips cortos de 4 a 15 segundos con audio incorporado a partir de una descripción textual, lo que permite iterar conceptos creativos antes de una producción completa.
- Creación de contenido para redes sociales: clips verticales u horizontales de unos 5 segundos con audio estéreo generado, adecuados para formatos de vídeo breve.
- Prototipado en pipelines de posproducción: la salida en MP4 y WAV facilita la integración en flujos de edición existentes para generar borradores de escenas con sonido.
- Generación de bandas sonoras y efectos para escenas sintéticas: el audio nativo a 32 kHz permite obtener una pista sincronizada sin herramientas externas.
- Despliegue en infraestructura NVIDIA Blackwell: al estar cuantizado en NVFP4 y orientado a TensorRT-LLM, encaja en entornos con GPU B300 o GB300 donde se busca reducir el coste de memoria frente al modelo en BF16.
- Investigación en cuantización de modelos generativos: sirve como referencia para estudiar el impacto de FP4 en la calidad de vídeo y audio mediante comparación ciega por pares frente al modelo BF16.
- Evaluación de modelos omni-modales: útil para experimentos que requieran generar vídeo y audio conjuntamente a partir de texto con una única pipeline.

## Benchmarks y rendimiento

La model card describe una evaluación con 48 prompts de texto-a-vídeo-y-audio (24 centrados en calidad visual y 24 en calidad de audio) procedentes del conjunto de prompts de H3 acceleration arena. Cada prompt se generó una vez con el modelo BF16 y otra con el NVFP4, con la misma semilla (42), a 1344×768, 124 fotogramas (unos 5 segundos) a 24 FPS, 50 pasos de muestreo y con audio. El método de etiquetado fue preferencia ciega por pares humana.

No se han publicado los resultados numéricos de esa comparación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 120,7 GB en total, aunque la cuantización NVFP4 reduce la huella del transformador frente a BF16.
- GPU compatibles según la model card: NVIDIA Blackwell B300 y GB300.
- No se indica compatibilidad con GPU de consumo (RTX 4090 u otras) ni con arquitecturas anteriores.
- Motor de ejecución soportado: TensorRT-LLM.
- Sistema operativo: Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-NVFP4 (este) | 33B (transformador) | no disponible | Texto a vídeo y audio | NVIDIA Open Model Agreement + MiniMax H3 Community License | Hugging Face |
| MiniMax-H3 (BF16) | 33B (transformador) | no disponible | Texto a vídeo y audio | MiniMax H3 Community License | Hugging Face |
| Otras alternativas de texto a vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de texto a vídeo en la información proporcionada.

## Limitaciones y advertencias

- Solo se incluye la pipeline T2VA; las variantes FL2VA y Ref2VA del modelo base no están disponibles en este repositorio.
- El modelo está optimizado para hardware NVIDIA Blackwell (B300, GB300) y TensorRT-LLM; no se garantiza su funcionamiento en otras GPU.
- La licencia NVIDIA Open Model Agreement se aplica al uso del modelo, y adicionalmente rige la MiniMax H3 Community License; es necesario revisar ambas antes de un uso comercial.
- El modelo no es propiedad de NVIDIA ni lo ha desarrollado NVIDIA; se trata de una cuantización de un modelo de terceros.
- Riesgo de alucinación visual y de audio: no se documentan métricas de fidelidad respecto al prompt en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; el rendimiento multilingüe no está especificado.
- Los detalles del dataset de entrenamiento original figuran como no divulgados, lo que limita la evaluación de riesgos de sesgo y de contenido.
- La fecha de creación del repositorio (2026-12-08) y la fecha de publicación indicada en la model card (12/01/2026) deben verificarse antes de citar el modelo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/max00700000/MiniMax-H3-NVFP4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
- Dataset de calibración VideoUFO: https://huggingface.co/datasets/WenhaoWang/VideoUFO
- Conjunto de prompts H3 acceleration arena: https://huggingface.co/spaces/multimodalart/h3-acceleration-arena/blob/main/prompts/prompts.json

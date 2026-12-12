# apple/FastFrames-S

## Resumen

FastFrames-S es un modelo de generación de vídeo texto-a-vídeo (text-to-video) desarrollado por Apple, presentado en el artículo *FastFrames: Video Generation at Interactive Latency* (arXiv:2611.23226). Se trata de un modelo autorregresivo de difusión de vídeo en dos pasos que genera vídeo a 480p con latencia interactiva, es decir, del orden de decenas de milisegundos por fotograma en lugar de los segundos o minutos habituales en modelos de difusión de vídeo convencionales.

Con 1.3 mil millones de parámetros, FastFrames-S es la variante pequeña de una familia que también incluye FastFrames-L (14B). El modelo parte de Wan2.1-T2V-1.3B y de la receta Causal Forcing++, manteniendo congelado el generador Causal Forcing++ de dos pasos y entrenando las redes que lo rodean (decodificador de píxeles y red de refinamiento de KV). El resultado es un generador que produce clips de 832 × 480 píxeles, 81 fotogramas a 16 fps, con un coste de inferencia muy reducido.

La relevancia del modelo reside en su enfoque de latencia: según el perfilado publicado, la generación completa de un fotograma cuesta aproximadamente 35,4 ms en una sola GPU (16,1 ms para la evaluación DiT en t=1000, 16,2 ms en t=833, 2,2 ms de refinamiento KV y 0,9 ms de decodificador de píxeles). Esto lo sitúa en el terreno de la generación de vídeo interactiva, un nicho poco explorado frente a los modelos de difusión de vídeo de alta calidad pero mucho más lentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo autorregresivo en dos pasos (basado en Causal Forcing++ sobre Wan2.1-T2V-1.3B) |
| Parametros totales | 1.3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de generación de 81 fotogramas a 16 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo es texto-a-vídeo; el prompt se procesa vía el codificador de texto de Wan2.1) |
| Licencia | apple-amlr (Apple Sample Code License para el código; los pesos de LingBot-World v2 siguen CC BY-NC-SA 4.0) |
| Formato de pesos | no disponible (repo de 1,8 GB; se descargan vía la guía de checkpoints del repositorio GitHub) |

## Arquitectura y entrenamiento

FastFrames-S es un modelo de difusión de vídeo autorregresivo que genera fotogramas de forma secuencial manteniendo una caché KV completa. La arquitectura se apoya en un transformer de difusión (DiT) que se evalúa en dos pasos de ruido (t=1000 y t=833), seguido de una red de refinamiento de KV y un decodificador de píxeles. El generador de dos pasos por fotograma (Causal Forcing++) se mantiene congelado durante el entrenamiento; lo que se entrena son las redes auxiliares que lo rodean.

El proceso de entrenamiento parte de Wan2.1-T2V-1.3B. Según la model card, para FastFrames-L se destila primero Wan2.1-14B en un modelo causal de dos pasos siguiendo la receta Causal Forcing++, y después se entrenan el decodificador de píxeles y la red de refinamiento de KV de la misma forma que en FastFrames-S. Se publican todos los checkpoints intermedios: el profesor causal entrenado sobre latentes de Wan2.1-14B, el modelo destilado por consistencia, el modelo destilado por DMD y el generador final con decodificador de píxeles y red de refinamiento KV. La innovación técnica principal es la reducción del número de evaluaciones del DiT por fotograma a dos, combinada con una caché KV persistente, lo que permite la latencia interactiva.

## Capacidades

- Generación de vídeo texto-a-vídeo a 832 × 480 píxeles, 81 fotogramas a 16 fps.
- Generación autorregresiva fotograma a fotograma con caché KV completa, lo que permite streaming de vídeo con latencia baja.
- Control de cámara condicionado: la model card menciona una demo interactiva con LingBot que permite control fluido de cámara.
- Integración con LingBot 1.3B: se libera una versión optimizada de LingBot 1.3B, 16 veces más rápida que el modelo oficial, para la demo interactiva.
- Reproducibilidad de la evaluación VBench (Quality / Semantic / Total) mediante scripts del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de vídeo interactiva en tiempo real: con ~35 ms por fotograma en una sola GPU, el modelo puede alimentar aplicaciones de creación de vídeo donde el usuario ajusta el prompt o la cámara y ve el resultado casi al instante, algo inviable con modelos de difusión de vídeo tradicionales.
- Previsualización rápida en pipelines de producción audiovisual: los equipos pueden generar borradores de 81 fotogramas a 480p para validar guiones gráficos antes de renderizar con modelos de mayor calidad.
- Control de cámara en demos interactivas: la integración con LingBot 1.3B optimizado permite demos donde el usuario controla la trayectoria de cámara en tiempo real.
- Investigación en generación de vídeo autorregresiva: el modelo y sus checkpoints intermedios (profesor causal, destilación por consistencia, DMD) sirven como base para estudiar destilación y decodificación causal en vídeo.
- Evaluación comparativa con VBench: el repositorio incluye scripts para reproducir las puntuaciones Quality, Semantic y Total, útil para benchmarks internos.
- Prototipado de aplicaciones de vídeo generativo en el ecosistema Apple: al ser un modelo de Apple con licencia apple-amlr, encaja en flujos de investigación y desarrollo internos de la compañía.
- Generación de clips cortos para redes sociales o contenido web: 81 fotogramas a 16 fps (~5 segundos) a 480p es un formato adecuado para previews y contenido ligero.

## Benchmarks y rendimiento

La model card menciona la reproducción de la Tabla 1 del artículo con puntuaciones VBench (Quality / Semantic / Total), pero no incluye los valores numéricos en la información proporcionada. El único dato cuantitativo disponible es el perfilado de latencia por componente:

| Componente | Llamadas | Latencia por llamada | Latencia total |
|---|---:|---:|---:|
| Evaluación DiT, t=1000 | 1 | 16,1 ms | 16,1 ms |
| Evaluación DiT, t=833 | 1 | 16,2 ms | 16,2 ms |
| Refinamiento KV | 1 | 2,2 ms | 2,2 ms |
| Decodificador de píxeles | 1 | 0,9 ms | 0,9 ms |
| **Total** | | | **35,4 ms** (artículo: 36 ms) |

No se han publicado resultados numéricos de benchmarks de calidad (VBench u otros) en la información disponible.

## Requisitos de hardware

- Entorno: Linux x86-64 con GPU NVIDIA y driver compatible con CUDA 12.8.
- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,8 GB, lo que sugiere que el modelo en precisión original cabe en GPUs de consumo, aunque no se confirma la cuantización ni el pico de memoria durante la inferencia.
- GPU recomendadas: el perfilado se realiza en 1 GPU para FastFrames-S y en 8 GPUs para FastFrames-L; no se especifica el modelo de GPU utilizado.
- Cabe en GPU de consumo: probablemente sí por tamaño (1,3B parámetros), pero no confirmado en la información disponible.
- Opciones de despliegue: scripts propios del repositorio (`scripts/generate.py`, `apps/lingbot/demo.py`), instalación con `uv sync`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~35,4 ms por fotograma en 1 GPU a 480p con caché KV completa (FastFrames-S).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFrames-S | 1.3B | Difusión de vídeo autorregresiva en 2 pasos | 81 fotogramas, 832×480, 16 fps | apple-amlr | Hugging Face (apple/FastFrames-S) |
| FastFrames-L | 14B | Difusión de vídeo autorregresiva en 2 pasos | 81 fotogramas, 832×480, 16 fps | apple-amlr | Hugging Face (apple/FastFrames-L) |
| Wan2.1-T2V-1.3B | 1.3B | Difusión de vídeo texto-a-vídeo | no disponible | no disponible en la información | Hugging Face (Wan-AI/Wan2.1-T2V-1.3B) |
| Causal Forcing++ | no disponible | Generador causal de dos pasos por fotograma | no disponible | no disponible en la información | GitHub (thu-ml/Causal-Forcing) |

La comparación con modelos de difusión de vídeo de propósito general (p. ej., otros T2V de 1-2B) no está disponible en la información proporcionada; no se aportan datos de calidad comparables.

## Limitaciones y advertencias

- Licencia apple-amlr: es necesario revisar los términos exactos para uso comercial; los pesos de LingBot-World v2 asociados siguen CC BY-NC-SA 4.0, lo que restringe el uso comercial de esa parte.
- El modelo está diseñado para 480p y 81 fotogramas a 16 fps; no se documenta soporte para resoluciones o duraciones mayores.
- No se dispone de información sobre sesgos, riesgo de alucinación visual o limitaciones idiomáticas del codificador de texto.
- La calidad de generación (VBench) no se cuantifica en la información disponible; el foco del artículo es la latencia, no necesariamente la fidelidad máxima.
- Requiere entorno Linux x86-64 con CUDA 12.8 y GPU NVIDIA; no se menciona soporte para CPU, macOS ni otras plataformas.
- El modelo se apoya en checkpoints de terceros (Wan2.1, Causal Forcing++, LingBot) cuya disponibilidad y licencias deben verificarse por separado.
- No se documentan mecanismos de seguridad, filtros de contenido ni moderación de prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apple/FastFrames-S
- Modelo FastFrames-L: https://huggingface.co/apple/FastFrames-L
- Página del proyecto: https://apple-aiml-research.github.io/ml-fastframes/
- Artículo arXiv: https://arxiv.org/abs/2611.23226
- Repositorio GitHub: https://github.com/apple-aiml-research/ml-fastframes
- Guía de instalación y checkpoints: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/installation.md#checkpoints
- Guía de inferencia y perfilado: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/inference.md
- Guía de entrenamiento: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/training.md
- Guía de LingBot: https://github.com/apple-aiml-research/ml-fastframes/blob/main/docs/lingbot.md
- Licencia Apple Sample Code: https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE
- Licencia LingBot: https://github.com/apple-aiml-research/ml-fastframes/blob/main/LICENSE_LINGBOT
- Agradecimientos: https://github.com/apple-aiml-research/ml-fastframes/blob/main/ACKNOWLEDGEMENTS
- Wan2.1: https://github.com/Wan-Video/Wan2.1
- Self-Forcing: https://github.com/guandeh17/Self-Forcing
- Causal Forcing++: https://github.com/thu-ml/Causal-Forcing

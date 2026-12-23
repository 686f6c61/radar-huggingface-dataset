# DRDOOM5378/Sentinel-Video

## Resumen

Sentinel-Video es un adaptador LoRA de generacion de video texto-a-video publicado por el usuario DRDOOM5378 (Vijay Kumar Reddy) sobre el modelo base Wan-AI/Wan2.1-T2V-1.3B-Diffusers. Su proposito es convertir prompts de texto en clips verticales cortos (formato 9:16, 480x832, 16 fps, unos 3 segundos) siguiendo instrucciones de estilo como cartoon coding-reel, cinematic, anime, code-tutorial o personajes 3D. El adaptador se distribuye bajo licencia Apache-2.0 y se integra mediante la libreria diffusers.

El modelo esta pensado para contenido de tipo "devreel": reels verticales de tematica de desarrollo de software. El autor indica explicitamente que los personajes son sinteticos o genericos y que no esta entrenado para clonar rostros de personas reales. El repositorio incluye ademas un modo de video largo (`long_video.py` y un notebook de demo con Gradio) que encadena segmentos de 81 frames usando Wan2.1-VACE-1.3B-diffusers para continuar desde los ultimos 8 frames del segmento anterior, con el primer frame como referencia fija de personaje y estilo.

La relevancia actual es limitada pero concreta: es un ejemplo de adaptacion LoRA ligera (1.3B de parametros base) para generacion de video vertical con estilos especializados, con un pipeline de extension a videos largos (15 s, 60 s, 5 min) documentado, aunque el propio autor senala que no se ha medido el rendimiento real en GPU y que el estado de entrenamiento se actualiza segun terminan las ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.1-T2V-1.3B (modelo de difusion texto-a-video) |
| Parametros totales | No disponible (modelo base de 1.3B; el LoRA no reporta su tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; genera clips de 33 frames / ~3 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos de diffusers (subcarpeta `lora`), cargables con `pipe.load_lora_weights` |

## Arquitectura y entrenamiento

Sentinel-Video es un adaptador LoRA, no un modelo completo: se aplica sobre Wan-AI/Wan2.1-T2V-1.3B-Diffusers, un modelo de difusion texto-a-video de 1.3B de parametros. La inferencia se realiza con `WanPipeline` de diffusers, cargando el VAE con `AutoencoderKLWan` en float32 y el pipeline en float16 sobre CUDA. El LoRA se carga desde la subcarpeta `lora` del repositorio.

Los datos de entrenamiento documentados son dos fuentes: 29 clips verticales propios del autor (codeinreallife_ Dev Tools Reels), etiquetados como "devreel style", y 220 clips cortos de finetrainers/OpenVid-1k-split (subconjunto de OpenVid-1M, CC-BY-4.0) con puntuacion estetica >= 5.3 y sin personas mencionadas, recortados en 9:16. Los clips son de 480x832, 16 fps y unos 3 segundos. El autor afirma que no se usaron reels de Instagram de otros creadores.

Para el modo de video largo se describen datos adicionales de continuacion: 26 clips continuos mas largos (ventanas de 10 s de reels propios) y 19 pares de continuacion (clip N seguido de clip N+1), almacenados en el dataset privado DRDOOM5378/sentinel-video-data bajo `long/`. El pipeline de extension divide el prompt en una lista de planos, genera el primer segmento con Wan2.1-T2V-1.3B (mas el LoRA cuando existe) y continua cada segmento posterior desde los ultimos 8 frames del anterior con Wan2.1-VACE-1.3B-diffusers, usando el primer frame como referencia fija. Cada segmento se guarda en `renders/<job>/` si hay token de HF, y ffmpeg une los segmentos eliminando frames solapados y anadiendo crossfades.

## Capacidades

- Generacion de video texto-a-video en formato vertical 9:16 (480x832, 16 fps, ~3 s por clip de 33 frames).
- Seguimiento de instrucciones de estilo: cartoon coding-reel, cinematic, anime, code-tutorial y personajes 3D.
- Generacion de personajes sinteticos o genericos; no clonacion de rostros reales.
- Modo de video largo mediante encadenado de segmentos de 81 frames (~5 s a 16 fps) con continuidad por los ultimos 8 frames y referencia de estilo fija.
- Reanudacion de renders largos guardando segmentos intermedios en un repositorio de Hugging Face.
- Postprocesado con ffmpeg: union de segmentos, eliminacion de frames solapados, crossfades y superposicion opcional de texto.
- Demo interactiva con Gradio en Colab o Kaggle (notebook `sentinel_video_demo.ipynb`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues (no aplican a un modelo texto-a-video).

## Casos de uso

- Creacion de reels verticales de tematica de desarrollo: el modelo genera clips 9:16 de ~3 s con estilo "devreel" a partir de un prompt, adecuado para contenido corto de redes sociales sobre programacion.
- Tutoriales de codigo en video: con el estilo code-tutorial, se pueden generar planos de desarrolladores escribiendo en un portatil o mostrando pantallas de codigo para insertar en videos educativos.
- Prototipado rapido de storyboards: generar clips cortos con estilos cinematic o anime para validar ideas visuales antes de una produccion mayor.
- Videos largos de 15 s a 5 min: usando `long_video.py`, se divide el prompt en planos y se encadena cada segmento con Wan2.1-VACE-1.3B-diffusers, manteniendo el primer frame como referencia de personaje y estilo para limitar el drift.
- Renders reanudables en entornos gratuitos: el guardado de segmentos en `renders/<job>/` permite continuar un render de 5+ minutos en una sesion posterior de Kaggle o Colab cuando se agota el tiempo de GPU.
- Generacion de clips con personajes 3D genericos: util para piezas de marca o contenido de fantasia sin necesidad de rostros reales, dado que el modelo no esta entrenado para clonar personas.
- Automatizacion de contenido con postprocesado: el pipeline con ffmpeg permite unir segmentos, aplicar crossfades y superponer texto, integrable en un flujo de publicacion de videos verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo incluye una estimacion de tiempo de render no medida: asumiendo una T4 o P100 gratuita, aproximadamente 2 a 5 minutos por segmento de 5 s a 30 pasos y 480x832, lo que equivale a unos 25 a 60 minutos de GPU por minuto de video (60 s en ~25-60 minutos; 5 min en ~2-5 horas). El propio autor indica que estos tiempos se reemplazaran tras la primera ejecucion real en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 1.3B de parametros y la inferencia se ejecuta en float16 sobre CUDA, lo que sugiere que cabe en GPUs consumer, pero no se proporciona una cifra concreta.
- GPU recomendadas: el autor menciona T4 y P100 (entornos gratuitos de Colab y Kaggle) como referencia para el modo de video largo; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun la referencia a T4 y P100 del autor; no se detallan modelos concretos de consumer.
- Opciones de despliegue: diffusers (`WanPipeline`, `AutoencoderKLWan`), `load_lora_weights`; demo con Gradio en Colab o Kaggle; postprocesado con ffmpeg. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no medidos; estimacion del autor de 2 a 5 minutos por segmento de 5 s en T4/P100 a 30 pasos y 480x832.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-Video (LoRA sobre Wan2.1-T2V-1.3B) | Base 1.3B; LoRA no reportado | Clips de ~3 s (33 frames); modo largo hasta 5 min por encadenado | Sin benchmarks publicados | Apache-2.0 | Hugging Face (DRDOOM5378/Sentinel-Video) |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | 1.3B | No disponible en la informacion | No disponible | Apache-2.0 (segun la model card) | Hugging Face |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers | 1.3B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (usado para continuacion) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de entrenamiento incompleto: el autor indica que el estado de entrenamiento y los clips de muestra se anaden segun terminan las ejecuciones, por lo que el adaptador puede no estar finalizado.
- Sin benchmarks ni mediciones reales: no hay resultados de calidad ni tiempos de render medidos en GPU; la estimacion de 25-60 minutos de GPU por minuto de video es aproximada.
- Sesgos conocidos: no disponibles; el dataset incluye OpenVid-1k-split filtrado con puntuacion estetica >= 5.3 y sin personas mencionadas, lo que puede sesgar el contenido hacia escenas genericas.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede generar artefactos, incoherencias temporales y deriva de personaje en videos largos; el modo largo usa el primer frame como referencia para limitarlo, pero no lo elimina.
- Limitaciones de formato: clips de 480x832, 16 fps y ~3 s; el modo largo depende de encadenado por segmentos y de ffmpeg para unir y aplicar crossfades.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos de terceros (OpenVid-1k-split, CC-BY-4.0) imponen sus propias condiciones de atribucion.
- No clonacion de rostros: el modelo no esta entrenado para replicar caras reales; los personajes son sinteticos o genericos.
- Dependencia de infraestructura: el modo largo requiere token de HF para guardar segmentos y reanudar renders, y sesiones de GPU gratuitas (Colab/Kaggle) con limites de tiempo.
- Idiomas: no disponibles; no se documenta soporte multilingue en prompts.

## Enlaces

- Hugging Face: https://huggingface.co/DRDOOM5378/Sentinel-Video
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Modelo de continuacion: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- Dataset de continuacion (privado): https://huggingface.co/datasets/DRDOOM5378/sentinel-video-data
- Dataset de entrenamiento de terceros: https://huggingface.co/datasets/finetrainers/OpenVid-1k-split
- Resultado de busqueda web no relacionado (Discord, Wikipedia): https://en.m.wikipedia.org/wiki/Discord

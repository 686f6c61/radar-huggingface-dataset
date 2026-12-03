# itslenoid/stable-audio-3-small-music-lofi-jazz-lora

## Resumen

El repositorio `itslenoid/stable-audio-3-small-music-lofi-jazz-lora` contiene un adaptador LoRA de tipo DoRA-rows de solo 9,6 MB para el modelo de generación musical `stabilityai/stable-audio-3-small-music` (también conocido como `sm-music`). Lo desarrolla el usuario itslenoid y su función es especializar el modelo base en la generación de pistas instrumentales de lo-fi jazz con textura de vinilo, tempo entre 65 y 85 BPM y una paleta de instrumentos concreta: piano cálido, Rhodes desafinado, guitarra suave, saxo melancólico y baterías con escobillas.

El adaptador se entrenó con 507 segmentos de audio de entre 23 y 30 segundos extraídos de 120 pistas fuente repartidas en cinco subgéneros de lo-fi jazz, con un dataset sintético generado mediante la herramienta Synthetic-Conductor y el proceso de fine-tuning ejecutado con Bard sobre el framework MLX de Apple Silicon. El resultado es un adaptador de rango 8 y alpha 8 entrenado durante 1.000 pasos que se carga sobre el modelo base en tiempo de inferencia.

La relevancia de esta ficha es doble: por un lado, muestra un caso práctico de fine-tuning eficiente de un modelo de audio generativo en hardware de consumo (Apple M1 Pro con 16 GB de memoria unificada); por otro, ilustra el patrón de distribución de adaptadores LoRA ligeros frente a checkpoints fusionados completos. El adaptador está publicado con licencia MIT, aunque el modelo base sobre el que opera tiene su propia licencia de Stability AI, lo que condiciona el uso comercial del conjunto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA-rows (LoRA) sobre el modelo de difusión de audio Stable Audio 3 Small Music (`sm-music`) |
| Parámetros totales | No disponible (adaptador de 9,6 MB; el modelo base no reporta su recuento en la información disponible) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la generación se controla por duración en segundos, no por tokens) |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; el modelo base se ejecuta en MLX) |
| Idiomas soportados | No disponible (modelo de audio; las indicaciones de prompt están en inglés) |
| Licencia | MIT (adaptador); el modelo base se rige por la Stability AI Community License |
| Formato de pesos | Safetensors (adaptador); el checkpoint fusionado alternativo se distribuye en `.npz` comprimido |

## Arquitectura y entrenamiento

El adaptador es un DoRA-rows de rango 8 y alpha 8, es decir, una variante de LoRA que descompone la actualización de pesos en magnitud y dirección para mejorar la estabilidad del ajuste fino con rangos bajos. Se aplica sobre el modelo de difusión de audio Stable Audio 3 Small Music, que genera audio a partir de texto mediante un proceso de difusión iterativo; el adaptador modifica los pesos de las capas seleccionadas del modelo base sin alterar su arquitectura. El entrenamiento se realizó en MLX sobre Apple Silicon con compilación MLX activada y gradient checkpointing, con una tasa de aprendizaje de 3e-4, muestreo de timesteps uniforme, dropout de CFG de 0,1, dist-shift en modo `full` y recorte latente de 1.300 (aproximadamente 120 segundos) con recorte aleatorio activado.

Los datos de entrenamiento proceden del dataset `itslenoid/jazz-lofi`, generado con Synthetic-Conductor, y constan de 507 segmentos de 23 a 30 segundos extraídos de 120 pistas fuente. La composición por subgénero es: 30 pistas de Noir Minor Lo-Fi, 24 de Midnight Study Beats, 24 de Neo-Soul & Jazz Hop, 24 de Reharmonized Tape Loops y 14 de Rainy Rhodes Chill. El fine-tuning se ejecutó con la herramienta Bard durante 1.000 pasos, con un tiempo de entrenamiento de 1.919 segundos (unos 32 minutos) y un rango de pérdida de 0,1 a 0 (el dato aparece truncado en la model card). No se reporta el uso de RLHF ni DPO, lo cual es coherente con un modelo de difusión de audio.

## Capacidades

- Generación de audio musical a partir de descripciones textuales, especializada en lo-fi jazz instrumental.
- Control de tempo mediante prompt, con un rango óptimo documentado de 65 a 85 BPM.
- Generación de texturas atmosféricas: crujido de vinilo, calidez de cinta, sonidos de lluvia, ambiente nocturno y sensación acogedora.
- Selección de instrumentación por prompt: piano cálido, Rhodes desafinado, guitarra suave, saxo melancólico, baterías suaves, con escobillas o "polvorientas".
- Generación de pistas de duración configurable (los ejemplos de la model card van de 45 a 50 segundos; el recorte latente de entrenamiento cubre hasta unos 120 segundos).
- Ejecución local en Apple Silicon mediante MLX, con un pico de memoria de aproximadamente 2,3 GB.
- Carga como adaptador sobre el modelo base mediante el flag `--lora` en el binario `sa3`, lo que permite intercambiar adaptadores sin recargar el modelo base.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es exclusivamente texto a audio.

## Casos de uso

- Producción musical de fondo para vídeo y pódcast: el adaptador genera pistas instrumentales de lo-fi jazz de 45 a 50 segundos con una sola pasada y 16 pasos de difusión, adecuadas como música de fondo libre de voces para contenido editorial.
- Generación de bandas sonoras para aplicaciones de concentración y estudio: los prompts de "midnight study beats" y "noir minor lo-fi" producen pistas coherentes con playlists de estudio, y el bajo consumo de memoria permite ejecutarlo en un portátil Apple Silicon.
- Prototipado rápido de ideas musicales: un compositor puede generar variaciones de ambiente (Rhodes desafinado, cinta reharmonizada) en unos 9 segundos por clip para evaluar direcciones antes de grabar.
- Diseño de sonido para videojuegos y experiencias interactivas: la generación condicionada por texto permite crear ambientes de jazz nocturno o de cafetería lluviosa bajo demanda, con tempo controlado por prompt.
- Creación de contenido para redes y streaming: la generación local sin dependencia de servicios en la nube facilita producir música de fondo original con licencia MIT para el adaptador (sujeta a la licencia del modelo base).
- Investigación en fine-tuning de modelos de audio: el adaptador sirve como ejemplo reproducible de entrenamiento DoRA sobre MLX con un dataset sintético pequeño (507 segmentos) y 1.000 pasos, útil para estudiar la eficiencia de adaptadores de bajo rango en difusión de audio.
- Experimentación con intercambio de adaptadores: al ser un LoRA de 9,6 MB, se puede cargar y descargar rápidamente para comparar estilos (por ejemplo, lo-fi jazz frente a otros adaptadores) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento y recursos: pico de RAM de aproximadamente 2,3 GB en un Apple M1 Pro con 16 GB de memoria unificada, tiempo de entrenamiento de 1.919 segundos para 1.000 pasos y un rango de pérdida de 0,1 a 0 (dato truncado). No se ofrecen comparaciones cuantitativas de calidad de audio (FAD, CLAP score u otras) frente al modelo base ni frente a alternativas.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 2,3 GB de memoria unificada en el pico de inferencia según la model card, medida en un Apple M1 Pro de 16 GB.
- GPU recomendadas: Apple Silicon (M1 Pro o superior) por el uso de MLX; no se documenta soporte para GPU NVIDIA ni CUDA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada (el pico reportado es de 2,3 GB, aunque el sistema operativo y el modelo base consumen memoria adicional).
- Opciones de despliegue: el binario `sa3` del repositorio `stable-audio-3/optimized/mlx/`, con el flag `--lora` apuntando al archivo safetensors del adaptador; también existe un checkpoint fusionado autónomo en `.npz` que no requiere cargador LoRA.
- Latencia y throughput: aproximadamente 9 segundos por clip según la model card, con 16 pasos de difusión y CFG 3,0; no se reportan métricas de throughput para lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `itslenoid/stable-audio-3-small-music-lofi-jazz-lora` (este) | Adaptador DoRA sobre difusión de audio | 9,6 MB (adaptador) | Clips de 45-50 s en ejemplos; recorte de entrenamiento ~120 s | MIT (adaptador) | Hugging Face, MLX |
| `itslenoid/stable-audio-3-small-music-lofi-jazz-fused` | Checkpoint fusionado | ~1,56 GB (`.npz` comprimido) | Igual que el anterior | Stability AI Community License | Hugging Face, MLX |
| `stabilityai/stable-audio-3-small-music` (base) | Modelo de difusión de audio | No disponible | No disponible | Stability AI Community License | Hugging Face |

No se dispone de información sobre otros adaptadores o modelos comparables de lo-fi jazz en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo proyecto y al modelo base.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en lo-fi jazz instrumental; fuera de ese género y de ese rango de tempo (65-85 BPM) su ventaja frente al modelo base se reduce o desaparece.
- Los prompts de la model card están en inglés; no se documenta soporte multilingüe para las indicaciones de texto.
- El adaptador requiere cargar el modelo base `sm-music` en inferencia, lo que añade consumo de memoria y complejidad de despliegue frente al checkpoint fusionado.
- La licencia MIT cubre solo el adaptador; el modelo base se rige por la Stability AI Community License, cuyas restricciones de uso comercial deben verificarse antes de producción.
- No se han publicado evaluaciones objetivas de calidad de audio ni comparaciones cuantitativas con el modelo base, por lo que la mejora cualitativa se basa en los ejemplos A/B incluidos en la model card.
- El entrenamiento se realizó sobre un dataset sintético pequeño (507 segmentos de 120 pistas), lo que puede limitar la diversidad tímbrica y aumentar el riesgo de sobreajuste a los estilos concretos del dataset.
- No se documentan sesgos específicos, pero al ser un modelo de audio generativo puede reproducir patrones estilísticos presentes en los datos de entrenamiento.
- El rango de pérdida reportado (0,1 a 0) aparece truncado en la model card, lo que impide evaluar la convergencia real del entrenamiento.
- No hay soporte documentado para GPU NVIDIA ni CUDA; el despliegue está atado al ecosistema MLX de Apple Silicon.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/itslenoid/stable-audio-3-small-music-lofi-jazz-lora
- Checkpoint fusionado: https://huggingface.co/itslenoid/stable-audio-3-small-music-lofi-jazz-fused
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-music
- Dataset de entrenamiento: https://huggingface.co/datasets/itslenoid/jazz-lofi
- Herramienta Synthetic-Conductor: https://github.com/project-kingmaker/synthetic-conductor
- Herramienta de fine-tuning Bard: https://github.com/project-kingmaker/bard

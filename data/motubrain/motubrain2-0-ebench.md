# Motubrain/MotuBrain2.0-EBench

## Resumen

Motubrain2.0-EBench es una política de manipulación robótica de cuatro cámaras, ajustada finamente a partir de Motubrain2.0-Base, un modelo mundo-acción de aproximadamente 20.000 millones de parámetros desarrollado por Motubrain (GensPI). El modelo resuelve el problema de control robótico generalista: a partir de observaciones RGB sincronizadas de varias vistas, el estado del robot y una instrucción en lenguaje natural, predice secuencias de acciones (chunks) para un brazo manipulador con chasis móvil. Es relevante porque un único checkpoint cubre tanto tareas de manipulación móvil como tareas de destreza sobre mesa, y lo hace con resultados que lideran la comparativa publicada en su informe de evaluación (73,5 % de éxito global en 26 tareas de EBench).

El modelo combina un transformador de difusión (DiT) para la generación de acciones con un VAE de vídeo (Wan 2.2), un codificador de texto T5Gemma y un estimador de profundidad (Depth Anything 3). Los pesos liberados corresponden a la media móvil exponencial (EMA) tras 50.000 pasos de ajuste fino sobre el modelo base. El repositorio ocupa 39 GB en safetensors y los pesos están en BF16.

La ficha se centra en el contrato de entrada/salida del checkpoint, sus resultados en EBench y los requisitos para ejecutarlo en inferencia offline. No se dispone de información sobre el entrenamiento del modelo base ni sobre sus datos de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo mundo-acción (world-action model) con DiT para acciones, VAE de vídeo Wan 2.2, codificador de texto T5Gemma y Depth Anything 3 |
| Parametros totales | 19.524.185.191 (~19,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la política consume una ventana de 5 fotogramas por vista: primer fotograma del episodio y 4 fotogramas previos separados 3 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (instrucciones en texto plano; el codificador es T5Gemma) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El checkpoint es una política de manipulación de cuatro cámaras construida sobre Motubrain2.0-Base. La política recibe observaciones RGB de las cámaras izquierda, de supervisión (overlook), derecha y superior (top), además del primer fotograma del episodio y cuatro fotogramas anteriores espaciados 3 pasos, y un estado del robot de 19 dimensiones (poses de ambos brazos, ambas pinzas y chasis, con posición XYZ y cuaternión XYZW). Con esa entrada y la instrucción en texto, predice un chunk de acciones.

El ajuste fino parte de los tres embeddings de vista aprendidos del modelo base y añade un embedding inicializado aleatoriamente para la cámara superior. Las imágenes de supervisión y superior se redimensionan a un área objetivo de 120.000 píxeles; cada imagen de muñeca usa 30.000 píxeles. El modelo nativo devuelve, además de `decoded_action` (36 × 19), las acciones DiT (`action`, 36 × 55 con 22/55 canales activos), los latentes de vídeo predichos (`video`) y una máscara booleana `decoded_valid`. Los pesos liberados son la EMA tras 50.000 pasos de ajuste fino. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de acciones de manipulación robótica en chunks de 36 pasos y 19 canales (poses de dos brazos, pinzas, incrementos XY del chasis y canal de guiñada fijado a cero).
- Control de manipulación móvil y de destreza sobre mesa con una única política.
- Fusión de cuatro flujos de cámara sincronizados con historial temporal (codificación `causal_5_to_2` con paso de 3 fotogramas).
- Condicionamiento por instrucción en lenguaje natural en texto plano.
- Predicción de latentes de vídeo como salida auxiliar del modelo mundo-acción.
- Estimación de profundidad integrada mediante Depth Anything 3.
- Salida con máscara de validez (`decoded_valid`) para filtrar coordenadas no válidas.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Manipulación móvil en simulación GenManip: la política se conecta al cliente de evaluación de EBench y ejecuta las 19 tareas de manipulación móvil con el embodiment ARX Lift2, usando las cuatro cámaras y el estado de 19 dimensiones.
- Tareas de destreza sobre mesa: el mismo checkpoint resuelve las 7 tareas de tabletop de EBench, lo que permite reutilizar una sola política para ambos entornos sin cambiar de modelo.
- Evaluación comparativa de políticas robóticas: sirve como referencia fuerte (73,5 % de éxito global) para contrastar nuevos métodos en el protocolo de EBench.
- Investigación en modelos mundo-acción: las salidas de latentes de vídeo permiten estudiar la relación entre la predicción visual y la acción generada.
- Generación de datos sintéticos de trayectorias: los chunks de acción con máscara de validez pueden alimentar pipelines de imitación o de aumento de datos en simulación.
- Adaptación a nuevos embodiments: el contrato de perfil (`profile.json`) y normalización permite mapear el controlador y la codificación de historial a otros robots, partiendo de los pesos ajustados.
- Prototipado de control con instrucciones en lenguaje natural: la entrada de instrucción en texto plano facilita interfaces de alto nivel para especificar tareas sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 510 episodios oficiales de simulación de EBench (19 tareas de manipulación móvil y 7 de tabletop; SR = tasa de éxito, score sobre 100):

| Política | SR móvil (%) | Score móvil | SR tabletop (%) | Score tabletop | SR global (%) | Score global |
|---|---:|---:|---:|---:|---:|---:|
| Motubrain 2.0-WAM (este release) | 72,7 | 83,3 | 75,7 | 84,0 | 73,5 | 83,5 |
| Motubrain 2.0-WAM Nano | 64,5 | 78,0 | 57,1 | 71,3 | 62,5 | 76,2 |
| PICA-WAM | 67,5 | 78,3 | 45,0 | 66,3 | 61,4 | 74,9 |
| OpenWAM-α | 60,2 | 74,1 | 42,1 | 59,6 | 55,3 | 70,0 |
| Vela | 51,7 | 66,1 | 44,3 | 64,1 | 49,7 | 65,5 |
| InternW0-Δ | 55,0 | 70,0 | 33,6 | 55,2 | 49,2 | 66,0 |
| Qwen-RobotManip | 43,9 | 57,6 | 50,0 | 69,7 | 45,6 | 60,8 |
| π₀.₅ | 45,9 | 57,8 | 29,3 | 45,3 | 41,4 | 54,4 |
| InternVLA-A1.5 | 42,3 | 56,2 | 12,1 | 21,6 | 34,2 | 46,8 |
| π₀ | 34,0 | 46,8 | 32,9 | 49,4 | 33,7 | 47,5 |
| GigaBrain-0.7 | 31,6 | 41,4 | 37,9 | 59,0 | 33,3 | 46,0 |
| Cosmos3-Edge | 33,2 | 46,6 | 18,6 | 31,6 | 29,3 | 42,5 |
| Fast-WAM | 34,0 | 46,1 | 2,9 | 13,0 | 25,6 | 37,1 |
| X-VLA | 29,3 | 40,2 | 8,6 | 24,1 | 23,7 | 35,8 |

El checkpoint supera a la variante Nano en 11,0 puntos porcentuales de éxito y 7,3 puntos de score en las 26 tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~19,5 B de parámetros en BF16 los pesos ocupan aproximadamente 39 GB, por lo que se requiere una GPU con al menos 40 GB de memoria para cargar el modelo completo en BF16.
- GPU recomendadas: no disponibles en la información; por tamaño, encajan A100 80 GB, H100 80 GB o GPUs con 48 GB o más.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 de 24 GB) en BF16 sin cuantización, y no se documentan tipos de cuantización.
- Despliegue: inferencia offline mediante `python -m motubrain2.inference` del repositorio Motubrain-2.0, con el extra `geometry`. Carga por separado el VAE Wan 2.2, el codificador T5Gemma y Depth Anything 3; requiere acceso aprobado a T5Gemma y una máquina CUDA con soporte BF16. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Muestreo: schedule Euler de 30 pasos con `--video-shift 6` y `--action-shift 1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SR global EBench (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Motubrain2.0-EBench | ~19,5 B | no disponible | 73,5 | CC BY-NC-SA 4.0 | Hugging Face |
| Motubrain 2.0-WAM Nano | no disponible | no disponible | 62,5 | no disponible | no disponible |
| PICA-WAM | no disponible | no disponible | 61,4 | no disponible | no disponible |
| π₀.₅ | no disponible | no disponible | 41,4 | no disponible | no disponible |

Las alternativas se comparan únicamente por su resultado en EBench según la tabla publicada; no se dispone de datos de parámetros, contexto ni licencia para ellas en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- El checkpoint está ajustado para el embodiment ARX Lift2 en la simulación GenManip; su transferencia a robots reales u otros entornos no está validada en la información disponible.
- El contrato de entrada es estricto: requiere cuatro cámaras sincronizadas, historial de cinco fotogramas por vista con paso de 3, estado de 19 dimensiones y normalización que coincida con la revisión de los pesos.
- La conversión de cuaterniones de XYZW a WXYZ y la expansión de las pinzas a los dedos emparejados son pasos manuales obligatorios para ejecutar en GenManip.
- Requiere acceso aprobado a T5Gemma y descarga de modelos auxiliares (Wan 2.2, Depth Anything 3), lo que añade dependencias externas y latencia de carga.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de la distribución de EBench; los resultados proceden exclusivamente de simulación.
- El canal de guiñada de las acciones está fijado a cero, lo que limita la rotación del chasis en las trayectorias generadas.
- No se dispone de información sobre cuantización, por lo que el despliegue en hardware limitado no está soportado de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Motubrain/MotuBrain2.0-EBench
- Modelo base: https://huggingface.co/Motubrain/Motubrain2.0-Base
- Código de Motubrain 2.0: https://github.com/shengshu-ai/Motubrain-2.0
- Documentación de evaluación (EBench): https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/evaluation.md#ebench
- Documentación de uso e instalación: https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/usage.md
- EBench: https://internrobotics.github.io/EBench-home/
- T5Gemma (codificador de texto): https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Wan 2.2 (VAE de vídeo): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Depth Anything 3: https://huggingface.co/depth-anything/DA3-LARGE-1.1

# Motubrain/Motubrain2.0-robocasa365

## Resumen

Motubrain 2.0 · RoboCasa365 es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por Motubrain, orientado a la manipulación de un robot PandaOmron dentro del simulador RoboCasa365. No es un modelo de lenguaje conversacional: su función es mapear observaciones RGB multicámara, estado del robot e instrucciones en lenguaje natural a secuencias de acciones motoras de 72 pasos y 12 canales. El checkpoint aquí descrito es la variante ajustada para RoboCasa365 y publicada como bundle de inferencia junto con su configuración y sampler.

El modelo combina un encoder de texto congelado (t5gemma-9b-9b-prefixlm-it), un VAE de vídeo derivado de Wan2.2-TI2V-5B, un backbone de geometría multi-vista DA3-LARGE-1.1 y un policy head basado en DiT con un student de consistencia de cuatro pasos. El total de parámetros del repositorio asciende a 19.523.603.516 (unos 19,5 mil millones) y el repo ocupa 39,0 GB en safetensors. Su relevancia radica en que publica una política con contrato de E/S explícito, perfil de robot y datos de normalización versionados, lo que facilita reproducir la evaluación en simulación.

La evaluación reportada por el autor cifra un 64,7 % de éxito global en 50 tareas de cocina simuladas tras fine-tuning sobre Human300, con un 81,7 % en tareas atómicas vistas y un 39,3 % en tareas compuestas no vistas. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, y varios componentes de terceros imponen condiciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política VLA con policy head DiT, student de consistencia de 4 pasos, encoder de texto congelado (t5gemma-9b-9b-prefixlm-it), VAE de vídeo (Wan2.2-TI2V-5B) y backbone de geometría (DA3-LARGE-1.1) |
| Parámetros totales | 19.523.603.516 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de vídeo de 13 frames con 6 acciones por frame; 5 frames de historial codificados en 2 latentes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (con componentes de terceros bajo licencias propias) |
| Formato de pesos | safetensors (model.safetensors, config.json, sampling.json, profile.json) |

## Arquitectura y entrenamiento

El checkpoint es una política de acción que recibe tres vistas RGB (cámara externa izquierda, eye-in-hand y externa derecha), cada una con el primer frame del episodio y cuatro frames anteriores espaciados 3 frames, además de un estado del robot de 16 dimensiones (gripper, efector final y base móvil) y una instrucción en texto plano. La salida decodificada es una matriz de 72 pasos × 12 canales que cubre XY y yaw de la base, torso, modo de control, incrementos de traslación y rotación del efector final, y gripper. El adaptador del simulador convierte los canales de modo y gripper en comandos discretos.

El sistema se apoya en un student de consistencia de cuatro pasos que predice los 72 pasos de acción, con tres embeddings de cámara correspondientes a cabeza, muñeca derecha y vista lateral. El VAE de vídeo trabaja sobre una ventana de 13 frames con 6 acciones por frame de vídeo, y el perfil RoboCasa365 codifica cinco frames de historial con stride 3 en dos latentes. El encoder de texto t5gemma-9b-9b-prefixlm-it se usa congelado para las instrucciones, y DA3-LARGE-1.1 aporta características de geometría multi-vista como condicionamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; sí se menciona fine-tuning sobre Human300.

## Capacidades

- Generación de acciones motoras de 72 pasos × 12 canales para un robot PandaOmron en simulación RoboCasa365.
- Percepción multi-vista a partir de tres cámaras RGB, con historial de cinco frames codificado en dos latentes.
- Condicionamiento por instrucciones en lenguaje natural mediante un encoder de texto congelado.
- Predicción de latentes de vídeo (`video`) además de las acciones, útil para supervisión o análisis interno.
- Máscara booleana `decoded_valid` que indica la validez de cada acción decodificada.
- Control de base móvil, torso, efector final y gripper en un único vector de acción.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento conversacional, visión general, audio ni modo thinking.

## Casos de uso

- Evaluación de políticas VLA en simulación: usar el checkpoint con el perfil y los datos de normalización de la misma revisión para reproducir el protocolo de RoboCasa365 y comparar tasas de éxito en tareas atómicas y compuestas.
- Investigación en manipulación robótica con instrucciones en lenguaje natural: el contrato de E/S explícito permite integrar el modelo en pipelines de experimentación que varíen instrucciones o vistas de cámara.
- Benchmarking de tareas compuestas no vistas: el split de 16 tareas compuestas no vistas (39,3 % de éxito) sirve para medir generalización ante plantillas de tarea retenidas.
- Estudio de consistencia y destilación: el student de cuatro pasos y la predicción de 72 acciones por inferencia permiten analizar el equilibrio entre coste computacional y calidad de acción.
- Análisis de condicionamiento geométrico: el uso de DA3-LARGE-1.1 como backbone congelado facilita experimentos sobre cómo afectan las características multi-vista al rendimiento en manipulación.
- Prototipado de adaptadores de simulador: el modelo devuelve canales de modo y gripper que un adaptador convierte en comandos discretos, útil para desarrollar integraciones con otros entornos simulados.
- Docencia y divulgación en robótica: el bundle incluye configuración, sampler y perfil, lo que simplifica montar demostraciones reproducibles en un entorno controlado.

## Benchmarks y rendimiento

Resultados reportados por el autor en RoboCasa365 tras fine-tuning sobre Human300 (50 rollouts por semilla, media de tres semillas):

| Split de tareas | Tareas | Tasa de éxito |
|---|---:|---:|
| Atómicas, vistas | 18 | 81,7 % |
| Compuestas, vistas | 16 | 71,3 % |
| Compuestas, no vistas | 16 | 39,3 % |
| **Global** | **50** | **64,7 %** |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 19,5 mil millones de parámetros y pesos en safetensors, el repositorio ocupa 39,0 GB, por lo que la carga en precisión nativa requiere al menos ese orden de memoria, más el VAE y el encoder de texto.
- GPU recomendadas: no disponible; por tamaño, se sitúa en el rango de GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, aunque no se confirma compatibilidad.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repo (39,0 GB) supera la VRAM de la mayoría de GPUs de consumo actuales en precisión nativa.
- Opciones de despliegue: CLI de inferencia de Motubrain con `--model` apuntando al directorio descargado; el VAE se carga a través de Diffusers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas VLA para manipulación en RoboCasa365) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Componentes de terceros con licencias propias: Wan2.2-TI2V-5B (Apache 2.0), t5gemma-9b-9b-prefixlm-it (Google Gemma Terms of Use) y DA3-LARGE-1.1 (código Apache 2.0, pesos CC BY-NC 4.0), que pueden imponer restricciones adicionales.
- El modelo está diseñado para el simulador RoboCasa365 con un robot PandaOmron; no se documenta transferencia a robots físicos ni a otros simuladores.
- El rendimiento cae notablemente en tareas compuestas no vistas (39,3 % frente a 81,7 % en atómicas vistas), lo que limita su uso en escenarios de generalización.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al ser una política de acción, el riesgo se traduce en acciones inválidas o no ejecutables, mitigado parcialmente por la máscara `decoded_valid`.
- Idiomas soportados no disponibles: el encoder de texto es t5gemma, pero no se confirma qué lenguas maneja para las instrucciones.
- Es imprescindible cargar perfil y datos de normalización de la misma revisión que los pesos; mezclar revisiones puede invalidar las acciones.
- No se documentan cuantizaciones oficiales ni opciones de despliegue en producción más allá de la CLI de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Motubrain/Motubrain2.0-robocasa365
- Guía de evaluación RoboCasa365: https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/benchmarks/robocasa365.md
- Protocolo de evaluación completo: https://github.com/shengshu-ai/Motubrain-2.0/blob/main/docs/benchmarks/evaluation.md#robocasa365
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode
- Wan2.2-TI2V-5B (Diffusers): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers#license-agreement
- Términos de uso de Google Gemma: https://ai.google.dev/gemma/terms
- DA3 (Depth-Anything-3) código: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/main/LICENSE
- DA3 pesos (CC BY-NC 4.0): https://github.com/ByteDance-Seed/Depth-Anything-3/blob/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4/README.md#L221

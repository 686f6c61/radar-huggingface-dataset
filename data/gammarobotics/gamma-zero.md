# GammaRobotics/Gamma-Zero

## Resumen

Gamma-Zero (γ0) es un modelo de tipo world-action model para loco-manipulación de robots humanoides, desarrollado por GammaRobotics. Se presenta en el artículo "Gamma-Zero (γ0): A Coarse-to-Fine World-Action Model for Humanoid Loco-Manipulation" (arXiv:2612.44265) y se distribuye como un conjunto de checkpoints de inferencia para el robot Unitree G1 en los simuladores HumanoidArena Base y LocoManiLab.

El repositorio no contiene un único modelo monolítico, sino diez checkpoints de política (siete de tarea única y uno multi-tarea en HumanoidArena, uno atómico y uno composicional en LocoManiLab), un VAE compartido, tres tablas de prompts precalculadas y las grabaciones originales de ambos benchmarks. El problema que resuelve es generar acciones de locomoción y manipulación coordinadas a partir de observaciones y prompts, con un enfoque coarse-to-fine (de grueso a fino) que combina un modelo de mundo con la política de acción.

Es relevante ahora porque propone una formulación world-action aplicada a humanoides y publica artefactos reproducibles (pesos, prompts, vídeos y manifiestos de verificación) para evaluar en simulación. La licencia CC-BY-NC-4.0 restringe el uso comercial, y las evaluaciones publicadas solo cubren entornos simulados, no robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model coarse-to-fine (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo de robótica, no de texto) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (10 checkpoints de política + assets/vae.safetensors compartido + tablas de prompts en safetensors) |

Datos adicionales del repositorio: tamaño del repo 139,7 GB; los pesos ocupan aproximadamente 125 GiB; pipeline declarado `robotics`; etiquetas `robotics`, `humanoid`, `safetensors`.

## Arquitectura y entrenamiento

Gamma-Zero se describe como un world-action model con esquema coarse-to-fine para loco-manipulación de humanoides. El repositorio agrupa la propuesta en varias familias de políticas según el benchmark y el tipo de tarea: HumanoidArena single-task (7 checkpoints), HumanoidArena multi-task (1 checkpoint), LocoManiLab atomic (1 checkpoint) y LocoManiLab compositional (1 checkpoint), todas ellas compartiendo un VAE común (`assets/vae.safetensors`) y tablas de prompts cacheadas por modo.

No se ha publicado en la información disponible el número de parámetros, la composición del dataset, el volumen de tokens o muestras de entrenamiento, ni si se emplearon técnicas de RLHF, DPO u otros métodos de ajuste. Tampoco se detallan innovaciones concretas de inferencia (decodificación especulativa, atención lineal, etc.). El enfoque coarse-to-fine y la integración de un modelo de mundo con la política de acción son los elementos arquitectónicos destacados por el título del artículo.

## Capacidades

- Generación de políticas de acción para loco-manipulación de humanoides en simulación (Unitree G1).
- Ejecución de tareas únicas y multi-tarea en HumanoidArena Base.
- Ejecución de tareas atómicas y composicionales en LocoManiLab.
- Condicionamiento por prompts mediante tablas de prompts precalculadas por modo de evaluación.
- Representación compartida mediante un VAE común a todas las políticas.
- Reproducción de evaluaciones con grabaciones MP4 registradas por episodio y mapeadas en `videos/index.csv`.
- Verificación de integridad de artefactos mediante manifiestos SHA-256 (`ARTIFACTS.sha256`, `SHA256SUMS`).
- No disponible: soporte de tool calling, razonamiento multi-paso textual, capacidades multilingües, visión o audio en el sentido de un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa en HumanoidArena Base: cargar los siete checkpoints single-task o el multi-task junto con `prompts.safetensors` y reproducir las 21 grabaciones por modo para comparar políticas frente a líneas base del simulador.
- Investigación en loco-manipulación composicional: usar el checkpoint compositional de LocoManiLab con `prompts_compositional.safetensors` para estudiar cómo se generaliza la política a combinaciones de habilidades atómicas.
- Análisis de tareas atómicas: emplear el checkpoint atomic y sus 4.520 grabaciones para descomponer el rendimiento por habilidad y detectar modos de fallo.
- Desarrollo de modelos de mundo: reutilizar el VAE compartido y las políticas como base para experimentos de predicción de dinámica y planificación coarse-to-fine.
- Reproducibilidad de resultados de investigación: verificar pesos y vídeos con `./run.sh verify --weights --videos` y los manifiestos SHA-256 antes de publicar comparativas.
- Estudio de transferencia sim-to-real: usar las políticas y grabaciones simuladas como punto de partida para diseñar experimentos en robot físico, teniendo en cuenta que el propio autor advierte de que no se ha establecido rendimiento en hardware real.
- Integración en pipelines de evaluación automatizada: descargar solo una política concreta mediante el ejemplo de descarga selectiva de `ARTIFACTS.md` para reducir el consumo de disco frente a los 125 GiB completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye grabaciones de evaluaciones (21 episodios por modo en HumanoidArena; 4.520 y 4.820 en LocoManiLab atomic y compositional) y un `videos/index.csv` que mapea cada vídeo a su episodio y resultado registrado, pero las métricas numéricas no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos completos ocupan aproximadamente 125 GiB en disco (repo de 139,7 GB), pero no se especifica el tamaño por checkpoint ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. El tamaño agregado de los diez checkpoints sugiere GPU de clase A100/H100 para cargar el conjunto completo, aunque no hay datos oficiales.
- Cabe en GPU de consumo: no disponible; la descarga selectiva de una sola política (según `docs/ARTIFACTS.md`) es la vía indicada para reducir requisitos.
- Opciones de despliegue: inferencia mediante el repositorio de código `Gamma-Robot/Gamma-Zero` con `./run.sh verify --weights`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son políticas de robótica, no modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: reservar al menos 125 GiB para pesos, más espacio para los ZIP de grabaciones y los MP4 extraídos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world-action models para humanoides) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Evaluaciones solo en simulación: el autor indica explícitamente que los resultados reportados cubren entornos simulados y no establecen rendimiento en robots físicos.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial de los pesos; la licencia de software se aplica únicamente al código.
- Sin datos de sesgos: no se documentan sesgos conocidos ni análisis de robustez fuera de los benchmarks citados.
- Riesgo de alucinación: no aplica en el sentido de un modelo de lenguaje, pero no hay información sobre fallos de política o modos de error.
- Especificidad de plataforma: las políticas están entrenadas para el Unitree G1 y para los simuladores HumanoidArena Base y LocoManiLab; su uso fuera de esos entornos no está validado.
- Tamaño de descarga elevado (125 GiB de pesos, 139,7 GB de repo): requiere planificación de almacenamiento y ancho de banda.
- Dependencia de tablas de prompts: cada modo usa su propia tabla (`prompts.safetensors`, `prompts_atomic.safetensors`, `prompts_compositional.safetensors`); mezclarlas puede invalidar la evaluación.
- Componentes de terceros: consultar `THIRD_PARTY_NOTICES.md` para términos de componentes upstream.
- Idiomas y contexto: no disponibles; no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/GammaRobotics/Gamma-Zero
- Artículo (paper): https://huggingface.co/papers/2612.44265
- Repositorio de código y resultados de evaluación: https://github.com/Gamma-Robot/Gamma-Zero
- Instalación y verificación de artefactos: https://github.com/Gamma-Robot/Gamma-Zero/blob/main/docs/ARTIFACTS.md
- Checkpoints HumanoidArena single-task: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/single_task/checkpoints
- Checkpoints HumanoidArena multi-task: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/multi_task/checkpoints
- Checkpoints LocoManiLab atomic: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/atomic/checkpoints
- Checkpoints LocoManiLab compositional: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/compositional/checkpoints
- Grabaciones: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/recordings (single_task.zip, multi_task.zip, atomic.zip, compositional.zip)

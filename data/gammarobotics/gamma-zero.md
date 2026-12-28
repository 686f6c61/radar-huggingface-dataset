# GammaRobotics/Gamma-Zero

## Resumen

Gamma-Zero es un conjunto de políticas de inferencia para el robot humanoide Unitree G1, desarrollado por GammaRobotics y publicado en Hugging Face el 24 de diciembre de 2026. No es un modelo de lenguaje: se trata de un paquete de checkpoints de control motriz orientados a los simuladores HumanoidArena (modo Base) y LocoManiLab, con diez políticas entrenadas, un VAE compartido, tres tablas de prompts en caché y las grabaciones originales de ambos benchmarks.

El repositorio ocupa 139,7 GB, de los cuales aproximadamente 125 GiB corresponden a pesos en formato safetensors. La distribución incluye siete checkpoints para tareas individuales de HumanoidArena, uno multi-tarea, uno para tareas atómicas de LocoManiLab y uno para composicionales, acompañados de 21, 21, 4.520 y 4.820 grabaciones respectivamente. Es relevante ahora porque ofrece artefactos verificables (con manifiestos SHA256) para reproducir evaluaciones de locomoción y manipulación en robots humanoides simulados, un nicho con pocas referencias abiertas.

La model card no detalla arquitectura, número de parámetros, contexto, idiomas ni licencia, por lo que buena parte de las especificaciones técnicas figura como no disponible. La evaluación reportada se limita a entornos simulados y no establece rendimiento en robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (políticas de inferencia; incluye un VAE compartido en `assets/vae.safetensors`) |
| Parametros totales | No disponible (los pesos ocupan aproximadamente 125 GiB en total entre diez checkpoints y el VAE) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponible (aplicación robótica, no lingüística) |
| Licencia | No disponible (la model card indica que la licencia de software aplica al código; los términos de los componentes de terceros están en `THIRD_PARTY_NOTICES.md`) |
| Formato de pesos | Safetensors (checkpoints de política, VAE y tablas de prompts en `.safetensors`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de las políticas ni el proceso de entrenamiento: no se indican tipo de red (transformer, difusión, policy network, etc.), número de parámetros, volumen de datos, composición del dataset ni si hubo etapas de ajuste por refuerzo o preferencias. Lo único documentado es la estructura del paquete: diez checkpoints agrupados en cuatro modos de evaluación (HumanoidArena single-task con 7 checkpoints, HumanoidArena multi-task con 1, LocoManiLab atomic con 1 y LocoManiLab compositional con 1), un VAE compartido por todas las políticas y tres tablas de prompts en caché (`prompts.safetensors`, `prompts_atomic.safetensors` y `prompts_compositional.safetensors`).

Como innovación técnica documentada, el paquete incorpora grabaciones originales en MP4 preservando rutas, con un `videos/index.csv` que mapea cada grabación a su episodio y resultado registrado. HumanoidArena registró un episodio por tarea y semilla; LocoManiLab registró todos los episodios, incluidas las evaluaciones aleatorizadas. La verificación de integridad se realiza mediante `ARTIFACTS.sha256` para los MP4 y safetensors extraídos, y un manifiesto `SHA256SUMS` completo en el repositorio de GitHub.

## Capacidades

- Generación de políticas de control para el robot humanoide Unitree G1 en simulación.
- Ejecución de tareas individuales en HumanoidArena Base (7 checkpoints dedicados).
- Ejecución multi-tarea en HumanoidArena (1 checkpoint compartido).
- Ejecución de habilidades atómicas en LocoManiLab (1 checkpoint).
- Ejecución de tareas composicionales en LocoManiLab (1 checkpoint).
- Condicionamiento mediante tablas de prompts en caché específicas por modo.
- Reproducción de evaluaciones con grabaciones de referencia y resultados registrados por episodio.
- Verificación de artefactos mediante sumas SHA256.
- No se documentan capacidades de generación de texto, visión, audio, tool calling, uso de agentes ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas humanoides en simulación: el paquete incluye checkpoints, tablas de prompts y grabaciones de referencia, de modo que un equipo puede ejecutar `./run.sh verify --weights --videos` y contrastar sus resultados con los episodios registrados por el autor.
- Investigación en locomoción y manipulación con LocoManiLab: los checkpoints atomic y compositional permiten comparar el rendimiento en habilidades aisladas frente a tareas compuestas, con 4.520 y 4.820 grabaciones respectivamente como línea base.
- Benchmarking de tareas individuales en HumanoidArena: los siete checkpoints single-task cubren tareas concretas y facilitan medir transferencia o especialización frente al checkpoint multi-task.
- Construcción de pipelines de simulación a física: las políticas sirven como punto de partida en el simulador antes de cualquier traslado a hardware, aunque la model card advierte explícitamente de que no se ha establecido rendimiento en robots reales.
- Docencia y formación en robótica humanoide: el conjunto de grabaciones MP4 con índice por episodio y resultado permite analizar fallos y trayectorias sin necesidad de reproducir la simulación completa.
- Auditoría de integridad de artefactos en producción interna: los manifiestos SHA256 de pesos y vídeos permiten verificar que los checkpoints desplegados internamente coinciden con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados de evaluación están en el repositorio de GitHub (`https://github.com/Gamma-Robot/Gamma-Zero`), pero no incluye cifras en el texto proporcionado, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos completos ocupan aproximadamente 125 GiB, repartidos entre diez checkpoints y el VAE; la model card indica que la guía de descarga incluye un ejemplo para descargar una sola política, lo que reduce el espacio necesario, pero no se especifica el tamaño por checkpoint ni la memoria requerida en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la evaluación se ejecuta mediante el repositorio de GitHub con `./run.sh verify --weights`, en los simuladores HumanoidArena Base y LocoManiLab; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 139,7 GB, incluyendo grabaciones; la descarga selectiva con `hf download --include '*.safetensors'` reduce el volumen a unos 125 GiB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables (otras políticas humanoides publicadas para Unitree G1 en HumanoidArena o LocoManiLab) en la información proporcionada. No disponible.

## Limitaciones y advertencias

- Las evaluaciones reportadas cubren únicamente entornos simulados; la model card advierte de que no establecen rendimiento en robots físicos.
- La licencia no está disponible en la ficha de Hugging Face; la model card indica que la licencia de software aplica al código y que los componentes de terceros se rigen por los términos de `THIRD_PARTY_NOTICES.md`, que debe revisarse antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma o contexto, al no tratarse de un modelo de lenguaje.
- El tamaño del repositorio (139,7 GB, con unos 125 GiB solo de pesos) exige planificación de almacenamiento y ancho de banda; la descarga de una única política requiere seguir la guía `docs/ARTIFACTS.md`.
- Las políticas requieren el entorno del repositorio de GitHub y los simuladores HumanoidArena y LocoManiLab; no se documenta compatibilidad con otros simuladores ni con hardware real.
- La verificación de integridad de los archivos extraídos depende de `ARTIFACTS.sha256`; se recomienda ejecutarla antes de usar los checkpoints en cualquier evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GammaRobotics/Gamma-Zero
- Código y resultados de evaluación: https://github.com/Gamma-Robot/Gamma-Zero
- Instalación y verificación de artefactos: https://github.com/Gamma-Robot/Gamma-Zero/blob/main/docs/ARTIFACTS.md
- Checkpoints HumanoidArena single-task: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/single_task/checkpoints
- Checkpoints HumanoidArena multi-task: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/multi_task/checkpoints
- Checkpoints LocoManiLab atomic: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/atomic/checkpoints
- Checkpoints LocoManiLab compositional: https://huggingface.co/GammaRobotics/Gamma-Zero/tree/main/compositional/checkpoints
- Grabaciones HumanoidArena single-task: https://huggingface.co/GammaRobotics/Gamma-Zero/blob/main/recordings/single_task.zip
- Grabaciones HumanoidArena multi-task: https://huggingface.co/GammaRobotics/Gamma-Zero/blob/main/recordings/multi_task.zip
- Grabaciones LocoManiLab atomic: https://huggingface.co/GammaRobotics/Gamma-Zero/blob/main/recordings/atomic.zip
- Grabaciones LocoManiLab compositional: https://huggingface.co/GammaRobotics/Gamma-Zero/blob/main/recordings/compositional.zip
- Avisos de terceros: https://huggingface.co/GammaRobotics/Gamma-Zero/blob/main/THIRD_PARTY_NOTICES.md

# kelvinzhaozg/VQActFlow-LIBERO90-VQVAE

## Resumen

VQActFlow-LIBERO90-VQVAE es el tokenizador de acciones basado en VQ-VAE que utiliza la política VQActFlow, presentada en el artículo arXiv:2606.21600 ("VQActFlow: Vector-Quantized Action Mode Steering for Multi-Task Robot Manipulation"). Lo desarrolla un equipo académico liderado por Zhigen Zhao y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje: es un componente de un sistema de manipulación robótica multi-tarea que convierte secuencias de acciones continuas en tokens discretos.

El problema que resuelve es la tokenización eficiente de chunks de acción de 32 pasos y 7 dimensiones (típicos en control robótico de manipuladores) mediante un encoder convolucional temporal y una cuantización contra un codebook de 512 entradas con dimensión de embedding 256. La política y el crítico de VQActFlow se entrenan sobre este tokenizador manteniéndolo congelado, de modo que actúa como representación discreta compartida del espacio de acciones.

Es relevante en el contexto de la investigación en robótica porque aplica técnicas de cuantización vectorial, habituales en generación de imágenes y audio, al dominio del control motor, permitiendo un modelado discreto de "modos de acción" en tareas de manipulación. Con 1.800.711 parámetros, es un componente ligero que se integra en un pipeline mayor y no funciona de forma autónoma: no implementa `select_action`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VQ-VAE con encoder convolucional temporal (tokenizador de acciones) |
| Parametros totales | 1.800.711 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de 32 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; codebook de 512 entradas, dimensión de embedding 256) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El tokenizador emplea un encoder convolucional temporal que transforma chunks de acción de 32 pasos con 7 dimensiones en representaciones latentes, que después se cuantizan contra un codebook de 512 entradas con dimensión de embedding de 256. Es un VQ-VAE clásico adaptado al dominio de acciones robóticas: la cuantización vectorial discretiza el espacio continuo de acciones en un vocabulario finito de "modos de acción", lo que facilita el modelado posterior por parte de la política y el crítico.

Se entrenó sobre demostraciones del benchmark LIBERO-90 convertidas al formato LeRobot (dataset `kelvinzhaozg/libero_90`). La configuración completa de entrenamiento está en `train_config.json` y en `config/libero_90/vqvfm_cfg/train_vqvae.json` del repositorio de código. Una vez entrenado, el tokenizador se congela y sirve de base para entrenar la política VQActFlow y el crítico de viabilidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de componente).

## Capacidades

- Codificación de chunks de acción de 32 pasos y 7 dimensiones en tokens discretos.
- Cuantización contra un codebook de 512 entradas con embedding de 256 dimensiones.
- Actúa como base congelada para el entrenamiento de la política VQActFlow y el crítico de viabilidad.
- Integración con el ecosistema LeRobot mediante tipos de política personalizados (`lerobot_policy_vqvfm`).
- No genera acciones de forma autónoma: `select_action` no está implementado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Entrenamiento de políticas de manipulación multi-tarea: se usa como `vqvae_repo_path` al entrenar una nueva política VQActFlow sobre LIBERO-90, aportando una representación discreta congelada del espacio de acciones.
- Entrenamiento del crítico de viabilidad: el crítico se entrena sobre los tokens producidos por este tokenizador, lo que permite evaluar la factibilidad de modos de acción discretos.
- Investigación en tokenización de acciones: sirve como referencia para estudiar cómo la cuantización vectorial afecta al rendimiento en control robótico frente a políticas que operan directamente en espacio continuo.
- Reproducción de experimentos del artículo: permite replicar los resultados de VQActFlow en LIBERO-90 cargando este checkpoint junto con la política y el crítico correspondientes.
- Transferencia a nuevos benchmarks de manipulación: al ser un componente ligero (1,8 M de parámetros), puede reentrenarse sobre otros conjuntos de demostraciones y reutilizarse en pipelines de investigación similares.
- Base para ablaciones sobre tamaño de codebook: su configuración explícita (512 entradas, 256 dimensiones) facilita experimentos controlados variando estos hiperparámetros y midiendo el impacto en la política resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1.800.711 parámetros, los pesos en precisión completa ocupan aproximadamente 7 MB (FP32) o 3,6 MB (FP16). No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100 para este componente aislado.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia del tokenizador.
- Opciones de despliegue: a través del repositorio de código VQActFlow (`pip install -e ".[libero]"`) y del ecosistema LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| VQActFlow-LIBERO90-VQVAE | 1.800.711 | chunks de 32 pasos x 7 dim. | Apache 2.0 | Hugging Face (lerobot) |
| VQActFlow-LIBERO90-Policy | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| VQActFlow-LIBERO90-Critic | no disponible | no disponible | no disponible | Hugging Face (lerobot) |

No se dispone de información sobre otros tokenizadores de acciones comparables en la documentación proporcionada. Las alternativas más directas son los otros dos componentes del mismo sistema (política y crítico), que no son equivalentes funcionalmente sino complementarios.

## Limitaciones y advertencias

- Es un checkpoint de fase de entrenamiento: no produce acciones por sí solo y `select_action` no está implementado.
- Requiere el repositorio de código VQActFlow y tipos de política personalizados; no funciona con LeRobot estándar sin esa instalación.
- Entrenado exclusivamente sobre LIBERO-90, por lo que su generalización a otros dominios de manipulación no está documentada.
- El codebook de 512 entradas impone un límite de expresividad en el espacio de acciones; no se han publicado análisis de pérdida de cuantización.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el uso en producción requeriría validar el pipeline completo (política y crítico) y no solo este componente.
- No se documentan limitaciones de idioma porque no es un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-VQVAE
- Política VQActFlow: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-Policy
- Crítico de viabilidad: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-Critic
- Dataset LIBERO-90 en LeRobot: https://huggingface.co/datasets/kelvinzhaozg/libero_90
- Repositorio de código VQActFlow: https://github.com/zhigenzhao/VQActFlow
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Artículo: https://arxiv.org/abs/2606.21600

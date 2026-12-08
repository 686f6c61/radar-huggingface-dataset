# chibifire/MotionBricks-G1-GGML

## Resumen

MotionBricks-G1-GGML es una conversión nativa a formato GGML/GGUF de los checkpoints publicados por NVIDIA para MotionBricks, un modelo generativo latente de movimiento en tiempo real orientado al control interactivo de personajes. El repositorio lo mantiene el usuario chibifire y no contiene pesos entrenados desde cero, sino una reempaquetación reproducible de los pesos oficiales de NVIDIA para el esqueleto Unitree G1 de 34 articulaciones, junto con las primitivas de estilo originales en formato `.mbstyle`.

El modelo resuelve un problema concreto: ejecutar generación de movimiento humanoide sobre CPU y Vulkan sin depender del stack de NVIDIA, mediante el runtime `motion-bricks.cpp`. Los pesos se distribuyen en F32 (sin cuantización), con un total de 136.588.272 parámetros y un tamaño de repositorio de 0,7 GB, lo que refleja que se trata de un modelo compacto de generación de movimiento y no de un modelo de lenguaje.

Su relevancia actual radica en que NVIDIA publica los pesos de MotionBricks dentro del repositorio GR00T-WholeBodyControl vía Git LFS, sin un repositorio de modelo independiente en Hugging Face. Esta conversión ofrece un punto de descarga directo, con manifiesto y sumas SHA-256 para verificar procedencia, y un pipeline de ejecución alternativo para robótica humanoide y animación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo latente de movimiento (MotionBricks) con decodificador VQ; checkpoints de pose, raíz y VQ-decoder |
| Parametros totales | 136.588.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 nativo (GGML/GGUF); no se documentan otras precisiones |
| Idiomas soportados | No aplica (generación de movimiento, no texto) |
| Licencia | Apache 2.0 (código) + NVIDIA Open Model License (pesos) |
| Formato de pesos | GGUF/GGML (F32), más ficheros `.mbstyle` para primitivas de estilo |

## Arquitectura y entrenamiento

MotionBricks es un modelo generativo latente para control de movimiento interactivo en tiempo real, desarrollado por NVIDIA (NVlabs). La conversión incluye tres componentes diferenciados: un checkpoint de pose, un checkpoint de raíz y un decodificador VQ, lo que sugiere una arquitectura de espacio latente discreto donde el decodificador VQ reconstruye el movimiento a partir de representaciones comprimidas, mientras los módulos de pose y raíz modelan la cinemática del esqueleto. El objetivo es el esqueleto Unitree G1 de 34 articulaciones.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste por preferencias, ya que la model card del repositorio de conversión no los detalla y remite al código upstream. La innovación técnica destacable de esta publicación no está en el entrenamiento, sino en la portabilidad: la conversión a GGML permite inferencia en CPU y Vulkan a través de `motion-bricks.cpp`, con un manifiesto (`MANIFEST.json`) y sumas de verificación (`SHA256SUMS`) que fijan la revisión exacta del código fuente de NVIDIA (`a0732b6`).

## Capacidades

- Generación de movimiento humanoide para el esqueleto Unitree G1 de 34 articulaciones.
- Control interactivo en tiempo real mediante el runtime `motion-bricks.cpp`.
- Aplicación de primitivas de estilo predefinidas (ficheros `.mbstyle`) sobre el movimiento generado.
- Salida de pose, raíz y decodificación VQ como componentes separados.
- Inferencia en CPU y en GPU vía Vulkan.
- Verificación de integridad y procedencia mediante manifiesto y hashes SHA-256.
- No soporta generación de texto, código, visión ni tool calling: es un modelo específico de movimiento.

## Casos de uso

- Control de robots humanoides Unitree G1 en simulación: el modelo genera trayectorias de movimiento para las 34 articulaciones, y el runtime en CPU permite probar políticas sin acceso a GPU dedicada.
- Animación procedural de personajes en motores gráficos: las primitivas de estilo permiten modular el movimiento generado (por ejemplo, variaciones de marcha) sin reentrenar.
- Investigación en generación de movimiento latente: los checkpoints separados de pose, raíz y VQ-decoder permiten analizar cada etapa del pipeline de forma aislada.
- Prototipado rápido en estaciones de trabajo sin CUDA: la conversión GGML con backend Vulkan habilita ejecución en equipos con GPU integrada o discreta no NVIDIA.
- Integración en pipelines de robótica con verificación de artefactos: el manifiesto y los hashes SHA-256 permiten validar que los pesos desplegados coinciden con la revisión upstream fijada.
- Reproducibilidad de experimentos académicos: al fijar la revisión `a0732b642c0333077e127a2f56ab0014c196bca4` y documentar rutas y tamaños, se facilita replicar resultados sobre los pesos oficiales de NVIDIA.
- Docencia y demos interactivas: el tamaño compacto del repositorio (0,7 GB) y la ejecución en CPU reducen la barrera para demostraciones en aula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de pesos F32 de 136,6 millones de parámetros, el peso bruto ronda los 0,55 GB; con overhead del runtime, se puede estimar en torno a 1 GB de memoria, aunque no se documenta una cifra oficial.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta backend Vulkan, por lo que funciona con GPU compatibles con Vulkan de distintos fabricantes.
- GPU de consumo: por el tamaño del modelo, cabe previsiblemente en cualquier GPU de consumo con soporte Vulkan, e incluso en CPU.
- Opciones de despliegue: `motion-bricks.cpp` (CPU y Vulkan) mediante `scripts/download_gguf_weights.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que el modelo upstream está diseñado para control interactivo en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MotionBricks-G1-GGML (esta ficha) | 136,6 M | No aplica | Apache 2.0 + NVIDIA Open Model License | GGUF F32 | Hugging Face (conversión) |
| MotionBricks original (NVlabs) | No disponible | No aplica | NVIDIA Open Model License | Checkpoints originales vía Git LFS | Repositorio GR00T-WholeBodyControl |
| Alternativas de generación de movimiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado por el autor del repositorio; cualquier limitación del modelo original de NVIDIA se hereda íntegramente.
- Dirigido exclusivamente al esqueleto Unitree G1 de 34 articulaciones; no es generalizable a otros humanoides o rigs sin conversión.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- Solo se distribuyen pesos en F32; no hay versiones cuantizadas documentadas, lo que limita optimizaciones de memoria en despliegues muy restringidos.
- Doble licencia: el código es Apache 2.0, pero los pesos están sujetos a la NVIDIA Open Model License; es obligatorio conservar `UPSTREAM_LICENSE` y `NOTICE` al redistribuir.
- Riesgo de desalineación con el upstream: si NVIDIA actualiza los checkpoints, esta conversión queda fijada a la revisión `a0732b6` y no se actualiza automáticamente.
- Repositorio con muy baja adopción (40 descargas, 0 likes) y sin pipeline declarado; no hay evidencia comunitaria de validación en producción.
- No se documentan sesgos, tasas de alucinación ni límites de contexto porque no aplican al dominio de generación de movimiento, pero tampoco se aportan métricas de calidad del movimiento generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chibifire/MotionBricks-G1-GGML
- Runtime de conversión e inferencia: https://github.com/localai-org/motion-bricks.cpp
- Repositorio upstream de NVIDIA: https://github.com/NVlabs/GR00T-WholeBodyControl
- Revisión fijada del upstream: https://github.com/NVlabs/GR00T-WholeBodyControl/tree/a0732b642c0333077e127a2f56ab0014c196bca4/motionbricks
- Licencia del código: https://github.com/localai-org/motion-bricks.cpp/blob/HEAD/LICENSE
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license

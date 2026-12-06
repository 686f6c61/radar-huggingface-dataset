# 15y6u87/MaLiang

## Resumen

MaLiang es un modelo de generación de vídeo condicionado por mapas semánticos numéricos, desarrollado conjuntamente por Tencent, la National University of Singapore y la Nanyang Technological University. Su propósito es convertir el estado interno de un videojuego —rasterizado como un identificador de clase `uint8` por píxel— en fotogramas de vídeo fotorrealistas en tiempo real. El modelo parte de Wan-AI/Wan2.2-TI2V-5B, un modelo de difusión image-to-video de 5.000 millones de parámetros, y le añade un codificador de agrupación de clases de 9,4 millones de parámetros que inyecta la información numérica en el patch embedding.

La relevancia de MaLiang reside en su enfoque de "world model" para juegos: en lugar de renderizar la escena con un motor gráfico tradicional, el juego entrega al modelo un mapa de clases por píxel (terreno, edificios, vegetación, partes del cuerpo del jugador y del jefe, efectos de ataque) y el modelo pinta el mundo. Gracias a una destilación en tres etapas (teacher forcing, consistency distillation y DMD), el estudiante causal resultante genera cuatro pasos por fotograma y transmite a 22 fotogramas por segundo en una sola GPU.

El repositorio contiene cinco checkpoints en bf16 safetensors a resolución 832×480, con un total de 50,1 GB. La licencia es research-only, lo que restringe el uso comercial. El modelo está pensado para investigación en generación de vídeo condicionada y modelos del mundo para videojuegos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión image-to-video basado en Wan2.2-TI2V-5B, con codificador de agrupación de clases (9,4 M de parámetros) para condicionamiento numérico |
| Parámetros totales | 5.000 millones (modelo base Wan2.2-TI2V-5B) más 9,4 millones del codificador de clases |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 81 fotogramas por clip; ventana de streaming de 241 celdas en la evaluación de rollout |
| Tipos de cuantización | bf16 (checkpoints publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (prompts de texto) |
| Licencia | Research-only (other) |
| Formato de pesos | safetensors (bf16) |
| Resolución | 832×480 |
| Vocabulario del mapa | `parts_fx`: 7 clases estáticas, partes del cuerpo del jugador y del jefe, 4 clases de efectos de ataque, 255 para desconocido |
| Velocidad | 22 fps en una GPU (estudiante causal de 4 pasos) |
| Tamaño del repo | 50,1 GB (5 checkpoints de 10 GB) |

## Arquitectura y entrenamiento

MaLiang se construye sobre Wan2.2-TI2V-5B, un transformer de difusión para image-to-video. La innovación principal es el condicionamiento numérico nativo: el juego rasteriza su estado en un mapa de identificadores de clase `uint8` por píxel, sin render pass ni codificador visual. Un codificador de agrupación de clases de 9,4 millones de parámetros transforma cada bloque de 4×4 píxeles en proporciones de clase que se suman al patch embedding del modelo base. Esto permite que cualquier regla del juego escrita en el mapa se pinte en el siguiente paso.

El entrenamiento se realizó en varias fases. Primero, un profesor bidireccional con teacher forcing durante 10.667 pasos (batch global 16, lr=1e-5, cond_lr=1e-4) sobre el dataset YeyingLab/MaLiang-Data, que contiene 256 partidas, 1.228.800 fotogramas y 21,3 horas de grabaciones de juego con RGB, mapa de clases, whitebox, imagen de condición, acciones y metadatos por fotograma. Después, una destilación en tres etapas: teacher forcing 8.000 pasos, consistency distillation 8.000 pasos y DMD 500 pasos, produciendo el estudiante causal de 4 pasos que se despliega. El profesor se entrenó con DeepSpeed ZeRO.

## Capacidades

- Generación de vídeo image-to-video condicionada por mapas semánticos numéricos.
- Pintado en tiempo real de escenas de juego a 22 fps en una sola GPU.
- Interpretación de un vocabulario de clases que incluye terreno, edificios, vegetación, partes del cuerpo del jugador y del jefe, y efectos de ataque.
- Streaming causal con ventana deslizante (241 celdas en la evaluación de rollout).
- Replay de un mismo mapa desde cualquier primer fotograma para generar un mundo nuevo.
- Condicionamiento por prompts de texto en inglés.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni visión general.

## Casos de uso

- Prototipado rápido de videojuegos: un equipo puede definir la lógica de un nivel como un mapa de clases y obtener vídeo fotorrealista del mundo sin construir assets 3D, acelerando la iteración de diseño.
- Modelos del mundo para investigación en IA: el modelo permite estudiar cómo un agente aprende la dinámica de un entorno a partir de su estado rasterizado, con 22 fps para experimentos interactivos.
- Generación de vídeo para cinemáticas de juego: a partir de un primer fotograma y una secuencia de mapas de clases, se pueden producir clips de 81 fotogramas a 832×480 para tráilers o prototipos.
- Evaluación de motores de juego: el modelo puede servir como referencia visual para comparar cómo distintas reglas de rasterización afectan a la percepción del mundo generado.
- Investigación en destilación de modelos de difusión: los cinco checkpoints (profesor, estudiante y ablaciones de interfaz) permiten reproducir y comparar estrategias de condicionamiento y destilación.
- Replay y aumento de datos: un mismo mapa puede reproducirse desde distintos primeros fotogramas para generar variaciones de un mundo, útil para aumentar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un manifiesto de test de 100 clips y scripts de métricas en `experiments/`, pero no incluye cifras numéricas de MMLU, HumanEval, GSM8K ni métricas de vídeo como FVD o PSNR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base Wan2.2-TI2V-5B en bf16 requiere del orden de 10 GB solo para pesos, más activaciones y VAE, por lo que se recomienda una GPU con al menos 24 GB.
- GPU recomendadas: una sola GPU de gama alta (A100, H100) para el estudiante en tiempo real a 22 fps; el profesor se entrenó con DeepSpeed ZeRO.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) para inferencia del estudiante en bf16, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `diffsynth`, scripts `sample_user.py` y `gcdistill/eval_rollout.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: 22 fps en una GPU con el estudiante causal de 4 pasos; latencia por fotograma no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaLiang | 5.000 M + 9,4 M | 81 fotogramas / 241 celdas | 22 fps (1 GPU) | Research-only | Hugging Face |
| Wan2.2-TI2V-5B | 5.000 M | No disponible | No disponible | No disponible | Hugging Face |
| Otros world models de juego | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia research-only: no se permite el uso comercial sin autorización expresa de los autores.
- El modelo está entrenado sobre un único videojuego y un vocabulario de clases concreto (`parts_fx`); generalizar a otros juegos requiere reentrenamiento o adaptación.
- Los prompts de texto solo están disponibles en inglés.
- Riesgo de alucinación visual: el modelo puede generar elementos no presentes en el mapa de clases.
- La ventana de contexto es limitada (81 fotogramas por clip; 241 celdas en streaming), lo que puede provocar deriva en rollouts largos.
- No se documentan sesgos específicos, pero al entrenarse con grabaciones de un juego concreto puede heredar sesgos visuales de ese dominio.
- El repositorio es grande (50,1 GB) y requiere verificar checksums antes de usar los pesos.
- No se documentan cuantizaciones alternativas, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/15y6u87/MaLiang
- Dataset: https://huggingface.co/datasets/YeyingLab/MaLiang-Data
- Paper (arXiv): https://arxiv.org/abs/2611.35782
- Página del proyecto: https://sylvana20.github.io/maliang/
- Código (GitHub): https://github.com/YeyingLab/MaLiang
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B

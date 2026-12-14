# fesvhtr/phygenhand-minimax-h3-hot3d-controlnet

## Resumen

PGH MiniMax-H3 HOT3D ControlNet es un adaptador de ControlNet acompañado de un LoRA para el modelo de generación de vídeo MiniMax-H3 en su variante FL2VA (first-last frame to video with audio), desarrollado por el usuario fesvhtr. El adaptador condiciona la generación de vídeo a mapas de canales físicos empaquetados en un único fotograma RGB: profundidad en el canal R, segmentación mano/objeto/fondo en el canal G e intensidad de contacto en el canal B. De esta forma se busca controlar la interacción mano-objeto en vídeos generados.

El modelo se entrenó sobre el conjunto HOT3D (split train_aria, 1516 clips), con 1441 clips de entrenamiento y 75 de validación, a 832×480, 24 fps y 124 fotogramas por clip. La parte ControlNet parte de los pesos de alibaba-pai/MiniMax-H3-Fun-Controlnet-Union y se continúa entrenando a peso completo en 5 bloques de inyección (3,40B parámetros), mientras que el DiT se ajusta mediante LoRA de rango 32. El repositorio ocupa 35,6 GB e incluye checkpoints por época.

Es relevante porque propone una interfaz de control físico explícita (profundidad, máscara de mano/objeto y contacto) para modelos de vídeo de gran escala, un enfoque poco común frente a los ControlNet basados en pose o bordes. No obstante, el propio autor indica que el entrenamiento ha finalizado pero no se ha realizado evaluación de inferencia con los pesos entrenados, por lo que su rendimiento real está sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet (5 bloques de inyección, 3,40B parámetros) + LoRA sobre el DiT de MiniMax-H3 FL2VA |
| Parametros totales | 3,40B en el ControlNet; LoRA de rango 32 sobre `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1`, `mlp.fc2` (tamaño exacto del LoRA no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; clips de 124 fotogramas a 24 fps en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato interno de DiffSynth: q/k/v fusionados en `qkv_proj`) |

## Arquitectura y entrenamiento

El componente ControlNet se inicializa desde alibaba-pai/MiniMax-H3-Fun-Controlnet-Union y se entrena a peso completo en 5 bloques de inyección, con 3,40B parámetros totales. En paralelo se entrena un LoRA de rango 32 sobre las proyecciones de atención (`attn.qkv_proj`, `attn.out_proj`) y las capas MLP (`mlp.fc1`, `mlp.fc2`) del DiT de MiniMax-H3 FL2VA. La entrada de control es un vídeo RGB donde R codifica profundidad (cerca brillante, lejos oscuro), G codifica la clase (mano 255, objeto 128, fondo 0) y B codifica la intensidad de contacto.

El entrenamiento usó los 1516 clips del split train_aria de HOT3D renderizados como pares (vídeo real, mapa de canales), divididos en 1441 de entrenamiento y 75 de validación, a 832×480, 24 fps y 124 fotogramas, sin audio (peso de pérdida de audio 0). Se ejecutaron 5 épocas con LR 1e-4, AdamW con weight decay 0,01, batch efectivo 8 (4 GPU × acumulación de gradiente 2), en 4×H200 con BF16, DeepSpeed ZeRO-2 y checkpointing de gradiente, usando DiffSynth-Studio (commit 6b3c254). Cada época tardó aproximadamente 66 minutos con un pico de unos 110 GB de VRAM por GPU. El autor señala que el entrenamiento está completo pero no se ha evaluado la inferencia con los pesos resultantes.

## Capacidades

- Generación de vídeo condicionada a imagen (pipeline image-to-video) mediante el modelo base MiniMax-H3 FL2VA.
- Control físico de la interacción mano-objeto mediante mapas de profundidad, segmentación y contacto empaquetados en un vídeo RGB.
- Combinación de ControlNet y LoRA sobre el DiT para ajustar el comportamiento del modelo base.
- Condicionamiento por primer y último fotograma (FL2VA) del modelo base, con una nota del autor sobre la necesidad de un parche de DiffSynth para usarlo junto al ControlNet.
- Generación de vídeo sin audio en el adaptador (la pérdida de audio se fijó a 0 durante el entrenamiento).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni visión general; el adaptador está orientado exclusivamente al control de vídeo.

## Casos de uso

- Investigación en interacción mano-objeto: el adaptador permite condicionar la generación de vídeo a mapas de profundidad, máscara de mano/objeto y contacto, útil para estudiar cómo el modelo responde a señales físicas explícitas en escenarios de manipulación.
- Generación de datos sintéticos para entrenamiento de modelos de percepción: a partir de mapas de canales derivados de capturas reales (por ejemplo, HOT3D), se pueden generar vídeos con manos y objetos coherentes para aumentar datasets de detección de manos o estimación de contacto.
- Reconstrucción y aumento de clips de manipulación: dado un clip real de una mano interactuando con un objeto, se pueden generar variaciones controladas manteniendo la estructura de profundidad y contacto.
- Prototipado de control de vídeo con señales físicas: sirve como referencia para implementar ControlNets que usen canales geométricos en lugar de pose o bordes, integrándose en el pipeline de DiffSynth.
- Evaluación de modelos de vídeo en tareas de contacto: el mapa de contacto del canal B permite analizar si el modelo generado respeta las zonas de contacto especificadas, como banco de pruebas cualitativo.
- Experimentos de fine-tuning de LoRA sobre DiT: el LoRA de rango 32 incluido sirve como ejemplo reproducible de ajuste eficiente de un modelo de vídeo de gran escala con recursos limitados (4×H200, ZeRO-2).
- Base para escenarios de robótica o animación: los mapas de mano/objeto y contacto pueden adaptarse a la generación de demostraciones de agarre o manipulación en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el entrenamiento ha finalizado pero no se ha realizado evaluación de inferencia con los pesos entrenados.

## Requisitos de hardware

- Entrenamiento: 4×H200 en BF16 con DeepSpeed ZeRO-2, checkpointing de gradiente y un pico de aproximadamente 110 GB de VRAM por GPU; unas 66 minutos por época.
- Inferencia: no se han publicado requisitos de VRAM para inferencia del adaptador. El repositorio ocupa 35,6 GB, con checkpoints de ControlNet de 6,34 GiB y LoRA de 296 MiB por época.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en H200. No hay datos sobre si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: DiffSynth-Studio (commit 6b3c254) con `MiniMaxH3Pipeline`; el ControlNet se carga en formato interno de DiffSynth y requiere mapear las claves `.module.` cuando se activa la gestión de VRAM. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vídeo de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGH MiniMax-H3 HOT3D ControlNet | ControlNet + LoRA para vídeo | 3,40B (ControlNet) + LoRA rango 32 | Clips de 124 fotogramas a 24 fps en entrenamiento | no disponible | Hugging Face (fesvhtr) |
| alibaba-pai/MiniMax-H3-Fun-Controlnet-Union | ControlNet base para MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face (alibaba-pai) |
| MiniMaxAI/MiniMax-H3 | Modelo base de vídeo (FL2VA) | no disponible | no disponible | no disponible | Hugging Face (MiniMaxAI) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación de dependencia (el adaptador se entrena sobre el ControlNet Union y el modelo base MiniMax-H3).

## Limitaciones y advertencias

- No se ha evaluado la inferencia con los pesos entrenados; el rendimiento real es desconocido.
- La licencia no está disponible, por lo que no se puede confirmar si se permite uso comercial.
- El adaptador está entrenado exclusivamente con el split train_aria de HOT3D (1516 clips), lo que limita su generalización a otros dominios, cámaras o escenarios de manipulación.
- Los vídeos de entrenamiento no tienen audio y la pérdida de audio se fijó a 0, por lo que el adaptador no controla la generación de audio del modelo base.
- El ControlNet está en formato interno de DiffSynth (q/k/v fusionados en `qkv_proj`), no en el formato original de PAI; la carga requiere mapear claves `.module.` cuando se activa la gestión de VRAM.
- El uso conjunto de la condición de primer fotograma (FL2VA) y el ControlNet requiere un parche de DiffSynth, según el autor.
- El código, el parche y el renderizado de datos están en un repositorio privado (`cvm-physics-proxy`), lo que dificulta la reproducibilidad completa.
- Riesgo de alucinación y sesgos: no documentados; al ser un adaptador de vídeo, pueden aparecer artefactos en manos y objetos, pero no hay evaluación publicada.
- El tamaño del repositorio (35,6 GB) y los checkpoints por época (6,34 GiB + 296 MiB cada uno) implican un coste de almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/fesvhtr/phygenhand-minimax-h3-hot3d-controlnet
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- ControlNet base: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Dataset: https://huggingface.co/datasets/bop-benchmark/hot3d
- DiffSynth-Studio (commit 6b3c254): no disponible como enlace directo en la información proporcionada
- Repositorio de código del autor (`cvm-physics-proxy`, rama privada): no disponible públicamente

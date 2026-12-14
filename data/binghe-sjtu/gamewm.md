# binghe-sjtu/GameWM

## Resumen

GameWM es una familia de modelos de mundo (world models) orientada a la generación de vídeo interactivo para videojuegos, desarrollada por el grupo de investigación binghe-sjtu (Shanghai Jiao Tong University). El sistema se compone de dos piezas: el GameWM-engine, que mantiene las reglas, el estado, la cámara, el layout y el movimiento grueso de cada interacción y los renderiza como un vídeo proxy; y el GameWM-VM, que transforma ese proxy, un primer fotograma, una hoja de personaje opcional y un caption en el vídeo final, añadiendo la apariencia del mundo y el detalle de cada interacción. El repositorio publicado contiene únicamente los pesos del GameWM-VM.

La familia incluye tres variantes construidas sobre backbones distintos: GameWM-H3-33B (LoRA r128 sobre MiniMax-H3, 1280×704, 124 fotogramas a 24 fps), GameWM-Wan2.2-14B (LoRA r128 sobre Wan2.2-I2V-A14B, solo el experto de alto ruido, 832×480, 81 fotogramas a 16 fps) y GameWM-Wan2.2-5B (fine-tuning completo sobre Wan2.2-TI2V-5B, 1280×704, 121 fotogramas a 24 fps). Cada variante se ofrece en dos versiones: BD (Stage0.5, flow matching bidireccional) y BD-Sheet, que acepta además una hoja de personaje con vistas frontal, lateral y trasera.

El modelo es relevante porque aborda la generación de vídeo condicionada por interacción en entornos de juego, un problema en el que los modelos de vídeo generalistas no mantienen coherencia de estado ni de mecánicas a lo largo del tiempo. La aproximación de separar la simulación determinista (engine) de la renderización neuronal (VM) permite control explícito de reglas y física, dejando al modelo generativo la tarea de síntesis visual. La licencia es heterogénea y restrictiva en una de las variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos de difusión vídeo (flow matching) con adaptación LoRA o fine-tuning completo sobre backbones MiniMax-H3 y Wan2.2 |
| Parámetros totales | 33B (GameWM-H3-33B, backbone MiniMax-H3); 14B (GameWM-Wan2.2-14B, solo experto high-noise); 5B (GameWM-Wan2.2-5B) |
| Parámetros activos | No disponible (no se especifica si los backbones son MoE; Wan2.2-I2V-A14B usa arquitectura de dos expertos, pero no se detalla el reparto de activos) |
| Longitud de contexto | No disponible (en vídeo: 124 fotogramas a 24 fps en H3-33B; 81 fotogramas a 16 fps en Wan2.2-14B; 121 fotogramas a 24 fps en Wan2.2-5B) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (condicionado por captions; no se declaran idiomas) |
| Licencia | GameWM-H3-33B: MiniMax H3 Community License (restringida por territorio); GameWM-Wan2.2-14B y 5B: Apache-2.0 |
| Formato de pesos | `adapter.pt` (LoRA en H3-33B); `student.safetensors` (Wan2.2-14B y 5B); `release.json` con metadatos y SHA-256 |
| Resolución de salida | 1280×704 (H3-33B y Wan2.2-5B); 832×480 (Wan2.2-14B) |
| Pasos de muestreo | 30 (variantes BD y BD-Sheet) |
| Tamaño del repo | 23,0 GB |

## Arquitectura y entrenamiento

GameWM-VM es un modelo de generación de vídeo condicionado que recibe como entradas un vídeo proxy pre-codificado (generado por el engine), un primer fotograma, opcionalmente una hoja de personaje y un caption. La arquitectura subyacente es la del backbone correspondiente: MiniMax-H3 en la variante de 33B y Wan2.2 en las variantes de 14B y 5B. Sobre MiniMax-H3 y Wan2.2-14B se aplica LoRA de rango 128 sobre las proyecciones Q/K/V/O de atención; sobre Wan2.2-5B se realiza fine-tuning completo. La variante de 14B utiliza únicamente el experto de alto ruido del backbone Wan2.2-I2V-A14B.

El entrenamiento se organiza en etapas: los pesos publicados corresponden a Stage0.5 con flow matching bidireccional (BD). Las variantes BD-Sheet se entrenaron con la hoja de personaje como segunda imagen, pero con la hoja descartada en una quinta parte de las muestras, de modo que el modelo sigue funcionando solo con el primer fotograma. No se han publicado los estudiantes causales autorregresivos ni los destilados DMD. No se detalla en la información disponible el número de tokens de vídeo, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por interacción: convierte un proxy renderizado por el engine en vídeo final con apariencia y detalle.
- Generación image-to-video: acepta un primer fotograma como condición visual.
- Condicionamiento por hoja de personaje (variantes BD-Sheet): permite fijar la identidad visual de un personaje mediante vistas frontal, lateral y trasera.
- Condicionamiento por caption textual para describir la escena o la interacción.
- Coherencia de mecánicas de juego: el engine aporta reglas, estado, cámara y layout; el modelo añade la capa visual.
- Resolución y duración variables según backbone: hasta 1280×704 y 124 fotogramas a 24 fps en H3-33B.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-step; es un modelo generativo de vídeo, no un LLM conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado rápido de videojuegos: a partir de un proxy generado por el engine con la mecánica ya definida, el modelo produce vídeo final con estética de producción, lo que permite iterar sobre el look del juego sin rehacer assets.
- Previsualización de animaciones de personaje: usando la variante BD-Sheet con una hoja de personaje, se puede generar vídeo coherente de un personaje concreto realizando una interacción, útil para validar diseño de personajes antes de modelado 3D.
- Generación de cinemáticas y tráilers: el condicionamiento por caption y primer fotograma permite crear secuencias de vídeo con encuadre y estado controlados por el engine, adecuado para material promocional.
- Simulación visual de mecánicas para playtesting: el equipo de diseño define la regla en el engine y el modelo renderiza el resultado, permitiendo evaluar la legibilidad visual de una mecánica sin implementación completa.
- Creación de contenido para mods y comunidades: con la variante Apache-2.0 (Wan2.2-5B o 14B) se puede desplegar en pipelines de generación de vídeo para contenido derivado sin las restricciones territoriales de la licencia MiniMax.
- Investigación en world models: el par engine + VM sirve como banco de pruebas para estudiar cómo separar simulación determinista y renderización neuronal en entornos interactivos.
- Generación de vídeo de alta resolución para material de marketing: la variante H3-33B a 1280×704 y 24 fps es adecuada cuando se necesita máxima fidelidad, siempre que el uso cumpla la licencia MiniMax.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repo es de 23,0 GB, pero los pesos de cada variante varían: 0,64 GB (H3-33B BD y BD-Sheet), 0,84 GB (Wan2.2-14B BD y BD-Sheet) y 10,0 GB (Wan2.2-5B BD y BD-Sheet). Estos tamaños corresponden solo a los adaptadores o estudiantes, no al backbone, que debe descargarse por separado.
- El backbone MiniMax-H3 (33B) y Wan2.2-I2V-A14B (14B) requieren hardware de centro de datos; Wan2.2-TI2V-5B es el más asequible de los tres.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los backbones, se presume necesario al menos A100/H100 para las variantes de 33B y 14B; no se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue: el repositorio indica el uso de `solarwm.runtime.local_file_launcher` con `--nproc-per-node 8`, lo que sugiere ejecución multi-GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameWM-H3-33B | 33B (backbone) | 124 fotogramas, 24 fps | 1280×704 | MiniMax H3 Community License (restringida por territorio) | Pesos publicados (Stage0.5 BD/BD-Sheet) |
| GameWM-Wan2.2-14B | 14B (experto high-noise) | 81 fotogramas, 16 fps | 832×480 | Apache-2.0 | Pesos publicados (Stage0.5 BD/BD-Sheet) |
| GameWM-Wan2.2-5B | 5B | 121 fotogramas, 24 fps | 1280×704 | Apache-2.0 | Pesos publicados (Stage0.5 BD/BD-Sheet) |
| Wan2.2-I2V-A14B (backbone) | 14B | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |
| Wan2.2-TI2V-5B (backbone) | 5B | No disponible | No disponible | Apache-2.0 | Público en Hugging Face |
| MiniMax-H3 (backbone) | 33B | No disponible | No disponible | MiniMax H3 Community License | Público en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de mundo o de generación de vídeo alternativos.

## Limitaciones y advertencias

- La licencia de GameWM-H3-33B (MiniMax H3 Community License) no permite uso, reproducción, modificación ni distribución en la Unión Europea, el Reino Unido, la República de Corea ni los Estados Unidos de América, e incluye una política de uso aceptable. Es un impedimento crítico para despliegues en esos territorios.
- Solo se publican los modelos bidireccionales de Stage0.5; los estudiantes causales autorregresivos y los destilados DMD no están disponibles, lo que limita el uso en inferencia causal o en tiempo real.
- Los pesos publicados son adaptadores LoRA (`adapter.pt`) o estudiantes (`student.safetensors`) que requieren descargar el backbone por separado; el repo de 23,0 GB no es autosuficiente.
- La generación está condicionada a un proxy pre-codificado por el engine; no es un modelo de texto-a-vídeo autónomo. Requiere el pipeline del engine y el formato de caché documentado en el repositorio de GitHub.
- No se declaran idiomas soportados ni se detalla la composición del dataset de entrenamiento, por lo que se desconoce el sesgo lingüístico y cultural.
- Riesgo de alucinación visual: al ser un modelo generativo de vídeo, puede introducir artefactos o inconsistencias respecto al estado del engine, especialmente en interacciones largas o poco representadas.
- No se dispone de información sobre cuantizaciones, por lo que no se puede confirmar su viabilidad en hardware de consumo.
- El uso comercial está permitido bajo Apache-2.0 en las variantes Wan2.2, pero sujeto a las condiciones del backbone Wan2.2; en la variante H3-33B está sujeto a la licencia MiniMax y sus restricciones territoriales.

## Enlaces

- Hugging Face: https://huggingface.co/binghe-sjtu/GameWM
- Paper (arXiv): https://arxiv.org/abs/2611.19247
- Página del proyecto: https://game-world-model.github.io/
- Repositorio de código: https://github.com/hebing-sjtu/GameWM
- README del GameWM-VM: https://github.com/hebing-sjtu/GameWM/tree/main/GameWM-VM
- Backbone MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Backbone Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B

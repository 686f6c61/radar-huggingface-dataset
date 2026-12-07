# alipanju/supertuxkart-wm

## Resumen

SuperTuxKart world model (kart-wm) es un modelo del mundo jugable desarrollado por alipanju que genera, fotograma a fotograma, una partida del circuito Lighthouse de SuperTuxKart sin motor de juego subyacente. Dado un segundo de fotogramas pasados y las teclas pulsadas, un transformer de difusión latente de 130 millones de parámetros sintetiza el siguiente fotograma a 128×128 píxeles y 15 fps. La arquitectura es un transformer de difusión con enmascaramiento causal por bloques, entrenado con flow matching y diffusion forcing sobre latentes del VAE congelado de FLUX.1.

El modelo resuelve un problema de investigación concreto: modelar la dinámica de un videojuego directamente en el espacio de píxeles condicionado por acciones, sin simulación física ni renderizado explícito. Es relevante porque demuestra que un modelo de mundo compacto (130M de parámetros, 0,7 GB de pesos en fp32) puede sostener una interacción jugable en tiempo real en una única GPU, y porque publica código, datos de validación y un reproductor en navegador, lo que facilita su reproducción y extensión.

El contexto es de hasta 16 fotogramas (aproximadamente un segundo) y las acciones se codifican como 8 teclas por fotograma (arriba, abajo, izquierda, derecha, derrape, nitro, disparo y rescate). Se entrenó durante unas 12 horas en una RTX 6000 Ada sobre 30 horas de conducción guionizada en el circuito Lighthouse, con Tux y sin oponentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión latente con enmascaramiento causal por bloques (768 de ancho, 12 bloques, 12 cabezas) |
| Parametros totales | 130 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 16 fotogramas (aproximadamente 1 segundo) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de generación de vídeo, sin entrada de texto) |
| Licencia | CC BY-SA 4.0 (pesos); código MIT en el repositorio de GitHub |
| Formato de pesos | `ckpt.pt` (PyTorch, pesos EMA en fp32, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión latente con atención causal por bloques: cada fotograma se codifica con el VAE congelado de FLUX.1-schnell en un latente de 16×16×16, que se divide en parches de 2×2 hasta 64 tokens por fotograma. Las acciones (8 teclas por fotograma) condicionan la generación, y el objetivo es flow matching con diffusion forcing, es decir, un nivel de ruido independiente por fotograma, lo que permite entrenar con secuencias de longitud variable y generar de forma autorregresiva. Las teclas se eliminan en el 10 % de los clips para que funcione la guía libre de clasificador.

El entrenamiento usó 30 horas de datos (600 episodios de tres minutos, 1,62 millones de fotogramas) de un conductor guionizado en Lighthouse con Tux y sin oponentes. El conductor mezcla conducción normal con marcha en sentido contrario, salidas de pista, choques contra paredes e inactividad, de modo que el modelo también aprende a recuperarse. La ejecución fue de 100.000 pasos con 32 clips de 16 fotogramas por paso, AdamW con tasa 3e-4, EMA 0,999 y precisión bf16, en una sola RTX 6000 Ada durante aproximadamente 12 horas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación autorregresiva de vídeo condicionada por acciones: produce el siguiente fotograma a partir de hasta 16 fotogramas previos y las teclas pulsadas.
- Interacción en tiempo real: genera unos 55 fotogramas por segundo en una RTX 6000 Ada con 5 pasos de denoising, por encima de los 15 fps a los que se reproduce.
- Modelado de dinámica de juego: aprende efectos de aceleración, giro, derrape, choques y recuperación tras salidas de pista, aunque los efectos de nitro, disparo y rescate son débiles por su rareza en los datos.
- Control por teclado con 8 acciones discretas por fotograma (arriba, abajo, izquierda, derecha, derrape, nitro, disparo y rescate).
- Composición de escenas con el VAE de FLUX.1: decodifica latentes de 16×16×16 a imágenes de 128×128.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, código, matemáticas ni capacidades multilingües: es un modelo de mundo visual, no un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en modelos del mundo: sirve como banco de pruebas reproducible para estudiar diffusion forcing, condicionamiento por acciones y estabilidad de rollouts largos, con código y datos de validación publicados.
- Desarrollo de videojuegos experimentales: permite prototipar mecánicas de conducción sin motor físico, generando cada fotograma a partir de las entradas del jugador en un circuito concreto.
- Demostraciones interactivas en navegador: el reproductor del repositorio y la demo en alipanju.com/kart-wm permiten enseñar generación de vídeo condicionada por acciones a audiencias no técnicas.
- Evaluación de técnicas de difusión en tiempo real: con 5 pasos de denoising y 55 fps en una RTX 6000 Ada, es un caso práctico para medir latencia y throughput de pipelines de difusión latente.
- Comparación de recetas entre juegos: la misma receta aplicada a Mario Kart DS en la demo pública permite estudiar la transferibilidad del método entre títulos.
- Generación de datos sintéticos de conducción: los fotogramas generados pueden usarse como aumentación o para estudiar el arrastre de error en rollouts autorregresivos frente a datos reales.
- Docencia sobre VAE y difusión: el uso del VAE de FLUX.1 y de latentes de 16×16×16 hace visible el proceso de codificación, difusión y decodificación en un caso acotado.

## Benchmarks y rendimiento

PSNR de fotogramas generados frente a reales (ambos decodificados por el VAE) en 32 partidas reservadas: el modelo recibe 4 fotogramas reales y genera 30 a partir de las teclas realmente pulsadas.

| PSNR (dB), fotogramas por delante | 1 | 5 | 15 | 30 |
|---|---|---|---|---|
| Este modelo, 10 pasos de denoising | 24,8 | 23,1 | 20,8 | 18,8 |
| Este modelo, 5 pasos (juego en tiempo real) | 24,8 | 23,0 | 20,7 | 18,6 |
| Repetir el último fotograma real | 22,1 | 18,7 | 17,1 | 16,6 |

En la evaluación original durante el entrenamiento, sobre 4 partidas, el modelo obtuvo 25,3 / 22,3 / 20,3 / 18,3 dB en los mismos horizontes. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en fp32 ocupan aproximadamente 0,5 GB (130M de parámetros) y el repositorio completo pesa 0,7 GB, por lo que el cuello de botella es el VAE de FLUX.1 y el búfer de contexto, no los pesos del transformer.
- GPU recomendadas: el autor valida una RTX 6000 Ada; se requiere una GPU NVIDIA según las instrucciones de reproducción.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos es plausible en tarjetas con suficiente VRAM para el VAE, pero no se documenta.
- Opciones de despliegue: script de reproducción `game_wms.tuxkart.web` del repositorio de GitHub, con `uv` y Python 3.10; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 55 fotogramas por segundo con 5 pasos de denoising en una RTX 6000 Ada, frente a los 15 fps de reproducción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperTuxKart world model (este) | 130M | 16 fotogramas | Difusión latente causal condicionada por acciones, un circuito | CC BY-SA 4.0 (pesos), MIT (código) | Pesos en Hugging Face, código en GitHub |
| Receta Mario Kart DS (mismo autor) | no disponible | no disponible | Misma receta aplicada a otro juego | no disponible | Demo en alipanju.com/kart-wm |
| Modelos de mundo de videojuegos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Un solo circuito (Lighthouse), un solo kart (Tux) y sin oponentes: el modelo no conoce otras pistas, personajes ni interacciones con rivales.
- Resolución de 128×128: el detalle fino está limitado por el VAE de FLUX.1.
- Los rollouts largos se desvían de lo que mostraría el juego real, por acumulación de error autorregresivo.
- Nitro, disparo y rescate son raros en los datos de entrenamiento, por lo que sus efectos son débiles.
- La partición de validación original no se conservó: `data/` se regeneró con los mismos ajustes de recolección y una semilla nueva, aunque el modelo puntúa de forma similar.
- Riesgo de alucinación visual: al no haber motor de juego, el modelo puede inventar geometría, texturas o dinámicas plausibles pero incorrectas.
- Sesgos: no se documentan sesgos sociales ni demográficos; el sesgo principal es de dominio (estilo gráfico y comportamiento del conductor guionizado).
- Licencia CC BY-SA 4.0 en los pesos por reproducir arte de SuperTuxKart (mayoritariamente CC BY-SA); el uso comercial exige cumplir la cláusula de compartir igual y atribuir a SuperTuxKart y a sus autores.
- Requiere GPU NVIDIA y Python 3.10; no se documentan alternativas de despliegue en CPU ni en otros backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alipanju/supertuxkart-wm
- Código, entrenamiento y reproductor: https://github.com/aliabbaspanju/kart-wm
- Demo jugable de la receta en Mario Kart DS: https://alipanju.com/kart-wm/
- SuperTuxKart: https://supertuxkart.net
- VAE de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Vídeo comparativo real frente a generado: media/real_vs_generated.mp4 (en el repositorio del modelo)

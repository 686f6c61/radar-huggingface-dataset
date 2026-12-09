# cocktailpeanut/kart-wm

## Resumen

Kart World Models (kart-wm) es una colección de modelos generativos de vídeo que funcionan como "world models" jugables: dado un segundo de fotogramas pasados y las teclas que pulsa el usuario, generan el siguiente fotograma en tiempo real sin motor de juego subyacente. El modelo está desarrollado por cocktailpeanut (Ali Abbas Panju) y cubre cuatro circuitos de Mario Kart DS y el circuito Lighthouse de SuperTuxKart, además de variantes multi-piloto para 16 karts.

La arquitectura es un Diffusion Transformer (DiT) latente de tipo block-causal con 130 millones de parámetros, 768 dimensiones, 12 bloques y 12 cabezas de atención. Trabaja sobre latentes de un VAE FLUX.1-schnell congelado (16×16×16 latentes, parches 2×2), lo que permite generar a 15 fps en una única GPU NVIDIA RTX 6000 Ada.

Su relevancia es doble: por un lado demuestra que un world model de difusión de tamaño moderado puede ser interactivo y jugable en el navegador; por otro, publica checkpoints listos para inferencia (bf16 EMA, ~260 MB por modelo de Mario Kart DS) junto con contextos de línea de salida pre-codificados, de modo que se puede ejecutar sin disponer de una ROM. La licencia es mixta (CC BY-SA 4.0 más restricciones de investigación), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) latente block-causal |
| Parámetros totales | 130 M (768 dim, 12 bloques, 12 cabezas) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 fotogramas latentes (~1 segundo de contexto) |
| Tipos de cuantización | bf16 (EMA en Mario Kart DS), fp32 (EMA en SuperTuxKart); no se documentan GGUF ni INT8 |
| Idiomas soportados | no disponible (modelo de vídeo, no de lenguaje) |
| Licencia | mixta: CC BY-SA 4.0 + restricciones de investigación (mixed-cc-by-sa-4.0-and-research) |
| Formato de pesos | PyTorch `.pt` (`weights.pt`, `ckpt.pt`), `stats.json`, `starts.pt` |

## Arquitectura y entrenamiento

El modelo es un DiT latente block-causal que opera sobre latentes de 16×16×16 producidos por el VAE congelado de FLUX.1-schnell, con parcheado 2×2 (64 tokens por fotograma latente). La generación es autorregresiva a nivel de bloque: cada nuevo fotograma se condiciona a los 15 fotogramas latentes previos y a las teclas de acción pulsadas. Para Mario Kart DS se usan 6 teclas de acción; los modelos multi-piloto añaden una condicional de identidad de kart (`n_karts=16`), de modo que el piloto seleccionado persiste tras colisiones y rescates de Lakitu.

El entrenamiento se realizó en una única NVIDIA RTX 6000 Ada. Los modelos base por circuito se entrenaron durante 100.000 pasos; los fine-tunes multi-piloto, 20.000 pasos sobre los anteriores, y el modelo conjunto de dos circuitos, 50.000 pasos. En SuperTuxKart el checkpoint corresponde al paso 100.000 con pesos EMA en fp32. La inferencia usa 5 pasos de denoising y alcanza 15 fps. No se documentan en la información disponible el volumen total de tokens de vídeo, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo interactiva en tiempo real a 15 fps condicionada a acciones del teclado.
- Simulación de dinámica de conducción: derrapes, impulsos con seta, giros en sentido contrario, choques contra barreras, caídas por el borde y marcha atrás.
- Condicionamiento multi-piloto en las variantes `*_karts`: 8 personajes × 2 karts = 16 identidades de kart.
- Soporte de múltiples circuitos: Yoshi Falls, Moo Moo Farm, Waluigi Pinball y Delfino Square en Mario Kart DS; Lighthouse en SuperTuxKart.
- Modelo conjunto de dos circuitos (`two_track_karts`) con 32 contextos de salida.
- Ejecución en navegador mediante el despliegue alojado en alipanju.com/kart-wm.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: es un modelo de vídeo, no de lenguaje.

## Casos de uso

- Investigación en world models: sirve como banco de pruebas reproducible para estudiar difusión latente autorregresiva con condicionamiento a acciones, partiendo de checkpoints de 260 MB y contextos de salida pre-codificados.
- Demos interactivas en navegador: el despliegue en alipanju.com/kart-wm permite mostrar generación de vídeo jugable sin instalar nada, útil para divulgación y validación de la latencia en tiempo real.
- Estudio de estabilidad a largo plazo: los rollouts condicionados a teclas permiten medir deriva y acumulación de error en generaciones autorregresivas de cientos de fotogramas sobre trayectorias de conducción.
- Comparación de estrategias de condicionamiento: las variantes base (1 kart) frente a las multi-piloto (16 karts) permiten aislar el efecto de añadir una condicional discreta de identidad sobre la calidad y la coherencia temporal.
- Evaluación de VAE y compresión latente: al usar el VAE de FLUX.1-schnell congelado, el modelo sirve para analizar cómo afecta la cuantización latente (16×16×16 con parches 2×2) a la fidelidad de vídeos generados de 128×128.
- Prototipado de entornos simulados para RL: las trayectorias generadas pueden emplearse como señales auxiliares o datos sintéticos en experimentos de aprendizaje por refuerzo sobre conducción, siempre dentro de los límites de la licencia de investigación.
- Reproducción de experimentos: el repositorio de GitHub incluye recolección de datos, entrenamiento y hosting, lo que facilita replicar el pipeline completo en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas operativas: 130 M de parámetros, inferencia a 15 fps, 5 pasos de denoising y contextos de 15 fotogramas latentes.

## Requisitos de hardware

- VRAM estimada: no se indica de forma explícita; con 130 M de parámetros en bf16 (unos 260 MB de pesos) más el VAE de FLUX.1-schnell congelado, el consumo dominante proviene del decodificador VAE y de los buffers de activaciones.
- GPU de entrenamiento documentada: una NVIDIA RTX 6000 Ada.
- GPU recomendadas para inferencia: cualquier GPU NVIDIA con soporte CUDA; se requiere GPU NVIDIA según la model card.
- ¿Cabe en GPU de consumo? No se confirma en la información disponible; el requisito declarado es una GPU NVIDIA y Python 3.10+.
- Opciones de despliegue: el repositorio propio `game_wms` (con `uv sync`), el servidor web incluido (`game_wms.tuxkart.web`) y la demo alojada en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15 fps en la RTX 6000 Ada con 5 pasos de denoising.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kart-wm (este modelo) | 130 M | 15 fotogramas latentes | World model de vídeo para karting | Mixta CC BY-SA 4.0 + investigación | Pesos en Hugging Face y demo web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos directamente comparables de la misma categoría (world models de vídeo jugables con condicionamiento a acciones) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia mixta (CC BY-SA 4.0 más restricciones de investigación): el uso comercial no está garantizado y requiere revisión legal específica.
- Modelo de vídeo, no de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso.
- Contexto corto: solo 15 fotogramas latentes (~1 segundo); la coherencia a largo plazo depende de la generación autorregresiva y puede acumular deriva.
- Dominio muy acotado: únicamente los circuitos y karts entrenados; no generaliza a otras pistas, juegos o condiciones visuales.
- Riesgo de artefactos y alucinación visual: al no existir motor de juego, la física y las colisiones son aproximaciones generadas y pueden producir comportamientos inconsistentes.
- Resolución limitada: fotogramas de 128×128, insuficiente para producción de vídeo de alta calidad.
- Requiere GPU NVIDIA y Python 3.10+; no se documentan rutas de despliegue en CPU ni formatos GGUF.
- Sin datos publicados de sesgos, composición del dataset ni evaluaciones de calidad objetivas.
- Los checkpoints de Mario Kart DS se distribuyen sin ROM, pero el material derivado de Mario Kart DS puede estar sujeto a derechos de terceros no cubiertos por la licencia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocktailpeanut/kart-wm
- Repositorio de código, datos y entrenamiento: https://github.com/aliabbaspanju/kart-wm
- Demo jugable y artículo técnico: https://alipanju.com/kart-wm/
- VAE utilizado (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell

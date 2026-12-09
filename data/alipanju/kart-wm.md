# alipanju/kart-wm

## Resumen

Kart World Models (kart-wm) es un conjunto de modelos generativos de vídeo que funcionan como "world models" jugables de dos videojuegos de carreras: Mario Kart DS (cuatro circuitos y variantes multi-piloto sobre 16 karts) y SuperTuxKart (circuito Lighthouse). Lo desarrolla alipanju (Ali Abbas Panju) y se publica bajo una licencia mixta CC-BY-SA-4.0 con restricciones de investigación.

El modelo no contiene un motor de juego: dado un segundo de fotogramas pasados y las teclas pulsadas por el usuario, un diffusion transformer de 130 millones de parámetros genera cada fotograma nuevo en tiempo real a 15 fps. Esto lo convierte en una demostración práctica de modelos del mundo neuronales aplicados a entornos interactivos, un área de creciente interés en investigación de IA.

Técnicamente se apoya en un transformer de difusión latente con atención causal por bloques (block-causal), 768 dimensiones, 12 bloques y 12 cabezas de atención, que opera sobre latentes del VAE de FLUX.1-schnell. El repositorio ocupa 2,5 GB e incluye pesos en bf16 (formato PyTorch `.pt`), estadísticas de normalización por canal y contextos de línea de salida precalculados para poder ejecutar rollouts sin necesidad de ROM del juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer latente con atención causal por bloques (block-causal latent DiT) |
| Parametros totales | 130 millones (768 dim, 12 bloques, 12 cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 fotogramas de contexto pasado (1 segundo a 15 fps); clip_len configurable por checkpoint |
| Tipos de cuantizacion | Pesos en bf16 (MKDS) y fp32 (SuperTuxKart); no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | Mixta: CC-BY-SA-4.0 + restricciones de investigación (license: other) |
| Formato de pesos | PyTorch `.pt` (state dict con EMA), `stats.json`, `starts.pt` |
| Resolucion de video | 128×128 píxeles |
| Latentes | 16×16×16 (VAE FLUX.1-schnell), parches 2×2 → 64 tokens |
| Acciones | 6 teclas de acción (MKDS); kart index (n_karts=16) en variantes multi-piloto |
| Frecuencia de generación | 15 fps en tiempo real |
| Pasos de denoising | 5 pasos (configuración de inferencia documentada) |
| Hardware de entrenamiento | NVIDIA RTX 6000 Ada (una GPU) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer latente de 130 millones de parámetros que genera fotogramas de vídeo condicionado por las acciones del jugador y por un contexto de fotogramas pasados. La atención es causal por bloques, lo que permite procesar secuencias de fotogramas manteniendo coherencia temporal. Los fotogramas de 128×128 se codifican con el VAE congelado de FLUX.1-schnell, produciendo latentes de 16×16×16 que se dividen en parches 2×2, resultando en 64 tokens por fotograma. La inferencia usa 5 pasos de denoising para alcanzar 15 fps en tiempo real.

Los checkpoints de Mario Kart DS se entrenaron durante 100.000 pasos para los cuatro circuitos base (Yoshi Falls, Moo Moo Farm, Waluigi Pinball, Delfino Square) con un único kart (Mario). Las variantes multi-piloto se obtuvieron por fine-tuning de 20.000 pasos (por circuito) o 50.000 pasos en modo conjunto sobre dos circuitos, condicionadas por identidad de kart (`n_karts=16`, ocho personajes × dos karts). El checkpoint de SuperTuxKart se entrenó 100.000 pasos sobre el circuito Lighthouse. Se exportan únicamente pesos EMA (sin estado del optimizador), con estadísticas de normalización por canal y contextos de línea de salida precalculados. No se documenta en la información disponible la composición exacta del dataset de entrenamiento ni si se empleó RLHF/DPO (no aplicable en un modelo de vídeo de este tipo).

## Capacidades

- Generación de vídeo interactivo en tiempo real a 15 fps y 128×128 píxeles a partir de las teclas pulsadas.
- Simulación de dinámica de conducción: derrapes (drifting), impulsos con seta, giros en dirección contraria, choques contra barreras, caídas por el borde y marcha atrás.
- Persistencia de la identidad del kart seleccionado a través de colisiones y rescates de Lakitu en las variantes multi-piloto.
- Condicionamiento multi-pista: el checkpoint conjunto `two_track_karts` maneja dos circuitos (32 inicios distintos).
- Rollouts sin ROM: los contextos de línea de salida precalculados (`starts.pt`) permiten iniciar partidas sin necesidad de emulador.
- Reproducción de partidas retenidas (held-out) en SuperTuxKart comparables a las reales desde las mismas pulsaciones.
- No soporta tool calling, agentes, texto ni capacidades multilingües: es exclusivamente un modelo de vídeo condicionado por acciones.

## Casos de uso

- Investigación en world models: servir como banco de pruebas reproducible para estudiar modelos del mundo neuronales en entornos interactivos, con checkpoints ligeros (260 MB) y código de entrenamiento e inferencia público.
- Demostración interactiva en navegador: el autor aloja una versión jugable en alipanju.com/kart-wm, útil para divulgación y evaluación cualitativa de la calidad de generación en tiempo real.
- Estudio de coherencia temporal en difusión: la atención causal por bloques y el contexto de 15 fotogramas permiten analizar cómo decae la consistencia a lo largo de rollouts largos.
- Benchmarking de eficiencia de difusión: con 5 pasos de denoising a 15 fps y 130M parámetros, es un caso de referencia para optimizar pipelines de difusión latente en una sola GPU.
- Condicionamiento por acciones y agentes: el mapeo teclas→fotogramas y la condicional por identidad de kart permiten experimentar con políticas de control (por ejemplo, agentes RL que jueguen contra el world model).
- Reproducción de trayectorias: los datos held-out de SuperTuxKart (latentes VAE + teclas + posición en pista) permiten evaluar fidelidad de reconstrucción frente a partidas reales.
- Educación en generación de vídeo: código y datos de recolección publicados en GitHub facilitan reproducir el pipeline completo de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas operativas: 15 fps en tiempo real, 130M parámetros, 5 pasos de denoising y comparaciones visuales cualitativas (real vs. generado) para SuperTuxKart.

## Requisitos de hardware

- VRAM estimada para inferencia: un checkpoint MKDS ocupa unos 260 MB en bf16; el checkpoint SuperTuxKart se distribuye en fp32. Con el VAE de FLUX.1-schnell y buffers de activación, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA RTX 6000 Ada (la usada para entrenar), así como A100, H100 o RTX 4090 para inferencia. Cualquier GPU NVIDIA con soporte CUDA y suficiente VRAM debería servir.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo (130M parámetros) y la resolución de 128×128.
- Opciones de despliegue: PyTorch nativo con `diffusers` (AutoencoderKL) y el paquete `game_wms` del repositorio; servidor web incluido para SuperTuxKart (`python -m game_wms.tuxkart.web`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vídeo).
- Latencia y throughput: 15 fps en tiempo real con 5 pasos de denoising; no se detalla hardware exacto de la medición más allá de la RTX 6000 Ada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kart-wm | 130M | 15 fotogramas, 128×128, 15 fps | World model de carreras (MKDS, SuperTuxKart) | Mixta CC-BY-SA-4.0 + investigación | Hugging Face + GitHub |
| GameNGen (Google) | no disponible | no disponible | World model de DOOM | no disponible | Paper, sin pesos públicos conocidos |
| Genie (DeepMind) | no disponible | no disponible | World model generativo jugable | no disponible | No público |
| DIAMOND (Mirage) | no disponible | no disponible | World model de Atari/CS:GO | no disponible | Pesos parcialmente públicos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos citados se incluyen por categoría (world models jugables) y no por coincidencia exacta de tamaño o benchmark.

## Limitaciones y advertencias

- Alcance muy restringido: solo genera los circuitos y karts entrenados; no generaliza a otros juegos, pistas o vehículos no vistos.
- Resolución baja (128×128) y 15 fps: adecuado para demostración e investigación, no para producción de vídeo de calidad.
- Degradación en rollouts largos: la ventana de contexto de 15 fotogramas puede provocar deriva acumulada en partidas prolongadas (no cuantificada en la información disponible).
- Licencia mixta con restricciones de investigación: el uso comercial requiere revisar los términos exactos; parte del contenido deriva de CC-BY-SA-4.0 y hay cláusulas específicas de research.
- Posible riesgo legal por IP de terceros: Mario Kart DS es propiedad de Nintendo; los pesos generan contenido derivado de un juego comercial, lo que puede limitar su redistribución o uso.
- Sesgos: no documentados; al ser un modelo de vídeo de un dominio cerrado, los sesgos sociales típicos de LLM no aplican, pero sí posibles artefactos visuales sistemáticos.
- Alucinación visual: al no haber motor de juego, la física y la geometría pueden desviarse de las del juego original (colisiones, atajos, comportamiento de rivales).
- Dependencia de hardware NVIDIA y CUDA; no se documenta soporte para CPU, AMD o Apple Silicon.
- Sin benchmarks publicados: la evaluación es fundamentalmente cualitativa, lo que dificulta comparaciones objetivas.

## Enlaces

- Hugging Face: https://huggingface.co/alipanju/kart-wm
- Demo jugable y write-up técnico: https://alipanju.com/kart-wm/
- Repositorio de código, datos y entrenamiento: https://github.com/aliabbaspanju/kart-wm
- VAE utilizado (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Repositorio previo de SuperTuxKart (redirige al actual): https://huggingface.co/alipanju/supertuxkart-wm

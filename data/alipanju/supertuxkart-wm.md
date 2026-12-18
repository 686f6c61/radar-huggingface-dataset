# alipanju/supertuxkart-wm

## Resumen

`alipanju/supertuxkart-wm` es un world model jugable de SuperTuxKart (circuito Lighthouse) desarrollado por Ali Abbas Panju (alipanju) y entrenado junto a una familia de modelos para Mario Kart DS. A diferencia de un emulador o de un motor de juego, no existe motor subyacente: dado un segundo de fotogramas pasados y las teclas pulsadas, un diffusion transformer de aproximadamente 130 millones de parámetros genera cada fotograma en tiempo real a 15 fps. El repositorio original de SuperTuxKart fue absorbido por el repositorio `alipanju/kart-wm`, que conserva las rutas antiguas para no romper scripts de descarga existentes.

La arquitectura es un DiT latente de bloques causales (768 dimensiones, 12 bloques, 12 cabezas) que opera sobre latentes de 16×16×16 producidos por el VAE congelado de FLUX.1-schnell, con parches 2×2. El modelo se entrenó en una única NVIDIA RTX 6000 Ada durante 100.000 pasos. Es relevante como demostración de que un world model de vídeo de tamaño medio puede ser interactivo y jugable en tiempo real, y como referencia reproducible (código, recogida de datos y entrenamiento abiertos) para investigación en modelos de mundo para videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT latente de bloques causales (block-causal latent DiT), 768 dim, 12 bloques, 12 cabezas |
| Parametros totales | ~130 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 segundo de fotogramas pasados (~15 fotogramas latentes); `clip_len` definido en el checkpoint |
| Tipos de cuantizacion | no disponible; pesos en fp32 (EMA) y bf16 en checkpoints de Mario Kart DS |
| Idiomas soportados | no aplica (modelo de generacion de video, no de texto) |
| Licencia | mixed-cc-by-sa-4.0-and-research (`license: other`) |
| Formato de pesos | `ckpt.pt` (PyTorch, EMA fp32, sin estado de optimizador); `weights.pt` bf16 en checkpoints MKDS |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer latente con atención de bloques causales: cada fotograma se genera condicionado por el contexto de fotogramas anteriores y por las acciones (teclas) del jugador. Los fotogramas de 128×128 se codifican con el VAE congelado de FLUX.1-schnell en latentes de 16×16×16, que se parchean en bloques de 2×2 antes de entrar al transformer. La generación se realiza por denoising iterativo; la model card muestra ejemplos con 5 pasos de denoising para las rutas de validación de SuperTuxKart.

El checkpoint de SuperTuxKart corresponde al paso 100.000, con pesos EMA en fp32 y sin estado de optimizador. El entrenamiento se hizo en una sola NVIDIA RTX 6000 Ada. El repositorio incluye `data/stats.json` con la media y desviación por canal para normalizar los latentes del VAE, así como `data/val/` con rutas de validación retenidas (latentes del VAE de FLUX.1, teclas y posición en pista). No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de vídeo condicionada por acciones: produce el siguiente fotograma a partir de un segundo de contexto y las teclas pulsadas.
- World model jugable en tiempo real: 15 fps según la model card, sin motor de juego subyacente.
- Rollouts interactivos: permite jugar al circuito Lighthouse de SuperTuxKart desde el checkpoint.
- Condicionamiento por identidad de kart en los modelos hermanos de Mario Kart DS (`n_karts=16`), aunque el checkpoint de SuperTuxKart no declara esta capacidad.
- Evaluación con rutas retenidas: incluye datos de validación para comparar la generación con la partida real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de vídeo, no un LLM.

## Casos de uso

- Investigación en world models para videojuegos: usar el checkpoint como línea base reproducible para estudiar cómo un DiT latente aprende la dinámica de un juego a partir de fotogramas y acciones, comparando con los checkpoints de Mario Kart DS del mismo repositorio.
- Prototipado de entornos interactivos sin motor: generar un entorno jugable de demostración para experimentos de agentes o de RL donde el entorno se aprenda en lugar de programarse.
- Evaluación de la fidelidad de la dinámica aprendida: comparar los rollouts generados con las rutas retenidas de `data/val/` (latentes, teclas y posición en pista) para medir deriva y coherencia temporal.
- Demostraciones interactivas en navegador o escritorio: el autor publica una demo jugable en `alipanju.com/kart-wm`, y el script `game_wms.tuxkart.web` permite lanzar una versión local con el checkpoint.
- Estudio de latentes de vídeo con VAE preentrenado: reutilizar la tubería FLUX.1-schnell VAE + DiT latente como referencia para otras tareas de generación de vídeo condicionada por acciones.
- Reproducción de experimentos de entrenamiento: el repositorio `kart-wm` incluye recogida de datos, entrenamiento y alojamiento, lo que permite reproducir o extender el entrenamiento en una sola GPU de gama profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la tasa de generación (15 fps en tiempo real) y muestra comparativas cualitativas entre la partida real y la generada (`media/real_vs_generated.webp` y `.mp4`) con 5 pasos de denoising.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~130 M de parámetros y el VAE de FLUX.1-schnell (latentes 16×16×16) el modelo es ligero, pero el VAE y los búferes de rollouts añaden consumo. El repositorio de 2,5 GB incluye pesos y datos de validación.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX 6000 Ada; para inferencia se requiere una GPU NVIDIA según la model card ("Needs an NVIDIA GPU and Python 3.10+").
- Cabe en GPU consumer: no disponible de forma explícita; por tamaño de parámetros es plausible en GPUs consumer con suficiente VRAM, pero no se confirma en la información proporcionada.
- Opciones de despliegue: el repositorio `github.com/aliabbaspanju/kart-wm` con `uv sync` y el módulo `game_wms.tuxkart.web --ckpt ... --data ...`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: 15 fps en tiempo real según la model card; no se detallan latencias por paso de denoising ni throughput en batch.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. La única comparación interna posible es con los checkpoints hermanos del mismo repositorio `alipanju/kart-wm`:

| Modelo | Juego / pista | Pasos | Conductores | Formato |
|---|---|---:|---|---|
| `supertuxkart-wm` (este) | SuperTuxKart / Lighthouse | 100.000 | no disponible | `ckpt.pt` fp32 EMA |
| `mkds/yoshi_falls` | Mario Kart DS / Yoshi Falls | 100.000 | Mario (1 kart) | `weights.pt` bf16 |
| `mkds/moo_moo_farm` | Mario Kart DS / Moo Moo Farm | 100.000 | Mario (1 kart) | `weights.pt` bf16 |
| `mkds/waluigi_pinball` | Mario Kart DS / Waluigi Pinball | 100.000 | Mario (1 kart) | `weights.pt` bf16 |
| `mkds/delfino_square` | Mario Kart DS / Delfino Square | 100.000 | Mario (1 kart) | `weights.pt` bf16 |
| `mkds/two_track_karts` | Yoshi Falls + Moo Moo Farm | 50.000 (conjunto) | 16 karts × 2 pistas | `weights.pt` bf16 |

## Limitaciones y advertencias

- Licencia mixta `mixed-cc-by-sa-4.0-and-research` (`license: other`): no queda claro en la información disponible qué parte es CC BY-SA 4.0 y qué parte es solo para investigación; conviene revisar los términos antes de cualquier uso comercial.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación externa.
- Sin benchmarks cuantitativos publicados: el rendimiento solo está respaldado por comparativas cualitativas y la tasa de 15 fps.
- Alcance muy limitado: un único circuito (Lighthouse) y un único juego; no se declara generalización a otras pistas ni a otros juegos.
- Riesgo de deriva y alucinación visual en rollouts largos: al ser un world model generativo sin motor subyacente, los fotogramas pueden divergir de la dinámica real del juego; la model card solo muestra rutas retenidas de duración limitada.
- Dependencia de un VAE externo (FLUX.1-schnell) y de sus latentes normalizados: cambios en el VAE o en `stats.json` rompen la compatibilidad.
- Requiere GPU NVIDIA y Python 3.10+; no se documenta soporte para CPU ni para otras aceleradoras.
- El repositorio original `alipanju/supertuxkart-wm` redirige a `alipanju/kart-wm`; las rutas antiguas se conservan, pero el mantenimiento futuro depende del repositorio unificado.

## Enlaces

- Hugging Face: https://huggingface.co/alipanju/supertuxkart-wm
- Repositorio unificado en Hugging Face: https://huggingface.co/alipanju/kart-wm
- Demo y documentación técnica: https://alipanju.com/kart-wm/
- Código, recogida de datos y entrenamiento: https://github.com/aliabbaspanju/kart-wm
- VAE utilizado: https://huggingface.co/black-forest-labs/FLUX.1-schnell

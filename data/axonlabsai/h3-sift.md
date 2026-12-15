# axonlabsai/h3-sift

## Resumen

h3-sift es un conjunto de artefactos de destilación en espacio de pesos derivados de MiniMax-H3, un transformer ómnibus de generación de vídeo y audio de 33,1 B de parámetros densos, publicado por axonlabsai. El objetivo declarado no es producir un modelo utilizable, sino documentar de forma medible el punto en el que un DiT (diffusion transformer) deja de ser funcional al truncarse su rango matricial: el repositorio se presenta explícitamente como "deliberadamente roto".

El método empleado es una SVD truncada por matriz 2-D a rango 191 sobre 5376, aplicada de forma uniforme a los 638 tensores, más un códec binario con estructura 2:4 que comprime el transformer completo a 0,630 bit por peso. No hay destilación de salidas del profesor ni calibración con activaciones, porque el acondicionador (Qwen3-VL-32B, 66,7 GB) no cabe en el hardware objetivo (T4 de 16 GB, 30 GB de RAM). La relevancia actual es metodológica: sirve como referencia cuantitativa de error de reconstrucción y energía retenida por rango en modelos de difusión.

Los artefactos son cuatro: tres niveles anidados (`tier-2b`, `tier-500m`, `tier-200m`) y una versión empaquetada a 0,630 bit/peso (`q08`). El repositorio ocupa 8,0 GB y solo contiene el transformer; la generación completa requiere VAE, schedulers y tokenizer del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de flujo único ómnibus, derivado por SVD truncada de MiniMax-H3 |
| Parametros totales | 33,1 B en el profesor; 1,996 B (`tier-2b`), 0,496 B (`tier-500m`), 0,204 B (`tier-200m`), 33,1 B a 0,630 bit/peso (`q08`) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SVD truncada a rango uniforme (191, 47, 19); códec binario 2:4 estructurado con escala fp16 por grupo de 128; bf16 en tensores no empaquetables |
| Idiomas soportados | No disponible (condicionamiento multimodal texto/vídeo/audio vía Qwen3-VL-32B) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de flujo único con 33,1 B de parámetros densos, de los cuales 19,3 B son cargables en inferencia y los 13 B restantes residen en ramas AdaLN que el checkpoint incluye pero la inferencia no necesita. El acondicionamiento proviene de Qwen3-VL-32B (66,7 GB) mediante `hidden_states[50]`. La dimensión de las matrices cuadradas es 5376, la proyección descendente de la FFN es 14336 y la entrada de AdaLN es 2688.

La "destilación" de h3-sift es en espacio de pesos, no de salidas: cada peso 2-D `W [out, in]` recibe una SVD truncada a rango 191 en GPU, y los tres niveles son truncamientos exactos de la misma factorización (`W ≈ B·A`, con `A = S·Vᵀ` y `B = U` recortados), de modo que son anidados y coherentes entre sí. Cada `nn.Linear` se convierte en dos lineales encadenados en tiempo de carga, sin modificar el grafo de módulos ni la firma de forward. El artefacto `q08` aplica un códec binario 2:4 estructurado: por cada grupo de 4 entradas se conservan 2, el patrón 2-de-4 se elige por fila de salida (3 bits por fila) según energía retenida, cada superviviente se colapsa a su signo y se añade una escala fp16 por cada 128. Los 368 tensores empaquetables 2-D están incluidos; `proj_in` (in=96) y `audio_proj_in` (in=32) son demasiado estrechos para enmascarar y permanecen en bf16, lo que explica el 0,630 bit/peso final frente al 0,626 teórico.

No se aplica blanqueado de activaciones, calibración ni finetune de recuperación, porque los métodos SVD-LLM/ASVD requieren ejecutar el profesor, algo inviable en el hardware objetivo. La carga se construye primero en `torch.device("meta")` para evitar asignar 66 GB antes de reemplazar cada `nn.Linear` por su forma factorizada o empaquetada.

## Capacidades

- Generación de vídeo y audio conjunta (audio-video) heredada de MiniMax-H3, aunque degradada severamente por el truncamiento.
- Generación de vídeo a 24 fps con audio estéreo a 32 kHz en el ejemplo publicado.
- Condicionamiento por prompt de texto mediante la tabla de embeddings de entrada de Qwen3-VL-32B (1,5 GB) como sustituto del acondicionador completo.
- Carga selectiva por niveles (`tier-2b`, `tier-500m`, `tier-200m`, `q08`) con grafos de módulos y pipeline de diffusers intactos.
- Decodificación del códec 2:4 en PyTorch puro, sin kernels personalizados.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un modelo de difusión, no un modelo de lenguaje.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre compresión de DiT: el repositorio permite medir error de Frobenius relativo y energía retenida por rango en matrices reales del profesor, útil para calibrar umbrales de rango en pipelines de destilación propios.
- Estudio de códecs binarios 2:4 estructurados: `q08` sirve como referencia reproducible de un esquema de 0,630 bit/peso con selección de patrón por energía y escalas por grupo de 128, aplicable a otros transformers de difusión.
- Validación de carga en memoria con `torch.device("meta")`: el patrón de construcción en meta y sustitución posterior de `nn.Linear` es reutilizable para cargar checkpoints de decenas de miles de millones de parámetros en máquinas de 16 GB de VRAM.
- Demostración educativa de degradación por rango: los niveles 19, 47 y 191 permiten ilustrar empíricamente la transición de "movimiento reconocible" a "sopa de textura" con métricas objetivas (delta entre fotogramas de 29,8/255, delta primera-última de 56,8/255).
- Pruebas de integración de pipelines diffusers: al mantener intacta la firma de forward y el pipeline, sirve para probar rutas de carga, muxado mp4 h264+aac y gestión de VAE y schedulers sin necesitar el modelo completo.
- Reproducción en CPU de bajo coste: el ejemplo `demo/sift200m_0_32x32.mp4` se renderizó en un kernel de Kaggle sin GPU, lo que lo hace apto para entornos de CI sin acelerador.
- Análisis de fallos del cabezal de audio: el ejemplo documenta clipping (pico 1,69) por desbordamiento del cabezal destilado sin normalización, útil como caso de estudio de ausencia de post-procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas de reconstrucción de pesos sobre dos matrices reales del profesor (`transformer_blocks.0`):

| Artefacto | Rango | `attn.to_q` relerr | Energía retenida | `ff.net.2` relerr | Energía retenida |
|---|---:|---:|---:|---:|---:|
| `tier-200m` | 19 | 0,979 | 4,2 % | 0,994 | 1,2 % |
| `tier-500m` | 47 | 0,960 | 7,9 % | 0,986 | 2,9 % |
| `tier-2b` | 191 | 0,887 | 21,3 % | 0,948 | 10,1 % |

Métricas de la demo (`tier-200m`, 203,8 M, prompt "a cat riding a skateboard through a supermarket, fluorescent light, handheld camera", renderizado en CPU):

| Medida | Valor |
|---|---|
| Contenedor | mp4 / h264 + aac |
| Vídeo | 32x32, 24 fps, 124 fotogramas, 5,175 s |
| Audio | 32 kHz estéreo, 5,175 s, RMS 0,553, pico 1,69 (clipping) |
| Delta absoluto entre fotogramas | 29,8/255 |
| Diferencia primer vs último fotograma | 56,8/255 |
| Colores únicos en primer fotograma | 602 |

## Requisitos de hardware

- VRAM estimada: `tier-200m` (0,41 GB en disco) y `tier-500m` (0,99 GB) caben en cualquier GPU consumer; `tier-2b` (3,99 GB) y `q08` (2,61 GB) caben en GPUs de 8 GB o superiores.
- Construcción densa del config: 33,1 B de parámetros, unos 66 GB, inviable en consumer; por eso `build_slim` construye primero en `torch.device("meta")`.
- Acondicionador completo: Qwen3-VL-32B requiere 66,7 GB; el autor indica que se necesita una máquina de ~80 GB para cargarlo y eliminar el parche de embeddings.
- Componentes adicionales del stack: `vae/` (10,4 GB), `audio_vae/`, `scheduler/`, `audio_scheduler/`, `tokenizer/`.
- Hardware de referencia del autor: T4 de 16 GB de VRAM y 30 GB de RAM (Kaggle); la demo se ejecutó en CPU de 4 núcleos sin GPU.
- Despliegue: carga mediante `h3sift.load.build_slim` y `h3sift.packdir.pack_dir`, con decodificación del códec 2:4 en PyTorch puro sin kernels; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que un render de 32x32 a 124 fotogramas completa en una sesión de Kaggle en CPU de 4 núcleos, y que renders mayores (128x224, estudiante de 500 M) requieren los notebooks `googmyers/h3-sift-demo` y `-demo-cpu`.

## Comparativa con modelos similares

No disponible. El autor no publica comparaciones con otros modelos de la misma categoría; los únicos puntos de referencia son los propios niveles internos del repositorio.

| Artefacto | Rango | Parámetros | En disco | Estado funcional declarado |
|---|---:|---:|---:|---|
| `tier-2b` | 191 | 1,996 B | 3,99 GB | Único nivel que "aún parece movimiento" |
| `tier-500m` | 47 | 0,496 B | 0,99 GB | Las formas sobreviven, la identidad no |
| `tier-200m` | 19 | 0,204 B | 0,41 GB | "Sopa de textura con latido" |
| `q08` | — | 33,1 B | 2,61 GB | Transformer completo a 0,630 bit/peso |

## Limitaciones y advertencias

- El modelo está deliberadamente roto: el autor lo describe como "pasado por una trituradora y vuelto a pegar con cinta". No es apto para producción ni para generación de vídeo utilizable.
- Error de reconstrucción de pesos muy alto: 0,887 de error de Frobenius relativo y 21,3 % de energía retenida en el mejor caso (`tier-2b`, `attn.to_q`); en `ff.net.2` la energía retenida cae al 10,1 %.
- Acondicionamiento degradado en la ruta de demo: se sustituye la capa 50 de Qwen3-VL-32B por su tabla de embeddings de entrada (1,5 GB), de modo que el prompt solo controla color y contenido grueso, no la composición.
- Resolución de la demo (32x32) muy inferior al borde corto entrenado (768p), elegida por límites de tiempo en CPU.
- Clipping de audio: pico de 1,69 sin normalización; el desbordamiento proviene del cabezal de audio destilado, no del muxer.
- Sin calibración ni blanqueado de activaciones: no se recupera precisión mediante métodos SVD-LLM/ASVD porque exigirían ejecutar el profesor.
- Licencia `minimax-h3-community-license-agreement`: es una licencia comunitaria con condiciones que deben revisarse antes de cualquier uso comercial; el repositorio la marca como `license: other`.
- Sin datos de idiomas soportados, contexto ni benchmarks estándar.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en 2026-11-23; no hay evidencia de mantenimiento ni de comunidad.
- El repositorio solo contiene el transformer: faltan VAE, audio VAE, schedulers y tokenizer del modelo base para generar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axonlabsai/h3-sift
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Demo en Kaggle (CPU): `googmyers/h3-sift-demo-tiny`
- Demos adicionales: `googmyers/h3-sift-demo` y `googmyers/h3-sift-demo-cpu`
- Archivos de referencia en el repo: `RUN.md`, `examples/run_slim.py`, `demo/sift200m_0_32x32.mp4`

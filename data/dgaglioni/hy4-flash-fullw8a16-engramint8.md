# dgaglioni/Hy4-Flash-FullW8A16-EngramINT8

## Resumen
Hy4-Flash-FullW8A16-EngramINT8 es una cuantización de precisión mixta del modelo Tencent Hy4-flash (220B parámetros totales, 11.3B activos en texto y 0.43B en visión, contexto nativo de 1M tokens) publicada por el usuario dgaglioni. El checkpoint aplica W8A16 en todo el tronco no enrutado (matrices de atención, MLP densa de la capa L0, expertos compartidos y proyecciones latentes MoE, proyecciones lineales Engram y el drafter especulativo DFly2 de 5 capas) y almacena las tablas de embeddings Engram multi-cabeza (63.5B parámetros) en INT8 por fila con escala BF16.

El objetivo es reducir la huella del modelo para que pueda ejecutarse en estaciones de trabajo con 2 a 6 GPU de 24 GB (48-144 GB de VRAM) mediante el motor QEngine v2.6.1, que admite detección automática del formato por tensor. Frente a la variante anterior con tronco BF16, el repositorio reduce el tamaño en disco de 232.28 GB a 226.60 GB y libera unos 5.9 GB de VRAM no reservada a expertos en una configuración de 4× RTX 3090, permitiendo mantener 283.8 de los 512 expertos MoE residentes por capa (11.635 slots totales).

La relevancia actual radica en que combina una arquitectura MoE multimodal de muy gran escala (220B totales) con un esquema de cuantización que hace viable su despliegue en hardware de consumo, a costa de depender de un motor específico: ni vLLM, ni SGLang, ni Transformers cargan de serie las tablas Engram en I8 ni las capas mixtas W8A16 del tronco y del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con drafter especulativo DFly2 de 5 capas integrado y tablas Engram multi-cabeza |
| Parametros totales | 220B (modelo base Tencent Hy4-flash) |
| Parametros activos | 11.3B en texto + 0.43B en visión |
| Longitud de contexto | 1M tokens nativo (prefill consistente por encima de 600K con HY4_KV_BIG_STAGE=1) |
| Tipos de cuantizacion | W8A16 group-128 (I32 empaquetado + weight_scale BF16 + weight_shape I64) en tronco y drafter; I8 por fila con escala BF16 en tablas Engram; expertos MoE enrutados en W8A16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (código "other"); enlace a la licencia del modelo base en Hugging Face |
| Formato de pesos | safetensors (148 shards, formato compressed-tensors pack-quantized), 226.60 GB / 211.04 GiB |

## Arquitectura y entrenamiento
El modelo base es Tencent Hy4-flash, un transformer con mezcla de expertos (MoE) de 220B parámetros totales y 11.3B activos en el flujo de texto, más 0.43B dedicados a visión, con contexto nativo de 1 millón de tokens. Incluye además un drafter especulativo denominado DFly2 de 5 capas, utilizado para decodificación especulativa, y tablas de embeddings multi-cabeza Engram que acumulan 63.5B parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El trabajo de dgaglioni no es un reentrenamiento, sino una cuantización post-entrenamiento con dos componentes diferenciados. Por un lado, las 434 matrices lineales BF16 no enrutadas (proyecciones de atención, MLP densa de la capa L0, expertos compartidos y proyecciones latentes MoE, proyecciones lineales Engram y las 5 capas del drafter DFly2) pasan de 11.53 GB en BF16 a 5.86 GB en W8A16 group-128, con un error relativo medio L2 de reconstrucción del 0.661%. Por otro, las tablas Engram multi-cabeza (63.5B parámetros, repartidas en los shards 00001-00004) se almacenan en INT8 simétrico por fila con escala BF16. El repositorio incluye además un prior de enrutamiento equilibrado por dominio (expert_prior.bin). Los shards 00005-00148 contienen tanto los expertos MoE enrutados como las capas lineales cuantizadas, en formato compressed-tensors pack-quantized.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de contexto nativa de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo base incorpora 0.43B parámetros de visión.
- Razonamiento en modo thinking (etiquetas think), con distinta fidelidad cuando el modo thinking está activado o desactivado.
- Carga de trabajo agéntica y de código, con decodificación especulativa mediante el drafter DFly2 de 5 capas.
- Ejecución con paralelismo tensorial (TP) sobre varias GPU mediante QEngine v2.6.1.
- Gestión de KV cache parcial por prefijos de 32K (checkpoints v2) y staging de KV para prefill de más de 600K tokens.
- Visión ejecutable en CPU sin coste de VRAM o en CUDA bajo demanda mediante hy4_vram_lend.
- Soporte multilingüe: no disponible (no se documentan los idiomas del modelo base).

## Casos de uso
- Despliegue de un MoE de 220B en una estación con 4× RTX 3090 (96 GB): es el escenario de referencia del autor, con 283.8 de 512 expertos residentes por capa y 112.90 GiB de RAM de host para el resto de los expertos, lo que permite servir el modelo en hardware de consumo.
- Razonamiento agéntico de varios pasos: la combinación de modo thinking, 11.3B parámetros activos y drafter especulativo ofrece 80.05 tok/s en tareas narrativas y 102.19 tok/s en código con decodificación especulativa, adecuado para bucles de herramientas.
- Asistencia de programación con contexto de repositorio completo: la ventana de 1M tokens permite cargar grandes bases de código; el modo thinking activado rinde 102.19 tok/s en el benchmark de código y 129/150 aciertos p@1 en el 8-Pack Quality.
- Procesamiento de documentos largos con imágenes: el pipeline image-text-to-text y el prefill consistente por encima de 600K tokens permiten analizar informes extensos con figuras en una sola pasada.
- Aplicaciones con requisitos de latencia y memoria de host: el prior de enrutamiento incluido reduce la RAM de expertos fijada en 27.64 GiB respecto a la versión sin prior, útil en servidores con memoria de sistema limitada.
- Análisis de código y datos estructurados: la suite de 7 dominios del autor (169 tareas) se completa en 13.577 s con 67.0 tok/s de media, lo que da una referencia concreta para tareas de evaluación y análisis automatizado.
- Entornos sin GPU dedicada para visión: la ejecución de visión en CPU o en CUDA bajo demanda permite usos mixtos donde el presupuesto de VRAM está acaparado por los expertos MoE.

## Benchmarks y rendimiento

Los datos disponibles provienen de los benchmarks del propio autor ejecutados con QEngine v2.6.1 sobre 4× RTX 3090 a 290 W:

| Benchmark | Variante tronco BF16 | Hy4-Flash-FullW8A16-EngramINT8 |
|---|---|---|
| club-3090 bench.sh, narración (Thinking ON) | 72.44 tok/s (pico 76.65) | 80.05 tok/s (pico 83.29) |
| club-3090 bench.sh, código (Thinking ON) | 79.36 tok/s (pico 85.33) | 102.19 tok/s (pico 107.55) |
| Prefill 10K / decode | 947.2 / 52.56 tok/s | 1.009.7 / 57.90 tok/s |
| Prefill 90K / decode | 1.040,6 / 55.34 tok/s | 1.090,8 / 55.96 tok/s |
| club-3090 8-Pack Quality (Thinking ON) | 128/150 p@1 (85.3%), 134/150 p@3 (89.3%) | 129/150 p@1 (86.0%), 134/150 p@3 (89.3%) |
| club-3090 8-Pack Quality (Thinking OFF) | 124/150 p@1 (82.7%), 132/150 p@3 (88.0%) | 116/150 p@1 (77.3%), 125/150 p@3 (83.3%) |
| Suite 7 dominios (169 tareas, Thinking ON) | 140/169 (82.8%) en 15.540 s | 134/169 (79.3%) en 13.577 s |
| Total combinado 319 tareas (Thinking ON) | 268/319 (84.0%) | 263/319 (82.4%) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Tampoco hay datos de throughput para configuraciones distintas de las 4× RTX 3090.

## Requisitos de hardware
- VRAM: el autor recomienda configuraciones de 2 a 6 GPU de 24 GB (48-144 GB de VRAM). En 4× RTX 3090 (96 GB) caben 283.8 de 512 expertos MoE por capa (11.635 slots, 55.4% del total).
- RAM de host: 112.90 GiB para los expertos no residentes en GPU con el prior de enrutamiento incluido, frente a 140.54 GiB sin prior.
- Almacenamiento: 226.60 GB (211.04 GiB) en 148 shards safetensors.
- GPU recomendadas: RTX 3090 de 24 GB en configuraciones multi-GPU (el escenario validado por el autor). No hay datos publicados para A100, H100 ni otras GPUs.
- Arranque: 110.5 s en 4× RTX 3090; 129 s con precarga Engram en RAM (--engram-ram 1, 18.8 s adicionales).
- Motor de despliegue: exclusivamente QEngine v2.6.1, rama hy4-flash del port de dgaglioni (o PR #187 en el repositorio upstream). vLLM, SGLang y Transformers no cargan de serie este checkpoint.
- Renderizado: se pueden usar los 4 shards de tablas Engram en I8 y las capas W8A16 mixtas; no se dispone de estimaciones de VRAM para cuantizaciones de menor precisión, ya que el modelo ya está en 8 bits.
- Rendimiento medido: 80.05 tok/s narración y 102.19 tok/s código con Thinking ON; 1.009,7 tok/s de prefill a 10K y 1.090,8 tok/s a 90K en la misma configuración.
- Opciones de engine: TP-sharding de pesos no enrutados, CUDA VMM lazy para W.x_ik y kvw, HY4_KV_BIG_STAGE=1 para prefill por encima de 600K, HY4_AR_EARLY=1, pf_warm_cache_tp y QE_ASYNC_PROMPT=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Observaciones |
|---|---|---|---|---|---|
| Hy4-Flash-FullW8A16-EngramINT8 (este repo) | 220B totales, 11.3B activos (+0.43B visión) | 1M | tencent-hy-license | safetensors W8A16 + I8 Engram, QEngine | 102.19 tok/s en código (4× 3090); 263/319 en total combinado |
| Hy4-Flash-W8A16-EngramINT8 (variante anterior) | 220B totales, 11.3B activos | 1M | tencent-hy-license | safetensors W8A16 expertos + Engram I8, tronco BF16, QEngine | 232.28 GB en disco; 252.1/512 expertos residentes; 268/319 en calidad con 15.540 s |
| Tencent Hy4-flash (modelo base) | 220B totales, 11.3B activos | 1M | tencent-hy-license | BF16 original | Referencia de precisión; su tamaño impide el despliegue en 4× 24 GB en las mismas condiciones |
| Alternativas de código abierto del mismo orden | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la documentación consultada |

## Limitaciones y advertencias
- Dependencia de un motor específico: vLLM, SGLang y Transformers no cargan las tablas Engram en I8 ni las capas W8A16 mixtas del tronco y del drafter. El uso fuera de QEngine requiere implementar el formato.
- Licencia tencent-hy-license: es una licencia propia del modelo base, con condiciones comerciales que deben revisarse antes de un uso en producción.
- Pérdida de calidad con Thinking OFF: en el 8-Pack Quality el checkpoint obtiene 116/150 p@1 (77.3%) frente a 124/150 (82.7%) de la variante BF16, una caída de 5.4 puntos. El autor sugiere HY4_QABS_W8=0 para mayor fidelidad en modo no-thinking.
- Degradación en la suite de 7 dominios: 134/169 (79.3%) frente a 140/169 (82.8%) de la variante BF16, aunque con un 12.6% menos de tiempo de ejecución.
- Error de cuantización acumulado: el tronco W8A16 tiene un error L2 relativo medio del 0.661%, que puede afectar tareas sensibles a la precisión numérica.
- RAM de host elevada: incluso con el prior de enrutamiento, se requieren 112.90 GiB de RAM para los expertos no residentes en GPU en una configuración de 4× 3090.
- Idiomas, sesgos y tasas de alucinación no documentados en la información disponible; el modelo base no publica en este repositorio la composición de su dataset ni evaluaciones de seguridad.
- El rendimiento de visión no se ha validado mediante benchmarks publicados en la información disponible (solo se documenta la ejecución en CPU o CUDA bajo demanda).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- Modelo base Tencent Hy4-flash: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante anterior (tronco BF16): https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Fork de QEngine con soporte hy4-flash: https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream: https://github.com/bpx03/QEngine
- PR #187 de QEngine: https://github.com/bpx03/QEngine/pull/187
- Repositorio club-3090 (bench.sh y 8-Pack): https://github.com/noonghunna/club-3090
- Suite local-llm-quality-pack: https://github.com/dgaglioni/local-llm-quality-pack

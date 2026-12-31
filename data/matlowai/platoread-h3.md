# MATLOWAI/PlatoRead-H3

## Resumen
PlatoRead-H3 es un conjunto de puentes lineales en precisión FP16 publicados por MATLOWAI que conectan las representaciones internas del DiT de MiniMax-H3 (bloques 30 y 35, evaluados en σ = 0,001) con el espacio de embeddings visuales de Qwen3-VL-32B (capa 0 y DeepStack ds0..ds2). La propuesta es recuperar prompts nativos de tipo [Shot 1] a partir de latentes de vídeo sin decodificar píxeles ni invocar el torre de visión (ViT) de Qwen3-VL. Es un artefacto de interpretabilidad mecanicista y de ingeniería inversa de representaciones, no un modelo generativo autónomo.

El repositorio ocupa 0,7 GB e incluye dos ficheros safetensors: uno de 421 MiB que lee los bloques 30 y 35 (dimensión de entrada 10.752) y otro de 211 MiB que solo lee el bloque 30 (dimensión 5.376). Ambos proyectan a 5.120 dimensiones, que es la dimensión del slot visual de Qwen3-VL-32B.

Resulta relevante ahora porque propone una alternativa de bajo coste al pipeline estándar video → ViT → LLM: si la representación latente del DiT basta para reconstruir el prompt visual, se eliminan las llamadas al ViT y el coste asociado a decodificar píxeles. Los datos de validación del autor (R² de 0,1757 en el conjunto diverso de 20 clips y hasta el 93,5 % del oráculo ViT por píxeles en clips nativos de H3) sugieren viabilidad parcial, aunque con limitaciones claras fuera de distribución.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Puente lineal (regresión ridge) sobre activaciones internas de un DiT (MiniMax-H3); sin transformer propio |
| Parametros totales | No disponible (los pesos son matrices de 10.752×5.120 o 5.376×5.120 por cada uno de los 4 objetivos, en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo anfitrión Qwen3-VL-32B; el puente procesa 1.215 tokens visuales, 15×27 por fotograma tras promediado temporal en 3 bins) |
| Tipos de cuantizacion | FP16 (ficheros safetensors publicados); la fórmula de inferencia se ejecuta en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 tensores por fichero: `{t}__W` en float16, `{t}__mu_x` y `{t}__mu_y` en float32, para t ∈ {vit_emb, vit_ds0, vit_ds1, vit_ds2}) |

## Arquitectura y entrenamiento
Cada fichero contiene una proyección afín por objetivo: Y_t = mu_y + (X − mu_x) @ W, donde X es la concatenación (o el bloque 30 solo) de los tokens de vídeo capturados en la salida del DiT a σ_v = 0,001 con texto de sondeo neutro. La captura se temporaliza promediando 3 bins y se pasa de [1215, 5376] (bloque 30) o [1215, 10.752] (bloques 30+35) a [1215, 5.120], la dimensión de los slots visuales de Qwen3-VL-32B (vit_emb, ds0, ds1, ds2).

El entrenamiento usó regresión ridge en streaming con FP64 y medias desplazadas exactas sobre 420 vídeos disjuntos por escena (510.300 parches alineados de 32×32); el hiperparámetro α se seleccionó únicamente sobre un conjunto interno de validación de 16 clips. No hay RLHF ni DPO: se trata de un ajuste supervisado de proyección sobre pares latente-representación de prompt. El autor reporta robustez a cuantización: un 2 % de ruido simulado en las activaciones del DiT produce una deriva de R² de −0,00025 (+0,17570 → +0,17545), lo que indica compatibilidad con checkpoints BF16, FP8 y ConvRot INT8 de MiniMax-H3.

## Capacidades
- Reconstrucción de prompts nativos de MiniMax-H3 a partir de latentes de vídeo, sin decodificar píxeles ni ejecutar el ViT de Qwen3-VL.
- Inyección directa en cuatro puntos del espacio visual de Qwen3-VL-32B (vit_emb, ds0, ds1, ds2) para condicionar la generación de texto.
- Lectura selectiva de bloques del DiT (30 solo o 30+35) para elegir coste/calidad.
- Extracción de etiquetas de interpretabilidad mecanicista sobre representaciones internas de un DiT.
- Generación de prompt orientada a vídeo (video-to-prompt) mediante el LLM Qwen3-VL-32B como decodificador.
- Integración con ComfyUI mediante nodos personalizados (repo `matlowai/ComfyUI-PlatoRead`).
- No dispone de capacidad propia de generación de texto, visión, audio, tool calling ni razonamiento autónomo: ese papel recae en el modelo anfitrión.

## Casos de uso
- Etiquetado de latentes de vídeo sin renderizado: permite recuperar descripciones de escena para vídeos generados en latent space por MiniMax-H3, evitando el coste de decodificar píxeles cuando solo se necesita texto.
- Pipelines de curaduría de datasets: aplicar el puente sobre lotes de latentes para generar prompts de entrenamiento de forma masiva, reduciendo el consumo de GPU al eliminar el ViT.
- Depuración e interpretabilidad de DiT: inspeccionar qué información visual codifican los bloques 30 y 35 del DiT de MiniMax-H3 comparando la salida proyectada con el prompt real.
- Integración en ComfyUI: nodo adicional para recuperar el prompt desde un vídeo o latente generado dentro de un flujo de producción, útil para reproducir resultados y auditorías.
- Investigación de transferencia de representaciones: evaluar si los latentes de un DiT contienen suficiente información semántica para sustituir a un ViT en tareas de comprensión.
- Análisis comparativo de checkpoints cuantizados: como el puente es robusto a ruido de activación, permite comparar BF16, FP8 e INT8 midiendo el impacto en la calidad de la reconstrucción del prompt.
- Generación automatizada de descripciones para archivado: a partir de latentes de clips generados, obtener prompts de tipo [Shot 1] para clasificación posterior sin almacenar píxeles.

## Benchmarks y rendimiento
Resultados reportados por el autor (2026-12-17, entrenamiento con ridge sobre 420 vídeos):

| Metrica | Valor |
|---|---|
| `diverse20` vit_emb R² (B30+B35) | +0,1757 (cCos = 0,4212; 3,92× frente a `raw_vae`) |
| `diverse20` ds0 R² (B30+B35) | +0,3915 |
| `diverse20` vit_emb R² (B30 solo) | +0,1703 |
| Escalado de manifold N=20 → 420 | 2,46× (+0,0714 → +0,1757) |
| Held-out nativos H3 (`heldout_pilot5`) Stage 1B + cProjCos | +0,20305 frente a +0,21725 del oráculo ViT con píxeles reales (93,5 % del oráculo) |
| Robustez a ruido de activación (2 %) | −0,00025 de R² (+0,17570 → +0,17545) |
| Decodificación cerrada (16 clips, Qwen3-VL-32B BF16, max_new_tokens=1024) | 128/128 decodes terminados en EOS; MeanGen = 278,49; MaxGen = 418; Cutoffs = 0; RepeatLoops = 0 |

El autor no ha publicado comparativas formales frente a otros puentes o modelos equivalentes; los números anteriores son mediciones internas del propio repositorio.

## Requisitos de hardware
- VRAM del puente en sí: los safetensors pesan 421 MiB (B30+B35) y 211 MiB (B30) en FP16; la inferencia de la fórmula se hace en FP32 sobre activaciones de [1215, 10.752], que consumen aproximadamente 50 MB adicionales.
- El coste real de VRAM viene del modelo anfitrión: MiniMax-H3 (DiT, no se especifica tamaño en la información disponible) y Qwen3-VL-32B (~32B parámetros), que exigen GPUs de alta gama como A100 80 GB, H100 80 GB o H200, y en la mayoría de casos despliegue multi-GPU o cuantización FP8/INT8.
- No cabe en GPU de consumo (RTX 4090, 24 GB) si se ejecuta Qwen3-VL-32B en BF16; con cuantización agresiva (INT4/INT8) del anfitrión sería posible cargarlo, aunque el tamaño del DiT de MiniMax-H3 no está confirmado.
- Opciones de despliegue: nodos de ComfyUI (`matlowai/ComfyUI-PlatoRead`, colocando los ficheros en `ComfyUI/models/platoread/`); vLLM o TGI para el modelo anfitrión; llama.cpp no es aplicable al puente (no es un LM), pero sí podría usarse para Qwen3-VL-32B cuantizado a GGUF.
- Latencia y throughput estimados: no disponibles. El autor menciona la opción de usar solo el bloque 30 como salida temprana más rápida, pero no publica cifras.

## Comparativa con modelos similares
No se han identificado modelos comparables en la información disponible. El artefacto es específico de un par arquitectónico concreto (DiT de MiniMax-H3 y Qwen3-VL-32B) y no existen en la información proporcionada otros puentes latente-a-prompt equiparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoRead-H3 (B30+B35) | No disponible | No disponible | R² = +0,1757 en diverse20; 93,5 % del oráculo ViT | Apache-2.0 | Hugging Face, 0 descargas, 2 likes |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un puente, no un modelo autónomo: sin MiniMax-H3 para extraer latentes y Qwen3-VL-32B para decodificar, no produce texto.
- Rendimiento moderado en sentido absoluto: R² de +0,1757 sobre `diverse20` indica que una fracción significativa de la varianza de la representación visual no se recupera.
- Advertencia explícita del autor sobre dominio OOD: en vídeos reales con movimiento de cámara tembloroso (`ood_gopro3`), el puente puede derivar en objetos finos respecto al ViT de píxeles.
- Solo cubre texto/slots visuales; no reproduce audio ni flujos de voz, aunque el autor menciona que una futura versión podría leer el stream de audio.
- Idioma limitado al inglés en las etiquetas y en los prompts de entrenamiento (`language: en`); no hay evidencia de soporte multilingüe.
- Riesgo de alucinación en los prompts generados: el decodificador es un LLM libre (Qwen3-VL-32B) y puede completar detalle ausente en la representación latente.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución deben respetarse y conviene revisar la licencia de MiniMax-H3 y Qwen3-VL-32B (el puente no las hereda automáticamente).
- Repositorio sin descargas registradas y con datos de evaluación internos sin terceros: las cifras no están verificadas externamente.
- Dependencia significativa de la versión concreta de MiniMax-H3: si la arquitectura del DiT cambia (bloques, tamaño o σ), el puente deja de ser válido.

## Enlaces
- Hugging Face: https://huggingface.co/MATLOWAI/PlatoRead-H3
- Nodos de ComfyUI: https://github.com/matlowai/ComfyUI-PlatoRead
- Space de demostración: https://huggingface.co/spaces/MATLOWAI/PlatoRead
- Código de investigación y entrenamiento (Stages 1A/1B/1C): https://github.com/matlowai/PlatoRead-H3
- Documento de hoja de ruta y escalado: https://github.com/matlowai/ComfyUI-PlatoRead/blob/main/docs/ROADMAP_AND_SCALING_PLAYBOOK.md
- Repositorios de referencia citados por el autor: `alisson-anjos/ComfyUI-H3-Text-Encoders`, `alisson-anjos/TARA-H3` (no se dispone de URL directa en la información proporcionada)

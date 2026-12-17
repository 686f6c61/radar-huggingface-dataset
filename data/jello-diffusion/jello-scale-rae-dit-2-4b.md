# jello-diffusion/jello-scale-rae-dit-2.4b

## Resumen

JELLO para Scale-RAE DiT-2.4B es un checkpoint de ajuste fino por preferencias humanas sobre el modelo base `nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B`, desarrollado por el autor `jello-diffusion`. El método JELLO (Jointly Evolving Loops via Lamarckian Optimization) alinea Diffusion Transformers (DiT) preentrenados con recompensas de preferencia humana mediante la evolución conjunta de planificaciones de bucles (loop schedules) específicas por paso y bloque, junto con adaptadores ligeros NoRA y puertas residuales por bucle que se heredan entre generaciones.

El resultado es un modelo de texto-a-imagen que genera a 224×224 píxeles en el espacio latente RAE (SigLIP2), condicionado por texto mediante un LLM Qwen 1.5B, con un backbone de 32 bloques LightningDiT. La relevancia de este checkpoint radica en que logra mejoras notables en métricas de preferencia (ImageReward de 0.409 a 1.000, HPSv3 de 6.40 a 10.82) con menos llamadas de bloque (468 frente a 480 del base) y menor coste computacional (9.21 TMACs frente a 9.46), sin requerir modelo de recompensa, búsqueda ni re-ranking en inferencia: una sola pasada hacia adelante con la planificación aprendida y los pesos adaptados.

El modelo se distribuye bajo licencia `jello-cc-by-nc-4.0-upstream-bases`, que combina CC BY-NC 4.0 para las contribuciones JELLO con los términos de los modelos base congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (LightningDiT) con adaptadores NoRA y planificación de bucles aprendida |
| Parametros totales | 2.4B (backbone DiT) + Qwen 1.5B (condicionamiento de texto) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por prompt de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | No disponible |
| Licencia | jello-cc-by-nc-4.0-upstream-bases (CC BY-NC 4.0 para contribuciones JELLO; términos upstream para bases congeladas) |
| Formato de pesos | PyTorch (schedule.json, state.json, learned_states/) |

## Arquitectura y entrenamiento

El modelo parte de `nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B`, un Diffusion Transformer de 32 bloques (LightningDiT) que opera en el espacio latente del autoencoder RAE basado en SigLIP2 (`nyu-visionx/siglip2_decoder`), con condicionamiento de texto mediante un LLM Qwen 1.5B. La generación se realiza en 11 pasos de denoising (12 puntos de flujo) con 468 llamadas de bloque por muestra y un coste de 9.21 TMACs con adaptadores fusionados.

JELLO aplica una optimización lamarckiana que evoluciona conjuntamente las planificaciones de bucles por paso y bloque, adaptadores NoRA (rango externo 192, rango interno 4 / 48 dimensión interna) y puertas residuales por bucle, más offsets AdaLN. Los adaptadores y puertas se heredan entre generaciones. En inferencia no se necesita modelo de recompensa, búsqueda ni re-ranking: una única pasada hacia adelante con la planificación aprendida y los pesos adaptados. El checkpoint se distribuye en FP32 y soporta además Loop Guidance con `g=6` (820 llamadas de bloque) reutilizando directamente los mismos pesos.

## Capacidades

- Generación de texto a imagen a resolución 224×224 en el espacio latente RAE (SigLIP2).
- Condicionamiento de texto mediante LLM Qwen 1.5B.
- Alineación con preferencias humanas sin modelo de recompensa en inferencia (una sola pasada).
- Planificación de bucles aprendida específica por paso y bloque (T=11, 468 llamadas de bloque).
- Soporte de Loop Guidance opcional (`g=6`, 820 llamadas de bloque) para mayor calidad.
- Adaptadores NoRA con puertas residuales por bucle y offsets AdaLN.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de ilustraciones conceptuales: el modelo produce imágenes a 224×224 a partir de prompts descriptivos con una sola pasada hacia adelante, adecuado para prototipado rápido de ideas visuales sin infraestructura de re-ranking.
- Exploración de prompts con control de semilla: al fijar semillas concretas (por ejemplo, `2027`), se pueden comparar variantes de prompt manteniendo la misma trayectoria de ruido, útil para iteración de diseño.
- Evaluación de métodos de alineación: investigadores pueden usar el checkpoint como referencia para comparar JELLO frente a adaptadores NoRA solos, bucles densos o Loop Guidance en métricas como DPG-Bench, ImageReward, HPSv3, PickScore y GenEval.
- Investigación en optimización lamarckiana: el repositorio incluye `schedule.json` y `state.json`, lo que permite inspeccionar la planificación de bucles aprendida y reproducir experimentos del paper.
- Integración en pipelines de generación condicionada: la API de Python (`JelloInference.from_checkpoint`) permite generar lotes de imágenes con semillas controladas dentro de scripts de experimentación.
- Generación con Loop Guidance para mayor fidelidad: cuando se requiere mayor calidad (por ejemplo, HPSv3 de 11.10 frente a 10.82), la variante `loop_guidance` reutiliza los mismos pesos con 820 llamadas de bloque.
- Estudio de eficiencia computacional: con 9.21 TMACs y 468 llamadas de bloque, el modelo sirve como caso de estudio de alineación de DiT con menor coste que bucles densos (28.0 TMACs) o Loop Guidance con `g=2.8` (36.2 TMACs).

## Benchmarks y rendimiento

Evaluado en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward / HPSv3 / PickScore), GenEval y GenEval 2 (upsampling a 512 px).

| Metodo | Pasos (T) | Llamadas de bloque | TMACs | DPG ↑ | ImageReward ↑ | HPSv3 ↑ | PickScore ↑ | GenEval ↑ | GenEval 2 (AM / GM) ↑ |
|---|---|---|---|---|---|---|---|---|---|
| Base (sin bucle, block-matched) | 15 | 480 | 9.46 | 76.97 | 0.409 | 6.40 | 20.65 | 0.465 | 0.545 / 0.133 |
| Dense Token Loop | 25 | 1424 | 28.0 | 80.45 | 0.664 | 7.92 | 20.90 | 0.573 | 0.604 / 0.142 |
| Loop Guidance (g=2.8) | 25 | 1840 | 36.2 | 80.47 | 0.673 | 8.17 | 20.84 | 0.594 | 0.622 / 0.133 |
| Adapters only (NoRA) | 15 | 480 | 9.46 | 79.50 | 0.920 | 9.91 | 21.12 | 0.499 | 0.574 / 0.146 |
| JELLO (este checkpoint) | 11 | 468 | 9.21 | 82.13 | 1.000 | 10.82 | 21.40 | 0.561 | 0.601 / 0.137 |
| JELLO + Loop Guidance (g=6) | 11 | 820 | 16.1 | 81.75 | 1.024 | 11.10 | 21.28 | 0.604 | 0.627 / 0.136 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el checkpoint se distribuye en FP32 y el tamaño del repositorio es de 1.1 GB (corresponde a los estados aprendidos, no al modelo completo; los pesos base se descargan aparte).
- GPU recomendadas: no disponible en la información proporcionada. El código de ejemplo usa `device="cuda"`.
- Cabe en GPU de consumo: no disponible (depende del backbone DiT 2.4B, el LLM Qwen 1.5B y el decoder SigLIP2, cuyos requisitos de memoria no se detallan).
- Opciones de despliegue: scripts propios del repositorio JELLO (`scripts/infer.py`, API `JelloInference`), con descarga automática de pesos base y `nyu-visionx/siglip2_decoder`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; sí se reporta el coste computacional por muestra (9.21 TMACs con adaptadores fusionados, 468 llamadas de bloque).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ImageReward / HPSv3 / DPG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Scale-RAE DiT-2.4B (sin bucle) | 2.4B DiT + Qwen 1.5B | No disponible | 0.409 / 6.40 / 76.97 | Términos upstream (no detallados) | Hugging Face (`nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B`) |
| Adapters only (NoRA) | 2.4B DiT + Qwen 1.5B | No disponible | 0.920 / 9.91 / 79.50 | No disponible | No disponible |
| JELLO (este checkpoint) | 2.4B DiT + Qwen 1.5B | No disponible | 1.000 / 10.82 / 82.13 | jello-cc-by-nc-4.0-upstream-bases | Hugging Face (`jello-diffusion/jello-scale-rae-dit-2.4b`) |
| JELLO + Loop Guidance (g=6) | 2.4B DiT + Qwen 1.5B | No disponible | 1.024 / 11.10 / 81.75 | jello-cc-by-nc-4.0-upstream-bases | Mismo checkpoint, variante `loop_guidance` |

No se han identificado en la información proporcionada modelos comparables de otros desarrolladores (por ejemplo, otros DiT de texto a imagen de tamaño similar).

## Limitaciones y advertencias

- Licencia no comercial: las contribuciones JELLO se distribuyen bajo CC BY-NC 4.0, lo que restringe el uso comercial; además, los modelos base congelados tienen sus propios términos upstream que deben respetarse.
- Resolución fija de 224×224: no se documenta soporte para resoluciones mayores nativas (GenEval 2 se evalúa con upsampling a 512 px).
- Idiomas soportados no disponibles: no se especifica el rendimiento multilingüe del condicionamiento de texto.
- Riesgo de alucinación visual: como modelo generativo de texto a imagen, puede producir contenido incoherente o no fiel al prompt; no se documentan mecanismos de seguridad ni filtros de contenido.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Dependencia de pesos base externos: requiere descargar `nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B` y `nyu-visionx/siglip2_decoder`, además del código Scale-RAE (commit `dab38002`), lo que añade complejidad de despliegue.
- Checkpoint orientado a investigación: no se documentan garantías de producción, latencia ni throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jello-diffusion/jello-scale-rae-dit-2.4b
- Modelo base: https://huggingface.co/nyu-visionx/Scale-RAE-Qwen1.5B_DiT2.4B
- Decoder SigLIP2: https://huggingface.co/nyu-visionx/siglip2_decoder
- Paper (arXiv): https://arxiv.org/abs/2612.09015
- GitHub: https://github.com/leo-lj-zhu/jello-code
- Web del proyecto: https://jello-diffusion.github.io/
- Repositorio Scale-RAE: https://github.com/ZitengWangNYU/Scale-RAE
- Licencia: https://huggingface.co/jello-diffusion/jello-scale-rae-dit-2.4b/blob/main/LICENSE
- Todos los checkpoints JELLO: https://huggingface.co/jello-diffusion

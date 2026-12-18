# MATLOWAI/PlatoRead-H3

## Resumen

PlatoRead-H3 es un conjunto de pesos lineales en FP16 publicados por MATLOWAI que actúan como puente ("bridge") entre las activaciones internas del DiT de MiniMax-H3 y el espacio de embeddings visuales de Qwen3-VL-32B. Concretamente, lee los bloques 30 y 35 del DiT de MiniMax-H3 en el paso de ruido σ = 0.001 y proyecta esas activaciones directamente a las capas de inyección visual (Layer 0 y DeepStack ds0..ds2) del modelo de lenguaje Qwen3-VL-32B, sin decodificar píxeles ni invocar el vision tower ViT.

El objetivo es la recuperación de prompts nativos `[Shot 1]` a partir de vídeo o latentes de vídeo de forma "zero-pixel": se evita el coste computacional de decodificar el VAE y de pasar la imagen por un ViT, operando únicamente sobre representaciones latentes internas del DiT. El repositorio ocupa 0,7 GB e incluye dos checkpoints (uno con los bloques 30+35 y otro solo con el bloque 30) más el código de entrenamiento e inferencia.

Es relevante para investigadores en interpretabilidad mecanicista y para usuarios de ComfyUI que quieran automatizar la generación de prompts a partir de vídeo con un coste muy inferior al de un pipeline visión-lenguaje convencional. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente lineal (regresión Ridge) sobre activaciones de DiT MiniMax-H3 hacia espacio visual de Qwen3-VL-32B |
| Parametros totales | No disponible (pesos lineales: 10.752×5.120 y 5.376×5.120 por cada uno de los 4 objetivos visuales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el modelo no tiene contexto propio; hereda el de Qwen3-VL-32B) |
| Tipos de cuantizacion | FP16 (pesos publicados); el autor indica robustez a BF16, FP8 e INT8 en el DiT de origen |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, con medias en FP32) |

## Arquitectura y entrenamiento

Cada archivo `.safetensors` contiene 12 tensores que cubren los 4 objetivos de inyección visual de Qwen3-VL-32B (`vit_emb`, `vit_ds0`, `vit_ds1`, `vit_ds2`). Para cada objetivo `t` se almacenan `{t}__W` de forma `[D_in, 5120]` en FP16 (con `D_in = 10.752` para B30+B35 o `5.376` para B30), `{t}__mu_x` de forma `[D_in]` en FP32 y `{t}__mu_y` de forma `[5120]` en FP32. La inferencia es una transformación lineal afín en FP32: `Y_t = mu_y + (X_fp32 - mu_x) @ W_fp32`, produciendo una matriz `[1215, 5120]`.

Las entradas `X_fp32` se obtienen ejecutando el DiT de MiniMax-H3 con σ_v = 0.001 (t_v = 0.999, t_a = 0.0) y un texto sonda neutro ("A video clip showing an action scene."), capturando los tokens de vídeo `[T, 15, 27, 5376]` en los bloques 30 y 35, promediando temporalmente en 3 bins `[(0,7), (7,15), (15,22)]` y concatenando ambos bloques en el eje de características hasta `[1215, 10752]`.

El entrenamiento usa Ridge en precisión FP64 con media desplazada sobre 420 vídeos disjuntos por escena y 510.300 parches alineados de 32×32. El hiperparámetro α se seleccionó exclusivamente sobre un conjunto `val_internal` de 16 clips sin mirar el test. El autor reporta un escalado del manifold de 2,46× en R² de `vit_emb` al pasar de N=20 a N=420 (de +0,0714 a +0,1757, con cCos = 0,4212 y 3,92× por encima de `raw_vae`), y un R² de `ds0` de +0,3915.

## Capacidades

- Proyección zero-pixel de latentes de vídeo de MiniMax-H3 al espacio visual de Qwen3-VL-32B sin decodificar píxeles ni invocar el ViT.
- Recuperación de prompts nativos `[Shot 1]` a partir de vídeo o latentes de vídeo.
- Integración directa con ComfyUI mediante nodos personalizados (`ComfyUI-PlatoRead`).
- Compatible con checkpoints de MiniMax-H3 en BF16, FP8 e INT8 (robustez verificada: 2 % de ruido simulado en activaciones del DiT produce una deriva de R² de solo -0,00025).
- Dos modos de operación: lectura de bloques 30+35 (recomendado, mayor fidelidad) o solo bloque 30 (más ligero y rápido, salida temprana).
- No dispone de generación de texto propia, tool calling, capacidades de agente ni razonamiento multi-paso: todas esas funciones las aporta el LM Qwen3-VL-32B aguas abajo.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- **Automatización de prompts en ComfyUI**: integrar el puente en un flujo de vídeo a prompt para generar descripciones `[Shot 1]` de clips existentes sin pasar por un pipeline VAE+ViT, reduciendo el coste de inferencia en el nodo `ComfyUI-PlatoRead`.
- **Investigación en interpretabilidad mecanicista**: analizar qué información semántica contienen los bloques 30 y 35 del DiT de MiniMax-H3 midiendo cuánto del prompt original es recuperable linealmente desde esas activaciones.
- **Análisis de latentes sin decodificación**: inspeccionar vídeos representados como latentes (por ejemplo, salidas intermedias de un pipeline de generación) y obtener una descripción textual sin materializar los píxeles.
- **Generación de metadatos en pipelines de vídeo**: etiquetar automáticamente clips en un corpus de entrenamiento o de archivo produciendo prompts reutilizables para re-renderizado o búsqueda.
- **Re-renderizado controlado**: usar el prompt recuperado para reinyectarlo en un pipeline de generación y comparar el resultado con el clip original, tal como se muestra en el Space `MATLOWAI/PlatoRead`.
- **Evaluación de robustez de cuantización**: aprovechar la tolerancia del puente a BF16/FP8/INT8 para medir cómo afecta la cuantización del DiT a la información semántica recuperable de sus activaciones.
- **Prototipado de puentes zero-pixel para otros modelos**: reutilizar el código de entrenamiento (etapas 1A/1B/1C) como plantilla para construir puentes equivalentes sobre otros DiT o modelos de difusión.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Escalado de manifold (`diverse20`, `vit_emb` R²) | +0,0714 (N=20) → +0,1757 (N=420), factor 2,46× |
| `diverse20` `vit_emb` cCos | 0,4212 (3,92× sobre `raw_vae`) |
| `diverse20` `ds0` R² | +0,3915 |
| `diverse20` `vit_emb` R² (B30 solo) | +0,1703 |
| Robustez a cuantización (2 % ruido en activaciones del DiT) | Deriva de R² de -0,00025 (+0,17570 → +0,17545) |
| Recuperación cerrada de prompt (16 clips held-out, Qwen3-VL-32B BF16, max_new_tokens=1024) | 128/128 terminaciones naturales en EOS, MeanGen = 278,49, MaxGen = 418, Cutoffs = 0, RepeatLoops = 0 |
| `heldout_pilot5` (clips nativos H3), zero-pixel Stage 1B + cProjCos | +0,20305 frente a +0,21725 del ViT Oracle con píxeles reales (93,5 % del oráculo) |
| Out-of-distribution (`ood_gopro3`, vídeo real con cámara inestable) | Deriva en objetos finos respecto al ViT con píxeles (caveat declarado por el autor) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LM generativo, sino un puente de proyección.

## Requisitos de hardware

- **VRAM para el puente**: los pesos ocupan 421 MiB (B30+B35) o 211 MiB (B30) en FP16, por lo que caben holgadamente en cualquier GPU consumer.
- **VRAM total del pipeline**: el cuello de botella no es el puente, sino el DiT de MiniMax-H3 y el LM Qwen3-VL-32B. El autor reporta ejecuciones con Qwen3-VL-32B en BF16; el requisito exacto de VRAM para el LM y el DiT no está disponible en la información proporcionada.
- **GPU recomendadas**: no disponible de forma explícita; por el tamaño del LM (32B) se requiere al menos una GPU de 40-80 GB para BF16, o cuantización para GPUs consumer.
- **Compatibilidad con GPU consumer**: el puente en sí cabe en cualquier GPU con más de 1 GB libre; el pipeline completo depende de la cuantización del LM y del DiT.
- **Opciones de despliegue**: nodos personalizados de ComfyUI (`matlowai/ComfyUI-PlatoRead`), carga directa de safetensors con la librería `safetensors`, y el código de investigación del repositorio `matlowai/PlatoRead-H3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque el artefacto no es un LM.
- **Latencia y throughput**: no disponible; el autor reporta longitud media de generación de 278,49 tokens (máximo 418) para Qwen3-VL-32B en el bucle cerrado, pero sin tiempos por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (puentes lineales zero-pixel sobre activaciones de DiT hacia espacios visuales de LMs). El autor cita como referencias técnicas `alisson-anjos/ComfyUI-H3-Text-Encoders`, `alisson-anjos/TARA-H3`, el trabajo *Plato's Key* de Stanford Hazy Research y `kohya-ss/musubi-tuner`, pero no se ofrecen métricas comparativas frente a ellos.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos; al depender de MiniMax-H3 y Qwen3-VL-32B, hereda los sesgos de ambos modelos.
- **Riesgo de alucinación**: el prompt recuperado lo genera Qwen3-VL-32B a partir de embeddings proyectados, por lo que puede inventar detalles no presentes en el vídeo original.
- **Limitación out-of-distribution**: en vídeo real con cámara inestable (`ood_gopro3`) el puente puede derivar en objetos finos respecto a un ViT con píxeles reales; el autor lo declara explícitamente como caveat.
- **Idioma**: solo inglés; no hay soporte declarado para otros idiomas.
- **Dependencia de versiones concretas**: el puente está entrenado para los bloques 30 y 35 del DiT de MiniMax-H3 en σ = 0.001 y para las capas Layer 0 + DeepStack ds0..ds2 de Qwen3-VL-32B. Cambios en esos modelos o en sus checkpoints invalidan la proyección.
- **Resolución temporal fija**: la entrada se promedia en 3 bins temporales `[(0,7), (7,15), (15,22)]`, lo que limita la granularidad temporal de la descripción recuperada.
- **Licencia**: Apache 2.0 permite uso comercial, pero el uso efectivo depende también de las licencias de MiniMax-H3 y Qwen3-VL-32B, que deben verificarse por separado.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-18; se trata de un artefacto de investigación reciente sin adopción comunitaria demostrada.
- **Ausencia de benchmarks estándar**: no hay métricas de MMLU, HumanEval ni similares porque el artefacto no es un LM; la evaluación se limita a métricas de recuperación (R², cCos) y de generación de prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/PlatoRead-H3
- Nodos personalizados de ComfyUI: https://github.com/matlowai/ComfyUI-PlatoRead
- Space interactivo de demostración: https://huggingface.co/spaces/MATLOWAI/PlatoRead
- Código de investigación y entrenamiento: https://github.com/matlowai/PlatoRead-H3
- Roadmap y playbook de escalado: https://github.com/matlowai/ComfyUI-PlatoRead/blob/main/docs/ROADMAP_AND_SCALING_PLAYBOOK.md
- Referencia citada: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Referencia citada: https://github.com/alisson-anjos/TARA-H3

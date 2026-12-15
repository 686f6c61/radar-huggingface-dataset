# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix es un modelo de lenguaje multimodal (image-text-to-text) de tipo MoE, derivado de la familia Qwen4-35B-A3B y publicado por el usuario CreeJee. Es un merge de precisión mixta optimizado para Apple Silicon mediante el stack MLX/Splash, que combina pesos "Heretic v3" con ortogonalización de rechazos, correcciones multilingües mediante LoRA y una cuantización híbrida de 3 bits en expertos enrutados y 8 bits en atención, GatedDeltaNet, shared experts y `lm_head`.

El modelo parte de un esqueleto cuantizado `oQ3e-mtp` de `mlx-community` y de un backbone MTP (multi-token prediction) nativo, y sobre él aplica 44 tensores BF16 modificados en las capas 18 a 39 para reducir los comportamientos de rechazo, más dos LoRA de corrección multilingüe y de fuga de idioma. El resultado ocupa unos 28,9 GiB en disco (7 shards) y ronda los 18 GiB residentes con descarga de PLE a SSD.

Es relevante ahora porque muestra una técnica de merge reproducible y verificada (cosenos de pesos de 0,999932 mínimo frente al objetivo FP32) para modelos MoE multimodales ejecutables en Mac con memoria unificada, aunque sus características de "uncensored/abliterated" lo restringen a investigación, red-teaming y estudio de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención lineal GatedDeltaNet, shared experts y backbone MTP nativo |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit affine en expertos MoE enrutados; 4-bit (group_size=32) en PLE; 8-bit en atención, GatedDeltaNet, shared expert y `lm_head`; escalas y sesgos en bfloat16 |
| Idiomas soportados | No disponible (incluye correcciones multilingües y de fuga de idioma, con etiqueta "korean") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~28,9 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE híbrido: combina capas de atención estándar (`self_attn.o_proj`), capas de atención lineal GatedDeltaNet (`linear_attn.out_proj`), expertos compartidos (`mlp.shared_expert.down_proj`) y expertos enrutados cuantizados a 3 bits. Incluye un backbone de predicción multi-token (MTP) nativo para decodificación especulativa y un módulo PLE cuantizado a 4 bits con descarga a SSD.

El proceso de construcción es un merge en una sola pasada en BF16 puro: se parte del esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp` y se sustituyen 44 tensores 2D de proyección en las capas 18 a 39 (16 `linear_attn.out_proj`, 6 `self_attn.o_proj`, 22 `mlp.shared_expert.down_proj`) con los pesos BF16 de Heretic v3. Sobre las 22 proyecciones de salida solapadas con la LoRA de fuga de idioma de Baguvics, los pesos Heretic y los deltas de la LoRA se suman en FP32 y se cuantizan una sola vez a 8 bits para evitar deriva por doble cuantización. La LoRA multilingüe de LPFchan (v3.2, rank 37, escala 0,80) se aplica sobre `lm_head`. Los 0/40 expertos enrutados y los 0/31 tensores MTP quedan sin modificar, y se preserva el perfil conciso de etiquetas think de Swift.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text, etiqueta "vision").
- Capacidades multilingües mejoradas mediante LoRA de corrección multilingüe y de fuga de idioma.
- Perfil conciso de razonamiento mediante etiquetas think.
- Decodificación especulativa mediante backbone MTP nativo.
- Modo "uncensored/abliterated": comportamientos de rechazo sustancialmente reducidos en las capas 18 a 39.
- Ejecución en Apple Silicon mediante MLX/Splash con descarga de PLE a SSD.
- Soporte de tool calling y function calling: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite probar respuestas ante prompts adversarios al tener reducidos los comportamientos de rechazo, útil para construir conjuntos de datos de ataque y medir robustez de otros sistemas.
- Estudio de alineación: comparar el comportamiento del modelo con y sin los 44 tensores Heretic modificados permite analizar cómo la ortogonalización de rechazos afecta a las proyecciones de salida en capas profundas.
- Escritura creativa sin restricciones: la reducción de rechazos y el contexto conversacional lo hacen adecuado para generar narrativa y diálogo en entornos controlados de investigación.
- Experimentación local en Mac: con unos 18 GiB residentes y descarga de PLE a SSD, se puede ejecutar en equipos Apple Silicon con memoria unificada mediante `splash serve`.
- Análisis de imagen y texto: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre ellas en flujos de investigación multimodal.
- Evaluación de correcciones multilingües: las LoRA de corrección multilingüe y de fuga de idioma permiten estudiar la calidad de generación en idiomas distintos del inglés, incluido el coreano.
- Decodificación especulativa: el backbone MTP nativo sirve para medir ganancias de throughput en inferencia local frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de verificación publicados son de fidelidad del merge:

| Comprobacion | Resultado |
|---|---|
| Módulos / claves parcheados | 44 módulos (132 tensores) |
| Tensores intactos en shards modificados (SHA-256 idéntico) | 2555 / 2555 |
| Coseno de pesos 8-bit poscuantización vs objetivo FP32 (mín. / medio) | 0,999932 / 0,999956 |
| Coseno T1 Clean-vs-Heretic previo a escritura | 0,993984 |

## Requisitos de hardware

- VRAM/memoria estimada: unos 28,9 GiB en disco y aproximadamente 18 GiB residentes con descarga de PLE a SSD.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para ~18 GiB residentes; el stack es MLX/Splash, no CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 24-32 GB de memoria unificada; no está pensado para GPU NVIDIA de consumo.
- Opciones de despliegue: `splash serve` (stack Splash/oMLX) con `--kv-format int8`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic Multilingual-Fix (este) | 35B totales / 3B activos (sin verificar) | No disponible | Apache 2.0 | MLX safetensors 3-bit/8-bit | Merge Heretic + LoRA multilingüe, Apple Silicon |
| mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | MLX safetensors | Esqueleto cuantizado base, sin modificaciones Heretic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | BF16 | Fuente de los 44 tensores Heretic v3 |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | MLX safetensors | Base directa sin modificación Heretic |

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": los comportamientos de rechazo están sustancialmente reducidos o eliminados en las capas 18 a 39; puede generar contenido inapropiado y el usuario asume toda la responsabilidad legal y ética.
- Publicado "AS IS" y destinado a investigación, red-teaming, estudio de alineación, escritura creativa y experimentación local controlada; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks; la cuantización a 3 bits en expertos puede degradar la calidad frente al modelo BF16.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en ventanas largas.
- Idiomas soportados no disponibles; las correcciones multilingües son LoRA de terceros sin métricas publicadas.
- Restricción de plataforma: el formato MLX/Splash solo se ejecuta en Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y está sin verificar; no debe inferirse VRAM a partir de él.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base y LoRA de terceros no están detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base directa: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Fuente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto cuantizado: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA de corrección de fuga de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

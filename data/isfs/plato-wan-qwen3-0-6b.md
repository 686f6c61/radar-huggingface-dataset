# isfs/plato-wan-qwen3-0.6B

## Resumen

plato-wan-qwen3-0.6B es un artefacto experimental publicado por el usuario isfs en Hugging Face. No es un modelo de lenguaje en sentido estricto, sino una "clave Plato" (Plato's Key): una transformación lineal cerrada que proyecta los estados ocultos de 1024 dimensiones de Qwen/Qwen3-0.6B al espacio de 4096 dimensiones que espera el text encoder UMT5-XXL de Wan2.2 TI2V-5B. El objetivo es sustituir un encoder de texto pesado (UMT5-XXL, varios miles de millones de parámetros) por uno mucho más ligero (Qwen3-0.6B) en pipelines de generación de vídeo, reduciendo requisitos de memoria y cómputo.

La pieza se ajustó sin ningún paso de gradiente: se acumularon estadísticas suficientes en streaming y se resolvió una regresión ridge en forma cerrada. El resultado es una matriz de pesos de forma [4096, 1024] más metadatos de normalización (mu_x, mu_y, scale, source_token_rms, target_token_rms). El repositorio, de 0.0 GB, se publicó el 29 de noviembre de 2026 y no registra descargas ni interacciones.

Es relevante únicamente como experimento de investigación sobre grafting zero-gradient entre encoders de texto. El propio autor advierte que la clave no se ha probado en generación de vídeo real, que no se ha verificado su compatibilidad con ningún loader o nodo de ComfyUI, y que los resultados pueden ser pobres o inutilizables. La calibración se hizo además contra un fine-tune NSFW comunitario de UMT5-XXL, no contra el encoder estándar de Wan, lo que limita su transferibilidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformación lineal cerrada (regresión ridge) sobre estados ocultos de Qwen3-0.6B; no es un modelo generativo |
| Parametros totales | No disponible como modelo; la matriz de proyección tiene 4096 × 1024 = 4.194.304 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de prompt (contrato de inferencia declarado) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye presumiblemente en fp16 según el proceso de ajuste |
| Idiomas soportados | No disponible (depende del tokenizador de Qwen3-0.6B) |
| Licencia | apache-2.0 (declarada por el uploader; el propio autor recomienda verificar las licencias de Qwen3-0.6B, UMT5 y el checkpoint fine-tune objetivo) |
| Formato de pesos | safetensors con layout ComfyUI-PlatoKeys v1 (weight, mu_x, mu_y, scale, source_token_rms, target_token_rms y metadatos plato.* en la cabecera) |

## Arquitectura y entrenamiento

El artefacto implementa una proyección afín `y_hat = mu_y + F.linear(x - mu_x, weight)` donde `weight` tiene forma [4096, 1024]. La fuente es el último estado oculto del backbone de texto de Qwen3-0.6B (1024 dimensiones, 28 capas). El destino es el espacio de salida de UMT5-XXL (4096 dimensiones) tal como lo consume la atención cruzada de Wan2.2 TI2V-5B. No se modificó nada en Wan.

El ajuste se realizó con cero pasos de gradiente: estadísticas suficientes en streaming y resolución de ridge regression en forma cerrada. La alineación entre tokenizadores se hizo por límites de byte UTF-8 compartidos (cada frontera byte-end común emparejada 1 a 1), con EOS final alineado en ambos lados. Los datos de calibración fueron 2250 prompts y 64008 grupos de tokens emparejados, procedentes de synthetic-video (400), Stable-Diffusion-Prompts (500), parti-prompts (500), MS_COCO_2017_URL_TEXT (500) y stable-diffusion-prompts-2.47M (500). El cómputo se hizo en Kaggle con 2× T4 en fp16.

El destino de calibración fue `SmurfJohn/nsfw_wan_umt5-xxl_int8_convrot_fixed`, un fine-tune NSFW comunitario de UMT5-XXL almacenado como checkpoint INT8-ConvRot de ComfyUI, dequantizado y des-rotado a fp16 para la calibración. El tokenizador y la configuración de destino provienen de `google/umt5-xxl`.

## Capacidades

- Proyección de embeddings de texto de 1024 a 4096 dimensiones para sustituir UMT5-XXL por Qwen3-0.6B en pipelines Wan2.2 TI2V-5B.
- Contrato de inferencia declarado: prompt crudo sin plantilla de chat, máximo 512 tokens, tokenizador de Qwen con `add_special_tokens=False` más EOS final, `last_hidden_state` de Qwen3-0.6B (solo tokens reales), aplicación de la fórmula, relleno de ceros en posiciones de padding y entrega de un tensor [B, S, 4096] a la atención cruzada de Wan.
- No genera texto, vídeo ni imágenes por sí mismo: es un adaptador de representaciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües propias más allá de las que herede el tokenizador de Qwen3-0.6B.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre grafting zero-gradient entre encoders de texto: sirve como caso de estudio reproducible de sustitución de un encoder grande (UMT5-XXL) por uno pequeño (Qwen3-0.6B) mediante una única transformación lineal ajustada en forma cerrada.
- Reducción de huella de memoria en prototipos de generación de vídeo: en un pipeline Wan2.2 TI2V-5B, reemplazar UMT5-XXL por Qwen3-0.6B más esta clave elimina la necesidad de cargar un encoder de varios miles de millones de parámetros, algo útil en entornos con VRAM limitada, siempre que se acepten las pérdidas de calidad descritas.
- Experimentación en ComfyUI: el layout ComfyUI-PlatoKeys v1 permite, en principio, integrar la clave en nodos de la comunidad para probar variantes de encoder de texto; el propio autor advierte que la compatibilidad no está verificada.
- Evaluación comparativa de encoders de texto para difusión de vídeo: permite medir, con la misma semilla, la degradación introducida al cambiar de encoder, aunque el autor señala que esa comparación no se ha realizado.
- Docencia y divulgación sobre alineación de tokenizadores: el método de emparejamiento por byte-end UTF-8 y EOS final es un ejemplo didáctico de alineación entre vocabularios distintos.
- Reproducción de metodología Plato's Key: el repositorio documenta datos, métricas y procedimiento, lo que facilita replicar el ajuste con otros pares de modelos fuente y destino.

## Benchmarks y rendimiento

Validación held-out a nivel de token con alineación byte-end:

| Métrica | Valor |
|---|---|
| Cosine de token | 0.601 |
| Cosine centrado | 0.529 |
| Cosine centrado del control de pares barajados (B0 ajustado) | 0.207 |
| Error L2 relativo | 0.787 |
| R² | 0.297 |
| Ratio de norma salida/objetivo | 0.682 |

El mapa supera claramente al control de pares barajados, lo que indica que aprendió estructura real. Sin embargo, el R² es bajo-moderado (explica solo parte de la varianza de UMT5) y la salida está encogida (ratio de norma por debajo de 1). Son métricas de espacio de embeddings y no demuestran que Wan genere vídeos de calidad con esta clave. No hay comparación de generación con la misma semilla frente a UMT5 real.

## Requisitos de hardware

- VRAM estimada para inferencia: la clave en sí ocupa unos pocos megabytes (4.194.304 pesos en fp16 ≈ 8 MB), pero el consumo real lo determina Qwen3-0.6B (≈1,2 GB en fp16) más el pipeline Wan2.2 TI2V-5B completo.
- GPU recomendadas: el ajuste se realizó en 2× T4 (Kaggle) en fp16; para inferencia real con Wan2.2 TI2V-5B se necesita una GPU con VRAM suficiente para el pipeline de vídeo, no especificada en la información disponible.
- ¿Cabe en GPU de consumo? Qwen3-0.6B sí cabe en GPUs de consumo (por ejemplo, RTX 3060/4060 en fp16 o cuantizado); el pipeline Wan completo no está caracterizado en la información disponible.
- Opciones de despliegue: ComfyUI con nodos ComfyUI-PlatoKeys (compatibilidad no verificada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plato-wan-qwen3-0.6B | Clave lineal 1024→4096 | 4,19 M pesos de proyección | 512 tokens de prompt | apache-2.0 (declarada) | Hugging Face, 0 descargas |
| UMT5-XXL (encoder original de Wan) | Text encoder T5 | No disponible en la información | No disponible | No disponible | Uso estándar en Wan2.2 |
| Qwen/Qwen3-0.6B (fuente) | LLM decoder | 0,6 B | No disponible | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks comparativos entre estos elementos en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental declarado por el autor: nunca evaluado en un pipeline de generación, sin comparación con la misma semilla frente a UMT5 real.
- Un único mapa lineal de 1024→4096 no puede recuperar todo lo que codifica UMT5; se espera pérdida de detalle fino y de fraseo exacto.
- Los prompts de calibración son en su mayoría leyendas cortas, mientras que los prompts de Wan suelen ser más largos y descriptivos.
- La calibración se hizo contra un fine-tune NSFW de UMT5-XXL, no contra el encoder estándar de Wan; la transferencia a UMT5 stock no se ha medido.
- La compatibilidad con ComfyUI-PlatoKeys u otros loaders no está verificada.
- La etiqueta `not-for-all-audiences` procede del checkpoint objetivo de calibración; los prompts de calibración provinieron de datasets generales de captioning.
- La licencia apache-2.0 fue fijada por el uploader; deben verificarse las licencias de Qwen3-0.6B, UMT5 y el checkpoint fine-tune objetivo antes de cualquier uso.
- Riesgo de alucinación y sesgos: no aplica directamente al ser un adaptador de representaciones, pero hereda los sesgos del encoder fuente y del corpus de calibración.
- Sin descargas ni validación comunitaria: no hay evidencia externa de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/isfs/plato-wan-qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Tokenizador/config de destino: https://huggingface.co/google/umt5-xxl
- Checkpoint objetivo de calibración: https://huggingface.co/SmurfJohn/nsfw_wan_umt5-xxl_int8_convrot_fixed
- Repositorio ComfyUI-PlatoKeys: https://github.com/Nynxz/ComfyUI-PlatoKeys
- Herramienta de conversión INT8-ConvRot: https://github.com/silveroxides/convert_to_quant

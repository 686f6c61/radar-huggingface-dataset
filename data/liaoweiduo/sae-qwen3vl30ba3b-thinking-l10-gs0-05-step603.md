# liaoweiduo/sae-qwen3vl30ba3b-thinking-l10-gs0.05-step603

## Resumen

SAE (sparse autoencoder) TopK entrenado sobre el flujo residual de la capa 10 (índice cero) de Qwen/Qwen3-VL-30B-A3B-Thinking, el modelo multimodal MoE de Qwen con modo de razonamiento. Lo publica el usuario liaoweiduo (liaoweiduo) como herramienta de interpretabilidad mecanicista: descompone activaciones de dimensión 2048 en un diccionario disperso de 65.536 características mediante TopK con k = 256.

No es un modelo generativo sino un adaptador de análisis: se aplica sobre la salida del bloque decodificador `model.language_model.layers.10` del modelo base para extraer características interpretables (features) y estudiar qué representaciones internas activa el modelo durante el razonamiento y la respuesta final. Es relevante para investigación en interpretabilidad de LLM y VLMs, auditoría de comportamiento y análisis de mecanismos internos en modelos MoE multimodales.

El repositorio ocupa 1,1 GB y contiene cuatro tensores FP32 en un formato de claves personalizado (`TOPK_SAE`), no compatible con PEFT estándar. El entrenamiento partió de un checkpoint previo (`sae-qwen3vl30ba3b-l10-gs0.05-step600`) y completó 603 pasos de optimizador sobre 60.300 ejemplos imagen-texto y 34.351.915 tokens.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre el flujo residual de un transformer MoE (Qwen3-VL-30B-A3B-Thinking) |
| Parámetros totales | No disponible (el adaptador contiene 4 tensores FP32; el modelo base es de 30B totales) |
| Parámetros activos | No aplica al SAE; el modelo base es MoE con 3B activos |
| Longitud de contexto | No disponible para el SAE; definida por el modelo base Qwen3-VL-30B-A3B-Thinking |
| Tipos de cuantización | No disponible (tensores en FP32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (claves personalizadas `TOPK_SAE`, FP32) |

## Arquitectura y entrenamiento

El SAE reconstruye la salida del bloque decodificador 10 (base cero) de `Qwen/Qwen3-VL-30B-A3B-Thinking`. La entrada tiene ancho 2.048 y el diccionario 65.536 características, con activación TopK de k = 256. La inferencia se realiza con `linear(x - b_dec, W_enc, b_enc)`, ReLU, topk(256) y reconstrucción con `acts @ W_dec + b_dec`, tal como muestra el código de la model card.

El entrenamiento se inicializó desde `liaoweiduo/sae-qwen3vl30ba3b-l10-gs0.05-step600` y ejecutó 603 pasos de optimizador sobre 60.300 ejemplos imagen-texto y 34.351.915 tokens. Se aplicaron un coeficiente de dispersión de grupo de 0,05 y un coeficiente de dispersión exclusiva de 0,25. El conjunto de entrenamiento incluyó tokens de razonamiento y de respuesta final, excluyendo el token predicho final. El adaptador no implementa el formato PEFT estándar y requiere cargar los tensores manualmente con `safetensors`.

## Capacidades

- Extracción de características interpretables del flujo residual de la capa 10 del modelo base.
- Reconstrucción de activaciones de dimensión 2.048 mediante un diccionario disperso de 65.536 features con k = 256.
- Análisis de representaciones internas durante tokens de razonamiento y tokens de respuesta final.
- Soporte para procesar lotes pequeños de tokens (por ejemplo, `[256, 2048]`).
- No realiza generación de texto, visión, tool calling ni razonamiento por sí mismo: es un instrumento de análisis sobre otro modelo.

## Casos de uso

- Auditoría de razonamiento: aplicar el SAE a las activaciones de la capa 10 durante cadenas de razonamiento para identificar features asociadas a pasos intermedios y detectar atajos o razonamiento espurio.
- Interpretabilidad mecanicista en investigación: estudiar cómo Qwen3-VL-30B-A3B-Thinking representa conceptos multimodales (imagen + texto) en el flujo residual, comparando activaciones entre modalidades.
- Detección de features de seguridad: monitorizar características activadas ante entradas adversarias o prompts de riesgo para construir clasificadores ligeros basados en el diccionario disperso.
- Análisis de diferencias entre modelos: comparar el diccionario de la capa 10 con SAEs entrenados en otras capas o modelos para estudiar la evolución de representaciones.
- Depuración de alucinaciones: inspeccionar qué features se activan antes de respuestas incorrectas y correlacionarlas con tokens de contexto, útil en pipelines de evaluación.
- Investigación académica reproducible: el repositorio incluye el código de carga y reconstrucción, lo que facilita replicar experimentos de interpretabilidad sobre un modelo MoE multimodal de 30B.
- Construcción de sondas (probes) para clasificación de estados internos: usar los índices y valores TopK como entrada a clasificadores lineales para tareas de monitorización en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el SAE: los cuatro tensores FP32 ocupan aproximadamente 1,1 GB; la reconstrucción sobre lotes de tokens requiere memoria adicional proporcional al tamaño del lote (por ejemplo, `[256, 2048]` en FP32 son ~2 MB por tensor intermedio).
- VRAM para el modelo base: Qwen3-VL-30B-A3B-Thinking (MoE de 30B totales, 3B activos) requiere GPUs de gama alta; en FP16/BF16 se estima en torno a 60 GB, por lo que se recomienda A100 80GB, H100 80GB o configuraciones multi-GPU.
- GPU de consumo: el SAE por sí solo cabe en cualquier GPU consumer (RTX 3060 o superior); el modelo base no cabe en GPUs consumer de 24 GB sin cuantización agresiva.
- Opciones de despliegue: el SAE se carga con `safetensors` y `huggingface_hub`; el modelo base puede servirse con vLLM, TGI o llama.cpp (para variantes cuantizadas), aunque el SAE debe aplicarse sobre activaciones capturadas, no sobre la API de servido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liaoweiduo/sae-qwen3vl30ba3b-thinking-l10-gs0.05-step603 | SAE TopK sobre capa 10 | 4 tensores FP32 (~1,1 GB) | No aplica | No disponible | Hugging Face |
| liaoweiduo/sae-qwen3vl30ba3b-l10-gs0.05-step600 | SAE TopK sobre capa 10 (checkpoint previo) | No disponible | No aplica | No disponible | Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Thinking | Modelo base MoE multimodal | 30B totales / 3B activos | No disponible | No disponible | Hugging Face |

No se dispone de información sobre otros SAEs comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es compatible con PEFT estándar; requiere carga manual de tensores y aplicar la función de reconstrucción sobre la salida exacta de `model.language_model.layers.10`.
- Solo cubre la capa 10 del modelo base; no proporciona interpretabilidad de otras capas ni del modelo completo.
- La licencia no está especificada en la información disponible, por lo que el uso comercial queda sujeto a verificación con el autor y con la licencia del modelo base.
- Los idiomas soportados no están documentados.
- El SAE se entrenó excluyendo el token predicho final, por lo que su comportamiento sobre ese token puede ser menos fiable.
- Riesgo de que las features no sean monossemánticas o estables fuera de la distribución de entrenamiento (60.300 ejemplos imagen-texto).
- No se han publicado benchmarks ni métricas de reconstrucción (L0, varianza explicada) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/liaoweiduo/sae-qwen3vl30ba3b-thinking-l10-gs0.05-step603
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Thinking
- Checkpoint previo: https://huggingface.co/liaoweiduo/sae-qwen3vl30ba3b-l10-gs0.05-step600

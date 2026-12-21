# liaoweiduo/sae-kimivla3b-thinking-l12-gs0.0-step600

## Resumen

SAE (sparse autoencoder) TopK entrenado sobre el flujo residual de la capa 12 (indexación zero-based) de `moonshotai/Kimi-VL-A3B-Thinking`, un modelo vision-language de la familia Kimi-VL. El artefacto no es un modelo generativo: es una sonda de interpretabilidad que descompone las activaciones internas del modelo base en 65.536 características dispersas mediante TopK con k = 256, sobre una entrada de anchura 2.048.

Lo publica el usuario `liaoweiduo` como continuación de un SAE previo entrenado sobre la variante instruct (`sae-kimivla3b-instruct-l12-gs0.0-step1200`). Este run completó 600 pasos de optimizador con 60.000 ejemplos imagen-texto y 58.677.815 tokens de entrenamiento, incluyendo tokens de razonamiento y de respuesta final. Es relevante para investigadores que quieran analizar qué representaciones internas usa Kimi-VL-A3B-Thinking durante el razonamiento multimodal, aunque el artefacto tiene 0 descargas y 0 likes y no cuenta con licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de la capa 12 del modelo base |
| Parametros totales | no disponible (repo de 1,1 GB; cuatro tensores FP32: encoder, decoder, sesgos) |
| Parametros activos | no aplica (no es MoE; el modelo base Kimi-VL-A3B sí lo es) |
| Longitud de contexto | no aplica al SAE (heredada del modelo base, no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, layout de claves TOPK_SAE personalizado) |

## Arquitectura y entrenamiento

El SAE opera sobre la salida del bloque decodificador 12 del `language_model` del modelo base (`language_model.model.layers.12`, primer elemento si la salida es una tupla), capturada antes del bloque siguiente. La anchura de entrada es 2.048 y el diccionario tiene 65.536 características con TopK k = 256. La reconstrucción se calcula como `(x - b_dec) @ W_enc + b_enc`, se aplica ReLU y TopK sobre la dimensión de características, y se decodifica con `acts @ W_dec + b_dec`. Los cuatro tensores (`sae_encoder.weight`, `sae_encoder.bias`, `sae_W_dec`, `sae_b_dec`) están en FP32 y el adaptador no es compatible con PEFT estándar.

El entrenamiento se inicializó desde `liaoweiduo/sae-kimivla3b-instruct-l12-gs0.0-step1200` y ejecutó 600 pasos de optimizador sobre 60.000 ejemplos imagen-texto (58.677.815 tokens). Los penalizadores de dispersión de grupo y exclusiva están desactivados (gs0.0). Las capturas se generaron con vLLM y solo se aceptaron respuestas completas con razonamiento y respuesta final; se excluyó el token predicho final. Se incluyeron tanto tokens de razonamiento como de respuesta.

## Capacidades

- Reconstrucción y descomposición dispersa de activaciones de la capa 12 de Kimi-VL-A3B-Thinking en 65.536 características interpretables.
- Extracción de características activas (`indices`, `values`) por token para análisis de interpretabilidad.
- Análisis de representaciones durante tokens de razonamiento y de respuesta final del modelo base.
- No es un modelo generativo: no produce texto, código, matemáticas ni visión por sí mismo.
- No soporta tool calling, agentes ni multi-step reasoning de forma nativa.
- Capacidades multilingües: no disponibles (dependen del modelo base, no caracterizadas en la información proporcionada).

## Casos de uso

- Análisis de interpretabilidad mecanística: ejecutar el modelo base con vLLM, capturar la salida de `language_model.model.layers.12` y pasar el tensor por `reconstruct()` para identificar qué características se activan en cada token durante el razonamiento.
- Estudio de circuitos de razonamiento multimodal: comparar las características activas en tokens de razonamiento frente a tokens de respuesta final, aprovechando que el entrenamiento incluyó ambos tipos.
- Detección de características asociadas a conceptos visuales: alimentar pares imagen-texto y correlacionar los índices TopK activos con regiones o entidades de la imagen.
- Auditoría de sesgos: localizar características que se activen de forma diferencial ante contenido sensible en las activaciones de la capa 12.
- Investigación de seguridad y alineamiento: monitorizar características activas como señal interna para detectar comportamientos anómalos en el modelo base.
- Comparación entre variantes: contrastar este SAE (entrenado sobre Kimi-VL-A3B-Thinking) con el SAE de la variante instruct para estudiar cómo el fine-tuning de razonamiento reorganiza las representaciones de la capa 12.
- Base para entrenar SAEs posteriores: servir como inicialización o referencia para runs más largos sobre la misma capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta métricas de reconstrucción (por ejemplo, pérdida L1/L2, varianza explicada ni fracción de características muertas).

## Requisitos de hardware

- El SAE en sí ocupa 1,1 GB en FP32 y puede cargarse en CPU o en cualquier GPU consumer (por ejemplo, RTX 3060 de 12 GB o superior).
- La inferencia del SAE es trivial en memoria: el tensor de entrada de ejemplo es `[256, 2048]` en FP32 (unos 2 MB) y la matriz de decoder tiene 65.536 x 2.048 entradas.
- Para capturar activaciones hay que ejecutar el modelo base Kimi-VL-A3B-Thinking, que requiere hardware de GPU de datacenter o GPUs consumer de gama alta con suficiente VRAM; el requisito exacto del modelo base no está disponible en la información proporcionada.
- El autor usó vLLM para las capturas de entrenamiento.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa | Caracteristicas | k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este SAE (`sae-kimivla3b-thinking-l12-gs0.0-step600`) | TopK SAE | 12 | 65.536 | 256 | no disponible | Hugging Face, 0 descargas |
| `liaoweiduo/sae-kimivla3b-instruct-l12-gs0.0-step1200` | TopK SAE | 12 | no disponible | no disponible | no disponible | Hugging Face (modelo de inicialización) |
| Otros SAE de interpretabilidad (por ejemplo, de familias Gemma o Llama) | TopK SAE | variable | variable | variable | variable | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para tareas de predicción, generación ni despliegue en producción como sustituto del modelo base.
- El adaptador usa un layout de claves TOPK_SAE personalizado y no es compatible con PEFT estándar; hay que cargar los tensores manualmente con `safetensors.torch.load_file`.
- La captura debe hacerse exactamente en `language_model.model.layers.12` (primer elemento si la salida es tupla), antes del bloque siguiente; cualquier desviación invalida la reconstrucción.
- Solo se entrenó con 600 pasos y 58,7 millones de tokens, lo que puede dejar características poco entrenadas o muertas; no se reportan métricas de calidad.
- Los penalizadores de dispersión de grupo y exclusiva están desactivados, lo que puede favorecer redundancia entre características.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución.
- Sesgos y riesgo de alucinación: no aplican directamente al SAE, pero las características reflejan los sesgos del modelo base Kimi-VL-A3B-Thinking.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/liaoweiduo/sae-kimivla3b-thinking-l12-gs0.0-step600
- Modelo base: https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking
- SAE de inicialización: https://huggingface.co/liaoweiduo/sae-kimivla3b-instruct-l12-gs0.0-step1200

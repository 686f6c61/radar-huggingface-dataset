# evolocal/inferyard-tiny-qwen3

## Resumen

evolocal/inferyard-tiny-qwen3 es un modelo especialista de 36,71 millones de parametros con arquitectura Qwen3 (`Qwen3ForCausalLM`), desarrollado por el usuario evolocal. No es un modelo de proposito general: se ha entrenado especificamente para pruebas end-to-end de inferencia multi-motor (llama.cpp, vLLM, mlx-lm, omlx y ninfer), de modo que los desarrolladores puedan validar sus pipelines de despliegue con un modelo minúsculo y rapido en lugar de recurrir a checkpoints de miles de millones de parametros.

El modelo emplea un vocabulario cerrado de 24.576 tokens BPE optimizado para chino, con 8 capas, `hidden_size=512` y una ventana de contexto de 8.192 tokens con `rope_theta=1000000.0`. Su entrenamiento se realizo en una Tesla T4 con dos fases: un preentrenamiento base de 48,4 millones de tokens y un ajuste supervisado (SFT) con 41.500 ejemplos sinteticos libres de contaminacion, orientado a protocolos concretos (JSON, SVGs, tool calling, clasificacion en chino).

Su relevancia ahora es practica: al pesar 72,29 MiB en BF16 y soportar multiples motores de inferencia, sirve como fixture reproducible y ligero para CI/CD de infraestructura de IA, con una tasa de aprobacion del 50% en 52 muestras dejadas fuera del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 36.709.888 (36,71 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`max_position_embeddings=8192`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizacion generica del ecosistema via llama.cpp/GGUF) |
| Idiomas soportados | chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio BF16 de 72,29 MiB) |

Datos adicionales de configuracion: `hidden_size=512`, `intermediate_size=1536`, `num_hidden_layers=8`, `num_attention_heads=8`, `num_key_value_heads=2` (GQA 4:1), `head_dim=64`, `rope_theta=1000000.0`, `tie_word_embeddings=true`, vocabulario de 24.576 tokens (8.501 caracteres CJK individuales, 4.088 bigramas CJK y 26 tokens especiales de Qwen3).

## Arquitectura y entrenamiento

El modelo replica la arquitectura Qwen3 en escala reducida: transformer causal con atención agrupada por cabezas (`num_key_value_heads=2` frente a 8 cabezas de atencion), embeddings de entrada y salida con pesos compartidos (tied) y RoPE con theta de 1.000.000 para extender el rango de posiciones hasta 8.192 tokens. El vocabulario esta cerrado y optimizado para chino, lo que densifica mucho la cobertura CJK con solo 24.576 entradas y encoge los embeddings a 12,6 M de parametros (de los 36,71 M totales).

El entrenamiento se realizo en una Tesla T4 en fp16 con inicializacion por proyeccion SVD (warm-start) de los embeddings desde Qwen/Qwen3-0.6B. La fase 1 de preentrenamiento acumulo 48.365.568 tokens con una perdida final de 4,589. La fase 2 de SFT especialista empleo 41.500 ejemplos sinteticos, 3 epocas, perdida final de 0,0531 y perdida de validacion de 0,5529; la model card describe estos datos como libres de contaminacion (zero-contamination) respecto al conjunto de prueba. El adjetivo del autor, "protocol specialist", indica que el SFT se centra en formatos de salida (JSON, SVG, tool calling, clasificacion en chino) mas que en conocimiento del mundo.

## Capacidades

- Generacion de texto en chino e ingles con 8.192 tokens de contexto.
- Formateo de salida estructurada: JSON, esquemas JSON y generacion de SVG (5/5 aciertos en la categoria `svg` del conjunto de evaluacion).
- Tool calling / function calling: categorias `tool_call` con 50% de acierto y 100% de tasa de parada por EOS.
- Clasificacion de texto en chino: 5/5 aciertos en `zh_classify`.
- Razonamiento aritmetico basico en chino (`zh_math`, 60% de acierto) y respuesta a preguntas en chino (`zh_qa`, 60%).
- Parada inmediata cuando debe emitir EOS (`fast_stop`, 80% de acierto, 100% EOS).
- Pares de razonamiento con etiquetas think (`thinking_pair`, 33,3% de acierto).
- Capacidad multilingue limitada a chino e ingles.
- No dispone de vision, audio ni capacidades multimodales.

## Casos de uso

- Pruebas E2E de motores de inferencia en CI: usar el checkpoint como fixture en pipelines que validan llama.cpp, vLLM, mlx-lm, omlx y ninfer sin coste de GPU. Un modelo de 72 MiB en BF16 cabe en RAM de cualquier runner y reduce el tiempo de arranque de los motores a segundos, permitiendo detectar regresiones de tokenizacion, sampling o EOS.
- Validacion de cuantizaciones y kernels: al ser tan pequeño, se puede cuantizar a Q4/Q8 en llama.cpp y comparar la degradacion de las tasas de acierto (50,0% de referencia en greedy) antes de llevar el pipeline a un modelo grande.
- Sanidad de infraestructura de serving: verificar la API convierte correctamente prompts y respuestas, especialmente en rutas de tool calling (`tool_call` con 50% de acierto y EOS garantizado en el 100% de las muestras) y en parseo de JSON estructurado.
- Pruebas de regresion de tokens especiales: el vocabulario cerrado con 26 tokens especiales de Qwen3 permite comprobar que un motor respeta los IDs especiales y que la tokenizacion BPE se reproduce bit a bit en todos los motores.
- Generacion de SVGs sinteticos en pruebas: la categoria `svg` obtiene 5/5, util como smoke test de generacion de formato estructurado en entornos sin capacidad de computo pesado.
- Clasificacion ligera en chino en entornos embebidos: con 36,71 M de parametros, un servidor o dispositivo muy limitado puede clasificar textos cortos en chino (5/5 en `zh_classify`) aunque no es un clasificador listo para produccion.
- Educacion y portabilidad de pesos: para investigar el flujo completo de entrenamiento de un Qwen3 a escala reducida y probar scripts de conversion safetensors -> GGUF -> MLX.

## Benchmarks y rendimiento

Evaluacion greedy sobre 52 muestras disjuntas (categorias del conjunto de prueba, sin datos de MMLU, HumanEval ni GSM8K publicados).

| Metrica | Valor |
|---|---:|
| Tasa de aprobacion global | 26/52 (50,0%) |
| Tasa de parada EOS | 47/52 (90,4%) |

| Categoria | Aprobadas | Tasa de aprobacion | Tasa EOS |
|---|---:|---:|---:|
| `fast_stop` | 4/5 | 80,0% | 100,0% |
| `json_extract` | 0/5 | 0,0% | 100,0% |
| `json_schema` | 0/5 | 0,0% | 40,0% |
| `svg` | 5/5 | 100,0% | 100,0% |
| `thinking_pair` | 2/6 | 33,3% | 66,7% |
| `tool_call` | 3/6 | 50,0% | 100,0% |
| `zh_classify` | 5/5 | 100,0% | 100,0% |
| `zh_format` | 1/5 | 20,0% | 100,0% |
| `zh_math` | 3/5 | 60,0% | 100,0% |
| `zh_qa` | 3/5 | 60,0% | 100,0% |

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB. Los pesos BF16 son 72,29 MiB; con KV cache para 8.192 tokens y 2 cabezas KV, `head_dim=64`, 8 capas, el KV cache en fp16 ronda los 8,4 MiB, despreciables frente a los pesos.
- GPUs recomendadas: cualquier GPU consumer (RTX 1650, RTX 3060, RTX 4090) es sobrada; el propio autor lo entrenó en una Tesla T4. Tambien funciona en CPU y Apple Silicon (mlx-lm, omlx).
- Cabe en cualquier GPU consumer y en Raspberry Pi/modulos embebidos de gama media por memoria.
- Opciones de despliegue: llama.cpp (GGUF), vLLM, mlx-lm, omlx y ninfer, que son precisamente los motores que el autor declara haber probado end-to-end.
- Latencia y throughput: no disponibles; no se publican numeros de `tokens/s`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| evolocal/inferyard-tiny-qwen3 | 36,71 M | 8.192 | Apache 2.0 | Hugging Face | Modelo de pruebas E2E, multilingue zh/en |
| Qwen/Qwen3-0.6B | 600 M | 32.768 | Apache 2.0 | Hugging Face | Base de la proyeccion SVD del tiny; modelo de proposito general |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa pequena de proposito general, no especializada en tests |
| SmolLM2-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face | Alternativa muy pequena de pruebas y prototipado |

Los modelos comparables de proposito general tienen entre 3,7x y 16x mas parametros; este checkpoint esta pensado para validacion de infraestructura, no para calidad linguistica comparable. No hay benchmarks publicados de este modelo frente a los anteriores en el material disponible.

## Limitaciones y advertencias

- Es un modelo de juguete para tests (36,71 M de parametros): no sirve para generacion de texto de calidad en produccion ni para razonamiento complejo.
- Solo chino e ingles; el vocabulario cerrado esta optimizado para CJK y puede degradar en otros alfabetos.
- Los JSON con esquema (`json_schema`, 0/5) y la extraccion de JSON (`json_extract`, 0/5) fallan en el conjunto de evaluacion; no uses este modelo para pruebas de extraccion rigurosa.
- Riesgo alto de alucinacion por la escala del modelo y por el dataset sintetico de SFT de solo 41.500 ejemplos.
- La tasa de parada EOS en `json_schema` es del 40%, lo que implica generaciones que pueden desbordar como mucho 8.192 tokens o quedarse sin cerrar el objeto.
- Conviene tratar el reparto 50% de aprobacion como referencia de smoke test, no como metrica de calidad general.
- Licencia Apache 2.0 permitida para uso comercial, pero el modelo no aporta garantia alguna sobre el contenido generado.
- El repo tiene 0 descargas y 0 likes a fecha de publicacion y la fecha de creacion (2026-12-24) coincide con la actualizacion; es un modelo nuevo sin adopcion verificable.

## Enlaces

- Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-qwen3
- Modelo base usado para la inicializacion de embeddings: https://huggingface.co/Qwen/Qwen3-0.6B

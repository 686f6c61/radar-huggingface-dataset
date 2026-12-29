# AlgoDriveAI/Inferno-Exp-2.0-Math-Base

## Resumen

Inferno-Exp-2.0-Math-Base es un modelo de lenguaje base de 2,12 mil millones de parámetros desarrollado por AlgoDriveAI, orientado específicamente a matemáticas y publicado bajo licencia Apache 2.0. Se trata de un transformer denso decoder-only con atención MLA (Multi-head Latent Attention), una variante inspirada en DeepSeek-V2, entrenado desde cero sobre un corpus con foco matemático. Es la primera incursión de la línea Inferno en problemas de nivel competición (estilo MATH) tras las versiones 1.x centradas en aritmética de primaria (estilo GSM8K).

El modelo se distribuye como checkpoint base preentrenado, sin ajuste por instrucciones (SFT) ni RL: continúa texto y no sigue órdenes ni mantiene conversaciones. Su contexto es de 4.096 tokens, emplea el tokenizador de Mistral-7B-v0.1 (ampliado con `<|endoftext|>` y rellenado hasta 32.064 tokens) y se publica en BF16 safetensors (~4,25 GB). Es relevante ahora como referencia abierta y experimental para investigar arquitecturas MLA en modelos pequeños especializados en razonamiento matemático, aunque el propio autor lo describe como un primer intento sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con atención MLA y FFN SwiGLU |
| Parámetros totales | 2.123.150.336 (2,12B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~4,25 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 36 capas con `d_model` de 2.048, 16 cabezas de atención de dimensión 128 (64 dimensiones sin RoPE y 64 con RoPE, base 10.000) y FFN SwiGLU con expansión ×3,5 (dimensión interna 7.168, proyección gate/up fusionada). La atención MLA emplea un rango latente KV (`kv_lora_rank`) de 512 y se aparta del diseño canónico de DeepSeek-V2 en varios puntos: una única proyección `q_proj` dividida en tiempo de ejecución en parte no-RoPE y parte RoPE (sin compresión low-rank de query), proyección RoPE de clave por cabeza (`d_model → 16 × 64`) en lugar de una clave RoPE compartida, proyecciones `k_up` y `v_up` separadas desde el latente de 512 dimensiones en vez de un `kv_b_proj` fusionado, y QK-norm aplicada tras RoPE y concatenación sobre la cabeza completa de 128 dimensiones. La normalización es RMSNorm pre-norm en cada bloque más RMSNorm final, sin biases, y el head de salida está atado a los embeddings de entrada.

El desglose de parámetros es: embeddings (atados al head) 65.667.072 (3,1 %), atención en 36 capas 471.886.848 (22,2 %) y SwiGLU FFN en 36 capas 1.585.446.912 (74,7 %). El entrenamiento se realizó desde cero sobre un corpus con foco matemático; la model card no detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO (no disponible). El tokenizador es el SentencePiece BPE de Mistral-7B-v0.1 (32.000 tokens) con `<|endoftext|>` añadido como token especial de fin de documento y vocabulario rellenado con tokens `<|dummy_N|>` hasta 32.064.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (continuación de texto, no instrucciones).
- Razonamiento matemático de nivel competición (estilo MATH) y, según pruebas informales del autor, algunos problemas estilo AIME de forma no fiable.
- Resolución de problemas aritméticos y matemáticos de primaria (herencia de la línea Inferno 1.x).
- Token especial `<|endoftext|>` como señal de parada emitida por el modelo.
- No soporta tool calling ni function calling de forma nativa (es un base model sin SFT).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- Capacidades multilingües limitadas al inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en arquitecturas MLA: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de la atención Multi-head Latent Attention con rango KV de 512 en un transformer de 2,12B, comparando frente a variantes GQA de la línea Inferno 1.x.
- Generación de datos matemáticos sintéticos: al ser un modelo base entrenado en corpus matemático, puede continuar enunciados y soluciones de problemas para ampliar datasets de entrenamiento, filtrando después por corrección.
- Fine-tuning supervisado para tutores matemáticos: como checkpoint base sin SFT, es un punto de partida para aplicar SFT o DPO y construir un asistente educativo de matemáticas en inglés con contexto de 4.096 tokens.
- Evaluación de razonamiento en problemas de competición: útil en pipelines de evaluación de modelos pequeños sobre subconjuntos de MATH, midiendo la brecha entre modelos de 2B y modelos mayores.
- Experimentos de decodificación y muestreo: con 4,25 GB en BF16 y una caché KV de 288 KiB por token, permite probar estrategias como maj@k en GPUs de 24 GB (L4, A10, RTX 4090, A100) con contextos completos.
- Educación e I+D en entornos con recursos limitados: cabe en GPUs de 16 GB (T4, V100) para generaciones individuales, lo que facilita su uso en laboratorios académicos sin infraestructura de gran escala.
- Estudio de tokenización y vocabulario: el tokenizador Mistral ampliado a 32.064 tokens con tokens dummy permite analizar efectos del padding de vocabulario en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks están aún por llegar y que las pruebas sobre problemas estilo AIME fueron informales y no fiables.

## Requisitos de hardware

- Pesos en BF16/FP16: ~4,25 GB; en FP32: ~8,5 GB.
- Caché KV en BF16: 288 KiB por token; 1,1 GiB para una secuencia completa de 4.096 tokens; ~9 GiB para maj@8 a contexto completo.
- GPU de 16 GB (T4, V100): ejecuta generaciones individuales con comodidad.
- GPU de 24 GB o más (L4, A10, RTX 4090, A100): cómoda para muestreo maj@k.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más; en 24 GB (RTX 4090) con margen para muestreo múltiple.
- CPU: funciona pero es lento.
- Opciones de despliegue: código PyTorch personalizado del repositorio; no es cargable con `AutoModel` de `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Atención | Licencia | Notas |
|---|---|---|---|---|---|
| Inferno-Exp-2.0-Math-Base | 2,12B | 4.096 | MLA | Apache 2.0 | Base model matemático, sin benchmarks publicados |
| Inferno-Exp 1.x | Modelos pequeños (tamaño no especificado) | No disponible | GQA | No disponible | Foco en matemáticas de primaria (GSM8K); variantes base, RL y GSM8K |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 | Transformer estándar | Apache 2.0 | Modelo matemático con benchmarks publicados |
| DeepSeekMath-7B | 7B | 4.096 | Transformer estándar | Licencia específica de DeepSeek | Referencia en matemáticas de competición, mayor tamaño |

La comparación con Qwen2.5-Math y DeepSeekMath se ofrece como referencia de categoría; no se dispone de datos de rendimiento de Inferno-Exp-2.0 para confrontarlos directamente.

## Limitaciones y advertencias

- Es un checkpoint base sin SFT ni RL: no sigue instrucciones, no mantiene conversaciones y no debe usarse como asistente sin ajuste previo.
- Sin benchmarks publicados: el rendimiento real en MATH, GSM8K, AIME u otras pruebas no está verificado; las afirmaciones sobre problemas estilo AIME son informales y no fiables.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o cadenas de razonamiento extensas.
- Riesgo de alucinación inherente a un modelo base de 2,12B entrenado en un dominio estrecho; puede generar pasos matemáticos plausibles pero incorrectos.
- Código personalizado: requiere el código del repositorio y no es compatible con `AutoModel`; la integración en stacks estándar exige trabajo adicional.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo experimental sin evaluación de seguridad, el autor no garantiza idoneidad para producción.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse en un corpus matemático en inglés, es previsible un sesgo hacia ese dominio y idioma.
- La model card está truncada en la sección de hardware; pueden faltar detalles sobre el código de inferencia y la caché.

## Enlaces

- Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-2.0-Math-Base
- Perfil del autor: https://huggingface.co/AlgoDriveAI

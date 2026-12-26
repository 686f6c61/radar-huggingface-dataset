# AnChill/Tintser-SColour-1.0

## Resumen
Tintser SColour 1.0 es un modelo de lenguaje base en vietnamita desarrollado por AnChill, publicado en Hugging Face el 23 de diciembre de 2026. Se trata de un transformer denso con arquitectura MoE-lite de 7 expertos (enrutamiento top-1) y 62.221.056 parametros totales (54.541.056 unicos, ya que `head.weight` esta atado a `tok_emb.weight`), con `d_model` de 384, 16 capas y ventana de contexto de 4096 tokens.

El modelo se distribuye como pesos abiertos bajo licencia Apache-2.0, tanto en PyTorch (float32) como en 9 archivos GGUF que cubren cuantizaciones reales desde 2 bits hasta 16 bits, generados con kernels K-quant de ggml. Su proposito es servir como modelo base para generacion de texto en vietnamita y como punto de partida para experimentacion con arquitecturas MoE de baja escala.

Es relevante por su perfil extremadamente compacto (el archivo Q4_K ocupa solo 35,81 MB) y por la transparencia de su model card, que documenta metricas de reconstruccion de pesos y coincidencia de logits por cuantizacion. El autor advierte explicitamente que es un modelo base sin SFT de chat, con calidad de escritura debil.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `scolours_moe7` — MoE-lite de 7 expertos, `top_k = 1`, transformer causal con LayerNorm |
| Parametros totales | 62.221.056 (54.541.056 unicos) |
| Parametros activos | No disponible (enrutamiento top-1 sobre 7 expertos; el activo exacto no se publica) |
| Longitud de contexto | 4096 tokens (learned positional embedding) |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, F16 |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch float32 (`.pt`), GGUF, tokenizer BPE (`tokenizer20000.json`) |

## Arquitectura y entrenamiento
Cada bloque de la arquitectura `scolours_moe7` consta de una LayerNorm seguida de self-attention causal (`qkv` 384→1152, `proj` 384→384) con conexion residual; a continuacion, otra LayerNorm y un router `384→7` que selecciona un unico experto (top-1, escalado por la probabilidad de enrutamiento), seguido de un experto de dos capas GELU (`w1` 384→416, `w2` 416→384) y residual. El modelo apila 16 bloque y termina con LayerNorm y una cabeza atada a las embeddings (`head` = `tok_emb`). La attention usa 6 cabezas con `head_dim = 64`. El vocabulario es de 20.000 tokens mediante BPE byte-level al estilo GPT-2 (19.743 merges), sin normalizer y con `add_prefix_space = false`; el unico token especial es `<eos>` (id 0), sin bos/pad/unk propios.

Los detalles del entrenamiento —corpus, numero de tokens, composicion del dataset y si hubo RLHF o DPO— no estan disponibles en la informacion publicada. El autor lo describe explicitamente como base model sin SFT chat.

## Capacidades
- Generacion de texto en vietnamita por continuacion de secuencia (modelo base, sin formato conversacional).
- Razonamiento y generacion de codigo: no disponible / no verificado en la informacion publicada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al vietnamita segun los metadatos del modelo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso
- Experimentacion academica con MoE-lite: el modelo permite reproducir un entrenamiento y inferencia MoE de 7 expertos con top-1 en una unica GPU, con 62 M de parametros y archivos de 35 MB en Q4_K, util como banco de pruebas para estudiar enrutamiento y balanceo de expertos.
- Generacion de texto auxiliar en vietnamita de baja latencia: con artefactos de 21-43 MB cabe en CPU y permite completar frases o campos cortos en aplicaciones embebidas.
- Pruebas de cuantizacion: los 9 GGUF con metricas publicadas (rel L2 y coincidencia de logits top-1 por nivel) sirven para evaluar pipelines de cuantizacion K-quant sobre un modelo pequeño.
- Prototipado de tokenizers BPE vietnamitas: el repo incluye `tokenizer20000.json` (20K, BPE byte-level) reutilizable para entrenar o validar tokenizadores en este idioma.
- Fine-tuning experimental de bajo coste: los 62 M de parametros permiten ajustar el modelo con SFT en una sola GPU consumer y estudiar el efecto de la atencion de cabeza atada en tareas especificas.
- Investigacion sobre evaluacion automatica de texto: el autor publica un rubric y un benchmark de 100 prompt con puntuacion 0-100, util como referencia reproducible para metricas de calidad en vietnamita.

## Benchmarks y rendimiento
El autor publica un benchmark propio de 100 prompt (5 grupos de 20, generacion greedy de hasta 80 tokens, repetition penalty 1,2, tokenizer 20K) con una rubrica automatica sobre 100 puntos por prompt. Los datos disponibles por grupo son parciales:

| Grupo (20 prompt) | SColour 1.0 | SColour 1.1 (ref.) | SColour 1.2 | SColour 1.3 |
|---|---:|---:|---:|---:|
| Descripcion | 11,00 | 10,76 | 23,20 | 23,91 |
| Presentacion | 11,00 | 11,55 | 28,40 | 21,4 |

El resto de grupos y los resultados por cuantizacion no estan incluidos en la informacion proporcionada. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware
- VRAM estimada en inferencia: inferior a 1 GB para cualquier cuantizacion (Q2_K 21,25 MB, Q4_K 35,81 MB, Q8_0 66,83 MB, F16 125,16 MB); el `.pt` float32 ocupa 218,29 MB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPUs; no necesita A100 ni H100.
- Cabe comodamente en GPU consumer, en portatiles y en dispositivos con poca memoria.
- Opciones de despliegue: inferencia via PyTorch (`model.py` + `load_scolours_weights`) o GGUF mediante el loader `load_gguf.py` incluido en el repo; la arquitectura `scolours_moe7` es custom, por lo que la compatibilidad con llama.cpp, vLLM, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles explicitamente; el autor indica que el calculo de logits de verificacion se hizo en CPU con float32.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tintser SColour 1.0 | 62 M (MoE 7 exp., top-1) | 4096 | Vietnamita | Apache-2.0 | HF + 9 GGUF 2-16 bits |
| Tintser SColour 1.1 / 1.2 / 1.3 | No disponible | No disponible | Vietnamita (por contexto) | No disponible en la informacion | Referencias en el benchmark del autor |
| Otros modelos vietnamitas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor referencia sus propias versiones 1.1, 1.2 y 1.3 como lineas comparativas del mismo benchmark, pero no aporta fichas de terceros comparables.

## Limitaciones y advertencias
- Es un modelo base sin SFT de chat: no debe usarse como asistente conversacional sin fine-tuning.
- Calidad de generacion baja: el autor declara explicitamente que la calidad de escritura es debil; en el benchmark propio, SColour 1.0 puntua 11,00 sobre 100 en los grupos de descripcion y presentacion, frente a 21-28 en versiones posteriores.
- Sesgos: no se documentan; un modelo entrenado en vietnamita con corpus no especificado puede presentar sesgos linguisticos y culturales no evaluados.
- Riesgo de alucinacion: alto en un base model de 62 M sin alineamiento; no se recomienda para tareas de precision factual en produccion.
- Limitacion de contexto e idioma: contexto de 4096 tokens, unicamente vietnamita; no hay soporte documentado para castellano ni otros idiomas.
- Licencia Apache-2.0: permite uso comercial con atribucion, sin restricciones de acceso; el artefacto no incluye politicas adicionales de uso responsable.
- Restriccion tecnica: arquitectura GGUF custom (`scolours_moe7`), de modo que herramientas estandar como llama.cpp podrian no cargar los archivos sin soporte especifico; el repo solo garantiza su propio loader.
- Tokenizacion peculiar: unico token especial `<eos>` (sin bos/pad/unk), BPE sin normalizer y `add_prefix_space = false`, lo que puede requerir ajustes en pipelines compatibles con GPT-2.

## Enlaces
- Hugging Face: https://huggingface.co/AnChill/Tintser-SColour-1.0
- Imagen de benchmark 1.0 vs 1.1: https://cdn-uploads.huggingface.co/production/uploads/6a657abbdb1f118750893996/uz2bzCiVYxr4dINkx6cM4.png (referenciada en la model card; la URL del grafico 1.0 a 1.3 aparece en el README con ruta de CDN no completa)
- Paper, blog, repositorio externo y demo: no disponible

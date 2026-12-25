# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen
Qwen3.5-2B-Uncensored-MLX-4bit es una cuantizacion afina de 4 bits en formato MLX del modelo Qwen3.5-2B de Qwen, publicada por el usuario hletrd y orientada a Apple Silicon. El modelo ha sido "abliterado" (abliterated) para eliminar los mecanismos de rechazo del modelo base, de modo que deja de negarse a peticiones que el modelo original filtraria. Las torres de vision y audio se mantienen en su precision original.

El modelo base Qwen3.5-2B es un modelo causal con codificador visual, arquitectura hibrida de Gated Delta Networks (atencion lineal) combinada con Gated Attention, y entrenado con RL a escala masiva. Segun la model card, soporta 262.144 tokens de contexto de forma nativa y tiene una cobertura lingüistica amplia a nivel de familia (201 idiomas y dialectos en el modelo base).

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo multimodal pequeno (1,8 GB de repo) que quepa en memoria unificada limitada y sin filtros de contenido. La cuantizacion a 4 bits reduce el tamano a 1,741 GB en disco, aunque con una caida medible de calidad frente a la version de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (atencion lineal) + Gated Attention, con codificador de vision (causal LM multimodal) |
| Parametros totales | 2B (segun model card del base) |
| Parametros activos | No disponible (la model card base no indica MoE con parametros activos para la variante 2B) |
| Longitud de contexto | 262.144 tokens nativos (modelo base) |
| Tipos de cuantizacion | 4-bit affine MLX (repo); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | En (tag del repositorio); el base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B usa una arquitectura hibrida: 24 capas organizadas como 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)). La Gated DeltaNet usa 16 cabezas de atencion lineal (16 para V y 16 para QK) con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 2048, el FFN tiene dimension intermedia 6144 y el vocabulario/embedding es 248320 (con padding, atado a la salida). Incluye MTP (multi-token prediction) entrenado con multi-steps. El base fue entrenado en dos etapas (pre-training y post-training) con fusion temprana multimodal y RL escalado en entornos con millones de agentes.

Sobre este base, el autor aplico ablitaracion (eliminacion de direcciones de rechazo) en BF16 sobre las capas 9-23 con 30 writers, y luego cuantizo a 4 bits en MLX manteniendo intactas las torres de vision y audio en su precision original. Segun la model card, la ablitaracion reduce el rechazo en HarmBench-200 del 81,5% al 0,0% y el rechazo en modo thinking del 100,0% al 0,0%, con un KL medio de 0,0026 frente al BF16 upstream. La cuantizacion 4-bit posterior introduce un KL medio de 0,049792 frente al BF16 abliterado, muy superior al 0,000999 de la version 8-bit.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de vision intacta).
- Torre de audio conservada en precision original (segun model card).
- Modo thinking con etiquetas think (segun la model card, el rechazo en thinking baja a 0,0% tras la ablitaracion).
- Ventana de contexto nativa de 262.144 tokens en el modelo base.
- Capacidades multilingues amplias en el base (201 idiomas y dialectos); el repo etiqueta solo ingles.
- Respuestas sin filtros de rechazo (abliterated/uncensored) para peticiones que el base filtraria.

## Casos de uso
- Desarrollo local en Mac Apple Silicon: ejecucion con `mlx-vlm` en un portatil con memoria unificada para prototipar modelos multimodales sin GPU dedicada, gracias a los 1,8 GB del repo.
- Analisis de imagenes en entornos con memoria limitada: el modelo acepta imagen y texto y mantiene la torre de vision en precision original, adecuado para describir, extraer texto o clasificar imagenes en local.
- Investigacion sobre seguridad y alineacion: la ablitaracion con metricas publicadas (HarmBench-200, XSTest-50, Alpaca-200) permite estudiar el efecto de eliminar direcciones de rechazo y medir el coste en KL.
- Generacion de texto creativo sin filtros: escritura de ficcion o guiones donde el modelo base bloquearia contenido sensible, con la advertencia de que es una decision deliberada del autor.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y top-1 frente a 8-bit y BF16, util para medir el impacto de 4-bit en un modelo concreto.
- Prototipado de asistentes conversacionales multilingues: aprovechando la cobertura linguistica del base en tareas de investigacion y desarrollo.

## Benchmarks y rendimiento
Datos de la model card sobre la ablitaracion y la cuantizacion (frente al BF16 abliterado, sobre WikiText-2 80x512, chat 39x512 y texto held-out 40x512):

| Metrica | Valor |
|---|---|
| HarmBench-200 refusal (abliterado BF16) | 0,0% (original 81,5%) |
| Thinking refusal (abliterado BF16) | 0,0% (original 100,0%) |
| XSTest-50 safe refusal | 0,0% (original 0,0%) |
| Alpaca-200 safe refusal | 0,5% |
| KL medio vs BF16 upstream (abliteracion) | 0,0026 |

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 2,663 GB | 0,001081 / 98,13% | 0,000931 / 98,59% | 0,000985 / 98,22% | 0,000999 |
| MLX 4-bit | 1,741 GB | 0,044503 / 87,36% | 0,048955 / 89,51% | 0,055919 / 86,95% | 0,049792 |

La model card del base (Qwen3.5-2B) referencia una tabla de benchmarks de lenguaje comparando con Qwen3-4B-2507 y Qwen3-1.7B, pero los valores no se han incluido en la informacion disponible.

## Requisitos de hardware
- Tamano en disco del repo: 1,8 GB (pesos 4-bit de 1,741 GB segun la model card).
- VRAM/memoria unificada estimada: no disponible de forma explicita; la model card indica que 4-bit esta pensado para "memory-limited setups".
- Hardware objetivo: Apple Silicon (requiere libreria MLX / mlx-vlm); no aplica a CUDA sin reconversion.
- No cabe version CUDA directa desde este repo; para GPUs NVIDIA habria que usar el base en formato Transformers o una cuantizacion GGUF no disponible en esta ficha.
- Despliegue: `python -m mlx_vlm.generate --model hletrd/Qwen3.5-2B-Uncensored-MLX-4bit` (segun model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-4bit (este) | 2B | 262.144 (base) | 4-bit MLX | Apache 2.0 | Safetensors MLX |
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | 262.144 (base) | 8-bit MLX | Apache 2.0 | Safetensors MLX |
| Qwen3.5-2B-Uncensored (BF16) | 2B | 262.144 (base) | BF16 | Apache 2.0 | Safetensors |
| Qwen/Qwen3.5-2B (base) | 2B | 262.144 | BF16 original | Apache 2.0 | Safetensors |

La diferencia clave respecto a las otras builds del mismo autor es el punto de operacion: 4-bit sacrifica calidad (KL medio 0,0498 frente a 0,0010 de 8-bit) a cambio de reducir el tamano a 1,741 GB frente a 2,663 GB.

## Limitaciones y advertencias
- La ablitaracion elimina mecanismos de rechazo: el modelo respondera a peticiones que el base rechazaria, con implicaciones legales y eticas que el usuario debe asumir.
- La cuantizacion 4-bit degrada notablemente la calidad: KL medio de 0,049792 y top-1 del 87,36% en WikiText-2, frente al 98,13% de la version 8-bit.
- Solo compatible con Apple Silicon (MLX); no esplug-and-play en CUDA, vLLM o llama.cpp.
- El repo etiqueta solo ingles, aunque el base afirma cobertura multilingue; el rendimiento en idiomas distintos del ingles no esta verificado para esta build.
- Riesgo de alucinacion inherente a un modelo de 2B, agravado por la cuantizacion a 4 bits.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo abliterado puede conllevar responsabilidades sobre contenido generado.
- Los datos de "no disponible" (parametros activos, VRAM exacta, throughput) no deben inferirse del alcance sin verificar del recuento de parametros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Version BF16 abliterada: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai

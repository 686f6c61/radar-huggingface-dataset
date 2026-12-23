# infosave/LFM3-1.7B-Base-cmf

## Resumen

LFM3-1.7B-Base-cmf es una redistribución cuantizada del checkpoint preentrenado LiquidAI/LFM3-1.7B-Base, publicada por el usuario infosave en formato CMF (Cortiq Model Format) para su uso con `cortiq`, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de machine learning. El modelo original emplea la arquitectura tri-híbrida de Liquid AI: 24 capas compuestas por 13 capas de convolución corta con compuerta, 6 capas de atención completa y 5 capas de atención con ventana deslizante, con una ventana de contexto de 262.144 tokens.

El propósito de esta ficha es servir como punto de partida para fine-tuning e investigación, no como modelo conversacional listo para producción; para chat, tool calling y agentes, Liquid recomienda la variante instruct LFM3-1.7B. La relevancia de esta distribución radica en que reduce el peso de los parámetros de 3,46 GB (bf16) a 1,76 GB en 8 bits o 0,93 GB en 4 bits, permitiendo ejecutar el modelo en GPUs con apenas 2 GB de memoria libre, en Apple Silicon vía Metal o incluso solo en CPU, con backend Vulkan/DX12 para NVIDIA, AMD e Intel.

La cuantización es selectiva: las normas, los taps de convolución corta y las compuertas de atención por cabeza permanecen en 16 bits, mientras que los pesos de las matrices se comprimen a 8 o 4 bits, lo que mantiene una perplejidad muy cercana al original (9,556 frente a 9,556 en wikitext-2 para q8_2f).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido de Liquid AI: 24 capas (13 de convolución corta con compuerta, 6 de atención completa, 5 de atención con ventana deslizante) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (KV cache por defecto limitada a 32.768, ampliable con `CMF_MAX_SEQ=262144`) |
| Tipos de cuantizacion | 8 bits (`q8_2f`) y 4 bits (`q4tp`); normas, taps de convolución y compuertas de atención en 16 bits |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | LFM Open License v1.0 (uso comercial restringido para entidades con ingresos anuales ≥ 10 millones de USD) |
| Formato de pesos | CMF (Cortiq Model Format); el original está en safetensors/Transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido desarrollado por Liquid AI que combina tres tipos de capas en un único bloque de 24 capas: 13 capas de convolución corta con compuerta (gated short-convolution), 6 capas de atención completa y 5 capas de atención con ventana deslizante. Esta mezcla reduce el coste computacional de la atención a larga distancia manteniendo capacidad de modelado de contexto largo. Las capas de convolución corta mantienen un estado fijo y las de ventana deslizante conservan solo las últimas 256 posiciones, de modo que el KV cache crece aproximadamente 25 KB por token.

No se dispone de datos detallados sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el checkpoint base. La model card indica que el modelo base vio datos de chat con y sin trazas de razonamiento durante el mid-training, usando la misma plantilla que LFM3-1.7B, lo que permite invocarlo con `cortiq run` y `cortiq serve` y solicitar respuestas directas con `--no-think`. La conversión a CMF se realizó con `cortiq convert` y la ruta de arquitectura fue verificada posición a posición frente a Transformers en LFM3-1.7B.

## Capacidades

- Generación de texto en modo base: completado y continuación de texto, sin ajuste específico para instrucciones.
- Razonamiento y matemáticas: capacidades heredadas del checkpoint base, sin benchmarks publicados en la información disponible.
- Generación de código: no se documentan métricas específicas para este checkpoint.
- Tool calling y function calling: no garantizado en el modelo base; la model card recomienda la variante instruct LFM3-1.7B para estos casos.
- Agentes y razonamiento multi-paso: no es el uso recomendado para el checkpoint base.
- Capacidades multilingües: 16 idiomas declarados (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Modo de razonamiento: el modelo fue expuesto a trazas de razonamiento durante el mid-training y admite la etiqueta think en la plantilla; `--no-think` fuerza respuesta directa.
- Ejecución en hardware heterogéneo: Vulkan/DX12 para NVIDIA, AMD e Intel; Metal para Apple Silicon; CPU pura con `CMF_GPU=0`.

## Casos de uso

- Fine-tuning específico de dominio: al ser un checkpoint base, es el punto de partida adecuado para ajustar el modelo a tareas concretas (clasificación, extracción de entidades, generación especializada) con datasets propios, aprovechando su contexto de 262.144 tokens para tareas que requieran documentos largos.
- Investigación en arquitecturas híbridas: permite estudiar el comportamiento de la combinación de convolución corta y atención con ventana deslizante en un modelo de 1,7B parámetros ejecutable en hardware modesto.
- Evaluación de cuantización en edge: los ficheros q8_2f y q4tp permiten medir el impacto de la cuantización selectiva (normas y taps en 16 bits) sobre perplejidad y precisión top-1 en tareas downstream.
- Despliegue en dispositivos con poca memoria: con 0,90 GB de pesos residentes en q4tp, el modelo cabe en GPUs con 2 GB libres, portátiles con Apple Silicon o incluso CPU, lo que habilita prototipos de generación de texto en entornos sin aceleradores dedicados.
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens (ampliable desde los 32.768 por defecto) permite resumir o analizar contratos, informes o código extenso sin salir del dispositivo.
- Base para destilación o adaptación a idiomas de baja representación: los 16 idiomas declarados, incluidos hindi, tailandés e indonesio, sirven como punto de partida para ajustes multilingües.
- Benchmarking de motores de inferencia: los scripts y comandos de reproducción (`cortiq ppl`, `cortiq bench`, `cortiq verify`) permiten comparar rendimiento de `cortiq` frente a otras implementaciones en el mismo checkpoint.

## Benchmarks y rendimiento

Perplejidad sobre los primeros 4096 tokens de wikitext-2 test (con BOS):

| Fichero | Pesos | Tamaño | Perplejidad wiki | Top-1 vs original | Recomendado para |
|---|---|---:|---:|---:|---|
| `lfm3-1.7b-base-q8_2f.cmf` | 8 bits | 1,76 GB | 9,556 | 98,6 % | Uso por defecto, casi sin pérdida |
| `lfm3-1.7b-base-q4tp.cmf` | 4 bits | 0,93 GB | 9,984 | 87,4 % | Menor huella de memoria |
| bf16 original (Transformers) | — | 3,46 GB | 9,556 | — | — |

Rendimiento medido con `cortiq bench --core --ignore-eos`, un stream, cortiq 0.8.49, NVIDIA A40 (48 GB, Vulkan):

| Fichero | Decode (tok/s) | Decode a 1k / 4k | Prompt 1k / 4k (tok/s) | Primer token, prompt 4k |
|---|---:|---:|---:|---:|
| `q8_2f` | 166 | 133 / 131 | 663 / 657 | 7,0 s |
| `q4tp` | 228 | 160 / 166 | 624 / 622 | 8,2 s |

Apple M4 (Metal), cortiq 0.8.50: `q4tp` decodifica a 84 tok/s (82 a profundidad de 1k) y procesa un prompt de 1k tokens a 565 tok/s; cada capa de un token se ejecuta en un único command buffer de Metal.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos residentes de 1,73 GB (`q8_2f`) y 0,90 GB (`q4tp`); ambos caben en cualquier tarjeta con 2 GB de memoria libre. El KV cache añade aproximadamente 25 KB por token, por lo que un contexto de 32.768 tokens supone unos 800 MB adicionales.
- GPU recomendadas: NVIDIA A40 (medido en la model card), H100/A100 para mayor throughput, RTX 4090 y GPUs consumer de gama media con ≥ 2 GB libres; también AMD e Intel mediante Vulkan/DX12.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB de VRAM libre; también en Apple Silicon vía Metal (medido en M4).
- CPU: soportado con `CMF_GPU=0`, sin cifras de rendimiento publicadas.
- Opciones de despliegue: `cortiq` (CLI y servidor, binarios precompilados para Linux, macOS y Windows desde la página de releases de GitHub); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (166 tok/s decode en A40 para q8_2f; 228 tok/s para q4tp; primer token en prompt de 4k en 7,0–8,2 s; 84 tok/s decode en Apple M4).
- Requisitos adicionales en Linux headless: instalar `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y definir `XDG_RUNTIME_DIR=/tmp`.
- Versión mínima del motor: cortiq 0.8.49 o superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-cmf (este) | 1,7B | 262.144 | LFM Open License v1.0 | HF (infosave), formato CMF | Cuantizado 8/4 bits, motor cortiq |
| LiquidAI/LFM3-1.7B-Base | 1,7B | 262.144 | LFM Open License v1.0 | HF (LiquidAI), safetensors | Checkpoint original bf16 (3,46 GB) |
| LFM3-1.7B-cmf (instruct) | 1,7B | 262.144 | LFM Open License v1.0 | HF (infosave), formato CMF | Variante instruct recomendada para chat y agentes |
| LFM3-1.7B (instruct, original) | 1,7B | 262.144 | LFM Open License v1.0 | HF (LiquidAI) | Variante instruct sin cuantizar |

No se dispone de datos comparativos frente a modelos de otras familias (Llama, Qwen, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no un modelo de instrucciones: no está optimizado para seguir órdenes ni para tool calling; para chat y agentes se recomienda LFM3-1.7B instruct.
- Licencia restrictiva: LFM Open License v1.0 impide el uso comercial a entidades con ingresos anuales de 10 millones de USD o más; revisar el fichero LICENSE incluido.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; al ser un modelo base, la generación puede derivar en contenido inventado sin ajuste posterior.
- Contexto: aunque la arquitectura admite 262.144 tokens, el KV cache por defecto se limita a 32.768; ampliarlo incrementa el consumo de memoria (~25 KB por token).
- Idiomas: los 16 idiomas declarados no implican calidad uniforme; no se publican métricas por idioma.
- Dependencia de un motor poco extendido: el formato CMF solo se ejecuta con `cortiq`, un proyecto de un único autor; no hay soporte documentado en ecosistemas estándar como Transformers, vLLM o llama.cpp.
- Cuantización 4 bits: `q4tp` pierde aproximadamente un 12,6 % de coincidencia top-1 frente al original bf16, lo que puede degradar tareas sensibles a la precisión.
- Repositorio con pocas descargas (29) y un solo like en el momento de la consulta: ecosistema de usuario reducido, sin garantías de mantenimiento.
- Requisitos de sistema en Linux headless (bibliotecas Vulkan y `XDG_RUNTIME_DIR`) pueden fallar si no se configuran correctamente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/infosave/LFM3-1.7B-Base-cmf
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Variante instruct en CMF: https://huggingface.co/infosave/LFM3-1.7B-cmf
- Repositorio CMF / cortiq: https://github.com/infosave2007/cmf
- Scripts de conversión LFM3: https://github.com/infosave2007/cmf/tree/master/scripts/lfm3
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave

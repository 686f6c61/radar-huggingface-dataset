# litert-community/Qwen3.5-0.8B

## Resumen
Qwen3.5-0.8B en formato LiteRT-LM es la conversión del modelo base Qwen/Qwen3.5-0.8B de Alibaba (Qwen) realizada por la comunidad litert-community para su ejecución en dispositivo (on-device) con el runtime LiteRT-LM de Google, el sucesor de TensorFlow Lite. El paquete proporciona los pesos en formato `.litertlm` listos para usar en CPU, GPU móvil y Apple Silicon, con variantes de cuantización int8, int8 dinámico y mixta (mixed48).

La relevancia de esta conversión es técnica: se trata, según la propia model card, de la primera variante de Qwen3.5 en formato LiteRT y del primer híbrido GatedDeltaNet servido por LiteRT-LM, además de la primera implementación capaz de ejecutar el escaneo delta-rule en GPU móvil (verificado en Metal en macOS e iPhone 17 Pro). El objetivo es ofrecer un modelo de 0,8B parámetros con memoria casi constante respecto a la longitud de contexto, adecuado para despliegues en teléfono o portátil sin conexión.

El repositorio incluye también una variante VL (vision-language) de 1,30 GB para entrada de imágenes. El checkpoint original de Qwen3.5-0.8B es multimodal, pero este paquete es únicamente el decodificador de texto, con la torre de visión y las cabezas MTP eliminadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques GatedDeltaNet (atención lineal con gated delta rule) intercalados con bloques de atención completa con compuerta (18 capas de atención lineal + 6 capas de atención) |
| Parametros totales | 0,8B (según nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de KV cache de 4096 tokens para las 6 capas de atención; el estado recurrente de las capas lineales es de tamaño constante |
| Tipos de cuantizacion | int8, int8 dinámico (wi8 + activaciones fp32), mixed48 (mixta), int8 con prefill rápido para GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base upstream usa safetensors |
| Libreria / runtime | litert-lm (requiere LiteRT-LM ≥ 0.15; varias variantes exigen ≥ 0.20.0) |
| Tamano del repositorio | 17,7 GB (múltiples variantes del fichero `.litertlm`) |
| Descargas | 18.380 |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Relacion con base | Cuantizado (base_model_relation: quantized) |
| Fecha de creación | 2026-08-06 (última actualización 2026-12-27) |

## Arquitectura y entrenamiento
Qwen3.5 es la arquitectura híbrida de Alibaba: bloques GatedDeltaNet (atención lineal con gated delta rule) intercalados con un número reducido de bloques de atención completa con compuerta. En esta variante 0,8B hay 18 capas de atención lineal y 6 capas de atención completa. Las capas lineales mantienen un estado recurrente de tamaño constante por capa (convolución + estado recurrente) en lugar de una KV cache creciente, por lo que el consumo de memoria permanece prácticamente plano con la longitud del contexto; solo las 6 capas de atención completa conservan KV cache, con un presupuesto de 4096 tokens.

El proceso de conversión a LiteRT-LM es el principal valor añadido del repositorio. El 2026-08-13 se reconvirtieron los mismos pesos reescribiendo el kernel de chunk del gated-delta-rule en una forma con todos los rangos ≤ 4 y sin padding, que el delegado GPU ejecuta correctamente; esto permitió delegar todo el grafo a la GPU y obtener un decode en GPU de unas 2,8 veces la velocidad de CPU en macOS e iPhone 17 Pro (Metal). La ejecución en GPU requiere activaciones fp32, lo que declara el paquete, con el coste de memoria correspondiente.

No hay datos en la información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La única anotación funcional relevante en la model card es que Qwen3.5 usa tokens distintos para el fin de turno del chat (`<|im_end|>`) y el `eos_token_id` de `config.json`; desde el 2026-08-07 se declara `<|im_end|>` como stop token adicional.

## Capacidades
- Generación de texto en decodificador causal (text-generation), con soporte de modo thinking (la model card menciona `--thinking-budget 256` para LiteRT-LM).
- Razonamiento multi-turno con historial de conversación limpio tras la corrección de stop tokens.
- Capacidades de visión en la variante `Qwen3.5-0.8B-VL_int8.litertlm` (1,30 GB) para entrada de imágenes.
- Ejecución en dispositivo en CPU, GPU móvil (Android, con y sin composición GPU) y Apple Silicon (Metal).
- Soporte de prefill acelerado en GPU (`fast_prefill_gpu_composite`).
- No se documentan explícitamente en la información disponible: tool calling / function calling, capacidades de agente, multilingüismo ni audio.

## Casos de uso
- Asistente de texto sin conexión en teléfono Android: el paquete ofrece una variante de 0,89 GB con prefill acelerado para GPU móvil y un mecanismo de memoria casi constante, adecuado para chats locales sin red.
- Aplicación de escritorio en Mac (Apple Silicon): con el fichero `mixed48_h1024` (0,49 GB) y LiteRT-LM ≥ 0,20.0, se puede integrar un asistente de texto local en aplicaciones nativas usando el delegado Metal, con decode en torno a 126 tok/s en Mac Studio M4 Max.
- Análisis de imágenes en dispositivo: la variante VL int8 permite clasificar o describir capturas desde el propio teléfono sin enviar datos a la nube, útil en escenarios de privacidad (documentos, entornos médicos o industriales).
- Generación asistida de borradores y resúmenes offline: un modelo de 0,8B encaja como "draft model" o para resumir notas en aplicaciones de productividad sin conexión.
- Prototipado e investigación en runtime LiteRT-LM: es el primer Qwen3.5 en formato `.litertlm` y el primer híbrido GatedDeltaNet servido por este runtime, por lo que sirve como referencia para probar kernels de atención lineal en GPU móvil.
- Aplicaciones de voz/accesibilidad en tiempo real en móvil, gracias a los tiempos de primer token (TTFT) medidos en torno a 400 ms en Galaxy S26 con GPU (LiteRT-LM 0.16.0, variante VL temprana).
- Evaluación de memoria en contextos largos: al mantener memoria casi constante con la longitud del contexto, permite experimentar con entradas largas en dispositivos con VRAM limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se han publicado métricas de rendimiento en dispositivo (edge-compat, sobre una variante VL anterior, sha256 `e3360b65…`, LiteRT-LM 0.16.0):

| Dispositivo | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 | GPU (25703 ops delegadas) | 35,1 | 551 | 400 ms |
| iPhone 17 Pro | GPU (Metal) | 45,7 | 588 | 1,68 s |
| Mac Studio M4 Max | GPU (Metal) | 126,2 | 1891 | 154 ms |

Se informa también de que el decode en GPU corre a ~2,8× la velocidad de CPU en macOS e iPhone 17 Pro tras la reconversión del kernel gated-delta-rule, y que `litert_torch.convert` reproduce el original con una diferencia de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16).

## Requisitos de hardware
- VRAM / almacenamiento: los ficheros van de 0,49 GB (`mixed48_h1024`) a 1,30 GB (VL int8); la KV cache de las 6 capas de atención completa tiene un presupuesto de 4096 tokens y el estado recurrente de las 18 capas lineales es constante.
- GPU recomendadas: GPU móvil con soporte de delegates de LiteRT (Snapdragon Galaxy S26 comprobado), GPU de Apple Silicon (Mac Studio M4 Max comprobado), GPU de iPhone 17 Pro (Metal).
- Cabe en hardware de consumo: sí, en teléfonos Android de gama alta y en cualquier Mac con Apple Silicon; también en CPU de sobremesa.
- Despliegue: runtime LiteRT-LM (`litert-lm run`), versión ≥ 0.15 en general, con variantes que exigen ≥ 0.20.0; también existe el paquete Python `litert-lm-api` comprobado en LiteRT-LM 0.21.0. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en Mac Studio M4 Max se logran 154 ms de TTFT y 126,2 tok/s de decode.
- Coste de memoria: la ejecución en GPU requiere activaciones fp32 (declarado por el paquete), con el impacto de memoria asociado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Rendimiento (decode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B (LiteRT-LM, este repo) | 0,8B | 4096 tokens KV (atención lineal constante) | Híbrida GatedDeltaNet + atención completa | 35,1 tok/s en Galaxy S26 GPU; 126,2 tok/s en Mac Studio M4 Max | Apache 2.0 | Paquete `.litertlm` en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Igual | No disponible en la información | Apache 2.0 | Upstream en Hugging Face, safetensors |
| Otros modelos 0,8B on-device (p. ej. TinyLlama, Qwen2-0.5B, Gemma 2B) | No disponible | No disponible | Transformer estándar | No disponible | Variable | No disponible en la información |

Solo se dispone del modelo base upstream y de este paquete; no se han encontrado comparativas contra alternativas en la información proporcionada. Respecto al base, la diferencia principal es el runtime (LiteRT-LM frente a inferencia con safetensors), la cuantización a `.litertlm` y la variante VL.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Alucinación: no hay datos evaluados; como modelo de 0,8B, cabe esperar fluidez limitada y mayor propensión a errores en tareas complejas.
- Contexto: solo las 6 capas de atención completa mantienen KV cache, con presupuesto de 4096 tokens; el estado recurrente no crece, pero el contexto efectivo está acotado por ese presupuesto.
- Idiomas: la información disponible no especifica qué idiomas soporta.
- Licencia: Apache 2.0 permite uso comercial, pero los modelos derivados pueden heredar restricciones del modelo base (Qwen/Qwen3.5-0.8B declara Apache 2.0 en la info del repo; procede verificar la licencia upstream de forma independiente).
- Riesgos de producción: el paquete es una conversión comunitaria (litert-community), no oficial de Alibaba; se han encontrado problemas upstream en LiteRT (issue #9272 sobre el delegado GPU), y la ejecución en GPU exige activaciones fp32.
- Requiere versiones específicas del runtime: LiteRT-LM ≥ 0,15; algunas variantes exigen ≥ 0,20.0; verificar compatibilidad con la versión instalada.
- El paquete es solo texto (torre de visión y cabezas MTP eliminadas), salvo la variante VL explícita.
- La variante VL se midió sobre un fichero anterior (sha256 `e3360b65…`), no necesariamente el actual.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue reportado upstream: https://github.com/google-ai-edge/LiteRT/issues/9272
- Benchmarks edge-compat (card Qwen3.5-0.8B VL int8): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-0.8b-vl-int8/CARD.md
- Benchmarks Android (apple-silicon-llm-bench): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md

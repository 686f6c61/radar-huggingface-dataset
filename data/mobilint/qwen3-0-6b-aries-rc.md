# mobilint/Qwen3-0.6B-aries-rc

## Resumen

Qwen3-0.6B-aries-rc es una compilación del modelo Qwen3-0.6B de Alibaba Qwen cuantizado y adaptado específicamente para ejecutarse en la NPU aries-rc de Mobilint. El paquete incluye tanto los artefactos del compilador (decoder.mxq) como los pesos en safetensors, junto con el código proxy necesario para cargarlo a través de transformers-mblt.

El modelo resuelve el problema de desplegar un LLM de 0,6 mil millones de parámetros en hardware NPU de bajo consumo de Mobilint, aplicando cuantización por proyección (4 y 8 bits en pesos) y compilando el grafo para el modo de núcleo seleccionable (single, global4 o global8). Su relevancia radica en que permite ejecución local y determinista en edge con longitud de secuencia máxima de 1024 tokens y caché de hasta 16384, manteniendo la licencia Apache 2.0 del modelo base.

Al ser una variante cuantizada del Qwen3-0.6B, hereda las capacidades conversacionales, de razonamiento y de generación de código del original, pero queda restringida exclusivamente al hardware aries-rc con los runtimes qb y transformes-mblt / vllm-mblt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) compilado para NPU |
| Parametros totales | 155.582.464 (según metadatos de pesos completos en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima (maxSequenceLength); caché hasta 16384 (maxCacheLength) |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones: 8 y 16 bits según proyección; sin override por capa |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | apache-2.0 (heredada del upstream Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors (model.safetensors, 622.329.992 bytes) + decoder.mxq (377.650.028 bytes) + HF_RUNTIME_MANIFEST.json |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only del modelo Qwen3-0.6B, portada a la NPU aries-rc de Mobilint mediante el compilador y runtime qb. La cuantización es asimétrica por tipo de proyección: las proyecciones ffn.* (gate, up, down), output, key, head y query usan 4 bits en pesos; router y value usan 8 bits. Las activaciones se cuantizan a 8 bits en head, key, query, router y value, y a 16 bits en ffn.down, ffn.gate, ffn.up y output. No existe override de ancho de bit por capa.

Los datos de entrenamiento son los del Qwen3-0.6B original (checkpoint `c1899de289a04d12100db370d81485cdf75e47ca`), no disponibles en detalle en esta ficha. La variante `aries-rc-all-nopair-rk` compila el grafo completo para tres modos de núcleo (single, global4 y global8), con tamaños de prefill de 128, 256 y 512 respectivamente; el modo se selecciona en config.json y por defecto es global8. El runtime está pensado para batch size 1 y una ventana máxima de caché de 16384 tokens. No se indica información sobre RLHF/DPO específica de esta compilación.

## Capacidades

- Generación de texto conversacional en modo decoder-only.
- Razonamiento y generación de código heredadas del modelo base Qwen3-0.6B (etiquetas think soportadas por el modelo base, según la nomenclatura del proyecto Qwen3).
- Ejecución en NPU aries-rc con modos de núcleo configurables (single, global4, global8) y chunk de prefill variable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Inferencia local en edge con NPU aries-rc: despliegue de un asistente conversacional de 0,6 B parámetros en dispositivos Mobilint con batch size 1 y secuencias de hasta 1024 tokens, aprovechando el modo global8 para maximizar el prefill a 512 tokens por chunk.
- Prototipado de pipelines de texto en hardware accelerado: uso de transformers-mblt con llm = AutoModelForCausalLM.from_pretrained(...) para validar el flujo end-to-end antes de portar modelos mayores al mismo target.
- Generación de código asistida en entornos embebidos: heredando las capacidades de Qwen3-0.6B para autocompletado y snippets pequeños, ejecutando el modelo en el propio dispositivo sin GPU dedicada.
- Servicio de inferencia de baja latencia con vLLM-mblt: despliegue vía llm = LLM(model="mobilint/Qwen3-0.6B-aries-rc", trust_remote_code=True) en entornos donde vLLM-mblt esté soportado sobre aries-rc.
- Evaluación comparativa de cuantización: el repositorio documenta bit-widths por proyección, permitiendo medir el impacto de la cuantización 4/8 bits frente al Qwen3-0.6B original (FP/BF16) en calidad de generación.
- Benchmarking de hardware NPU: uso del modelo como carga de referencia para medir throughput y latencia de aries-rc en los modos single/global4/global8 con configuraciones de prefill distintas.
- Educación y demostración de compilación de LLMs a NPU: el layout del repo (decoder.mxq, HF_RUNTIME_MANIFEST.json, proxy_qwen3.py, config.json) sirve como caso de estudio reproducible para portar otros modelos Qwen3 al backend aries-rc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con el Qwen3-0.6B original.

## Requisitos de hardware

- Target device obligatorio: NPU Mobilint aries-rc; el modelo no puede ejecutarse en GPU o CPU estándar (la model card indica explícitamente que solo corre en aries-rc con runtime qb y driver compatibles).
- Tamaño de repo: 1.0 GB; tamaños individuales: model.safetensors 622.329.992 bytes, decoder.mxq 377.650.028 bytes, tokenizer.json 11.422.654 bytes.
- VRAM equivalente en NPU: no disponible; la cuantización a 4 bits en pesos y 8/16 bits en activaciones reduce el footprint frente al modelo base en FP16.
- GPU recomendadas: no aplicable (solo aries-rc); no se soportan A100, H100, RTX 4090/3090 ni consumer GPU.
- Cabe en consumer GPU: no; el target es una NPU dedicada.
- Opciones de despliegue: transformers-mblt 0.8.0 (pip install transformers-mblt) para carga con transformers; vllm-mblt (pip install transformers-mblt vllm-mblt) para inferencia con vLLM; ambos requieren trust_remote_code=True y runtime qb + driver aries-rc.
- Restricciones de runtime: batch size 1; maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256; core_mode seleccionable entre single, global4 y global8 (default global8).
- Latencia y throughput: no disponibles. Los chunks de prefill por modo son 128 tokens (single), 256 (global4) y 512 (global8), que condicionan el throughput en función de la longitud de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / target | Rendimiento |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B-aries-rc | 155,58 M (según metadatos safetensors) | 1024 (secuencia); caché 16384 | Apache 2.0 | Solo NPU aries-rc con transformers-mblt / vllm-mblt | No disponible |
| Qwen/Qwen3-0.6B (upstream) | ~0,6 B según nombre; pesos completos no disponibles en la fuente | no disponible en esta ficha | Apache 2.0 | GPU/CPU estándar, transformers, vLLM, llama.cpp | No disponible en esta ficha |
| Otros LLMs de 0,5-1 B (p. ej. Llama 3.2 1B, Gemma 3 1B) | no disponible en la información proporcionada | no disponible | no disponible | GPU/CPU; requiere hardware no declarado | No disponible |

La única comparación con datos verificables es con el Qwen3-0.6B upstream: la variante aries-rc es una quantized-compile del mismo checkpoint, con la misma licencia Apache 2.0, pero con contexto operativo acotado a 1024 tokens de secuencia máxima y dependencia total del hardware aries-rc.

## Limitaciones y advertencias

- Dependencia de hardware y runtime: solo se ejecuta en NPU aries-rc con runtime qb y driver compatible; no es portable a GPU, CPU ni Apple Silicon.
- Contexto efectivo muy limitado: maxSequenceLength 1024 tokens frente al contexto completo del Qwen3-0.6B base (que no se detalla aquí), lo que restringe diálogos largos y documentos extensos.
- Batch size 1 en el runtime: el throughput por sesión está acotado a una sola petición concurrente.
- Licencia: Apache 2.0 heredada del upstream; la model card declara que no se conceden derechos adicionales.
- Cuantización agresiva: 4 bits en la mayoría de proyecciones (ffn, head, key, output, query) y 8 bits en router y value pueden degradar la fidelidad de razonamiento y código frente al original en FP/BF16; no hay métricas publicadas que cuantifiquen la pérdida.
- Sesgos y alucinación: al ser una compilación del Qwen3-0.6B, arrastra los sesgos y la propensión a alucinar del modelo base; no se documentan mitigaciones específicas en esta ficha.
- Idiomas soportados no declarados en la model card; no se garantiza multilingüismo en producción.
- Requiere trust_remote_code=True y ejecución con transformers-mblt 0.8.0 (o vllm-mblt), lo que implica auditar el código proxy_qwen3.py antes de confiar en él.
- No apta para cargas críticas sin benchmarks propios: el repositorio no publica resultados de evaluación y las descargas y likes son 0 en el momento de la ficha, lo que indica ausencia de validación pública por la comunidad.
- Sin depuración de datos de entrenamiento accesible en esta ficha; la procedencia se limita al checkpoint indicado del repo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-0.6B-aries-rc
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-0.6B
- Checkpoint upstream referenciado: Qwen/Qwen3-0.6B@c1899de289a04d12100db370d81485cdf75e47ca
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-0.6B (sección de licencia Apache 2.0)
- Paper, blog y demos: no disponibles en la información proporcionada.

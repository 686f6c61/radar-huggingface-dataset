# afanasjev/Hy-MT3-30B-A3B-NVFP4

## Resumen

Hy-MT3-30B-A3B-NVFP4 es un checkpoint cuantizado del modelo de traduccion tencent/Hy-MT3-30B-A3B, el miembro insignia de la tercera generacion de la familia Hy de Tencent. El modelo base es un MoE de 30.064.725.888 parametros totales con aproximadamente 3B parametros activos por token, disenado especificamente para traduccion automatica en 102 idiomas. Esta version, publicada por el usuario afanasjev, aplica cuantizacion NVFP4 (W4A4) para reducir el peso del modelo a 17,7 GB y permitir su despliegue en GPUs NVIDIA Blackwell.

La relevancia de esta ficha radica en que combina un modelo de traduccion multilingue de gran escala con una tecnica de cuantizacion agresiva (4 bits en pesos y activaciones) calibrada especificamente sobre pares de frases multilingues. El resultado es un checkpoint orientado a produccion que puede servirse con vLLM en hardware consumer de gama alta como la RTX 5090 o en plataformas como DGX Spark GB10, manteniendo el router MoE en precision original para preservar la estabilidad del enrutamiento.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. El checkpoint esta pensado para inferencia, no para entrenamiento adicional, y requiere transformers >= 5.6.0 para soporte nativo de la arquitectura hy_v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hy_v3 (MoE, 128 + 1 expertos compartidos) |
| Parametros totales | 30.064.725.888 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (W4A4, E2M1 pesos y activaciones, escalas de micro-bloque E4M3, group size 16) |
| Idiomas soportados | 102 idiomas (segun el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE denominada hy_v3, con 128 expertos mas uno compartido y aproximadamente 3B parametros activos por token sobre un total de 30B. Esta version cuantizada se genero con llm-compressor en el formato compressed-tensors, aplicando NVFP4 con escalas de micro-bloque FP8 y calibracion secuencial capa por capa. Las capas lm_head y las puertas del router MoE (mlp.gate) se mantienen en precision original para preservar la estabilidad del enrutamiento.

La calibracion se realizo sobre 6144 pares de frases multilingues (Helsinki-NLP/opus-100, 12 pares y 24 direcciones), con max_seq_length de 2048 y empaquetado, forzando el enrutamiento de todos los expertos durante la calibracion (moe_calibrate_all_experts). Los datos cubren lenguas germanicas, romances, eslavas y turquicas, CJK, arabe, devanagari, thai y vietnamita, de modo que las estadisticas de cuantizacion reflejan tanto la lectura de la peticion como la escritura de la traduccion en los alfabetos de uso real. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con especial cobertura de lenguas europeas, CJK, arabe, devanagari, thai y vietnamita.
- Generacion de texto condicionada por instrucciones de traduccion en formato chat.
- Manejo de pares de traduccion en ambas direcciones (24 direcciones cubiertas en calibracion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre los 102 idiomas soportados, aprovechando su contexto de 32K tokens para mantener coherencia terminologica en documentos largos.
- Localizacion de interfaces de producto: integrado en pipelines de CI/CD, permite generar cadenas traducidas para aplicaciones multilingues con un unico checkpoint de 17,7 GB desplegable en una RTX 5090.
- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en varios idiomas, traduciendo mensajes entrantes y salientes en tiempo real gracias a su bajo numero de parametros activos (~3B) y a la cuantizacion NVFP4.
- Traduccion de contenido editorial y marketing: adecuado para traducir articulos, blogs y materiales promocionales manteniendo el tono, con la ventaja de que la calibracion cubre alfabetos no latinos.
- Subtitulado y transcripcion multilingue: combinado con un sistema ASR, el modelo puede traducir transcripciones en lotes, aprovechando el soporte de chunked prefill y prefix caching de vLLM para alto throughput.
- Investigacion en traduccion automatica: sirve como checkpoint de referencia cuantizado para comparar el impacto de NVFP4 frente al modelo base en calidad de traduccion, al estar calibrado especificamente sobre pares paralelos.
- Despliegue en edge o estaciones de trabajo: su tamano de 17,7 GB permite ejecutarlo en DGX Spark GB10 o en GPUs consumer Blackwell, habilitando traduccion local sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,7 GB solo para pesos; con KV cache en FP8 y contexto de 32K, se recomienda al menos 24-32 GB de VRAM para un uso comodo.
- GPU recomendadas: NVIDIA Blackwell (DGX Spark GB10, RTX 5090, B200), ya que NVFP4 requiere soporte de hardware Blackwell.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y en plataformas GB10; no es compatible con GPUs Ampere o Ada sin soporte NVFP4.
- Opciones de despliegue: vLLM con --quantization=compressed-tensors (ejemplo oficial proporcionado); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el ejemplo de despliegue usa tensor-parallel-size=1, max-num-seqs=32 y max-num-batched-tokens=16384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-NVFP4 | 30B totales / ~3B activos | 32.768 | NVFP4 (W4A4) | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / ~3B activos | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Alternativas de traduccion de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision frente al modelo base; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- Requiere hardware NVIDIA Blackwell; no es ejecutable en GPUs Ampere, Ada ni en CPU de forma nativa.
- Requiere transformers >= 5.6.0 para soporte nativo de hy_v3; versiones anteriores no cargaran el modelo.
- El checkpoint esta calibrado sobre pares de frases de opus-100; dominios muy alejados de ese corpus (jerga tecnica, poesia, codigo) pueden sufrir mayor degradacion.
- Riesgo de alucinacion en traducciones de baja resource: no se han publicado tasas de error por idioma.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del modelo original.
- El checkpoint tiene solo 47 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/afanasjev/Hy-MT3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de cuantizacion vllm-quant: https://github.com/afanasjev82/vllm-quant
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: Helsinki-NLP/opus-100

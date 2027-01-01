# karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL

## Resumen
VX-P6-Uncensored-T4-IQ4XS-IQ4NL es una cuantización GGUF de tipo Q4 (4,36 bits por peso) derivada de orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez una variante sin censura del modelo Qwen/Qwen3.8-Flash-Next. La publica el usuario karwin7664 y está pensada para ejecutarse en GPUs de la familia Volta (V100) a plena velocidad de Tensor Core mediante el motor CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, etc.), manteniendo compatibilidad con llama.cpp estándar al emplear únicamente tipos de tensor GGUF convencionales (gate/up en IQ4_XS y down en IQ4_NL).

El modelo es de arquitectura MoE (etiqueta `moe`, `qwen4exp`) con 176.943.899.520 parámetros totales según los metadatos del Hub, y se distribuye en shards de GPU de 70,64 GB más 28,80 GB de PLE `IQ4_NL` residente en RAM. Incluye además un borrador especulativo de una capa (`mtp.vxd`, 1,89 GB) para acelerar la decodificación sin pérdida.

Su relevancia ahora reside en el enfoque: cuantizar un MoE de gran tamaño sin sacrificar compatibilidad ni rendimiento en GPUs antiguas (V100), ofreciendo cifras verificadas de throughput (165,92 tok/s en 5× V100-16GB con MTP y 4.140,4 tok/s de prefill a 32K) y una variante "uncensored" orientada a usuarios que necesitan respuestas sin los filtros del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos, etiqueta `qwen4exp`); decodificación especulativa con drafter MTP de 1 capa |
| Parámetros totales | 176.943.899.520 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (prefill medido a 32K tokens) |
| Tipos de cuantización | IQ4_XS (gate/up), IQ4_NL (down y PLE); 4,36 bpw |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (`other`) |
| Formato de pesos | GGUF (shards de GPU de 70,64 GB + 28,80 GB de PLE en RAM; `mtp.vxd` de 1,89 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen3.8-Flash-Next emplea una arquitectura MoE con implementación `qwen4exp`, y esta variante se ha cuantizado de forma "100% freshly quantized" a partir de orcarouter/Qwen3.8-Flash-Next-Uncensored con un imatrix de calibración uncensored de 300K tokens. La cuantización usa tipos GGUF estándar (`IQ4_XS` en gate/up, `IQ4_NL` en down), lo que permite ejecutarla tanto a plena velocidad de Tensor Core en VoltaXceed como en llama.cpp convencional.

Incluye un borrador especulativo universal `mtp.vxd` de una capa (fingerprint `5a393b88a1ee86be`) que aporta aceleraciones de decodificación de 2,08–2,54× sin errores (0 mismatches). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base; la información disponible solo detalla el proceso de cuantización y la variante uncensored.

## Capacidades
- Generación de texto conversacional en inglés, coreano y chino.
- Ejecución de modelos MoE con decodificación especulativa mediante el drafter MTP incluido (hasta 2,54× de aceleración en decodificación).
- Variante "uncensored": respuestas sin los filtros de seguridad del modelo base (orientada a investigación y generación libre).
- Compatible con el hub unificado CUDAXceed y sus forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell) para ejecución nativa a nivel de Tensor Core.
- Compatibilidad con llama.cpp estándar gracias a usar tipos GGUF convencionales.
- Soporte de despliegue en VRAM completa (80 GB+) o con offload a RAM (64 GB).
- No se documentan capacidades de tool calling, visión, audio ni etiquetas think en la información disponible.

## Casos de uso
- Investigación de seguridad y alineación: el modelo permite estudiar el comportamiento de un MoE sin filtros de censura, útil para auditoría de respuestas y análisis de sesgos en un entorno controlado.
- Despliegue en hardware heredado (V100): su diseño y benchmarks verificados en 5× V100-16GB lo hacen adecuado para clústeres con GPUs Volta de 80 GB que no pueden ejecutar versiones de mayor precisión.
- Generación conversacional multilingüe (en/ko/zh): cubre aplicaciones de chat y asistencia en esos tres idiomas, con decodificación acelerada vía MTP (165,92 tok/s en 5× V100).
- Prefill de contextos largos (32K tokens): con 4.140,4 tok/s de rendimiento de prefill, es apto para procesar grandes documentos en tareas de resumen o extracción.
- Prototipado rápido con llama.cpp: al usar tipos GGUF estándar, un desarrollador puede desplegarlo con herramientas convencionales sin necesidad de forks específicos.
- Evaluación de cuantizaciones Q4 en MoE: sirve como referencia para medir el impacto de IQ4_XS/IQ4_NL en calidad y velocidad frente a versiones de mayor precisión.

## Benchmarks y rendimiento
Los benchmarks están verificados en una V100-SXM2-16GB a 1.053 MHz con 12 prompts de 512 tokens, KV en f16 y relax 0.30, con 0 mismatches.

| Hardware y modo | Fallos de VRAM | Sin MTP (tok/s) | Con mtp.vxd (tok/s) | Prefill 32K (pf_hi) |
|---|---|---|---|---|
| 4× V100-16GB NVLink (64 GB, PP-4, offload RAM) | 35 MB/win | — | 143,82 | 266,5 (ref UD-IQ4_XS) |
| 5× V100-16GB (80 GB, PP-5, stages auto) | 0 | 65,31 | 165,92 | 4.140,4 (7,92 s; PIX: 4.127,2) |
| 5× V100-16GB (80 GB, Hybrid 1+4: 1 PP + 4 NV2) | 0 | 88,11 | no disponible | no disponible |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: 80 GB para almacenar 100% en VRAM con 0 expert misses (shards de GPU de 70,64 GB + 28,80 GB de PLE en RAM); también funciona en 64 GB con offload a RAM (143,82 tok/s).
- Configuraciones verificadas: 5× V100-16GB (80 GB) con PP-5 o Hybrid 1+4; 4× V100-16GB con NVLink (64 GB) y offload a RAM.
- GPUs recomendadas: familia V100 (Volta) es el objetivo nativo; el modelo también soporta Turing (T4, 2080 Ti), Ampere (A100), Ada, Hopper (H100) y Blackwell a través de los forks CUDAXceed.
- Cabe en GPUs de consumo? No se ha verificado en RTX 4090 u otras; la cuantización de 4,36 bpw con 80 GB de huella no es apta para una sola GPU de consumo.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed/TuringXceed/AmpereXceed/AdaXceed/HopperXceed/BlackwellXceed para ejecución nativa; llama.cpp estándar compatible; también hay despliegue en Vast.ai y RunPod mediante plantillas.
- Latencia y throughput estimados: 165,92 tok/s con MTP en 5× V100-16GB; 143,82 tok/s en 64 GB con offload; 88,11 tok/s sin MTP en Hybrid 1+4; prefill de 32K a 4.140,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176.943.899.520 (MoE) | no disponible | 165,92 tok/s (5× V100-16GB, +MTP) | qwen-community-1.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 (asumida) | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al ser una variante "uncensored", la ausencia de filtros de seguridad implica un mayor riesgo de generar contenido dañino, ilegal o basado en sesgos no mitigados.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente sin los filtros del modelo base.
- Limitaciones de contexto o idioma: solo soporta en, ko y zh; la longitud máxima de contexto no se especifica (solo se mide prefill a 32K).
- Restricciones de licencia: licencia qwen-community-1.0 (categoría `other`), por lo que el uso comercial está sujeto a los términos específicos de esa licencia, no a una licencia permisiva estándar.
- Caveats de producción: el modelo requiere hardware de 80 GB de VRAM (según los benchmarks, V100) para funcionar sin offload; la ejecución nativa a plena velocidad depende de los forks CUDAXceed, lo que limita la portabilidad frente a llama.cpp estándar.
- El proceso de cuantización con imatrix uncensored de 300K tokens puede degradar la calidad frente a versiones de mayor precisión; no se publican métricas de calidad comparativas.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud

# kusuriya-labs/Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw

## Resumen

Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw es una cuantización EXL3-INT8 a 4.0 bits por peso de un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje independiente. Lo publica el usuario kusuriya-labs y deriva del borrador original incoai/Qwen3.6-35B-A3B-DFlash2, diseñado para acelerar la inferencia del modelo objetivo Qwen/Qwen3.6-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos). Su función es proponer bloques de tokens candidatos que el modelo grande verifica después, dentro del runtime de decodificación especulativa shelf.

El interés técnico está en el formato de cuantización: emplea EXL3-INT8 con trellis y escalas `mul24`/`mul1` (`0x00DCD12D`) a 4.01 bpw efectivos, reduciendo el checkpoint de 1.004 MiB en BF16 a 452,3 MiB, es decir, un 55 % menos de peso en disco y memoria. El autor reporta una aceleración media de 1,169× sobre decodificación autorregresiva en una AMD Radeon AI PRO R9700, con coincidencia exacta del 100 % en 12 de 12 pruebas greedy, lo que confirma que la cuantización no degrada la salida del modelo objetivo.

Es relevante para quienes despliegan Qwen3.6-35B-A3B en hardware ROCm y quieren ganar throughput sin sacrificar fidelidad, aunque su utilidad queda restringida al ecosistema shelf y a los pesos EXL3 del modelo objetivo, ya que no es cargable por Transformers, vLLM, SGLang ni ExLlamaV3 estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa DFlash 2 (capas con atención Q/K/V/O, gate/up/down, convoluciones dinámicas y selector de candidatos); no es un transformer generativo estándar |
| Parámetros totales | 237.121.024 (según safetensors); 385,9M en las 43 lineales cuantizadas y 140,4M en el resto de tensores |
| Parámetros activos | no disponible (no es un modelo MoE autónomo; el MoE de 35B/3B corresponde al modelo objetivo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-INT8 4.0 bpw (trellis, `mul24`/`mul1` `0x00DCD12D`, 4.01 bpw efectivos) en 43 lineales; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 474.264.588 bytes); no compatible con Transformers, vLLM, SGLang ni ExLlamaV3 upstream |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de la familia DFlash 2. Su estructura interna incluye una capa `fc`, seis capas con proyecciones Q/K/V/O y gate/up/down, normalizaciones, convoluciones dinámicas y un selector de candidatos. La cuantización EXL3-INT8 se aplicó con la herramienta `tools/quantize/dflash2_quantize.py` del runtime shelf, con parámetros K=4, `out_scales=always`, `mul1=0x00DCD12D`, fallback data-free con H=I y semilla 0. Las 43 lineales cuantizadas suman 385,9M parámetros a 4,01 bpw efectivos; los 140,4M restantes (normas, convoluciones dinámicas y selector) permanecen en BF16.

No se dispone de información sobre el dataset de entrenamiento del borrador original, el número de tokens utilizados ni si hubo fases de RLHF o DPO. El error de reconstrucción de la cuantización es bajo: L2 relativo medio de 0,0671 y máximo de 0,0688 (en `layers.0.self_attn.q_proj.weight`). Los embeddings y la LM head no se incluyen en el checkpoint: se toman prestados del modelo objetivo en tiempo de ejecución, lo que explica el reducido tamaño del repositorio (0,5 GB).

## Capacidades

- Generación de bloques de tokens candidatos para decodificación especulativa sobre Qwen3.6-35B-A3B.
- Verificación greedy con coincidencia exacta del 100 % respecto a la decodificación autorregresiva en las pruebas publicadas.
- Aceleración dependiente del dominio: hasta 2,39× en matemáticas y JSON, 1,39× en código en inglés.
- Integración con el runtime shelf sobre ROCm (probado en gfx1201, Radeon AI PRO R9700).
- No soporta tool calling, function calling ni razonamiento multi-paso por sí mismo: esas capacidades residen en el modelo objetivo.
- Capacidades multilingües: no disponibles como modelo autónomo; la aceptación del borrador varía por idioma (prosa japonesa a 0,62×).
- No es un modelo de propósito general: no genera texto final, solo propuestas que el modelo objetivo valida.

## Casos de uso

- Aceleración de inferencia de Qwen3.6-35B-A3B en producción: desplegar el par borrador EXL3 + objetivo EXL3 dentro de shelf para elevar el throughput de 145,49 a 170,13 tok/s en Radeon AI PRO R9700, con salida idéntica a la autorregresiva.
- Generación de JSON estructurado y cargas de trabajo matemáticas: en estos dominios el borrador alcanza 342 tok/s (2,39×), por lo que resulta idóneo para pipelines que producen salidas JSON o resuelven problemas aritméticos de forma masiva.
- Asistentes de código en inglés: con 204 tok/s (1,39×), es adecuado para autocompletado y generación de código donde el dominio de aceptación es alto.
- Servicios con presupuesto de VRAM ajustado: el checkpoint de 452,3 MiB frente a 1.004 MiB en BF16 permite alojar el borrador junto al modelo objetivo en una sola GPU de 32 GB sin presión de memoria significativa.
- Despliegue en clústeres ROCm: al estar probado en gfx1201, encaja en infraestructura AMD donde las alternativas estándar (vLLM, SGLang) no ofrecen este formato.
- Evaluación de decodificación especulativa: sirve como referencia para medir tasas de aceptación (τ media de 2,58) y comparar configuraciones de cuantización del borrador frente al BF16 original.
- Evitar su uso en prosa japonesa: el rendimiento cae a 0,62×, por lo que en ese dominio conviene mantener la decodificación autorregresiva o usar otro borrador.

## Benchmarks y rendimiento

Evaluación del autor con shelf (`6b07d33d`) sobre 1× AMD Radeon AI PRO R9700 `gfx1201`, decodificación greedy (6 dominios × 2 prompts, 256 tokens), frente a kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw:

| Modo | Coincidencia exacta greedy | τ media | tok/s medios | Respecto a AR |
|---|---:|---:|---:|---:|
| Autorregresivo (AR) | — | — | 145,49 | 1,000× |
| DFlash2 EXL3-INT8 4.0 bpw | 12/12 (100 %) | 2,58 | 170,13 | 1,169× |

Desglose por dominio:

| Dominio | tok/s | Aceleración |
|---|---:|---:|
| Matemáticas / JSON | 342 | 2,39× |
| Código en inglés | 204 | 1,39× |
| Código-especificación en japonés | no disponible | 1,00× |
| Prosa en japonés | no disponible | 0,62× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo, además, no es evaluable de forma autónoma en esas pruebas.

## Requisitos de hardware

- VRAM para el borrador: aproximadamente 0,5 GB en el formato EXL3-INT8 4.0 bpw (452,3 MiB de pesos); en BF16 serían unos 1 GB.
- VRAM total: debe sumarse a la del modelo objetivo Qwen3.6-35B-A3B en EXL3-INT8 4 bpw; una GPU de 24-32 GB es suficiente para el conjunto en el hardware probado.
- GPU validadas: AMD Radeon AI PRO R9700 (gfx1201) con ROCm; no hay validación publicada en A100, H100 ni RTX 4090.
- GPU de consumo: el borrador cabe en cualquier GPU con más de 1 GB libre, pero el requisito real lo marca el modelo objetivo.
- Despliegue: exclusivamente mediante el runtime shelf (https://github.com/kusuriya-labs/shelf); no es cargable por vLLM, llama.cpp, Ollama, TGI, SGLang ni ExLlamaV3 upstream.
- Rendimiento medido: 170,13 tok/s medios con el borrador frente a 145,49 tok/s en autorregresivo, sobre la configuración indicada.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| kusuriya-labs/Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw | Borrador especulativo EXL3-INT8 4 bpw | 237,1M | no disponible | 1,169× sobre AR; τ 2,58 | Apache 2.0 | Hugging Face, solo shelf |
| incoai/Qwen3.6-35B-A3B-DFlash2 (original BF16) | Borrador especulativo BF16 | no disponible (checkpoint de 1.004 MiB) | no disponible | Base del cuantizado; aceptación por dominio idéntica según el autor | no disponible | Hugging Face |
| kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw | Modelo objetivo EXL3-INT8 4 bpw | 35B totales / 3B activos (MoE) | no disponible | 145,49 tok/s en AR en la misma prueba | Apache 2.0 | Hugging Face, solo shelf |

No se dispone de datos de otros borradores especulativos comparables (por ejemplo, EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: sin el modelo objetivo Qwen3.6-35B-A3B y el runtime shelf no produce salidas utilizables.
- Los pesos no son estándar: no cargan en Transformers, vLLM, SGLang ni ExLlamaV3 upstream, lo que limita la portabilidad y obliga a usar shelf.
- Dependencia de ROCm: la única validación publicada es en gfx1201; el comportamiento en CUDA no está documentado.
- Rendimiento desigual por dominio: la prosa en japonés cae a 0,62× y el código-especificación en japonés se queda en 1,00×, por lo que en esos casos la decodificación especulativa no aporta.
- La tasa de aceptación depende de los pesos del borrador original de incoai, no de esta cuantización; el error de reconstrucción (L2 relativo medio de 0,0671) es bajo pero no nulo.
- Sesgos conocidos: no disponible; al no generar texto final, los sesgos del sistema recaen en el modelo objetivo.
- Riesgo de alucinación: no aplica directamente al borrador, pero la verificación greedy del objetivo no exime de las alucinaciones del modelo grande.
- Idiomas soportados: no disponible; la cobertura multilingüe efectiva la determina el modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base incoai no se especifica en la información disponible y conviene verificarla antes de producción.
- Ecosistema muy joven: 24 descargas y 0 likes en el momento de la consulta, con un único commit; no hay evidencia de uso en producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw
- Modelo base (borrador original): https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo objetivo cuantizado EXL3-INT8 4 bpw: https://huggingface.co/kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Model card original (referenciada como `SOURCE_MODEL_CARD.md` en el repositorio): no disponible como enlace directo

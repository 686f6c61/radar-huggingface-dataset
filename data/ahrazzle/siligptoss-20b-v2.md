# ahrazzle/siligptoss-20b-v2

## Resumen

SiliGPT-OSS 20B v2 es una reempaquetación cuantizada del modelo openai/gpt-oss-20b, publicada por el usuario ahrazzle bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de OpenAI a un formato binario propietario denominado `.slqw v5`, empaquetado en un único archivo de 5,8714 GiB (6.304.412.608 bytes). El objetivo declarado es encajar el modelo en un sobre de ejecución de 8 GiB de VRAM y 31 GiB de RAM de sistema.

El modelo base es un transformer de tipo Mezcla de Expertos (MoE) con 24 capas, dimensión oculta de 2880 y vocabulario de 201.088 tokens. El empaquetado conserva los 32 expertos con enrutamiento top-4 y aplica distintos códecs de compresión según el tipo de tensor: `D4_SHIFT256_H64` para las capas MLP y MoE, `E8_H64` para las capas lineales sensibles y `MXFP8_G32` para los embeddings. La tasa de compresión varía entre 1,5625 y 8,25 bits por peso según el bloque.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un experimento de cuantización agresiva orientado a hardware de consumo, con verificación parcial en CPU (SQNR, CRC-32, SHA-256) pero sin evaluación de runtime en GPU, sin métricas de perplejidad y sin benchmarks de tareas. El autor reconoce explícitamente que la viabilidad en 8 GiB de VRAM y el throughput de decodificación quedan pendientes de una "Stage-3 runtime evaluation".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: openai/gpt-oss-20b), 24 capas, hidden 2880, vocab 201088 |
| Parametros totales | no disponible (el modelo base gpt-oss-20b declara 20B, pero la ficha no lo confirma) |
| Parametros activos | 32 expertos, top-4 (no se indica el recuento exacto de parametros activos) |
| Longitud de contexto | 32768 tokens (objetivo de runtime, no verificado en Stage-2) |
| Tipos de cuantizacion | `.slqw v5` con codecs `D4_SHIFT256_H64` (2,125 bpw), `E8_H64` (4,125 bpw), `MXFP8_G32` (8,25 bpw), `FP32_RAW` (exacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de openai/gpt-oss-20b) |
| Formato de pesos | Binario `.slqw v5` (archivo unico de 5,8714 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a openai/gpt-oss-20b, un transformer denso con capas de mezcla de expertos: 24 capas, dimensión oculta de 2880, vocabulario de 201.088 tokens y 32 expertos con enrutamiento top-4. Esta ficha no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO); esos datos pertenecen a la model card de OpenAI y no se reproducen aquí.

La innovación técnica de esta publicación es exclusivamente el esquema de compresión `.slqw v5`. Cada tipo de tensor recibe un códec distinto: las capas MLP y MoE usan `D4_SHIFT256_H64` a 2,125 bits por peso (17 bytes por bloque de 64), las capas lineales sensibles usan `E8_H64` a 4,125 bpw, los embeddings y la cabeza LM usan `MXFP8_G32` a 8,25 bpw, y 193 tensores se conservan en `FP32_RAW`. El empaquetado se realizó en una GPU en la nube; la verificación de dequantización zero-shot se ejecutó en CPU. No hay evidencia de entrenamiento adicional, fine-tuning ni recuperación LoRA (el autor indica que `K=1` LoRA recovery queda `NOT_RUN_IN_STAGE2`).

## Capacidades

- Generación de texto: el modelo base es text-only (0 tensores eliminados por modalidad, según la model card).
- Razonamiento y matemáticas: capacidades heredadas de gpt-oss-20b, no verificadas en este empaquetado.
- Generación de código: heredada del modelo base, sin benchmarks en esta ficha.
- Tool calling / function calling: presumiblemente soportado por el modelo base, no confirmado en esta publicación.
- Razonamiento multi-paso y uso como agente: no verificado en este empaquetado.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Modo thinking: el modelo base gpt-oss incluye etiquetas think, pero esta ficha no documenta su comportamiento tras la cuantización.
- Visión y audio: no soportados (modelo text-only).

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 8 GiB: el objetivo declarado del empaquetado es ejecutar un MoE de 20B en un sobre de 8 GiB de VRAM y 31 GiB de RAM, lo que permitiría probar el modelo en tarjetas de gama media sin infraestructura de datacenter. Requiere validación previa del runtime.
- Investigación en cuantización extrema: el archivo incluye recibos de SQNR por códec (`stage2_sqnr_receipt.json`), lo que lo convierte en un caso de estudio para medir el impacto de tasas de 1,5625-2,125 bpw en un MoE.
- Experimentos de decodificación especulativa y KV-cache: el autor declara un modo KV `nvfp4` con contexto de 32768 tokens como objetivo, útil para estudiar el comportamiento de la caché en formatos de muy baja precisión.
- Prototipado de asistentes conversacionales offline: si el runtime funciona, permitiría conversaciones multi-turno en hardware de consumo sin conexión, aunque sin garantías de calidad.
- Reproducibilidad y auditoría de artefactos: el repositorio incluye `SHA256SUMS`, CRC-32 y hashes SHA-256, lo que facilita pipelines de verificación de integridad en entornos de investigación.
- Evaluación comparativa de códecs: al aplicar cuatro códecs distintos sobre tensores del mismo modelo, sirve para comparar la degradación de SQNR entre `D4_SHIFT256_H64` (mínimo 9,9880 dB) y `E8_H64` (18,0886 dB en k_proj).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, perplejidad) en la información disponible. El autor indica explícitamente que la perplejidad de LM causal completa, la recuperación LoRA `K=1` y la ejecución en GPU Ampere de 8 GiB están `NOT_RUN_IN_STAGE2`.

Los únicos datos numéricos publicados son métricas de fidelidad de cuantización (SQNR) sobre una muestra de tensores:

| Codec | Tensor | Cobertura | SQNR (dB) | RMSE | Error maximo absoluto |
|---|---|---|---|---|---|
| `E8_H64` | `layers.7.self_attn.k_proj.weight` | 100,00% | 18,0886 | 0,002800 | 0,386719 |
| `MXFP8_G32` | `embed_tokens.weight` | 0,05% | 31,4243 | 0,057131 | 2,000000 |
| `FP32_RAW` | `layers.6.post_attention_layernorm.weight` | 100,00% | 99,0000 | 0,000000 | 0,000000 |
| `D4_SHIFT256_H64` | `layers.7.mlp.router.weight` | 100,00% | 9,9913 | 0,002640 | 0,019043 |
| `D4_SHIFT256_H64` | `layers.6.mlp.experts.down_proj.expert_0` | 3,16% | 9,9880 | 0,075770 | 0,875000 |

Resumen agregado: SQNR mínimo de 9,9880 dB (suelo calibrado >= 8,0 dB), media solo de tensores cuantizados de 17,3730 dB (suelo >= 12,50 dB), y media global de 33,6984 dB. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el objetivo declarado es 8 GiB de VRAM, pero el ajuste real está sin verificar (`NOT_RUN_IN_STAGE2`).
- RAM de sistema: 31 GiB declarados como parte del sobre de ejecución.
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB como objetivo; no se especifican modelos concretos (RTX 3060 Ti, RTX 3070, RTX 4060 Ti de 8 GiB serían candidatas por capacidad, pero no está confirmado).
- GPU de datacenter: no se documenta soporte para A100 ni H100.
- Cabe en GPU de consumo: potencialmente en tarjetas de 8 GiB, pendiente de validación.
- Opciones de despliegue: el formato `.slqw v5` es propietario y requiere la librería `custom-cuda` del autor; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (telemetría NVML ausente, estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGPT-OSS 20B v2 | 20B (MoE, 32 expertos top-4) | 32768 (objetivo, no verificado) | `.slqw v5` propietario | Apache 2.0 | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | 20B (MoE) | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face (oficial) |
| SiliInkling-2-Mini-FormA (mismo autor) | 13B | no disponible | no disponible | no disponible | Hugging Face |

La comparación con el modelo base es la más relevante: SiliGPT-OSS 20B v2 ofrece un archivo único de 5,87 GiB frente a los pesos originales en safetensors, a costa de una precisión reducida (SQNR mínimo de 9,9880 dB en tensores MoE) y de un runtime no estándar. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Runtime no verificado: el ajuste en 8 GiB de VRAM, el throughput de decodificación, el comportamiento de la KV-cache y la precisión end-to-end en hardware Ampere están sin evaluar (`NOT_RUN_IN_STAGE2`).
- Sin métricas de calidad: no hay perplejidad, benchmarks de tareas ni recuperación LoRA; no es posible afirmar que el modelo mantenga las capacidades del base.
- Formato propietario: `.slqw v5` requiere la librería `custom-cuda`; no es compatible con ecosistemas estándar (llama.cpp, vLLM, TGI, Ollama).
- SQNR bajo en tensores críticos: el router MoE y los expertos down_proj presentan SQNR en torno a 9,99 dB, cerca del suelo calibrado de 8,0 dB, lo que puede degradar el enrutamiento de expertos.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras la cuantización.
- Sesgos y alucinaciones: no documentados en esta ficha; heredados del modelo base sin evaluación adicional.
- Uso comercial: la licencia Apache 2.0 se hereda del modelo base, pero el autor remite a los archivos `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt` del repositorio; conviene revisarlos antes de un despliegue comercial.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto de un único autor sin validación comunitaria.
- Telemetría energética: no registrada; el autor declara explícitamente que no constituye una afirmación de eficiencia controlada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/siligptoss-20b-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/LICENSE
- Otro modelo del mismo autor (SiliSphere-2.0): https://huggingface.co/ahrazzle/SiliSphere-2.0
- Otro modelo del mismo autor (SiliInkling-2-Mini-FormA): https://huggingface.co/ahrazzle/SiliInkling-2-Mini-FormA
- Estadísticas de SiliInkling-2-Mini-FormA: https://openmodelstats.com/models/ahrazzle/siliinkling-2-mini-forma
- Estadísticas de SiliGemma-2.0: https://openmodelstats.com/models/ahrazzle/siligemma-2.0

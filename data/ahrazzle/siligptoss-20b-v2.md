# ahrazzle/siligptoss-20b-v2

## Resumen

`ahrazzle/siligptoss-20b-v2` es una versión cuantizada y empaquetada del modelo `openai/gpt-oss-20b` de OpenAI, publicada por el usuario ahrazzle. Se distribuye como un único archivo binario en formato propietario `.slqw v5` de 5,8714 GiB (6.304.412.608 bytes), con el objetivo declarado de ejecutarse dentro de un presupuesto de 8 GiB de VRAM y 31 GiB de RAM de sistema. El modelo base es un transformer MoE de 20B parámetros con 32 expertos y top-4 enrutamiento, 24 capas, dimensión oculta 2880 y vocabulario de 201.088 tokens.

La relevancia de esta ficha radica en que propone una vía para ejecutar un modelo de clase 20B en GPU de gama de consumo con 8 GiB, algo que con pesos en bf16 o incluso en cuantizaciones estándar de 4 bits resulta ajustado. Sin embargo, el propio autor advierte de que el rendimiento real en GPU, la perplejidad, la precisión end-to-end y la velocidad de decodificación no han sido verificados: las únicas comprobaciones publicadas son de dequantización zero-shot en CPU (SQNR mínimo de 9,9880 dB). Es, por tanto, un artefacto experimental orientado a evaluación, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: openai/gpt-oss-20b), 24 capas, hidden 2880, vocab 201088, 32 expertos top-4 |
| Parametros totales | 20B (modelo base) |
| Parametros activos | no disponible (top-4 sobre 32 expertos; el autor no publica el recuento exacto) |
| Longitud de contexto | 32768 tokens (marcado como no verificado por el autor) |
| Tipos de cuantizacion | SLQW v5 con codecs mixtos: `D4_SHIFT256_H64` (2,125 bpw), `E8_H64` (4,125 bpw), `MXFP8_G32` (8,25 bpw), `FP32_RAW` (sin comprimir), `D4_4D4STAR_H64` (1,5625 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de openai/gpt-oss-20b) |
| Formato de pesos | `.slqw` v5 (archivo binario único, 5,8714 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/gpt-oss-20b` en el commit fijado `6cee5e81ee83917806bbde320786a8fb61efebee`, un transformer de mezcla de expertos con 24 capas, 32 expertos y top-4, dimensión oculta de 2880 y vocabulario de 201.088 tokens. Este repositorio no reentrena el modelo: repaqueta los pesos upstream en un archivo `.slqw v5` con 1.899 tensores empaquetados y ninguno descartado (el checkpoint es solo texto).

La innovación técnica está en el esquema de compresión por bloques: cada bloque de pesos se almacena como un código corto más un byte de escala, y distintos tensores reciben codecs distintos según su sensibilidad. Los tensores MLP y MoE usan `D4_SHIFT256_H64` (2,125 bits por peso, 17 bytes por 64 valores), los tensores sensibles usan `E8_H64` (4,125 bpw) mediante retículos E8 y D4, la tabla de embeddings usa `MXFP8_G32` (8,25 bpw, un float de 8 bits con escala compartida por cada 32 valores) y las layer norms se mantienen en `FP32_RAW`. Además, un término `k_proj.bias` se calcula analíticamente en el lado de la consulta en lugar de almacenarse, y se añaden attention sinks por cabeza para que cada cabeza pueda atender a "nada" en lugar de repartir peso sobre tokens reales. El autor indica que el empaquetado se ejecutó en GPU en la nube y que las comprobaciones de SQNR se hicieron en CPU.

## Capacidades

- Generación de texto autoregresiva; el checkpoint base es solo texto, sin visión, audio ni imagen.
- Razonamiento y matemáticas heredados del modelo base `openai/gpt-oss-20b` (no se publican evaluaciones específicas de esta versión cuantizada).
- Generación de código y soporte de tool calling / function calling, heredados del modelo base.
- Capacidad de agente y razonamiento multi-paso, heredada del modelo base.
- Contexto objetivo de 32768 tokens (no verificado en tiempo de ejecución).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo "thinking" explícito ni etiquetas think en esta ficha.

## Casos de uso

- Prototipado en GPU de 8 GiB: el caso de uso declarado por el autor es ejecutar un modelo de clase 20B en una GPU con 8 GiB de VRAM y 31 GiB de RAM de sistema, útil para desarrolladores que quieren experimentar con un MoE grande sin acceso a A100/H100.
- Evaluación de esquemas de cuantización: el repositorio sirve como banco de pruebas para medir SQNR y perplejidad de codecs de retículos (E8, D4) frente a cuantizaciones estándar como GPTQ o AWQ.
- Investigación sobre attention sinks y sesgos analíticos: la inclusión de attention sinks por cabeza y del `k_proj.bias` calculado analíticamente permite estudiar su efecto en la estabilidad de la atención con contexto largo.
- Generación de texto offline en portátiles: con 5,87 GiB de archivo y 31 GiB de RAM de sistema, encaja en estaciones de trabajo modestas para tareas de resumen o generación de texto sin conexión.
- Integración en pipelines de CI para validación de formatos: el repositorio incluye `SHA256SUMS`, CRC-32 y recibos de verificación (`stage2_sqnr_receipt.json`), lo que permite automatizar comprobaciones de integridad en un pipeline.
- Base para destilación o ajuste fino posterior: al conservar la licencia Apache 2.0 y el modelo base identificado, puede usarse como punto de partida para experimentos de fine-tuning una vez validado el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de dequantización zero-shot en CPU:

| Metrica | Valor |
|---|---|
| SQNR minimo (5 tensores no escalares, todos los codecs activos) | 9,9880 dB (suelo calibrado >= 8,0 dB) |
| SQNR medio solo cuantizados (sin FP32_RAW) | 17,3730 dB (suelo calibrado >= 12,50 dB) |
| SQNR minimo FP32_RAW (exactitud) | 99,0000 dB (>= 60 dB) |
| Perplejidad del modelo completo | no medida |
| Precisión end-to-end | no medida |
| Velocidad de decodificación | no registrada |
| Energía por token / tokens por julio | no registrado (telemetría NVML ausente) |

## Requisitos de hardware

- VRAM objetivo: 8 GiB (presupuesto declarado por el autor; el ajuste real en GPU no está verificado).
- RAM de sistema objetivo: 31 GiB.
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB como objetivo de la evaluación Stage-3 pendiente; no se especifican modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, según el diseño, en tarjetas de 8 GiB (por ejemplo, gama RTX 3060 Ti / 4060 / 3070), aunque sin verificación empírica publicada.
- Opciones de despliegue: requiere un runtime CUDA que entienda el formato `.slqw` (`library_name: custom-cuda`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato no es GGUF ni safetensors.
- Latencia y throughput: no disponibles (no registrados).
- Modo de KV cache objetivo: `nvfp4`, 32768 tokens, marcado como no verificado en Stage-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `ahrazzle/siligptoss-20b-v2` | 20B MoE (32 expertos, top-4) | 32768 (no verificado) | `.slqw` v5, 5,87 GiB | Apache 2.0 | Solo texto; runtime CUDA propietario; sin benchmarks de precisión |
| `openai/gpt-oss-20b` (base) | 20B MoE | no disponible en esta ficha | safetensors | Apache 2.0 | Pesos originales sin comprimir; requiere más VRAM |
| Cuantizaciones GGUF de gpt-oss-20b (p. ej. Q4_K_M) | 20B MoE | depende del runtime | GGUF | Apache 2.0 | Compatibles con llama.cpp/Ollama; ampliamente soportadas |
| Cuantizaciones AWQ/GPTQ de gpt-oss-20b | 20B MoE | depende del runtime | safetensors cuantizado | Apache 2.0 | Compatibles con vLLM/TGI; ecosistema maduro |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Calidad no verificada: perplejidad, precisión end-to-end y comportamiento real en 8 GiB de VRAM no se han medido; el SQNR mínimo de 9,9880 dB indica pérdida de precisión notable en algunos tensores.
- Formato propietario: `.slqw v5` exige un runtime CUDA específico; no es compatible con las herramientas estándar (llama.cpp, vLLM, TGI, Ollama).
- Contexto no verificado: los 32768 tokens y el modo KV `nvfp4` están marcados como no verificados en Stage-2.
- Solo texto: el checkpoint upstream es text-only; no hay visión, audio ni multimodalidad.
- Idiomas no documentados: la model card no especifica cobertura lingüística.
- Telemetría energética ausente: no hay mediciones de potencia, energía por token ni tokens por julio; el estado se declara `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt` junto al binario.
- Repositorio de bajo uso: 111 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de funcionamiento en producción.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la cuantización agresiva (2,125 bpw en tensores MLP/MoE).

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/siligptoss-20b-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia upstream: https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/LICENSE
- Commit fijado del modelo base: `6cee5e81ee83917806bbde320786a8fb61efebee`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

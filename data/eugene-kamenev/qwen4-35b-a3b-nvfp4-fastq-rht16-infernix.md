# eugene-kamenev/Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix es un artefacto cuantizado en formato Infernix v3 del modelo multimodal Qwen4-35B-A3B, publicado por el usuario eugene-kamenev. Se trata de una conversión de RadixArk/Qwen4-35B-A3B-NVFP4 (a su vez derivado cuantizado del original Qwen/Qwen4-35B-A3B) mediante la receta `qwen4_35b_a3b_fastq_rht16`, diseñada específicamente para inferencia en una única GPU NVIDIA Blackwell o en un DGX Spark GB10 (`sm_121a`).

El modelo es de tipo MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Incluye componentes de texto, visión y un drafter MTP (Multi-Token Prediction), además de cabezales de propuesta y cribado de baja precisión. Su relevancia radica en que empaqueta un modelo multimodal de gran contexto (hasta 1.048.576 tokens nativos) en un formato optimizado para memoria unificada de GB10, con cuantización NVFP4 en expertos y proyecciones, y decodificación especulativa integrada.

El artefacto está pensado exclusivamente para el motor Infernix-dgx-spark-gb10 en un commit concreto o posterior, por lo que no es portable a otros runtimes estándar como vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con MTP drafter y cabezales de propuesta/cribado |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), según nomenclatura A3B |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 recomendados en configuración de servicio |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, proyecciones GDN), q8_g32_fp16, q4_g64_fp16, q2_g64_fp16 (cabezales), bf16/fp32 (encoder de visión, normas y routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Infernix v3 (`.infernix`) + volumen n-gram complementario (`.ngram`, fp8_e4m3fn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal con 40 capas y 256 expertos por capa enrutados. El artefacto incluye tres componentes diferenciados: texto, visión y MTP. Las proyecciones de entrada GDN (query/key/value/z) se cuantizan en NVFP4, con rotación RHT-16 en las capas externas (0-11 y 28-39) y NVFP4 estándar en las capas intermedias (12-27). Los expertos enrutados usan `nvfp4_mul` y pueden residir en memoria unificada del GB10 con `INFERNIX_EXPERTS_ON_GPU=1`. Los mixers de hiperconexión, proyecciones QSA y la cabeza LM se mantienen en q8_g32_fp16, mientras que el encoder de visión, las normas y los routers se conservan en bf16/fp32.

El artefacto incorpora pesos MTP en BF16 con fecha 12/07/2026 y un tokenizador/chat template sincronizados desde el commit `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` del modelo original. La decodificación especulativa se apoya en el drafter MTP, un volumen n-gram PLE de 160.003.584 filas en fp8_e4m3fn y cabezales de cribado de 2 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto multimodal (entrada imagen + texto, salida texto).
- Razonamiento con modo thinking: el artefacto preserva las etiquetas think y admite `--reasoning-effort high` y `--reasoning-loop conclude`.
- Decodificación especulativa con drafter MTP y borrador n-gram (hasta 31 tokens de borrador, coincidencia mínima de 8).
- Cribado de cabezales LM con cabezales de propuesta de 4 bits y cribado de 2 bits.
- Soporte de contexto largo: hasta 1.048.576 tokens nativos, con capacidad KV configurable (por ejemplo, 524.288).
- Concurrencia de hasta 8 peticiones simultáneas en la configuración de referencia.
- Capacidad de visión integrada mediante encoder preservado en bf16.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el modelo puede analizar contratos, informes o expedientes de cientos de miles de tokens combinando texto y capturas, gracias a su contexto nativo de 1.048.576 tokens y a la capacidad KV configurable.
- Asistente multimodal en estación de trabajo GB10: despliegue local en un DGX Spark para consultas sobre capturas de pantalla, diagramas técnicos o fotografías con razonamiento de alta exigencia (`--reasoning-effort high`).
- Generación de código asistida con contexto de repositorio extenso: el contexto de 262.144 tokens recomendado permite incluir múltiples ficheros y documentación en una sola ventana, con decodificación especulativa para reducir latencia.
- Análisis de imágenes técnicas en entornos aislados: al ejecutarse en hardware local sin dependencia de la nube, es adecuado para inspección de planos, radiografías industriales o capturas de instrumentación donde no se permite enviar datos fuera.
- Servicio de inferencia concurrente de baja latencia: con hasta 8 peticiones simultáneas y throughput de generación medido entre 151 y 291 tokens por segundo según concurrencia, es viable como backend de una aplicación interna de chat multimodal.
- Evaluación comparativa de cuantización NVFP4: el artefacto sirve como referencia reproducible para medir el impacto de la receta `qwen4_35b_a3b_fastq_rht16` frente al modelo base en tareas de razonamiento y visión.
- Prototipado de pipelines con decodificación especulativa: útil para investigar el rendimiento de MTP y borradores n-gram en hardware Blackwell antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia con `llama-benchy` en DGX Spark GB10 (`sm_121a`):

| Test | c | pp t/s | tg t/s | TTFT (ms) | Total (ms) | Tokens |
|---|---:|---:|---:|---:|---:|---:|
| pp2048 tg128 @ d0 | c1 | 5.950 | 167,6 | 344 | 1.102 | 2048+128 |
| pp2048 tg128 @ d0 | c2 | 5.529 | 227,3 | 684 | 1.749 | 2048+128 |
| pp2048 tg128 @ d0 | c4 | 5.643 | 266,8 | 1.316 | 3.025 | 2048+128 |
| pp2048 tg128 @ d4096 | c1 | 6.562 | 151,7 | 936 | 1.773 | 2048+128 |
| pp2048 tg128 @ d4096 | c2 | 5.857 | 214,9 | 1.916 | 3.079 | 2048+128 |
| pp2048 tg128 @ d4096 | c4 | 5.966 | 291,1 | 3.725 | 5.348 | 2048+128 |
| pp2048 tg128 @ d8192 | c1 | 6.276 | 161,8 | 1.632 | 2.417 | 2048+128 |
| pp2048 tg128 @ d8192 | c2 | 5.776 | 201,1 | 3.216 | 4.354 | 2048+128 |
| pp2048 tg128 @ d8192 | c4 | 5.803 | 286,6 | 6.415 | 8.117 | 2048+128 |

## Requisitos de hardware

- VRAM/memoria unificada: el fichero principal ocupa ~21,3 GiB y el volumen n-gram ~19,1 GiB, sumando más de 40 GiB en disco; el tamaño total del repositorio es de 66,1 GB. Con `INFERNIX_EXPERTS_ON_GPU=1` los expertos residen en memoria unificada del GB10.
- GPU recomendadas: NVIDIA DGX Spark GB10 (`sm_121a`) es el objetivo declarado; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de que el artefacto sea compatible con GPUs de consumo estándar, ya que depende de rutas OMMA W4A4 y de la memoria unificada de GB10.
- Opciones de despliegue: exclusivamente `infernix-serve` del repositorio eugene-kamenev/Infernix-dgx-spark-gb10 en el commit `6d602c9dad59ba0c8d512e74037da71bb6e37930` o posterior. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, TTFT entre 344 ms y 6.415 ms y generación entre 151,7 y 291,1 tokens por segundo, con concurrencia de 1 a 4 y contextos de 0 a 8.192 tokens.
- Configuración de referencia: `--kv-dtype int8`, `--expert-a4-activations`, `--vision`, `--spec mtp`, `--lm-head-draft`, `--prefill-chunk 16384`, `--kv-capacity 524288`, `--max-context 262144`, `--max-concurrency 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix | 35B totales / 3B activos | 1.048.576 nativos; 262.144 recomendados | Apache 2.0 | Infernix v3, solo GB10 | Cuantización NVFP4 con MTP y n-gram |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 (formato del autor) | Modelo base del que deriva este artefacto |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales | Modelo original sin cuantizar |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de motor: el artefacto solo funciona con Infernix-dgx-spark-gb10 en el commit `6d602c9dad59ba0c8d512e74037da71bb6e37930` o posterior; versiones anteriores rechazan `"model.ignore_merges": true` al arrancar.
- Hardware restringido: requiere NVIDIA Blackwell o DGX Spark GB10 (`sm_121a`); no hay rutas de despliegue alternativas documentadas.
- Tokenizador sensible: el artefacto preserva 201 tokens multibyte sin fusionar y entradas no NFC para tokenizar igual que tiktoken; cambios en el tokenizador pueden alterar resultados.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe, por lo que no se puede garantizar calidad fuera del idioma principal del modelo original.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de razonamiento que permitan acotar el riesgo.
- Sesgos: no disponibles; al ser una cuantización del modelo original, hereda los sesgos de este, pero no se documentan.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un motor concreto cuyo mantenimiento y soporte no están garantizados.
- Volumen n-gram adicional: el fichero `.ngram` de ~19,1 GiB es necesario para la decodificación especulativa con borrador n-gram; sin él se pierde esa ruta de aceleración.
- Estado del repositorio: 0 descargas y 4 likes en el momento de la consulta, lo que indica un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eugene-kamenev/Qwen4-35B-A3B-NVFP4-FastQ-RHT16-Infernix
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix para GB10: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Commit requerido del motor: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10/commit/6d602c9dad59ba0c8d512e74037da71bb6e37930
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# bearzi/Qwen3.8-Flash-Next-oQ2eL

## Resumen

Qwen3.8-Flash-Next-oQ2eL es una cuantización experimental del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario bearzi (yohann-bearzi) bajo el formato propietario oQeL de oMLX. Se trata de un checkpoint de 75.955 millones de parámetros totales que reduce el peso en disco a 104 GB mediante una combinación de expertos enrutados a 2 bits (oQeL) y el resto de capas en MLX affine 8 bits, manteniendo la tabla PLE en FP8 tomada de la versión oficial de Qwen. El objetivo es hacer viable la inferencia de un modelo de gran tamaño en Macs con Apple Silicon bajo condiciones de memoria muy ajustadas.

La relevancia de esta ficha es doble. Por un lado, documenta un proof of concept de interfaz de plugins de formato de cuantización para oMLX (release 4, tag `oqel-poc-r4`, plugin `omlx-oqel` 0.3.0). Por otro, advierte de que el checkpoint no es cargable con oMLX estándar, mlx-lm ni mlx-vlm: requiere un fork no upstream del runtime. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

La arquitectura subyacente es la del modelo base Qwen3.8-Flash-Next, del que esta ficha no dispone de especificaciones detalladas más allá de lo que revela la model card: capas MoE con expertos enrutados, una capa MTP (multi-token prediction) y una tabla PLE. La licencia aplicada es qwen-community-1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capa MTP; detalles completos del modelo base no disponibles |
| Parametros totales | 75.955.152.659 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a 2 bits (oQeL, grupos de 16 pesos con escala E2M5 y escala bfloat16 por fila); resto de capas en MLX affine 8 bits; tabla PLE en FP8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0, license: other) |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repositorio | 104,1 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Runtime requerido | Fork de oMLX (tag `oqel-poc-r4`) + plugin `omlx-oqel` 0.3.0 |
| Descargas | 245 |
| Likes | 0 |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento nuevo: es una recompresión del modelo Qwen3.8-Flash-Next mediante oQ, el cuantizador de oMLX, en su modo oQe nivel 2. Las matrices gate, up y down de las capas MoE y de la capa MTP se almacenan a 2 bits sobre una tabla de 4 niveles ajustada a los propios expertos de este modelo, con grupos de 16 pesos, un byte de escala E2M5 por grupo y una escala bfloat16 por fila. El `group_size: 64` que aparece en `config.json` es la receta nominal de oQ y no lo lee el layout oQeL. El resto de capas replica la build oQ2e refinada (MLX affine 8 bits) y la tabla PLE se toma en FP8 de la tabla oficial de Qwen.

La release 4 del proof of concept no cambia fuente, calibración, plan de bits ni tabla PLE respecto a las releases 2 y 3; cambia el runtime y el plugin. Las novedades técnicas son: verificación por lotes VFAST con schedules `FormatLinear` por fila y tablas DATA por chip, recurrencia de commit parcial en GDN con atención causal corta de 3 filas hasta 256 claves, transformada de Hadamard `oQh` integrada con fusión de productores, hook de escritura `encode_layer` unificado y eliminación de la sincronización GPU en `left_padding` irregular. La decodificación se mide ahora en tokens/s del lado del servidor en lugar de fotogramas SSE/s.

## Capacidades

- Generación de texto autoregresiva mediante el runtime oMLX con API compatible con OpenAI en el puerto 8000.
- Decodificación especulativa con la capa MTP (multi-token prediction) activable mediante `mtp_enabled: true`.
- Verificación adaptativa multistream (1, 2 y 4 flujos) con schedules de verificación por lotes VFAST.
- Razonamiento y generación de código: la model card reporta métricas KL sobre documentos de código y prosa en inglés, lo que indica evaluación en ambos dominios.
- Descarga de la tabla PLE a SSD (`qwen4_ple_ssd_offload`) para liberar memoria unificada en equipos de 128 GB.
- Soporte de tool calling, function calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación de la model card se limita a código y prosa en inglés.

## Casos de uso

- Investigación sobre formatos de cuantización: el checkpoint sirve para validar la interfaz de plugins de oMLX y comparar la fidelidad de oQeL frente a oQ2e mediante la KL a BF16 reportada (0,10672 en código y 0,20079 en prosa para oQ2eL).
- Inferencia local en Mac de 128 GB: con `qwen4_ple_ssd_offload` activado, el modelo cabe en memoria unificada y se sirve con `omlx serve`, lo que permite experimentar con un modelo de 76.000 millones de parámetros en hardware de escritorio Apple Silicon.
- Evaluación de decodificación especulativa: la capa MTP y el verificador VFAST permiten medir aceptación de borradores (1,517 borradores aceptados por ciclo en M3 Ultra) y comparar estrategias de decodificación adaptativa.
- Pruebas de latencia y throughput en M3 Ultra: con 97,12 tokens/s en un flujo con MTP adaptativo y 1.320 tokens/s de prefill a 2k, el checkpoint es útil para caracterizar el rendimiento de kernels de cuantización en Apple Silicon.
- Desarrollo de kernels y plugins: el hook `encode_layer`, `OqhFormat` y `OqhAffineFormat` permiten a desarrolladores de oMLX probar transformadas de Hadamard y fusión de productores sobre un modelo real.
- Estudio de degradación por cuantización extrema: la comparación de KL entre oQ2eL y oQ2e cuantifica el coste de bajar los expertos a 2 bits, útil para decidir niveles de compresión en despliegues con restricciones de memoria.
- Reproducción de benchmarks de fidelidad: los documentos de 16.384 tokens de código y prosa en inglés permiten replicar la métrica KL(BF16 || cuantizado) por token sobre el vocabulario completo.

## Benchmarks y rendimiento

Datos medidos por el autor contra la build oQ2e del mismo origen, calibración, plan de bits y tabla PLE FP8. Las celdas de M5 Max figuran como no medidas en la model card.

| Metrica | oQ2eL | oQ2e |
|---|---|---|
| KL a BF16, codigo / prosa (M5 Max) | 0,10672 / 0,20079 | 0,13686 / 0,24361 |
| Borradores MTP aceptados por ciclo (32 prompts, M3 Ultra) | 1,517 [1,399; 1,651] | 1,402 [1,285; 1,533] |
| Decode tok/s, 1 / 2 / 4 flujos, MTP off, M3 Ultra | 79,83 / 65,70 / 48,86 | 79,59 / 65,19 / 47,98 |
| Decode tok/s, 1 / 2 / 4 flujos, MTP adaptativo, M3 Ultra | 97,12 / 72,20 / 45,14 | 98,76 / 71,95 / 44,23 |
| Prefill tok/s 2k / 8k, M3 Ultra | 1.320 / 1.446 | 1.319 / 1.442 |
| Time to first token, frio / caliente, M3 Ultra | 1,77 / 1,56 s | 1,77 / 1,56 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Mac con Apple Silicon y Python 3.11 a 3.13; el runtime es exclusivamente MLX, no hay soporte CUDA ni ROCm.
- Memoria unificada: en un Mac de 128 GB se recomienda mantener la tabla PLE en SSD con `qwen4_ple_ssd_offload: true`; el checkpoint ocupa 104,1 GB en disco.
- GPU recomendadas: M3 Ultra es la plataforma de referencia de todas las mediciones de velocidad; M5 Max solo dispone de medición de KL. No hay datos para M1, M2, M4 ni para GPUs NVIDIA o AMD.
- No cabe en GPUs de consumo tipo RTX 4090 por dos motivos: el runtime es MLX y el tamaño del checkpoint excede la VRAM de cualquier GPU consumer.
- Despliegue: fork de oMLX en la tag `oqel-poc-r4` más el plugin `omlx-oqel` 0.3.0, servido con `omlx serve --model-dir ./models` en el puerto 8000 con API compatible con OpenAI. oMLX estándar, llama.cpp, Ollama, vLLM y TGI no pueden cargar este checkpoint.
- Latencia y throughput en M3 Ultra: 97,12 tokens/s en un flujo con MTP adaptativo, 79,83 tokens/s con MTP desactivado, 1.320 tokens/s de prefill a 2k y 1,77 s hasta el primer token en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2eL (este) | 75.955 M | no disponible | 2 bits oQeL en expertos + 8 bits affine | qwen-community-1.0 | Fork oMLX `oqel-poc-r4` + plugin 0.3.0 | 245 descargas, experimental |
| Qwen3.8-Flash-Next-oQ2e | 75.955 M | no disponible | MLX affine 8 bits con expertos oQ2e | qwen-community-1.0 | oMLX estándar | Build de referencia del mismo autor |
| Qwen/Qwen3.8-Flash-Next (BF16) | 75.955 M | no disponible | BF16 | qwen-community-1.0 | oMLX, mlx-lm, mlx-vlm | Modelo base oficial |

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto del modelo base en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint experimental: requiere un fork no upstream de oMLX y el plugin `omlx-oqel` 0.3.0; oMLX estándar, mlx-lm y mlx-vlm no pueden cargarlo.
- El layout oQeL y los kernels del plugin pueden cambiar, y una versión posterior del plugin podría rechazar este checkpoint.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni GPUs de consumo.
- La cuantización a 2 bits de los expertos introduce degradación medible: KL a BF16 de 0,10672 en código y 0,20079 en prosa, superior a la de una cuantización de mayor precisión.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; la model card solo reporta métricas de fidelidad de cuantización, no de calidad generativa.
- Idiomas soportados no declarados; la evaluación se limita a código y prosa en inglés.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial, ya que se trata de una licencia comunitaria con posibles restricciones.
- En Macs de 128 GB es obligatorio descargar la tabla PLE a SSD para evitar fallos de memoria; sin esa configuración el modelo puede no cargar.
- El rendimiento solo está medido en M3 Ultra; no hay datos de latencia ni throughput en otras plataformas Apple Silicon.
- El número de descargas (245) y la ausencia de likes indican una adopción muy limitada, sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ2eL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build de referencia oQ2e: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ2e
- Fork de oMLX (tag `oqel-poc-r4`): https://github.com/yohann-bearzi/omlx
- Plugin omlx-oqel (v0.3.0): https://github.com/yohann-bearzi/omlx-oqel
- Licencia qwen-community-1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE

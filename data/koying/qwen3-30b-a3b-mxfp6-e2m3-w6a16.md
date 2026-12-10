# Koying/Qwen3-30B-A3B-MXFP6-E2M3-W6A16

## Resumen

Qwen3-30B-A3B-MXFP6-E2M3-W6A16 es una versión cuantizada del modelo Qwen3-30B-A3B de Alibaba Qwen, publicada por el usuario Koying. Se trata de una derivación que aplica cuantización MXFP6 E2M3 a los pesos (6 bits por valor, formato OCP Microskaling con bloques de 32 elementos y escalas E8M0) manteniendo las activaciones en 16 bits (W6A16). El objetivo declarado es servir como checkpoint de referencia para validar y reproducir el soporte nativo de MXFP6 para MoE en vLLM sobre GPUs AMD gfx950 (MI350/MI355).

El modelo hereda la arquitectura Qwen3 MoE del original: 30.500 millones de parámetros totales según la nomenclatura de Qwen (23.057.872.896 parámetros reales en safetensors), con aproximadamente 3.300 millones de parámetros activos por token. La cuantización reduce el peso de los pesos de 62,13 GiB en bf16 a 22,97 GiB, lo que facilita el despliegue en hardware con memoria limitada.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantización emergente (MXFP6) que permite reducir el tamaño del modelo a menos de la mitad sin pérdida medible de precisión en GSM8K; por otro, sirve como caso práctico de integración entre el ecosistema de cuantización de AMD (Quark) y el motor de inferencia vLLM sobre ROCm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parámetros totales | 23.057.872.896 (23,06 mil millones); nomenclatura comercial Qwen3-30B |
| Parámetros activos | Aproximadamente 3.300 millones (modelo A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso fija `--max-model-len 4096`) |
| Tipos de cuantización | MXFP6 E2M3 (W6A16): pesos en 6 bits con bloques de 32 elementos y escalas E8M0; activaciones en 16 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportado con AMD Quark 0.12) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer de tipo Mixture of Experts con 48 capas y 128 expertos por capa, de los cuales se activan 8 por token (más un experto compartido). Esta ficha no reentrena el modelo: parte del checkpoint bf16 oficial y aplica cuantización post-entrenamiento (PTQ) con AMD Quark 0.12 y transformers 5.24. No se utilizaron datos de calibración; el redondeo es round-to-nearest.

La innovación técnica principal es el formato MXFP6 E2M3: cada peso se representa con 6 bits (1 bit de signo, 2 de exponente, 3 de mantisa) y comparte una escala E8M0 por cada bloque de 32 elementos, siguiendo la especificación OCP Microskaling. Todas las capas lineales (proyecciones de atención y todos los expertos MoE) se cuantizan a MXFP6, excepto `embed_tokens`, `lm_head`, el router MoE (`mlp.gate`) y el gate del experto compartido, que permanecen en bf16. El autor renombró los routers en `quantization_config.exclude` de `model.layers.N.mlp.gate.linear` a `model.layers.N.mlp.gate` para que vLLM los mantenga en bf16; no se modificó ningún peso.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredadas del modelo base Qwen3-30B-A3B.
- Razonamiento matemático: el modelo base obtiene 0,889 en GSM8K 5-shot; esta versión cuantizada mantiene 0,895 (nativo) y 0,889 (emulación).
- Generación de código y soporte de tool calling: capacidades del Qwen3 original, no verificadas específicamente en esta cuantización.
- Modo thinking: el modelo base Qwen3 incorpora etiquetas think para razonamiento explícito; esta derivación no documenta cambios al respecto.
- Capacidades multilingües: no documentadas en esta ficha; dependen del modelo base.
- Inferencia nativa MXFP6 en GPUs AMD gfx950 (MI350/MI355) mediante `RocmMxfp6Experts`; en otras GPUs se usa la ruta de emulación (dequantize-to-bf16).

## Casos de uso

- Validación de soporte MXFP6 en vLLM: este checkpoint es el artefacto de referencia para reproducir el PR #73135 de vLLM y verificar que los expertos MoE se ejecutan nativamente en gfx950. Adecuado para equipos que integran ROCm en su stack.
- Despliegue de Qwen3-30B-A3B con memoria reducida: los 22,97 GiB de pesos frente a 62,13 GiB en bf16 permiten servir el modelo en GPUs con 32-48 GB de VRAM, algo inviable en bf16.
- Benchmarking de cuantización: sirve para medir la degradación (o ausencia de ella) de MXFP6 frente a bf16 en tareas de razonamiento matemático con el script oficial de GSM8K de vLLM.
- Investigación en formatos OCP MX: útil para estudiar el comportamiento de bloques de 32 elementos con escalas E8M0 en modelos MoE de gran tamaño.
- Inferencia en clústeres AMD MI350/MI355: aprovecha la ruta nativa de expertos MXFP6 para reducir el ancho de banda de memoria y el footprint del modelo en producción.
- Pruebas de compatibilidad de pipelines: permite verificar que el tokenizer, la configuración y el export de Quark funcionan con transformers y vLLM antes de cuantizar modelos propios.

## Benchmarks y rendimiento

Evaluación GSM8K, 5-shot, 1319 preguntas, script `tests/evals/gsm8k/gsm8k_eval.py` de vLLM, sobre 1x MI350X:

| Modelo | Precisión |
|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | 0,889 |
| Esta versión, nativa (vLLM #73135) | 0,895 |
| Esta versión, emulación | 0,889 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,97 GiB para los pesos en MXFP6 (frente a 62,13 GiB en bf16); hay que sumar la caché KV y el overhead del runtime.
- GPU recomendadas: AMD Instinct MI350 y MI355 (gfx950) para la ruta nativa MXFP6; otras GPUs AMD o NVIDIA funcionan mediante la ruta de emulación (`--moe-backend emulation`), que dequantiza a bf16 y por tanto requiere más memoria.
- GPU de consumo: no hay datos publicados sobre ejecución en RTX 4090 u otras consumer; la ruta de emulación en bf16 (62 GiB) no cabe en GPUs de 24 GB, y no se documenta soporte en llama.cpp u Ollama.
- Opciones de despliegue: vLLM con el PR #73135 (en versiones anteriores el checkpoint W6A16 MoE falla al cargar). Comando de ejemplo: `vllm serve Koying/Qwen3-30B-A3B-MXFP6-E2M3-W6A16 --max-model-len 4096`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B (bf16) | 30,5B totales / ~3,3B activos | No disponible | 0,889 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-MXFP6-E2M3-W6A16 (esta ficha) | 23,06B reales / ~3,3B activos | No disponible | 0,895 nativo / 0,889 emulación | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-30B-A3B (GPTQ, AWQ, GGUF) | Depende del formato | Depende | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otras cuantizaciones en la información proporcionada para una comparación cuantitativa completa.

## Limitaciones y advertencias

- Requiere una versión de vLLM con el PR #73135; en versiones anteriores el checkpoint no carga.
- La ruta nativa MXFP6 solo está disponible en GPUs AMD gfx950 (MI350/MI355); en el resto de hardware se usa emulación a bf16, con mayor consumo de memoria y sin las ventajas del formato.
- Solo se ha publicado evaluación en GSM8K; no hay datos de MMLU, HumanEval ni otras tareas que permitan descartar degradación en otros dominios.
- No se usó calibración en la cuantización (round-to-nearest puro), lo que puede afectar a capas sensibles no evaluadas.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3-30B-A3B; no se documentan mitigaciones adicionales.
- Idiomas soportados no documentados en esta ficha; dependen del modelo base.
- Licencia Apache 2.0, igual que el modelo base; permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Koying/Qwen3-30B-A3B-MXFP6-E2M3-W6A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE
- PR de vLLM con soporte MXFP6 MoE: https://github.com/vllm-project/vllm/pull/73135
- Issue relacionada de vLLM: https://github.com/vllm-project/vllm/issues/73134
- Documentación de AMD Quark: https://quark.docs.amd.com/

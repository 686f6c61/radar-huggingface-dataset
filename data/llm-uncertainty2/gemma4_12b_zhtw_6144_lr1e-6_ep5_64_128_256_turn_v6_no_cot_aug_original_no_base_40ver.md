# LLM-Uncertainty2/gemma4_12B_zhtw_6144_lr1e-6_ep5_64_128_256_turn_v6_no_cot_aug_original_no_base_40ver

## Resumen

El modelo `gemma4_12B_zhtw_6144_lr1e-6_ep5_64_128_256_turn_v6_no_cot_aug_original_no_base_40ver` es un adaptador LoRA (PEFT) entrenado sobre `google/gemma-4-12B-it`, el modelo instructivo de 12.000 millones de parámetros de Google. Lo publica el usuario `LLM-Uncertainty2` y su propósito declarado, a partir del nombre y de los conjuntos de datos empleados, es el ajuste fino orientado a conversaciones multi-turno con herramientas (tool calling) y a la gestión de incertidumbre en escenarios con funciones ausentes o parámetros irrelevantes.

El adaptador se ha entrenado con LLaMA-Factory sobre ocho datasets pre-tokenizados que combinan ejemplos de tool calling, casos de función ausente o parámetro faltante, y variantes con y sin cadena de pensamiento (etiquetas think). El resultado reportado en la model card es una pérdida de validación de 0,4544 tras cinco épocas, con un total de 1.045 pasos de entrenamiento y un batch efectivo de 256.

La relevancia del modelo es acotada: se trata de un experimento de investigación sobre calibración de incertidumbre en agentes conversacionales, con licencia "other" y sin benchmarks públicos declarados. El repositorio ocupa 88,2 GB, lo que sugiere que incluye pesos fusionados o checkpoints intermedios además del adaptador, y no está pensado como un modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con adaptador LoRA sobre el modelo base |
| Parámetros totales | 12.000 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Gemma 4 admite contexto largo; el valor exacto no se especifica) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | other (hereda las restricciones de Gemma; revisar términos de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-12B-it`, un transformer decoder-only de 12.000 millones de parámetros con atención causal estándar. El ajuste se realiza mediante LoRA con PEFT 0.18.1 y LLaMA-Factory, con `learning_rate` de 1e-6, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8), scheduler coseno con 50 pasos de warmup, batch de 1 con acumulación de gradiente de 256 (batch efectivo 256) y 5 épocas completas (1.045 pasos).

Los datos de entrenamiento son ocho datasets pre-tokenizados construidos a partir de Gemma 4 12B IT, con nombres que indican su contenido: `apigen_gptossver_id_to_str_simple_thinking500_only`, `no_cot_irrelevance_simple_cot`, `6144no_cot_miss_func_gemma_simple_cot_filter_tool_after_turn`, `6144no_cot_miss_func_gemma_simple_cot_filter_tool_before`, `6144no_cot_miss_para_gemma_simple_cot_filter_tool_turn`, `6144miss_func_before_gemma_dup_800_to1_truncated`, `6144miss_func_after_gemma_dup_simple_cot_800_filter_tool_turn` y `6144miss_para_gemma_dup_simple_cot_filter_tool_800_turn`. Estos nombres apuntan a un corpus sintético centrado en tool calling con funciones ausentes o parámetros faltantes, con y sin razonamiento explícito. No se documenta el número total de tokens ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base Gemma 4 12B IT.
- Tool calling y function calling, con énfasis en escenarios donde falta una función o un parámetro (según los nombres de los datasets).
- Razonamiento con y sin cadena de pensamiento (etiquetas think), entrenado explícitamente en ambas variantes.
- Manejo de incertidumbre y casos de irrelevancia en conversaciones con herramientas.
- Capacidades multilingües: no documentadas en la model card; heredadas del modelo base, pero sin verificación.
- No se documentan capacidades de visión, audio ni agentes autónomos de largo horizonte.

## Casos de uso

- Investigación en calibración de incertidumbre: el adaptador está entrenado para responder cuando falta una función o un parámetro en una llamada a herramienta, lo que permite estudiar cómo el modelo expresa incertidumbre en lugar de alucinar argumentos.
- Evaluación de agentes con tool calling en entornos controlados: útil para probar pipelines de function calling donde se inyectan fallos deliberados (función ausente, parámetro faltante) y se mide la respuesta del modelo.
- Experimentos de ablación sobre cadena de pensamiento: al haberse entrenado con y sin etiquetas think, sirve para comparar el efecto del razonamiento explícito en tareas de selección de herramientas.
- Generación de datos sintéticos de conversación multi-turno: el modelo puede producir diálogos con estructura de llamadas a herramientas para aumentar datasets de entrenamiento.
- Prototipado de asistentes conversacionales con herramientas: sobre el modelo base Gemma 4 12B IT, el adaptador ajusta el comportamiento en escenarios de herramientas, útil para demos internas.
- Estudio de pérdida de validación y sobreajuste: la curva de entrenamiento publicada (de 1,0276 a 0,4544) permite analizar dinámicas de ajuste fino con LoRA en modelos de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card está vacío y el único dato de evaluación es la pérdida de validación final de 0,4544.

| Métrica | Valor |
|---|---|
| Pérdida de validación final | 0,4544 |
| Pérdida de entrenamiento final | 0,3445 |
| Pasos totales | 1.045 |
| Épocas | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 12B requiere aproximadamente 24 GB en FP16, 12-14 GB en cuantización de 8 bits y 7-8 GB en 4 bits. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 ajustado o cuantización 8 bits; RTX 3090/4080 para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización 8/4 bits y en RTX 3090 con 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (con soporte de LoRA), TGI, llama.cpp/Ollama si se fusionan y convierten los pesos a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (Gemma 4 12B IT + LoRA) | 12B | No disponible | other | Hugging Face, 12 descargas |
| google/gemma-4-12B-it | 12B | No disponible | Gemma terms | Hugging Face, ampliamente disponible |
| Mistral 7B Instruct | 7B | 32k | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 license | Hugging Face |

No se dispone de benchmarks que permitan comparar el rendimiento de este adaptador con las alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al heredar el modelo base Gemma, arrastra los sesgos de este, no evaluados en el adaptador.
- Riesgo de alucinación: el ajuste se centra en incertidumbre y funciones ausentes, pero no hay evaluación que confirme una reducción de alucinaciones en producción.
- Limitaciones de contexto e idioma: no se especifican; el adaptador se entrenó con datos pre-tokenizados cuyo idioma no se declara.
- Licencia "other": hereda las restricciones de Gemma de Google; es necesario revisar los términos antes de cualquier uso comercial.
- El repositorio de 88,2 GB y la ausencia de benchmarks y de documentación de uso previsto hacen desaconsejable su uso en producción sin una evaluación propia.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed").
- El nombre del modelo incluye referencias a versiones y parámetros internos que no se explican; la reproducibilidad del entrenamiento no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/LLM-Uncertainty2/gemma4_12B_zhtw_6144_lr1e-6_ep5_64_128_256_turn_v6_no_cot_aug_original_no_base_40ver
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- PEFT: https://github.com/huggingface/peft
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Transformers: https://github.com/huggingface/transformers

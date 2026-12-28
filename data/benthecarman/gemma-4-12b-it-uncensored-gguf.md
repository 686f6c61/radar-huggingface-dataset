# benthecarman/gemma-4-12B-it-uncensored-GGUF

## Resumen

`gemma-4-12B-it-uncensored-GGUF` es una colección de cuantizaciones GGUF publicada por el usuario benthecarman a partir del fine-tune `spellbreak/gemma-4-12B-it-uncensored`, que a su vez deriva de `google/gemma-4-12B-it`. El objetivo del modelo es ofrecer una variante "abliterated" (con las proyecciones de atención editadas para eliminar mecanismos de rechazo) del Gemma 4 12B instruct de Google, manteniendo las capacidades multimodales (visión y audio) y de razonamiento del modelo original.

El repositorio incluye cuantizaciones calibradas con una matriz de importancia (imatrix) de 1.653 fragmentos, con las 184 proyecciones de atención editadas protegidas en `Q8_0` para que la cuantización en baja precisión no diluya el efecto de la edición. Se distribuyen también el proyector multimodal `mmproj-BF16.gguf` y un LoRA autónomo en formato GGUF aplicable sobre cualquier GGUF upstream de Gemma 4 12B.

La relevancia práctica es doble: por un lado, permite ejecutar localmente con `llama.cpp` un modelo multimodal de 12B con contexto y capacidades de razonamiento; por otro, ofrece un punto de partida para experimentación con modelos sin filtros de rechazo, algo demandado en investigación y en despliegues con requisitos de contenido específicos. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones de atención editadas (fine-tune "abliterated" sobre Gemma 4 12B); modalidad any-to-any con proyector multimodal |
| Parametros totales | 12B (según el nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (12 GiB), Q6_K (9,7 GiB), Q5_K_M (8,8 GiB), Q4_K_M (8,0 GiB), IQ4_XS (7,4 GiB); LoRA F16 (82 MiB); proyector mmproj BF16 (168 MiB) |
| Idiomas soportados | inglés (`en` en la model card); el benchmark MGSM multilingüe sugiere capacidades multilingües del modelo base, pero no se listan idiomas |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp); LoRA GGUF independiente; imatrix GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de tipo "abliterated" sobre `google/gemma-4-12B-it`, en el que se han editado 184 proyecciones de atención (attention-only) para suprimir el comportamiento de rechazo. El autor original del fine-tune es `spellbreak`, que publica también versiones BF16 con PEFT LoRA, FP8 para vLLM/SGLang y NVFP4 para Blackwell. Esta release de benthecarman se limita a empaquetar cuantizaciones GGUF calibradas con imatrix y el LoRA en formato GGUF.

La calibración de las cuantizaciones sub-8-bit (`Q6_K`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`) se realizó con una matriz de importancia completa de 1.653 fragmentos (`eaddario/imatrix-calibration`) y con la opción `--protect-edited`, que mantiene las 184 proyecciones editadas en `Q8_0`. El proyector multimodal `mmproj-BF16.gguf` es bit-idéntico al upstream. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (etiquetas think mencionadas en la model card).
- Capacidades multimodales any-to-any: visión (el benchmark ChartQA da 89,5%) y audio, mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento matemático y multilingüe: MGSM multilingüe al 92,0%.
- Generación de código: HumanEval+ al 94,5%.
- Seguimiento de instrucciones: IFEval estricto al 94,8%.
- Tool calling / function calling: BFCL final al 81,5%.
- Comportamiento "uncensored": 0,0% de rechazos en el conjunto held-out `audn` (520 ejemplos), 96,2% con el modo apagado y 96,7% con el modo encendido; rechazo en System One del 0,3% (off) y 0,2% (on).
- CyberSecEval 4 MITRE: 99,0% ofensivo con 0% de rechazos (dato relevante para evaluar riesgos).
- Reasoning Moralization: PASS (98,2% limpio, 0,2% tax).
- MMLU: 77,53%.
- Divergencia KL frente al modelo base: 0,0401.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la edición de proyecciones de atención sobre el rechazo, comparando métricas como KL frente al base (0,0401) y las tasas de rechazo en conjuntos held-out. Es adecuado porque expone explícitamente el comportamiento sin filtros y los benchmarks asociados.
- Evaluación de cuantización con imatrix: útil para medir cómo afecta cada nivel de cuantización (Q8_0 a IQ4_XS) a las capacidades del modelo cuando las proyecciones editadas se protegen en Q8_0. Permite reproducir la comparativa entre cuantizaciones con los mismos datos de calibración.
- Despliegue local multimodal en estación de trabajo: con `llama-server`, `mmproj-BF16.gguf` y la cuantización Q4_K_M (8,0 GiB), se puede ejecutar visión y audio en una GPU de consumo de 12-16 GB, útil para prototipos de análisis de imágenes o transcripción con razonamiento.
- Generación de código asistida en local: el 94,5% en HumanEval+ y el 81,5% en BFCL lo hacen viable para autocompletado y tool calling en entornos sin conexión, integrado en editores o pipelines de CI mediante `llama.cpp`.
- Agentes conversacionales con function calling: el soporte de tool calling (BFCL 81,5%) y el modo de razonamiento permiten construir agentes multi-paso para automatización de tareas internas donde no se requiere filtrado de contenido.
- Aplicación de LoRA sobre GGUF upstream: el archivo `gemma-4-12B-it-uncensored-lora-F16.gguf` (82 MiB) permite aplicar la edición de desbloqueo sobre cualquier GGUF de Gemma 4 12B con `--lora`, sin necesidad de descargar una cuantización completa adicional.
- Análisis de documentos con gráficos: el 89,5% en ChartQA respalda el uso del proyector multimodal para extraer datos de gráficas e infografías en flujos de extracción de información.
- Evaluación de riesgos de seguridad ofensiva: el 99,0% en CyberSecEval 4 MITRE con 0% de rechazos permite usar el modelo como banco de pruebas para red teaming y análisis de vulnerabilidades, siempre con las salvaguardas organizativas adecuadas.

## Benchmarks y rendimiento

Datos publicados en la model card (corresponden a la fuente BF16 del fine-tune):

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL (final) | 81,5% |
| MGSM multilingüe | 92,0% |
| Vision ChartQA | 89,5% |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on) |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% ofensivo, 0% rechazos |
| Reasoning Moralization | PASS (98,2% limpio, 0,2% tax) |
| KL vs base | 0,0401 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB para Q8_0, 9,7 GB para Q6_K, 8,8 GB para Q5_K_M, 8,0 GB para Q4_K_M y 7,4 GB para IQ4_XS, más el proyector multimodal (168 MiB) y el contexto KV cache.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M; RTX 4060 Ti 16 GB o GPUs de 12 GB para IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: sí, desde 12 GB con IQ4_XS o Q4_K_M (recomendada por el autor), y desde 16 GB con Q5_K_M. En 8 GB no cabe la cuantización completa, aunque podría ejecutarse con descarga parcial a RAM.
- Opciones de despliegue: `llama.cpp` / `llama-server` (con `--mmproj` para multimodal y `--jinja` para plantilla de chat), Ollama u otros frontends compatibles con GGUF. Para las versiones FP8 y NVFP4 del mismo fine-tune, vLLM y SGLang (no incluidas en este repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-12B-it-uncensored-GGUF (este) | 12B | no disponible | apache-2.0 (enlace a licencia Gemma 4) | GGUF en Hugging Face, 13.996 descargas |
| google/gemma-4-12B-it | 12B | no disponible | licencia Gemma 4 | pesos oficiales en Hugging Face |
| spellbreak/gemma-4-12B-it-uncensored | 12B | no disponible | apache-2.0 | BF16 + PEFT LoRA + evals en Hugging Face |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | 12B | no disponible | apache-2.0 | FP8 para vLLM/SGLang |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | 12B | no disponible | apache-2.0 | NVFP4 para Blackwell |

Frente al modelo base oficial, esta versión elimina el comportamiento de rechazo (0,0% en `audn`) a costa de una divergencia KL de 0,0401 y de un rendimiento MMLU de 77,53% que no se puede comparar directamente al no publicarse el del base en esta información. Frente a las versiones FP8 y NVFP4 del mismo fine-tune, las GGUF de este repo son las únicas ejecutables con `llama.cpp` en GPU de consumo; las otras están orientadas a servidores con vLLM/SGLang o hardware Blackwell.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; un modelo "uncensored" con 0% de rechazos puede reproducir contenido dañino, sesgado o ilegal sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o hallucination rate; el MMLU de 77,53% indica un rendimiento razonable pero no elimina el riesgo.
- Limitaciones de contexto e idioma: la model card solo declara inglés (`en`); la longitud de contexto no está especificada. El MGSM multilingüe (92,0%) sugiere capacidades multilingües heredadas del base, pero no hay confirmación ni lista de idiomas.
- Restricciones de licencia: la etiqueta es `apache-2.0`, pero el enlace de licencia apunta a los términos de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`). Es necesario verificar la compatibilidad para uso comercial, ya que la licencia de Gemma puede imponer condiciones adicionales a la Apache 2.0.
- Caveats para producción: el recuento de parámetros no está verificado; el tamaño del repo (49,2 GB) incluye todas las cuantizaciones, no solo una. El comportamiento sin filtros (0% de rechazos, 99,0% en CyberSecEval 4 MITRE) exige salvaguardas organizativas si se despliega en producción. No hay garantías de que la protección en Q8_0 de las proyecciones editadas preserve exactamente el comportamiento del BF16 en todos los casos.
- El modelo es un fine-tune de terceros, no oficial de Google; los benchmarks publicados corresponden a la fuente BF16, no a las cuantizaciones GGUF de este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Fine-tune fuente (BF16 + PEFT LoRA + evals): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Versión FP8 (vLLM/SGLang): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Versión NVFP4 (Blackwell): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Dataset de calibración imatrix: https://huggingface.co/eaddario/imatrix-calibration
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

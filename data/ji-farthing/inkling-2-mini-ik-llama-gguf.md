# ji-farthing/Inkling-2-Mini-ik-llama-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Thinking Machines, distribuido originalmente en Hugging Face bajo licencia Apache 2.0. Esta ficha concreta no contiene el modelo original, sino una colección de cuantizaciones GGUF preparadas por el usuario ji-farthing para el runtime ik_llama.cpp, con el objetivo de hacer viable su despliegue en hardware de consumo y estaciones de trabajo con VRAM limitada.

El repositorio incluye ocho cuantizaciones del checkpoint base (desde NVFP4-FP8B128 de 19 GB hasta IQ1_KT de 6,8 GB), además de dos borradores DFlash2 para decodificación especulativa. Según los datos de la model card, el modelo cuenta con 26 070 millones de parámetros en los ficheros GGUF, aunque la información de safetensors reporta 494,98 millones de parámetros totales, discrepancia que conviene verificar contra el repositorio base.

La relevancia de esta ficha es práctica: permite ejecutar un modelo MoE de gran tamaño en GPUs de consumo mediante cuantización agresiva y decodificación especulativa, con métricas de calidad (KLD, same-top, PPL) publicadas para cada nivel de compresión. No obstante, requiere un runtime específico (ik_llama.cpp) y no es compatible con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; pesos con expertos enrutados en NVFP4/MXFP8 en el checkpoint original |
| Parametros totales | 26,07 mil millones (según BPW de ik_llama.cpp); 494.983.424 según safetensors del repo (dato discrepante, verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de la model card con `-c 65536`) |
| Tipos de cuantizacion | NVFP4-FP8B128, IQ4_KS, IQ4_KT, IQ3_KS, IQ3_KT, IQ2_KS, IQ2_KT, IQ1_KT; borradores DFlash2 en BF16 e IQ4_KS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo para ik_llama.cpp); checkpoint original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, según se deduce de la receta de cuantización publicada: las capas 0-19 contienen expertos enrutados que en el checkpoint de release están en NVFP4 (`NVFP4_KS` en la conversión), mientras que las capas 20-23 usan MXFP8 (`F8_E4M3_B128`). El resto de tensores permanece en BF16 y F32. La model card menciona además un "vision tower" que no está incluido en estas conversiones, por lo que el modelo original parece ser multimodal aunque esta distribución es solo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta el proceso de cuantización: el fichero NVFP4-FP8B128 es una conversión directa del checkpoint de release (commit `ed40e7da`) sin recuantizar, y las otras siete cuantizaciones se generaron con `llama-quantize --allow-requantize --imatrix inkling2-mini-r1.imatrix` usando la mezcla por defecto de ik_llama.cpp para cada tipo. Se incluye un borrador DFlash2 (block-diffusion) para decodificación especulativa, con verificación por el modelo objetivo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno, con soporte de plantilla de chat vía `--jinja`.
- Procesamiento de contexto largo: el ejemplo oficial usa 65 536 tokens.
- Decodificación especulativa mediante borradores DFlash2, con ganancias medidas de hasta ~64 % en throughput de decodificación.
- Capacidad multimodal (vision tower) presente en el modelo base, pero **no incluida** en estas conversiones GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estación de trabajo con GPU de consumo: usar IQ4_KS (14,5 GB) o IQ4_KT (13,7 GB) permite cargar el modelo completo en GPUs de 16-24 GB con `-ngl 99 -fa on`, manteniendo un KLD de 0,0090-0,0128 frente al BF16.
- Servidor de chat con contexto largo: con `-c 65536` y `--jinja` se puede ofrecer un endpoint conversacional compatible con la API de OpenAI (tag `endpoints_compatible`) para asistentes que necesiten arrastrar historial extenso.
- Inferencia con offload de expertos a RAM: en equipos con VRAM insuficiente, `-ot exps=CPU` mantiene los expertos enrutados en memoria del sistema y solo los tensores densos en GPU, permitiendo ejecutar incluso la variante NVFP4 de 19 GB en GPUs de 12-16 GB.
- Aceleración de decodificación en producción interactiva: combinar el objetivo NVFP4-FP8B128 con el borrador DFlash2 IQ4_KS (332 MB) eleva el throughput de 32,2 a 52,9 t/s en GSM8K, útil para asistentes de código o extracción de datos donde la latencia importa.
- Evaluación de calidad por nivel de compresión: los datos de KLD, same-top y PPL permiten elegir la cuantización según el presupuesto de VRAM y la tolerancia a degradación, por ejemplo IQ3_KS (12 GB, KLD 0,0247) para prototipos y IQ4_KS para producción.
- Investigación sobre decodificación especulativa: el par objetivo+DFlash2 sirve como banco de pruebas reproducible para medir tokens por ronda y velocidad en distintos tipos de prompt (código, extracción, narrativa).
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de copyleft, siempre que se respete la atribución.

## Benchmarks y rendimiento

Métricas de calidad de cuantización publicadas por el autor (KLD y same-top frente al checkpoint BF16 en transformers, sobre 16 × 512 tokens de wikitext-2; PPL BF16 de referencia: 8,205):

| Fichero | Tamano | BPW | KLD | Same top | PPL |
|---|---:|---:|---:|---:|---:|
| NVFP4-FP8B128 | 19,0 GB | 5,83 | 0,0024 | 97,8 % | 8,201 |
| IQ4_KS (v2) | 14,5 GB | 4,45 | 0,0090 | 95,7 % | 8,210 |
| IQ4_KT (v2) | 13,7 GB | 4,22 | 0,0128 | 94,7 % | 8,259 |
| IQ3_KS (v2) | 12,0 GB | 3,67 | 0,0247 | 93,1 % | 8,346 |
| IQ3_KT (v2) | 11,0 GB | 3,37 | 0,0309 | 92,9 % | 8,331 |
| IQ2_KS (v2) | 9,0 GB | 2,76 | 0,0894 | 87,4 % | 8,827 |
| IQ2_KT (v2) | 8,2 GB | 2,51 | 0,1054 | 87,0 % | 8,931 |
| IQ1_KT (v2) | 6,8 GB | 2,08 | 0,1817 | 83,6 % | 9,595 |

Rendimiento de decodificación especulativa (NVIDIA GB10, objetivo NVFP4-FP8B128, `-temp 0`, 20 prompts GSM8K de hasta 256 tokens, media de dos ejecuciones):

| Borrador | t/s decodificación | Tokens por ronda |
|---|---:|---:|
| Ninguno | 32,2 | - |
| DFlash2 BF16 | 49,8 | 5,03 |
| DFlash2 IQ4_KS | 52,9 | 4,98 |

En prompts de código y extracción, el borrador IQ4_KS alcanzó 56,0 y 50,1 t/s frente a 32,4 y 31,8 sin borrador; en un prompt narrativo quedó por debajo (28,0 frente a 32,2).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~7 GB (IQ1_KT) hasta ~19 GB (NVFP4-FP8B128) para cargar el fichero completo en GPU; con `-ot exps=CPU` se puede reducir la VRAM necesaria a costa de latencia.
- GPU recomendadas: NVIDIA GB10 (usada en las mediciones), A100/H100 para NVFP4 nativo, RTX 4090 (24 GB) para NVFP4 o IQ4 con margen.
- Cabe en GPU de consumo: sí, IQ4_KS (14,5 GB) e IQ4_KT (13,7 GB) en GPUs de 16 GB o más; IQ3 e IQ2 en GPUs de 12 GB; IQ1_KT en GPUs de 8 GB.
- Opciones de despliegue: exclusivamente ik_llama.cpp `main` en el commit `1180df7` o posterior (soporte Inkling 2 Mini en PR #2967); el borrador DFlash2 requiere el PR #2994. **No carga en llama.cpp estándar.** Comando de ejemplo: `llama-server -m Inkling-2-Mini-ik_llama-IQ4_KS.gguf -ngl 99 -fa on -c 65536 --jinja`.
- Latencia y throughput: 32,2 t/s en decodificación sin borrador y hasta 52,9 t/s con DFlash2 IQ4_KS en GB10 (GSM8K, `-temp 0`); la ganancia depende del tipo de texto y puede ser negativa en narrativa.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría, y no se dispone de datos de benchmarks estándar del modelo base para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Solo texto: el vision tower del modelo base no está incluido en estas conversiones.
- Compatibilidad restringida: los ficheros no cargan en llama.cpp estándar; requieren ik_llama.cpp en un commit concreto (`1180df7` o posterior) y, para DFlash2, el PR #2994.
- Discrepancia de parámetros: la model card indica 26,07 mil millones de parámetros en los GGUF, mientras que los safetensors reportan 494,98 millones; conviene verificar contra el repositorio base antes de asumir capacidades.
- Degradación en cuantizaciones bajas: IQ2 e IQ1 presentan KLD de 0,0894 a 0,1817 y same-top de 83,6-87,4 %, lo que implica pérdida apreciable de fidelidad; no recomendables para producción sensible.
- Riesgo de alucinación: no documentado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución; no se han identificado restricciones adicionales en la información proporcionada.
- Repositorio de gran tamaño (183,2 GB) y ficheros parcialmente re-subidos (v2) por un defecto del cuantizador en `output.weight`; usar las versiones v2.
- El rendimiento de la decodificación especulativa depende del tipo de prompt y puede degradar la velocidad en texto narrativo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint de release: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/ed40e7da625f594fc9c4990f5f66be24873c22d7
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR de soporte Inkling 2 Mini: https://github.com/ikawrakow/ik_llama.cpp/pull/2967
- PR de soporte DFlash2: https://github.com/ikawrakow/ik_llama.cpp/pull/2994
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

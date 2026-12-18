# Ar5en1c/qwen35-2b-eagle-w12a-v8k

## Resumen

`Ar5en1c/qwen35-2b-eagle-w12a-v8k` es una cabeza borrador (drafter) de tipo EAGLE para decodificación especulativa sobre el modelo base Qwen/Qwen3.5-2B, desarrollada por YouxAI Labs y publicada bajo licencia Apache-2.0. No es un modelo generativo completo: es un componente auxiliar de 27,19 MB (25,93 MiB) que predice tokens candidatos para que el modelo objetivo los verifique en paralelo, acelerando la inferencia en el motor WebGPU `youxai-webgpu`.

El repo contiene dos ficheros binarios en formato propietario EAGL1 con la misma forma y tamano: `qwen35-2b-w19a-bal-v8k.eagl1` (el recomendado actualmente por el autor) y `qwen35-2b-eagle-w12a-v8k.eagl1` (la versión anterior que da nombre al repo). Ambos se entrenaron sobre los estados ocultos de los pesos cuantizados a 4 bits que ejecuta el motor WebGPU, no sobre features en bf16, lo que alinea el drafter con la distribución real de activaciones en producción.

Su relevancia radica en que permite acelerar entre 1,18x y 2,04x la generación en un Apple M1 con Chrome 158 manteniendo exactitud bit a bit respecto a la decodificación greedy (12 de 12 pares con el mismo SHA-256), algo poco habitual en drafteres publicados abiertamente para entornos de navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE drafter (cabeza especulativa sobre Qwen3.5-2B, con Gated DeltaNet en el objetivo) |
| Parametros totales | No disponible (fichero de 27.190.992 bytes en 4-bit group-32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el motor de ejemplo usa `maxContext: 4096` |
| Tipos de cuantizacion | 4-bit group-32 con escalas f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EAGL1 (cabecera de 12 bytes `EAGL1\0\0\0` + longitud JSON u32, cabecera JSON y payload alineado a 16 bytes) |

Dimensiones internas declaradas: hidden 2048, intermediate 1024, vocabulario de borrador caliente de 8.192 tokens, hasta 4 pasos de borrador. El mapeo draft-to-target usa los 248.320 ids originales de Qwen3.5, por lo que es compatible sin remapeo con los pesos de vocabulario de 140K de `Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU`.

## Arquitectura y entrenamiento

El drafter sigue el esquema EAGLE: una cabeza ligera que, condicionada a los estados ocultos del modelo objetivo, predice varios tokens hacia adelante que el modelo grande verifica después en una sola pasada. El objetivo Qwen3.5-2B emplea Gated DeltaNet (atención lineal con decaimiento), y el drafter se entrena específicamente sobre los estados ocultos producidos por los pesos cuantizados a 4 bits que ejecuta el motor WebGPU, no sobre features en bf16, lo que reduce el desajuste entre entrenamiento e inferencia.

El linaje de entrenamiento es explícito: `w19a-bal` se inicializó en caliente desde `w12a_v8k`, que a su vez se entrenó en la Wave 12A contra un objetivo afinado anterior (`v64k-w8e`). Para `w19a-bal`, los 6.399 ids calientes compartidos con `w12a_v8k` partieron de sus filas, y el drafter se entrenó después sobre 1.914.476 tokens de transcripciones autodestiladas del objetivo zero-LoRA `v140k-broad` (los 8.100 prompts de entrenamiento, sin límite temporal), con una lista caliente equilibrada por dominio y muestreo uniforme entre JSON, matemáticas, código y prosa.

La función de pérdida combina rollout loss para K=1..4 (KL + 0,5 CE + 0,3 cosine feature loss), seguida de exportación a 4-bit group-32. Las features del profesor provienen de los pesos desquantizados del motor en fp32. El checkpoint se seleccionó por media macro de tau en un split de test reservado, elegido antes de la ejecución en M1 y nunca sobre los prompts del benchmark. Los prompts de entrenamiento fueron sintéticos y públicos en 8 dominios, sin datos de usuario.

## Capacidades

- Decodificación especulativa para Qwen3.5-2B en el motor `youxai-webgpu` (WebGPU, navegador).
- Predicción de hasta 4 tokens de borrador por paso (K configurable, K=2 recomendado en M1).
- Vocabulario caliente de 8.192 tokens con mapeo directo a los 248.320 ids originales de Qwen3.5.
- Compatibilidad sin remapeo con los pesos de vocabulario de 140K de `YouxAI-Qwen3.5-2B-WebGPU`.
- Reutilización de estados ocultos (`reuseHidden: true`) y ejecución GPU-resident (`gpuResident: 2, gpuResidentDepth: 2`).
- Verificación exacta: en las pruebas del autor, 12 de 12 pares drafter vs. greedy produjeron el mismo SHA-256.
- No es un modelo generativo autónomo: no tiene capacidades de chat, tool calling, visión ni agentes por sí mismo; hereda las del objetivo Qwen3.5-2B.

## Casos de uso

- Aceleración de inferencia en navegador: integrar el drafter en `youxai-webgpu` para reducir la latencia percibida en demos WebGPU sobre portátiles sin GPU dedicada, donde el autor mide 1,70x de media en M1.
- Generación de JSON estructurado: el drafter acepta más borradores en salida estructurada (1,85x, tau 2,18 en el prompt JSON del benchmark), útil en formularios, extracción de campos y respuestas de API desde el cliente.
- Razonamiento matemático en cliente: en el prompt Math del benchmark se alcanza 2,04x (tau 2,38), adecuado para asistentes educativos o calculadoras conversacionales que corren íntegramente en el navegador.
- Autocompletado de código en editores web: con 1,73x en el prompt Code y verificación exacta, encaja en complementos de IDE basados en WebGPU donde la latencia de red no es aceptable.
- Redacción de prosa asistida: aunque la ganancia es menor (1,18x, tau 1,43), sigue siendo positiva y mantiene la exactitud, útil en editores de texto con autocompletado de párrafos.
- Pipelines de CI/CD de evaluación de drafteres: el formato EAGL1 y las receipts públicas permiten reproducir benchmarks (SHA-256, tau, tok/s) como test de regresión de cambios en el motor.
- Investigación en decodificación especulativa: caso de estudio reproducible de entrenamiento de drafter sobre features cuantizadas a 4 bits en lugar de bf16, con código Apache-2.0 en `src/neuralDraft.ts`.

## Benchmarks y rendimiento

Mediciones del autor en Apple M1, Chrome 158, K=2, greedy, con `qwen3.5-2b-g32-d8-v140k-broad` y rondas GPU-resident (`gpuResident: 2, gpuResidentDepth: 2`), cuatro prompts de demo, 3 rondas, con batería y Low Power Mode desactivado:

| Prompt | Plain tok/s | Con `w19a-bal` tok/s | Speedup | tau |
|---|---:|---:|---:|---:|
| JSON | 46,83 | 86,63 | 1,85x | 2,18 |
| Math | 46,81 | 95,32 | 2,04x | 2,38 |
| Code | 48,37 | 83,84 | 1,73x | 2,11 |
| Prose | 48,32 | 57,15 | 1,18x | 1,43 |
| Media | 47,58 | 80,73 | 1,70x | no disponible |

El fichero anterior `w12a` midió 76,05 tok/s de media (47,71 plain, 1,59x) sobre los mismos pesos en una sesión separada con corriente alterna, también con 12 de 12 exactos. El autor señala que K=3 fue más lento que K=2 en M1 con el fichero anterior, y que la ganancia depende del texto: las salidas estructuradas y con mucha copia aceptan más borradores que la prosa abierta.

## Requisitos de hardware

- VRAM: el fichero del drafter ocupa 25,93 MiB; se suma a la memoria del objetivo Qwen3.5-2B en 4-bit group-32 (tamano exacto del objetivo no disponible en la información proporcionada).
- GPU recomendadas: el autor solo aporta mediciones en Apple M1 (GPU integrada). No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: el caso medido es un SoC Apple M1, que entra en la categoría de hardware de consumo. No hay datos para GPUs NVIDIA de consumo.
- Despliegue: `youxai-webgpu` (WebGPU, navegador, librería `gemma4-webgpu-engine`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato EAGL1 es específico del motor.
- Latencia y throughput: 80,73 tok/s de media con `w19a-bal` en M1 frente a 47,58 tok/s sin drafter (1,70x). El fichero `w12a` alcanzó 76,05 tok/s (1,59x) en otra sesión.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros drafteres EAGLE en la información proporcionada. Como referencia estructural, se compara con el objetivo y con el fichero hermano del mismo repo:

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen35-2b-eagle-w12a-v8k` (este repo) | Drafter EAGLE | No disponible (25,93 MiB en 4-bit) | No disponible | 76,05 tok/s en M1 (1,59x) | Apache-2.0 | Hugging Face |
| `qwen35-2b-w19a-bal-v8k` (mismo repo) | Drafter EAGLE | No disponible (25,93 MiB en 4-bit) | No disponible | 80,73 tok/s en M1 (1,70x) | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-2B` (objetivo) | LLM (Gated DeltaNet) | 2B (según nombre) | No disponible | 47,58 tok/s en M1 sin drafter | No disponible | Hugging Face |

No se han identificado en la información proporcionada otros drafteres EAGLE comparables de código abierto para Qwen3.5-2B en WebGPU.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el motor `youxai-webgpu` y los pesos objetivo `YouxAI-Qwen3.5-2B-WebGPU`; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia del formato EAGL1: es un contenedor propietario con cabecera JSON y payload alineado a 16 bytes, no safetensors ni GGUF; cualquier consumidor debe implementar `decodeEagleModel`.
- Dependencia de la cuantización: el drafter se entrenó sobre los estados ocultos de los pesos en 4-bit group-32 del motor; cambiar la cuantización del objetivo o usar bf16 puede degradar la tasa de aceptación (tau) y el speedup.
- Ganancia dependiente del dominio: en prosa abierta el speedup cae a 1,18x; en K=3 el rendimiento fue peor que con K=2 en M1.
- Solo hay mediciones en Apple M1 con Chrome 158; no hay datos publicados para otras GPUs, navegadores o sistemas operativos.
- La lista de idiomas soportados no está declarada; hereda los del objetivo Qwen3.5-2B, no disponibles en esta ficha.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, y la fecha de creación es 2026-12-05: es un artefacto muy reciente y poco validado por terceros.
- El nombre del repo (`w12a`) no coincide con el fichero recomendado por el autor (`w19a-bal`); el README indica que el repo se renombró y la URL antigua redirige, pero conviene fijar el SHA-256 al integrar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo objetivo y el motor tienen sus propias licencias que deben revisarse por separado.

## Enlaces

- Hugging Face del drafter: https://huggingface.co/Ar5en1c/qwen35-2b-eagle-w12a-v8k
- Pesos objetivo: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU
- Repo del motor (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Demo en vivo: https://ar5en1c.github.io/youxai-webgpu/demo/
- Receipts de benchmarks: https://ar5en1c.github.io/ai-receipts/
- Receipt wave 0 (w19a-bal, M1): https://github.com/Ar5en1c/youxai-webgpu/blob/main/demo/public/receipts/wave0-m1-engine-shootout-v140k-broad-w19abal.summary.json
- Receipt lane 17a (w12a, M1): https://github.com/Ar5en1c/youxai-webgpu/blob/main/demo/public/receipts/lane17a-m1-engine-shootout-v140k-broad.summary.json
- YouxAI: https://youxai.app
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repo del drafter referenciado en el snippet: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-Drafter-EAGL1

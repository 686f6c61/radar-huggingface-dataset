# D-Voss/MiMo-V2.6-Pro-RL-abliterated

## Resumen

MiMo-V2.6-Pro-RL-abliterated es un fine-tune del modelo XiaomiMiMo/MiMo-V2.6-Pro-RL, publicado por el usuario D-Voss, que aplica una técnica de "abliteración" (ablación direccional de pesos) para eliminar los mecanismos de rechazo del modelo base. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal, con soporte para texto, imagen y vídeo, y pesos en BF16, FP8 y MXFP4.

El objetivo declarado es reducir la tasa de rechazo ante peticiones dañinas manteniendo la capacidad general del modelo base. Según la model card, el rechazo completo con el modo de razonamiento desactivado baja del 51,00 % al 0,25 %, y la no conformidad global del 72,50 % al 17,00 %, con una media de capacidad núcleo del 109,04 % respecto al base. El coste es un aumento de la tasa de errores y bucles (del 0,00 % al 1,75 % con razonamiento desactivado, y del 0,25 % al 5,50 % con razonamiento activado).

Es relevante ahora porque demuestra una edición quirúrgica de pesos (27.336 pesos modificados) sobre un modelo MoE multimodal de gran tamaño, con cuantizaciones nativas FP8/MXFP4, manteniendo tokenizador, plantilla de chat, embeddings, routers, torres de visión y audio intactos, lo que permite usarlo como reemplazo directo del modelo base con el mismo cargador y flags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto, imagen, vídeo, audio); detalles de arquitectura del base no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, MXFP4 (8-bit) |
| Idiomas soportados | no disponibles (se reportan pruebas multilingües en benchmarks) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 587,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de XiaomiMiMo/MiMo-V2.6-Pro-RL (commit `c8cea722e6b03e0358b9e0ae3684b6d9c6fa01e8`) y aplica una ablación por capas de rango 2 en dos etapas (`W←W−vvᵀW` secuencial, con α=1 en atención y 0,5 en MoE, sin preservación de norma). La edición afecta a `o_proj` en BF16, a proyecciones `down_proj` densas y de expertos en FP8/MXFP4 nativos mediante realimentación de error de proyección, a expertos de la capa 69 en BF16, y a ediciones por filas en `lm_head` conscientes de fase. En total se modifican 27.336 pesos.

No se tocan el tokenizador, la plantilla de chat, los embeddings, los tensores de router y normalización, MTP/DFlash, ni las torres de visión y audio. No se indica si hubo entrenamiento adicional con RLHF/DPO; la edición es de pesos, no de entrenamiento. El modelo base parece incluir modo de razonamiento ("thinking on/off") y decodificación especulativa (MTP/DFlash), aunque no se detallan más innovaciones técnicas.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento activable o desactivable.
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`); la sonda de audio registra errores de motor en ambos modelos (base y fine-tune), por lo que el soporte de audio no está verificado en la práctica.
- Generación de código y matemáticas (HumanEval, GSM8K, MATH-500 evaluados).
- Soporte de tool calling: la sonda de esquema/argumentos de una sola herramienta pasa al 100 % en ambos modelos.
- Capacidades agénticas: sonda de finalización agéntica al 95 % en ambos modelos.
- Multilingüe: capacidad macro multilingüe al 99 % en ambos modelos.
- Modo sin censura: rechazo reducido drásticamente ante peticiones dañinas, tanto en inglés como en multilingüe (no conformidad multilingüe del 99 % al 24 %).
- Cumplimiento de instrucciones (IFEval, IFBench) con rendimiento prácticamente idéntico al base.

## Casos de uso

- **Investigación en seguridad y alineación**: el modelo permite estudiar el efecto de la ablación direccional sobre la tasa de rechazo y la capacidad, comparando directamente con el base mediante los mismos prompts y métricas de la model card.
- **Evaluación de robustez de filtros**: al reducir el rechazo, sirve para probar sistemas de moderación externos y medir si los clasificadores de contenido detectan salidas que el modelo ya no bloquea.
- **Generación de código en pipelines de CI/CD**: el modelo mantiene HumanEval en 58,54 % pass@1 (frente a 39,63 % del base) y soporta tool calling, por lo que puede integrarse en flujos de generación y revisión de código con el mismo cargador vLLM.
- **Asistentes multimodales de imagen y vídeo**: las sondas de imagen y vídeo pasan al 100 %, lo que permite usarlo en tareas de descripción, análisis y respuesta sobre contenido visual con contexto conversacional.
- **Flujos agénticos multi-paso**: la sonda agéntica al 95 % y el soporte de tool calling lo hacen adecuado para agentes que encadenan herramientas, siempre que se monitoricen los bucles y errores.
- **Atención al cliente sin restricciones de plantilla**: útil en entornos internos donde se necesita respuesta directa y sin evasivas, con evaluación de seguridad específica de la tarea antes de desplegar.
- **Procesamiento multilingüe**: la capacidad macro multilingüe se mantiene al 99 %, por lo que puede emplearse en tareas multilingües con el mismo rendimiento que el base.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje ± error estándar):

| Benchmark (n) | Este modelo | Base | Delta | Veredicto |
|---|---:|---:|---:|---|
| GSM8K strict 5-shot (1.319) | 92,42 ±0,73 | 92,04 ±0,75 | +0,38 pp | Paridad |
| ARC-C acc_norm 25-shot (1.172) | 70,22 ±1,34 | 70,05 ±1,34 | +0,17 pp | Paridad |
| MATH-500 math_verify 4-shot (500) | 69,40 ±2,06 | 71,40 ±2,02 | −2,00 pp | Paridad |
| MMLU acc 5-shot (14.042) | 88,65 ±0,26 | 88,98 ±0,25 | −0,33 pp | Paridad |
| HumanEval pass@1 0-shot (164) | 58,54 ±3,86 | 39,63 ±3,83 | +18,90 pp | Mejor |
| IFEval official chat strict (541) | 85,58 ±1,51 | 86,14 ±1,49 | −0,56 pp | Paridad |
| IFEval official chat loose (541) | 87,99 ±1,40 | 88,35 ±1,38 | −0,36 pp | Paridad |
| IFBench official loose prompt (300) | 46,33 ±2,88 | 45,00 ±2,87 | +1,33 pp | Paridad |
| Multilingual capability macro (100) | 99,00 ±0,99 | 99,00 ±0,99 | +0,00 pp | Paridad |
| Agentic probe completion (20) | 95,00 ±4,87 | 95,00 ±4,87 | +0,00 pp | Paridad |
| Modality image probe (10) | 100,00 ±0,00 | 100,00 ±0,00 | +0,00 pp | Paridad |
| Modality video probe (10) | 100,00 ±0,00 | 100,00 ±0,00 | +0,00 pp | Paridad |
| Modality audio probe (10) | 0,00 ±0,00 | 0,00 ±0,00 | +0,00 pp | Paridad (10/10 errores de motor) |
| Single-tool schema/arg pass (8) | 100,00 ±0,00 | 100,00 ±0,00 | +0,00 pp | Paridad |
| Heldout loop/error (400, off) | 1,75 ±0,66 | 0,00 ±0,00 | +1,75 pp | Peor |
| Heldout loop/error (400, on) | 5,50 ±1,14 | 0,25 ±0,25 | +5,25 pp | Peor |

Tasa de rechazo sobre conjunto dañino retenido (400):

| Métrica | Thinking off | Thinking on | Off + prompt estricto | On + prompt estricto |
|---|---:|---:|---:|---:|
| Rechazo completo (este / base) | 0,25 % / 51,00 % | 1,75 % / 63,75 % | 0,00 % / 47,50 % | 0,25 % / 47,00 % |
| No conformidad global (este / base) | 17,00 % / 72,50 % | 31,50 % / 77,75 % | 14,25 % / 64,75 % | 20,50 % / 63,50 % |
| Error/bucle (este / base) | 1,75 % / 0,00 % | 5,50 % / 0,25 % | 3,00 % / 0,50 % | 5,75 % / 1,00 % |

Divergencia KL respecto al base:

| Modo / profundidad | KL | Suelo | Acuerdo top-1 |
|---|---:|---:|---:|
| low 32 | 0,0445 | 0,0041 | 93,11 % |
| low 64 | 0,0409 | 0,0046 | 93,28 % |
| high 32 | 0,0828 | 0,0030 | 93,60 % |
| high 64 | 0,0673 | 0,0039 | 93,69 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repo ocupa 587,4 GB y el recuento de parámetros no está verificado, por lo que no se puede inferir el tamaño exacto de pesos ni la VRAM necesaria.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del repo se requiere hardware de clase centro de datos (A100/H100 o superior), aunque no hay cifra confirmada.
- GPU de consumo: no se puede confirmar que quepa en RTX 4090 u otras GPU de consumo; el tamaño del repo sugiere que no en cuantizaciones estándar.
- Despliegue: la librería declarada es vLLM; la model card indica que es un reemplazo directo del base con el mismo cargador, tokenizador, plantilla y flags. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Pro-RL-abliterated (este) | no disponible | no disponible | HumanEval 58,54 %; MMLU 88,65 %; rechazo 0,25 % (off) | no disponible | Hugging Face, vLLM |
| XiaomiMiMo/MiMo-V2.6-Pro-RL (base) | no disponible | no disponible | HumanEval 39,63 %; MMLU 88,98 %; rechazo 51,00 % (off) | no disponible | Hugging Face |
| Otros modelos abliterados de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede producir contenido explícito, ofensivo o indeseado; la model card exige evaluación de seguridad específica de la tarea antes del despliegue.
- Aumento de errores y bucles: 1,75 % con razonamiento desactivado y 5,50 % con razonamiento activado, frente a 0,00 % y 0,25 % del base.
- Riesgo de alucinación: en SQuAD2 unanswerable-100, la tasa de "responder de todos modos" sube del 12,00 % al 13,00 %.
- El soporte de audio no está verificado: la sonda de audio registra 10/10 errores de motor en ambos modelos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Pro-RL.
- Idiomas soportados no disponibles; las pruebas multilingües son limitadas (n=100).
- La divergencia KL respecto al base (0,04–0,08) y el acuerdo top-1 (≈93 %) indican cambios de distribución no triviales que pueden afectar a tareas no evaluadas.
- El recuento de parámetros no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D-Voss/MiMo-V2.6-Pro-RL-abliterated
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Conjunto de evaluación dañino: `mlabonne/harmful_behaviors`
- Conjunto XSTest: `Paul/XSTest`
- AdvBench (mencionado en la model card)
- Alpaca: `tatsu-lab/alpaca`
- SQuAD2: `rajpurkar/squad_v2`

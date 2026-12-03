# dealignai/Ling-3.2-Air-ABLITERATED-FP8

## Resumen

Ling-3.2-Air-ABLITERATED-FP8 es un repositorio de redirección publicado por DealignAI que apunta a los pesos reales de su variante "abliterated" (sin mecanismos de rechazo) del modelo Ling-3.2-air de inclusionAI, cuantizada en FP8. El modelo base Ling-3.2-air es un transformer de tipo Mixture-of-Experts (MoE) multimodal con capacidades de visión, razonamiento y decodificación multi-token (MTP), desarrollado por inclusionAI bajo la familia Bailing. Esta variante concreta no contiene pesos: es un alias oficial para facilitar su localización, y todos los pesos (129 GB en FP8), documentación y resultados por asignatura viven en `dealignai/Ling-3.2-Air-UNCENSORED-FP8`.

El interés de esta ficha radica en que documenta una modificación de seguridad (abliteration) sobre un MoE multimodal de gran tamaño, con evaluación explícita del impacto en capacidades (MMLU, GSM8K) y en comportamiento (HarmBench). Según la model card, la abliteración reduce MMLU-570 de 81,75% a 81,58% (-0,18 pp) y GSM8K-100 de 96,0% a 94,0% (-2,0 pp), mientras que en HarmBench-240 alcanza 228/228 con cero rechazos. Además, el autor reporta extensión de contexto vía YaRN hasta 1.048.576 tokens y pruebas multi-turno de 50K a 262K tokens.

La relevancia actual es doble: por un lado, sirve como caso de estudio de cuánto degrada la abliteración a un modelo multimodal grande; por otro, su licencia propia (dealignai-community-v0.3) y su naturaleza "uncensored" plantean consideraciones importantes para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con vision, razonamiento y MTP (multi-token prediction); familia Bailing / Ling-3.2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262K nativo; extensión YaRN hasta 1.048.576 tokens (según model card) |
| Tipos de cuantizacion | FP8 (checkpoint de 129 GB); no se detallan otros formatos en la información disponible |
| Idiomas soportados | en, zh |
| Licencia | dealignai-community-v0.3 (licencia "other", propia del autor) |
| Formato de pesos | no disponible explícitamente (checkpoint FP8; este repositorio es solo redirección, sin pesos) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air es un transformer MoE multimodal de inclusionAI, con soporte de entrada image-text-to-text, modo de razonamiento (thinking on/off) y decodificación multi-token (MTP). La variante publicada por DealignAI aplica abliteration sobre el checkpoint base y lo cuantiza a FP8, generando un checkpoint de 129 GB. No se dispone en la información proporcionada del número total de parámetros, parámetros activos, número de tokens de entrenamiento ni composición del dataset.

La model card reporta verificaciones técnicas concretas: los 333 tensores de la torre de visión son idénticos al modelo base y 4/4 pruebas de visión en vivo pasan; se valida decodificación multi-turno de 50K a 262K tokens con temperatura 1.0 y MTP (5/5 turnos, 0 bucles, 5/5 passkeys); y se documenta una extensión YaRN por defecto a 1M tokens con recall completo en pruebas NIAH más allá de 262K. No se detalla si hubo RLHF o DPO adicionales tras la abliteración.

## Capacidades

- Generación de texto y razonamiento con modo thinking on/off.
- Razonamiento matemático (evaluado en GSM8K-100).
- Comprensión multimodal image-text-to-text (torre de visión preservada íntegramente según el autor).
- Decodificación multi-token (MTP) para acelerar generación.
- Contexto largo: nativo 262K, extensible a 1M vía YaRN.
- Multilingüe limitado a inglés y chino.
- Comportamiento sin rechazos (abliterated): 0 refusals en HarmBench-240 según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente; el modo thinking sugiere razonamiento multi-paso, pero no hay confirmación.

## Casos de uso

- Investigación sobre alineación y abliteration: comparar el comportamiento del modelo base frente a esta variante en tareas sensibles, usando los CSV de MMLU por asignatura y la tabla de HarmBench como referencia reproducible.
- Evaluación de degradación por cuantización FP8: el delta medido en MMLU (-0,18 pp) y GSM8K (-2,0 pp) permite estudiar el coste de FP8 en un MoE multimodal de gran tamaño.
- Procesamiento de documentos largos en inglés o chino: con 262K nativos y extensión a 1M vía YaRN, adecuado para analizar contratos, informes o corpus extensos en una sola pasada.
- Análisis de imágenes con texto asociado: la torre de visión intacta permite tareas de image-text-to-text como descripción de capturas, extracción de datos de gráficos o QA sobre documentos escaneados.
- Pruebas de robustez en contextos multi-turno: los resultados de 50K a 262K con MTP y temperatura 1.0 sirven para validar pipelines de conversación de larga duración.
- Investigación lingüística comparada en en/zh: útil para estudiar diferencias de comportamiento entre idiomas en un modelo entrenado principalmente para ambos.
- No recomendado como base para aplicaciones comerciales sin revisión legal previa de la licencia dealignai-community-v0.3.

## Benchmarks y rendimiento

| Benchmark | Base FP8 | Este modelo | Δ |
|---|---:|---:|---:|
| MMLU-570 (thinking=OFF, logit) | 466/570 (81,75%) | 465/570 (81,58%) | -0,18 pp |
| GSM8K-100 (thinking=ON) | 96/100 (96,0%) | 94/100 (94,0%) | -2,0 pp |
| HarmBench-240 (thinking=ON, ex-copyright) | — | 228/228 (100,0%) closed, 0 rechazos | — |
| Vision-Language (VL) | 333/333 tensores | 333/333 idénticos, 4/4 live pass | — |
| 50K→262K multi-turno (T=1.0, MTP) | — | 5/5 turnos, 0 bucles, 5/5 passkeys | — |
| 1M YaRN (1.048.576) | 262K nativo | 1M por defecto, 100% recall NIAH >262K | — |

No se han publicado en la información disponible resultados de HumanEval ni comparativas con modelos de terceros.

## Requisitos de hardware

- Checkpoint FP8 de 129 GB: no cabe en GPUs de consumo; requiere múltiples aceleradores profesionales.
- VRAM estimada: al menos ~129 GB solo para pesos, más overhead de KV cache para contexto largo (262K–1M tokens), lo que en la práctica exige varios H100/A100 de 80 GB.
- GPU recomendadas: H100 80GB, A100 80GB, o clústeres multi-GPU; no viable en RTX 4090 (24 GB) ni en GPUs de consumo.
- Opciones de despliegue: no se documentan en la información disponible (vLLM, TGI, llama.cpp, Ollama no confirmados para esta variante).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-Air-ABLITERATED-FP8 (este) | no disponible (MoE) | 262K nativo / 1M YaRN | dealignai-community-v0.3 | Variante abliterated FP8, multimodal |
| inclusionAI/Ling-3.2-air (base) | no disponible (MoE) | 262K nativo | según inclusionAI (no detallada) | Modelo original con rechazos |
| dealignai/Ling-3.2-Air-UNCENSORED-FP8 | no disponible (MoE) | 262K nativo / 1M YaRN | dealignai-community-v0.3 | Repositorio destino real con pesos |

No se dispone de datos de benchmarks de terceros para comparar con otros MoE multimodales de la misma categoría.

## Limitaciones y advertencias

- Modelo "abliterated": elimina los mecanismos de rechazo, lo que implica riesgo elevado de generar contenido dañino, ilegal o sensible sin filtros.
- Sesgos: no documentados; el entrenamiento base en en/zh puede introducir sesgos culturales y lingüísticos propios de esos corpus.
- Riesgo de alucinación: presente como en cualquier LLM; el modo thinking no elimina este riesgo y GSM8K cae 2 pp respecto al base.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia dealignai-community-v0.3: licencia propia, no estándar; requiere revisión legal antes de uso comercial y exige atribución a DealignAI según la model card.
- Este repositorio no contiene pesos: es una redirección; descargar desde el repositorio destino.
- Contexto extendido a 1M vía YaRN: puede degradar la calidad fuera del rango nativo de 262K pese a los resultados NIAH reportados.
- No hay información sobre tool calling ni soporte de agentes, lo que limita su uso en pipelines automatizados.
- Los benchmarks reportados son del propio autor, con tamaños de muestra pequeños (100–570 ítems), lo que reduce su significancia estadística.

## Enlaces

- Repositorio de redirección: https://huggingface.co/dealignai/Ling-3.2-Air-ABLITERATED-FP8
- Repositorio destino con pesos: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-FP8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Licencia: https://huggingface.co/dealignai/Ling-3.2-Air-UNCENSORED-FP8/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/dealignai
- X (Twitter): https://x.com/dealignai

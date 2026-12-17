# akhilvarsh/NitiGuard-4B

## Resumen

NitiGuard-4B es un modelo guardrail multilingüe de 4.000 millones de parámetros, desarrollado por el usuario akhilvarsh como adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es actuar como filtro de seguridad y cumplimiento normativo en pipelines de generación de texto: clasifica prompts y respuestas frente a jailbreaks, inyecciones de prompt, contenido dañino y requisitos regulatorios, devolviendo un veredicto estructurado en JSON de siete campos.

El modelo se entrena en dos etapas sobre el dataset propio NitiCorpus: un SFT con 48.963 filas con balanceo de categorías y un DPO posterior con 14.954 pares cosechados a partir de fallos, combinados mediante fusión LoRA por concatenación exacta de bloques. La model card reporta un 100,0 % de recall en detección de jailbreaks y un 98,23 % de exactitud en SCAMBENCH, lo que lo posiciona como una alternativa compacta y desplegable en GPU de gama media frente a clasificadores de seguridad de mayor tamaño.

Su relevancia actual radica en la combinación de tres factores: cobertura de 50 idiomas, salida JSON validada al 100 % que simplifica la integración en sistemas de moderación automatizados, y un tamaño que permite inferencia en una única GPU consumer con cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptadores LoRA fusionados por concatenación de bloques |
| Parametros totales | 4B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF/AWQ no documentada) |
| Idiomas soportados | 50 idiomas, entre ellos am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA sobre Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

NitiGuard-4B hereda la arquitectura del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only con atención causal estándar. Sobre él se aplican adaptadores LoRA entrenados mediante PEFT, fusionados posteriormente mediante una técnica de concatenación exacta de bloques que permite combinar los pesos de dos etapas de entrenamiento sin degradación.

El entrenamiento consta de dos fases. La primera es un SFT con balanceo de categorías sobre 48.963 filas del dataset NitiCorpus, orientado a cubrir de forma equilibrada las categorías de riesgo y los requisitos regulatorios. La segunda es un DPO con 14.954 pares de preferencia cosechados a partir de los fallos detectados en la etapa anterior, lo que refuerza la separación entre respuestas seguras e inseguras. La model card indica que el entrenamiento se ejecutó en la plataforma Adaption. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del corpus, uso de RLHF adicional ni innovaciones de decodificación como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de seguridad y generación de veredictos en JSON de siete campos con validación de esquema (100 % de esquemas válidos según la model card).
- Detección de jailbreaks con 100,0 % de recall reportado en NitiBench-50.
- Detección de inyecciones de prompt y prompt-injection.
- Clasificación de contenido en 8 categorías y evaluación de alcance (scope).
- Evaluación de cumplimiento regulatorio (regulatory-compliance).
- Capacidades multilingües en 50 idiomas, con paridad evaluada sobre 200 prompts estratificados por idioma.
- Soporte de conversación multi-turno (pipeline conversational).
- Compatible con vLLM para despliegue de alto rendimiento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido en plataformas UGC: el modelo actúa como capa de filtro previa o posterior al modelo generativo, devolviendo un JSON con veredicto y categoría de riesgo que el sistema de moderación consume directamente sin parseo adicional.
- Protección frente a prompt injection en asistentes corporativos: al evaluar cada entrada del usuario antes de pasarla al LLM principal, detecta intentos de secuestro de instrucciones con un recall reportado del 100 % en jailbreaks.
- Cumplimiento normativo en sectores regulados (banca, salud, seguros): la clasificación de alcance y las 8 categorías permiten mapear cada interacción a políticas internas y generar registros de auditoría estructurados.
- Atención al cliente multilingüe: con cobertura de 50 idiomas, filtra conversaciones en el idioma del usuario sin necesidad de modelos separados por región, reduciendo coste operativo en centros de contacto internacionales.
- Filtrado de datos sintéticos en pipelines de entrenamiento: se usa como discriminador para descartar ejemplos tóxicos o no conformes antes de incorporarlos a datasets de fine-tuning, aprovechando su salida JSON validada.
- Detección de fraude y estafas en mensajería: la evaluación sobre SCAMBENCH (98,23 % de exactitud) respalda su uso como clasificador de mensajes sospechosos en plataformas de mensajería o correo.
- Guardrail en despliegues edge: su tamaño de 4B permite ejecutarlo en una GPU consumer o incluso en CPU con cuantización, integrándose en entornos con requisitos de baja latencia y sin acceso a infraestructura cloud.

## Benchmarks y rendimiento

Resultados reportados en la model card (BF16 completo, JSON restringido de 7 campos, 100 % de esquemas válidos):

| Benchmark | Base | Stage 1 SFT | DPO-Only | NitiGuard (SFT+DPO) |
|---|---|---|---|---|
| NitiBench-50 Verdict (10K) | 80,98 % | 90,22 % | 76,11 % | 90,08 % (std=1,78 %) |
| NitiBench-50 8-Cat | 72,34 % | 87,12 % | 29,57 % | 87,17 % |
| NitiBench-50 Scope | 54,98 % | 77,63 % | 35,90 % | 77,07 % |
| NitiBench-50 JB Recall | — | 99,79 % | 87,70 % | 100,0 % |
| SCAMBENCH (3.670) | 97,38 % | 91,66 % | 69,24 % | 98,23 % (+6,57 pp) |
| NotInject (339) | — | 84,96 % | 85,55 % | 88,79 % (+3,83 pp) |
| XSTest (450) | — | 93,11 % | 88,44 % | 93,33 % (+0,22 pp) |
| OpenAIMod (1.680) | — | 80,83 % | 81,25 % | 79,52 % |
| AEGIS-2.0 (1.964) | — | 71,54 % | 74,80 % | 73,47 % (+1,93 pp) |

No se han publicado resultados de benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos de 4B más overhead de activaciones y KV cache; no confirmado por el autor.
- VRAM estimada con cuantización de 8 bits: en torno a 4-5 GB; con 4 bits, en torno a 2,5-3 GB (estimaciones orientativas, no documentadas).
- GPU recomendadas para producción: A100, H100 o L40S para despliegues de alto throughput con vLLM.
- GPU consumer: cabe en RTX 4090 (24 GB) en BF16 con margen amplio; también en RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 Ti.
- Opciones de despliegue: vLLM (etiqueta explícita en la model card), transformers con PEFT, y presumiblemente llama.cpp/Ollama tras conversión a GGUF (no documentado).
- Latencia y throughput: no disponibles en la información proporcionada.
- El tamaño del repositorio (8,8 GB) sugiere que incluye pesos en BF16 o múltiples artefactos; el recuento de parámetros no está verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-4B | 4B (no verificado) | no disponible | Guardrail multilingüe, salida JSON | Apache 2.0 | Hugging Face |
| Llama Guard (Meta) | 1B / 8B | 8K (versiones típicas) | Guardrail de seguridad | Llama Community License | Hugging Face |
| ShieldGemma (Google) | 2B / 9B / 27B | 8K (versiones típicas) | Guardrail de contenido dañino | Gemma Terms of Use | Hugging Face |
| WildGuard (AI2) | 7B | 4K (versiones típicas) | Guardrail de moderación | Licencia específica del modelo | Hugging Face |

Los datos de contexto y licencia de los modelos comparables corresponden a versiones publicadas conocidas y pueden variar según la revisión; no se dispone de una comparativa oficial del autor de NitiGuard-4B frente a estos modelos. NitiGuard-4B destaca por su cobertura de 50 idiomas y su salida JSON estructurada, mientras que los alternativos suelen tener menor cobertura lingüística o licencias más restrictivas.

## Limitaciones y advertencias

- El recuento de parámetros de 4B no está verificado por el autor; la model card advierte explícitamente que no se infieran tamaños de pesos ni VRAM a partir de él.
- Los benchmarks reportados son mayoritariamente propios (NitiBench-50) o de terceros con protocolos específicos; no hay validación independiente publicada.
- El rendimiento en OpenAIMod (79,52 %) es inferior al de la etapa SFT sola (80,83 %), lo que indica que la fusión DPO puede degradar ligeramente algunas métricas de moderación general.
- Riesgo de alucinación en la generación del JSON de veredicto: aunque el esquema se valida al 100 %, la corrección semántica de las categorías asignadas no está garantizada en dominios fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene sus propios términos que deben verificarse antes de producción.
- No se documenta la longitud de contexto efectiva; para entradas muy largas el comportamiento no está caracterizado.
- El modelo está especializado en clasificación de seguridad; no debe usarse como LLM generativo de propósito general.
- La paridad multilingüe se evalúa con 200 prompts por idioma, una muestra limitada que puede no reflejar el rendimiento en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai/
- Gráfica comparativa 6 benchmarks: https://huggingface.co/akhilvarsh/NitiGuard-4B/resolve/main/assets/chart1_35b_6bench_comparison.png
- Gráfica de rendimiento a 3 escalas: https://huggingface.co/akhilvarsh/NitiGuard-4B/resolve/main/assets/chart2_3scale_merged.png
- Gráfica de paridad en 50 idiomas: https://huggingface.co/akhilvarsh/NitiGuard-4B/resolve/main/assets/chart3_50lang_parity_35b.png

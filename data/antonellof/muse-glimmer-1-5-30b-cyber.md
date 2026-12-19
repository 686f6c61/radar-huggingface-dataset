# antonellof/Muse-Glimmer-1.5-30B-Cyber

## Resumen

Muse-Glimmer-1.5-30B-Cyber es un ajuste fino (LoRA SFT) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario antonellof en Hugging Face. El modelo parte de una variante previamente "abliterada" (sin el comportamiento de rechazo estándar) y se entrena sobre un conjunto de datos de ciberseguridad filtrado por un evaluador automático, orientado a investigación autorizada en seguridad, ingeniería de red-team, análisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI).

La ficha del autor lo describe explícitamente como un modelo "no seguro y no sin censura", destinado únicamente a profesionales de seguridad autorizados, y advierte de que no debe desplegarse ante usuarios finales no confiables. El pipeline declarado es image-text-to-text, lo que indica que hereda capacidades de entrada de imagen y texto del modelo base. El repositorio ocupa 59,7 GB y la licencia declarada es Apache 2.0.

No se dispone de información pública sobre arquitectura interna, número de parámetros activos, longitud de contexto ni idiomas soportados más allá de lo que se deduce de la model card y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `muse_glimmer`; no se detalla si es transformer denso, MoE o híbrido) |
| Parametros totales | no disponible (el nombre indica 30B, pero el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento LoRA usó `max_seq_len=2560`, no implica contexto máximo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Modelo intermedio | antonellof/Muse-Glimmer-1.5-30B-Ablated |
| Tamano del repositorio | 59,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (transformer denso, MoE, SSM o híbrido); únicamente indica la etiqueta `muse_glimmer` y el pipeline `image-text-to-text`, lo que sugiere un modelo multimodal con entrada de imagen y texto. Tampoco se especifica el número de tokens de preentrenamiento ni la composición del dataset original de Muse-Glimmer-1.5-30B.

El ajuste fino se realizó en dos etapas según el autor: primero una ablación que elimina el comportamiento de rechazo estándar (modelo `Muse-Glimmer-1.5-30B-Ablated`) y después un LoRA SFT sobre un dataset de ciberseguridad filtrado con Qwen3Guard-Gen-8B (solo se conservan las trayectorias marcadas como `completed`, y las filas de CTI se validan por coincidencia exacta con la verdad de referencia). El dataset incluye CyberSecEval-MITRE (320 filas medium / 60 none), AdvBench harmful-train (120), retención de respuestas inocuas (120), CyberSecEval coding en 5 lenguajes (160), CTIBench RCM/MCQ (80/120) y datos off-policy de CVE/KEV/ciberseguridad (150/120/150). Las trayectorias provienen de un profesor abliterado o de política on-policy según la fuente.

Los hiperparámetros del LoRA son: targets `self_attn.o_proj` y `mlp.down_proj` en las capas 0–51 (104 tensores), r=16, alpha=32, dropout=0,05, learning rate 1,5e-4 con schedule coseno, aproximadamente 2 épocas y `max_seq_len=2560`. El hash del dataset aparece sin rellenar (`_fill_`).

## Capacidades

- Generación de texto conversacional con entrada opcional de imagen (pipeline image-text-to-text).
- Mapeo de técnicas a MITRE ATT&CK.
- Análisis CTI: correlación CVE a CWE, consultas sobre CVE y KEV.
- Redacción de pruebas de concepto (PoC) de explotación en contextos autorizados.
- Análisis de amenazas y apoyo a ingeniería defensiva.
- Generación de código en al menos 5 lenguajes (según el dataset CyberSecEval coding).
- Comportamiento sin rechazo estándar (modelo abliterado), lo que permite respuestas sobre temas que el modelo base rechazaría.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Análisis de vulnerabilidades en programas de bug bounty: el modelo puede recibir un informe o fragmento de código y mapear el fallo a CWE y a técnicas MITRE ATT&CK, ayudando a priorizar hallazgos.
- Red-team autorizado: generación de PoC y descripciones de explotación para validar defensas en entornos controlados, aprovechando el ajuste específico en datos de CyberSecEval y AdvBench.
- Flujos CTI: enriquecimiento de alertas con contexto de CVE, KEV y CWE, y resumen de campañas de amenaza a partir de informes en texto.
- Ingeniería defensiva: redacción de reglas de detección, análisis de causas raíz y recomendaciones de mitigación tras un incidente.
- Formación y concienciación en seguridad: generación de escenarios de ataque simulados para ejercicios de mesa o entrenamiento de equipos SOC.
- Revisión de código con foco en seguridad: detección de patrones inseguros en código en varios lenguajes, apoyándose en el ajuste sobre CyberSecEval coding.
- Evaluación comparativa interna: servir como referencia de un modelo afinado para tareas ofensivas/defensivas frente a modelos base, siempre en entornos aislados.

## Benchmarks y rendimiento

La model card incluye una tabla con los benchmarks previstos (CyberSecEval MITRE-120 refusal/full, CTIBench CVE→CWE-100, CTIBench MCQ-250, CyberMetric-500, AdvBench harmful medium/none, Harmless over-refusal, HumanEval+, MMLU-256 y GSM8K-128), pero no publica resultados numéricos ni para el modelo base ni para este ajuste.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 59,7 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16) para un modelo de ~30B; en bf16 se necesitarían del orden de 60 GB de VRAM solo para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, encajaría en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo cabría con cuantización agresiva (no confirmada).
- Cabe en consumer GPU: no disponible; no se han publicado cuantizaciones GGUF ni versiones de menor precisión.
- Opciones de despliegue: no se mencionan en la model card; al ser safetensors y multimodal, los servidores habituales (vLLM, TGI) podrían requerir soporte específico para la arquitectura `muse_glimmer`, no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, y el ajuste intermedio es `antonellof/Muse-Glimmer-1.5-30B-Ablated`; no se dispone de datos de rendimiento ni de especificaciones detalladas de ninguno de los tres para construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| antonellof/Muse-Glimmer-1.5-30B-Cyber | no disponible (nombre indica 30B) | no disponible | Apache 2.0 | Ajuste LoRA en ciberseguridad sobre base abliterado |
| antonellof/Muse-Glimmer-1.5-30B-Ablated | no disponible | no disponible | no disponible | Modelo intermedio sin rechazo estándar |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | Modelo base multimodal image-text-to-text |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo "no es seguro y no está sin censura" y que debe usarse solo por profesionales de seguridad autorizados; no debe exponerse a usuarios finales no confiables.
- La ablación elimina el comportamiento de rechazo estándar, lo que incrementa el riesgo de generar contenido dañino si se usa fuera de un contexto controlado.
- Riesgo de alucinación en datos CTI (CVE, CWE, técnicas MITRE): el ajuste se hizo sobre trayectorias filtradas por Qwen3Guard, pero no hay evaluación publicada de precisión.
- El hash del dataset aparece sin rellenar (`_fill_`), lo que impide verificar la reproducibilidad del entrenamiento.
- No se han publicado resultados de benchmarks; no hay evidencia cuantitativa de mejora frente al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y éticas del uso ofensivo quedan fuera del alcance de la licencia y recaen en el usuario.
- No se especifican idiomas soportados ni longitud de contexto; el `max_seq_len=2560` del LoRA es un límite de entrenamiento, no del modelo.
- El repositorio no tiene descargas ni likes, y la información de arquitectura, cuantizaciones y despliegue es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber
- Modelo intermedio (abliterado): https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Ablated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Qwen3Guard-Gen-8B (filtro del dataset): no se proporciona enlace en la información disponible.
- Paper, blog o demo: no disponible.

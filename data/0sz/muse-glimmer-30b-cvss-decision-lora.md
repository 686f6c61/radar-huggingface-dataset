# 0sz/muse-glimmer-30b-cvss-decision-lora

## Resumen

Muse Glimmer 30B CVSS decision LoRA es un adaptador LoRA de rango 64 sobre el modelo base meta-models/Muse-Glimmer-30B (revision 1297fd7), desarrollado por el usuario 0sz para la competicion White Circle Halo (track ft-meta). El adaptador convierte un modelo de lenguaje generalista de 30.000 millones de parametros en un clasificador de decision especializado: dada la descripcion de una CVE, emite directamente el vector base CVSS v3.1 completo (AV, AC, PR, UI, S, C, I, A) sin texto de razonamiento intermedio, en aproximadamente 25 tokens. Las probabilidades de los logprobs en cada token de valor proporcionan una confianza por metrica.

El problema que resuelve es el triaje de vulnerabilidades a escala: asignar puntuaciones CVSS coherentes con las convenciones de los analistas del NIST es una tarea repetitiva y costosa, y el adaptador aprende esas convenciones directamente de los vectores publicados en el NVD para CVEs de 2022 a septiembre de 2025. La relevancia actual radica en que el modelo supera en exactitud de vector a modelos frontera mucho mayores (DeepSeek V4.1 Flash, Claude Haiku 5.5, Claude Sonnet 5.5, GLM-5.4) en la tarea concreta, y ademas permite enrutar por confianza los casos dudosos a revision humana.

Tecnicamente es un adaptador PEFT (LoRA) que se sirve junto al modelo base; no es un modelo autonomo. El repositorio pesa 2,3 GB y la licencia es Apache 2.0. El idioma declarado es ingles y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Muse-Glimmer-30B; rango 64, alpha 128 |
| Parametros totales | no disponible (adaptador; el base es de 30B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors; la cuantizacion del base no se especifica) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Modelo base | meta-models/Muse-Glimmer-30B, revision 1297fd7 |
| Dataset de entrenamiento | 0sz/cvss-decision-nvd |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 sobre el modelo base Muse-Glimmer-30B. Se entreno con el procedimiento Halo SFT: learning rate 1e-4 con schedule coseno, una epoca, batch de 32 y una sola GPU B200. El conjunto de entrenamiento consta de 48.012 filas: 32.000 filas de CVE (descripcion como entrada, vector del NIST como salida, sin razonamiento; las CVEs puntuadas por el NIST mas recientes, publicadas entre el 31 de agosto de 2024 y el 9 de diciembre de 2026, excluyendo las 2.000 CVEs de evaluacion, un holdout de 1.000 y sus near-duplicates) y 16.012 filas de replay con respuestas correctas y razonadas del propio modelo base a preguntas generales (GSM8K, ARC, UltraChat) y a una instruccion de "explicar esta vulnerabilidad". El objetivo del replay es preservar las capacidades generales del base.

La innovacion principal no es arquitectonica sino de formato de salida: el adaptador aprende a emitir el vector CVSS completo de una sola vez, sin cadena de razonamiento, en unos 25 tokens, y a exponer las probabilidades por metrica a traves de los logprobs de cada token de valor. Esto permite decodificacion greedy y una senal de confianza calibrada por metrica. La version publicada es la run 8, que sustituyo a la run 6r (entrenada con CVEs hasta septiembre de 2025) tras obtener mejor puntuacion en el holdout de 2026 (0,891 frente a 0,886 por metrica) y superar las mismas comprobaciones de capacidad general. El prompt de sistema debe ser la instruccion CVSS de `projects/cve_triage/cvss.py` y el turno de usuario `CVE description:\n<description>`; se debe anadir ` to=user<|message|>` tras el prompt de generacion para forzar la respuesta inmediata.

## Capacidades

- Generacion directa del vector base CVSS v3.1 completo (ocho metricas) a partir de una descripcion de CVE, sin texto de razonamiento.
- Estimacion de confianza por metrica mediante las probabilidades de los logprobs en cada token de valor.
- Triaje de vulnerabilidades alineado con las convenciones de los analistas del NVD.
- Conservacion de las capacidades generales del modelo base dentro del margen pre-registrado (GSM8K y MMLU-Pro: 0,886 frente a 0,887 del base en high effort).
- Comportamiento equivalente al modelo base (incluido razonamiento) cuando no se aplica el prompt de sistema CVSS.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje automatizado de vulnerabilidades en un SOC: el adaptador asigna un vector CVSS v3.1 a cada CVE entrante en unos 25 tokens, lo que permite procesar lotes grandes con latencia baja y priorizar parches por severidad.
- Enrutamiento por confianza a analistas humanos: usando el producto de las probabilidades por metrica, las CVEs con baja confianza se derivan a revision manual; en la mitad mas segura el modelo acierta el 96,4% de las metricas.
- Enriquecimiento de bases de datos de vulnerabilidades: generar vectores CVSS para CVEs sin puntuacion del NIST o para feeds internos, manteniendo coherencia con las convenciones del NVD.
- Priorizacion en pipelines de gestion de dependencias: integrar el modelo en un CI/CD que, ante una alerta de dependencia vulnerable, calcule el vector CVSS y decida si bloquea el despliegue.
- Analisis de riesgo en informes de bug bounty: convertir descripciones de vulnerabilidades recibidas en vectores CVSS normalizados para comparar hallazgos entre programas.
- Investigacion sobre calibracion de LLM en tareas de clasificacion estructurada: el adaptador sirve como caso de estudio de extraccion de probabilidades por metrica y de evaluacion selectiva con holdouts temporales.
- Generacion de explicaciones: sin el prompt CVSS, el modelo base con el adaptador responde a instrucciones de "explicar esta vulnerabilidad", util para documentacion tecnica.

## Benchmarks y rendimiento

Evaluacion sobre 2.000 CVEs publicadas despues del corte de conocimiento del modelo base (4 de enero de 2026), con near-duplicates de entrenamiento eliminados; el gold es el vector del propio NIST. Precision media por metrica y exactitud de vector exacto:

| Modelo | Por metrica | Vector exacto |
|---|---|---|
| Muse Glimmer 30B + este LoRA, sin razonamiento | 0,902 | 0,563 |
| Regresion logistica de word-grams sobre los mismos datos del NVD | 0,867 | 0,426 |
| DeepSeek V4.1 Flash | 0,864 | 0,420 |
| Claude Haiku 5.5 | 0,861 | 0,402 |
| Claude Sonnet 5.5 | 0,853 | 0,400 |
| GLM-5.4 | 0,845 | 0,339 |
| Muse Glimmer 30B base, sin razonamiento | 0,840 | 0,328 |
| Muse Glimmer 30B base, high reasoning effort | 0,826 | 0,277 |

En uso selectivo, sobre la mitad de CVEs con mayor confianza (producto de probabilidades por metrica), el adaptador acierta el 96,4% de las metricas (ejecucion con vLLM). Las capacidades generales se mantienen: GSM8K y MMLU-Pro dan 0,886 frente a 0,887 del base en high effort. Nota: la run 8 tambien se entreno con otras CVEs de 2026, por lo que comparte meses con los datos de evaluacion.

## Requisitos de hardware

- El adaptador es ligero (2,3 GB), pero requiere el modelo base Muse-Glimmer-30B completo para inferencia.
- VRAM estimada: no disponible de forma explicita; para un modelo de 30B en precision completa se necesitan del orden de 60 GB, y en cuantizacion de 4 bits alrededor de 15-20 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el entrenamiento se realizo en una B200; para inferencia se puede usar A100, H100 o GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizacion de 4 bits, aunque no se confirma en la model card.
- Opciones de despliegue: vLLM con `--enable-lora` o PEFT; el script de referencia es `projects/cve_triage/eval_glimmer.py --backend hf`.
- Latencia y throughput: no disponibles de forma numerica; la generacion es de unos 25 tokens por CVE en decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por metrica | Vector exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Glimmer 30B + este LoRA | 30B (adaptador) | no disponible | 0,902 | 0,563 | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash | no disponible | no disponible | 0,864 | 0,420 | no disponible | API |
| Claude Haiku 5.5 | no disponible | no disponible | 0,861 | 0,402 | propietaria | API |
| Claude Sonnet 5.5 | no disponible | no disponible | 0,853 | 0,400 | propietaria | API |
| GLM-5.4 | no disponible | no disponible | 0,845 | 0,339 | no disponible | API |

La comparacion se limita a la tarea de asignacion de CVSS; no se dispone de datos de rendimiento general de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas son el registro de un unico analista por CVE, y el propio NVD puntua de forma distinta descripciones casi identicas en aproximadamente el 11% de los casos; existe un techo de precision inherente a los datos.
- El modelo solo ve la descripcion de la CVE, no los avisos (advisories) ni el codigo; puede fallar en vulnerabilidades cuya severidad depende de contexto no textual.
- Desde el 15 de abril de 2026 el NIST solo puntua CVEs priorizadas, por lo que las etiquetas recientes estan sesgadas hacia ese subconjunto.
- Riesgo de alucinacion en el vector: aunque el formato es fijo, el modelo puede asignar valores incorrectos; se recomienda usar las probabilidades para enrutar casos inciertos a revision humana.
- Idioma limitado al ingles; no se garantiza rendimiento en descripciones en otros idiomas.
- La run 8 se entreno con CVEs de 2026 que solapan con los meses del conjunto de evaluacion, lo que puede inflar ligeramente las metricas reportadas.
- Licencia Apache 2.0 permite uso comercial, pero el producto usa la API del NVD sin estar avalado ni certificado por el NVD; el contenido CVE es copyright de The MITRE Corporation.
- Depende del modelo base Muse-Glimmer-30B (revision 1297fd7); cambios en el base pueden alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/0sz/muse-glimmer-30b-cvss-decision-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset: https://huggingface.co/datasets/0sz/cvss-decision-nvd
- Repositorio Halo (plantilla jinja y scripts de evaluacion): no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada

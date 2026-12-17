# MoMarzouk/Wartilho-Teacher-V4

## Resumen

Wartilho-Teacher-V4 (`V4.1-WaqfV2`, "Locked Offline Teacher") es un sistema de reconocimiento automático del habla (ASR) especializado en recitación coránica en árabe, desarrollado por MoMarzouk y publicado con licencia MIT. No es un modelo de lenguaje generativo, sino un pipeline de ASR y verificación acústica compuesto por un backbone `LocalConformer10ms` de 18,6 millones de parámetros entrenado desde cero, un alineador fonético neural (MFA) con resolución de 10 ms y siete verificadores físicos de reglas de tajweed, entre ellos el módulo `Waqf-V2` para detección de pausas.

El sistema se distribuye como checkpoints PyTorch (`.pt`) que se ejecutan sobre el modelo congelado `MoMarzouk/Wartilho-Teacher-V3/best_model.pt`, con un tamaño de repositorio de 11,1 GB. Su relevancia radica en que evalúa reglas de recitación (madd, qalqalah, ikhfa, ghunnah, waqf) mediante verificación acústica explícita en lugar de depender únicamente de la salida del ASR, y reporta métricas de validación ciega zero-shot sobre conjuntos de datos públicos de recitación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LocalConformer10ms (Conformer local, resolución temporal de 10 ms) + alineador MFA neural + 7 verificadores acústicos de tajweed |
| Parametros totales | 18,6 M (backbone `LocalConformer10ms`); checkpoints adicionales: 53,4 MB (`best_v41_waqfv2.pt`), 38,3 MB (`best_v41.pt`), 15,5 MB (`waqf_v2_module.pt`), 74,6 MB (`best_stage2a.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (recitación coránica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El backbone es un `LocalConformer10ms` de 18,6 millones de parámetros entrenado íntegramente desde cero (100% from-scratch) bajo licencia MIT. Sobre él se ejecuta un alineador fonético neural con resolución de 10 ms (Neural MFA Aligner) y siete verificadores acústicos físicos de reglas de tajweed. La versión `V4.1-WaqfV2` añade un módulo dedicado `Waqf-V2` (con `waqf_stem` y `head_waqf`) que se ejecuta sobre el modelo congelado de la versión V3 (`MoMarzouk/Wartilho-Teacher-V3/best_model.pt`).

El checkpoint final `best_v41_waqfv2.pt` corresponde al paso 6.000 con pesos EMA. El autor declara "zero regression across all 299 non-waqf tensors", es decir, que la integración del módulo de waqf no degrada los tensores del resto de tareas. El repositorio incluye además artefactos de evaluación y calibración bloqueados (`final_paper_benchmark.json`, `calibration_v41.json`, `waqf_v2_report.json`, `v41_manifest.json`) y una línea base de ablación `best_stage2a.pt` (74,6 MB). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) para recitación coránica en árabe, con métrica de error fonético (PER) sobre el alfabeto Base35.
- Alineación fonética neural con resolución de 10 ms (Neural MFA Aligner).
- Verificación acústica de reglas de tajweed: Madd Munfasil, Qalqalah Kubra, Ikhfa, Madd Arid y ghunnah de noon cerrada ("Tight Noon Ghunnah").
- Detección de waqf (pausas en la recitación) mediante el módulo dedicado `Waqf-V2`, con evaluación zero-shot sobre habla humana real.
- Evaluación de ocultación (`concealment`) y separación de tide (`separate_tide`).
- Funcionamiento offline ("Locked Offline Teacher"), sin dependencia de servicios externos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio fuera del dominio de ASR coránico.

## Casos de uso

- Corrección automática de recitación en aplicaciones educativas: el pipeline compara la recitación del alumno con las reglas de tajweed mediante los siete verificadores acústicos, señalando errores concretos de madd, qalqalah o ghunnah con resolución de 10 ms.
- Evaluación de exámenes de recitación: el alineador MFA permite localizar el instante exacto de cada fonema y detectar pausas (waqf) incorrectas en grabaciones de alumnos, sustituyendo la escucha manual.
- Aplicaciones móviles de aprendizaje del Corán: el modelo está pensado para ejecución offline (checkpoints de 15-53 MB sobre un backbone de 18,6 M de parámetros) y se ha evaluado sobre habla real de móvil (`eval_retasy_golden`, PER Base35 del 5,18%).
- Investigación en ASR de árabe clásico: como línea base reproducible con licencia MIT y artefactos de calibración bloqueados, sirve para comparar nuevas técnicas de alineación fonética o verificación acústica.
- Control de calidad en plataformas de audio coránico: detección automática de recitaciones con errores de tajweed antes de su publicación, usando los umbrales de los verificadores (por ejemplo, AUC de 0,9624 en el MACRO-5 unificado).
- Sistemas de búsqueda y segmentación de audio coránico: el alineador de 10 ms permite indexar grabaciones por versículo, palabra o regla de recitación, facilitando la búsqueda dentro de archivos de audio largos.
- Evaluación comparativa de modelos de ASR coránico: los conjuntos de evaluación públicos (`obadx/qdat_bench`, `obadx/qdat`) y las métricas publicadas permiten contrastar otros modelos frente a este sistema.

## Benchmarks y rendimiento

Resultados de validación ciega zero-shot sobre habla humana real (`obadx/qdat_bench`, 159 hablantes, configuración D):

| Metrica | Wartilho-Teacher-V4 | Referencia (`obadx/muaalem-model-v3_2`) |
|---|---|---|
| Base35 Phonetic PER% | 2,22% (masculino 2,01%, femenino 2,30%) | 3,31% (-33% de errores relativos) |
| Madd Munfasil (2h vs >=4h) | 0,9846 (rho=0,855; 97,2%); config C 0,9944 | no disponible |
| Qalqalah Kubra | 0,9858 (Fusion, AP=0,992); Head=0,9674; b_span=0,9815 | no disponible |
| Ikhfa (أنت, misma ت) | 0,8959 (+16,2 pp sobre muaalem) | no disponible |
| Madd Arid | 0,9573 (rho=0,799; 91,7%) | no disponible |
| Tight Noon Ghunnah | 0,9885 (95,0%) | no disponible |
| Unified MACRO-5 AUC | 0,9624 | no disponible |
| Zero-Shot Human Waqf-V2 | 0,8707 (ValMFA Mid-Ayah = 0,9554 / 96,81%) | no disponible |
| `obadx/qdat` completo (1.505/1.505) | separate_tide = 0,9589; the_tight_noon = 0,9806; concealment = 0,8515 | no disponible |
| `eval_retasy_golden` (móvil real) | Correct Base35 PER = 5,18% | 6,47% (-20% de errores) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints son pequeños (15,5-74,6 MB) y el backbone tiene 18,6 M de parámetros, por lo que la huella de memoria es reducida, pero el repositorio completo ocupa 11,1 GB en disco.
- GPU recomendadas: no disponibles; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque el autor no publica requisitos.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del backbone, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: no disponibles; los pesos están en formato PyTorch (`.pt`), sin versiones GGUF ni integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PER Base35) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wartilho-Teacher-V4 | 18,6 M (backbone) | No aplica (ASR) | 2,22% (zero-shot, qdat_bench) | MIT | Hugging Face (`MoMarzouk/Wartilho-Teacher-V4`) |
| `obadx/muaalem-model-v3_2` | No disponible | No aplica (ASR) | 3,31% (zero-shot, qdat_bench); 6,47% en móvil real | No disponible | Hugging Face (`obadx`) |
| `MoMarzouk/Wartilho-Teacher-V3` | No disponible | No aplica (ASR) | No disponible | No disponible | Hugging Face (`MoMarzouk`) |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está especializado exclusivamente en recitación coránica en árabe; no es un ASR general ni un modelo de lenguaje.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los verificadores acústicos pueden producir falsos positivos o falsos negativos en reglas de tajweed; la métrica de `concealment` (0,8515) es la más baja de las reportadas.
- Limitaciones de idioma: solo árabe coránico; no se documenta soporte para otros dialectos ni para árabe conversacional.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo depende del checkpoint congelado `Wartilho-Teacher-V3` cuyas condiciones de licencia no se detallan en la información disponible.
- Caveats para producción: el sistema está etiquetado como "Locked Offline Teacher" y no se documentan requisitos de hardware, latencia ni guías de despliegue; el repositorio pesa 11,1 GB, lo que puede complicar la distribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se han publicado resultados de benchmarks fuera de los conjuntos coránicos citados; no hay datos de MMLU, HumanEval ni GSM8K porque el modelo no es de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/MoMarzouk/Wartilho-Teacher-V4
- Modelo base congelado: https://huggingface.co/MoMarzouk/Wartilho-Teacher-V3
- Referencia comparativa: https://huggingface.co/obadx/muaalem-model-v3_2
- Conjunto de evaluación: `obadx/qdat_bench` y `obadx/qdat` (referenciados en la model card; no se proporcionan URLs directas)
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.

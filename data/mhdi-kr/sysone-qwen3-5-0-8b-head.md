# mhdi-kr/sysone-qwen3.5-0.8b-head

## Resumen

SysOne es una cabeza de decisión multi-tarea calibrada de apenas unos 4 MB (`head.safetensors` más un adaptador LoRA en `lora_adapter/`) que se acopla quirúrgicamente al backbone de texto de `Qwen/Qwen3.5-0.8B`, al que se le ha retirado la `lm_head`. El modelo combina una fusión de características de 4 capas con un adaptador LoRA (`r=8, alpha=16`) y está destilado desde un profesor `Qwen4-35B-A3B` mediante objetivos blandos promediados por permutaciones comparativas sobre cinco benchmarks de Hugging Face. Lo publica el usuario mhdi-kr bajo licencia Apache 2.0 el 16 de diciembre de 2026.

El problema que aborda es el coste y la latencia de razonamiento deliberativo ("system two"): en lugar de generar cadena de pensamiento token a token, la cabeza produce directamente una decisión calibrada sobre tres primitivas (`choice`, `score` y `noul`) para tareas de clasificación y puntuación. Sobre 100 preguntas de evaluación, mejora la precisión media de 40,0% del backbone en zero-shot a 66,0%, con un descenso del 48% en la divergencia KL respecto al profesor y una tasa de cambio (flip rate) del 0,0%.

Es relevante por su eficiencia extrema: solo entrena 1.068.233 parámetros sobre un total de 753,5 millones (el 0,14%), lo que permite desplegar un clasificador calibrado multi-tarea sobre un modelo de menos de mil millones de parámetros en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer `Qwen3_5TextModel` (sin `lm_head`) + cabeza de fusión de 4 capas + adaptador LoRA (`r=8, alpha=16`) |
| Parametros totales | 753,5 millones en el backbone; 1.068.233 parámetros entrenables (0,14% del total: 527K de cabeza + 541K de LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`head.safetensors` + `lora_adapter/`), configuración `decision_config.json` |

## Arquitectura y entrenamiento

El modelo no es un generador de texto: está diseñado como un clasificador de decisión que sustituye la `lm_head` original por una cabeza de fusión de características de 4 capas, acoplada a un adaptador LoRA de rango 8 y alpha 16. La salida se calibra por primitiva (`choice`, `score`, `noul`) mediante escalado de temperatura con L-BFGS evaluado por validación. La pérdida combinada es `KL + 0.25·Brier + 0.25·OrdinalEMD + 0.05·L2PriorAnchor`, con 3 épocas, AdamW a `lr=2e-4` y early stopping por KL de validación. Es importante señalar que hasta 541K de parámetros de LoRA son entrenables durante el ajuste.

El profesor es el modelo `Qwen4-35B-A3B` (`qwen4:latest`), del que se extraen `logprobs` comparativos promediados por permutaciones. Los datos de entrenamiento provienen de cinco benchmarks públicos de Hugging Face (`fancyzhx/ag_news`, `nyu-mll/glue` —incluyendo MNLI y STSB—, `google/boolq` y `allenai/ai2_arc`), que cubren las tres primitivas. El proceso completo tiene 6 etapas de destilación, calibración y evaluación, documentadas en `eval_report.md`.

## Capacidades

- Clasificación multi-clase mediante la primitiva `choice` (por ejemplo, categorización de noticias con AG News).
- Predicción de puntuación ordinal de 0 a 5 mediante la primitiva `score` (similitud semántica en STSB).
- Verificación de verdad/falsedad/no verificable mediante la primitiva `noul` (BoolQ).
- Salidas probabilísticas calibradas con Brier y KL reducidos respecto al profesor.
- Abstención controlada mediante cobertura: en ag_news alcanza 100% de precisión al 50% de cobertura; en MNLI, 90% al 50% de cobertura.
- Integración con el tokenizador de `Qwen/Qwen3.5-0.8B` y carga mediante `SysOneForDecision.from_pretrained_qwen`.
- Sin capacidades de generación de texto libre, tool calling, agentes ni visión; es exclusivamente un back-end de decisión.

## Casos de uso

- **Enrutamiento de noticias a bajo coste**: la primitiva `choice` clasifica titulares y leads de ag_news con 80% de precisión (100% al 50% de cobertura), apropiado para aumentar un sistema de tagging de contenidos en producción sin invocar un modelo generativo.
- **Detección de abstención en pipelines críticos**: la cobertura selectiva (100% exactitud al 50% de cobertura en ag_news) permite derivar solo los casos dudosos a un modelo mayor o a revisión humana.
- **Verificación de respuestas en sistemas RAG**: la primitiva `noul` responde preguntas de sí/no o no verificable (90% en BoolQ), útil para filtrar documentos contextuales antes de una respuesta generativa.
- **Similitud semántica en búsqueda y deduplicación**: la primitiva `score` estima similitud ordinal 0–5 (45% en STSB frente a 15% zero-shot), útil para ranking barato de pares de textos en índices internos.
- **Inferencia de lenguaje natural en asistentes educativos**: la primitiva `choice` sobre MNLI (70% de precisión) puede usarse para filtrar informes QA y quizzes automáticos generados por otro modelo.
- **Pre-filtrado en pipelines de datos masivos**: dado su tamaño (~4 MB adicionales sobre un backbone de 753,5M), puede ejecutarse en CPU o GPU de gama baja para etiquetar lotes antes de un proceso más costoso.

## Benchmarks y rendimiento

Evaluación multi-tarea con 100 preguntas retenidas por benchmark (5 benchmarks):

| Benchmark (primitiva) | Zero-Shot 0.8B | SysOne | Ganancia de precisión | Acuerdo con profesor | KL (↓) | Brier (↓) | Flip rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| ag_news (`choice`) | 40,0% | 80,0% (100% @ 50% cov) | +40,0% | 35% → 90% | 1,128 → 0,172 | 0,729 → 0,294 | 0,0% |
| mnli (`choice`) | 30,0% | 70,0% (90% @ 50% cov) | +40,0% | 35% → 65% | 0,408 → 0,251 | 0,670 → 0,438 | 0,0% |
| boolq (`noul`) | 60,0% | 90,0% | +30,0% | 70% → 70% | 0,877 → 0,781 | 0,299 → 0,104 | 0,0% |
| stsb 0–5 (`score`) | 15,0% | 45,0% (3×) | +30,0% | 25% → 65% | 0,990 → 0,308 | 0,835 → 0,697 | 0,0% |
| arc (`choice`) | 55,0% | 45,0% | −10,0% | 55% → 45% | 0,752 → 0,654 | 0,712 → 0,617 | 0,0% |
| Promedio 5 tareas | 40,0% | 66,0% | +26,0% | 44% → 67% | 0,831 → 0,433 (−48%) | 0,649 → 0,430 (−34%) | 0,0% |

## Requisitos de hardware

- El backbone tiene 753,5 millones de parámetros; el artefacto adicional pesa alrededor de 4 MB total (`head.safetensors` + `lora_adapter/`).
- Cabe en GPU de consumo (RTX 4090, RTX 3090, incluso RTX 4070 con cuantización 8-bit/4-bit) por el tamaño del backbone; no se publican cifras oficiales de VRAM.
- Puede ejecutarse en CPU para cargas de baja concurrencia, dado que la cabeza acelera la decisión frente a generación autoregresiva.
- No se especifican recomendaciones de GPU ni despliegue (vLLM, TGI, llama.cpp, Ollama) en la información disponible; la carga usa `transformers` más el paquete `sysone`.
- Latencia y throughput no están documentados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SysOne (Qwen3.5-0.8B + head + LoRA) | 753,5M (+4 MB) | no disponible | 66,0% avg 5 tareas | Apache 2.0 | Hugging Face (`mhdi-kr/sysone-qwen3.5-0.8b-head`) |
| Qwen/Qwen3.5-0.8B zero-shot | 753,5M aprox. | no disponible | 40,0% avg 5 tareas | (no disponible en la información) | Hugging Face (`Qwen/Qwen3.5-0.8B`) |
| Qwen4-35B-A3B (profesor) | no disponible | no disponible | Acuerdo profesor SysOne 67% | no disponible | no disponible |
| Clasificadores fine-tuned por tarea (referencia conceptual) | típicamente 100M–1B | no aplica | variable | variable | no disponible |

## Limitaciones y advertencias

- La evaluación se limita a 100 preguntas por benchmark y a cinco conjuntos english-first; los resultados en otros idiomas no están documentados.
- En `arc` se degrada la precisión (−10,0% frente al zero-shot), pese a la mejora global en el resto de tareas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base `Qwen/Qwen3.5-0.8B` tiene su propia licencia que debe cumplirse; no se detalla en la información disponible.
- Solo emite salidas de decisión (`choice`, `score`, `noul`); no sustituye a un generador de texto ni soporta tool calling, multi-step reasoning o razonamiento libre.
- Los datos de entrenamiento provienen de benchmarks públicos de Hugging Face, con riesgo de sesgo de dominio y de contaminación si esos benchmarks han circulado ampliamente.
- No hay documentación sobre cuantización, longitud máxima de contexto efectivo ni idiomas soportados; conviene validar antes de producción.
- El paquete `sysone` y el checkpoint inicial aparecen con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay evidencia pública de uso en producción.

## Enlaces

- https://huggingface.co/mhdi-kr/sysone-qwen3.5-0.8b-head
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Evaluación: `eval_report.md` en el repositorio de Hugging Face del modelo
- Datasets: https://huggingface.co/datasets/fancyzhx/ag_news
- Datasets: https://huggingface.co/datasets/nyu-mll/glue
- Datasets: https://huggingface.co/datasets/google/boolq
- Datasets: https://huggingface.co/datasets/allenai/ai2_arc

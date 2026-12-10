# hsilvosa/rewindcast-inkling2-mini

## Resumen

RewindCast Inkling-2-Mini es un modelo de lenguaje especializado en pronóstico binario causal y análisis de investigación fundamentado en evidencias, desarrollado por el usuario hsilvosa. Se trata de un fine-tuning del modelo base thinkingmachines/Inkling-2-Mini, una arquitectura MoE con bucles (inkling2_loop) de aproximadamente 26.400 millones de parámetros, entrenado con el framework Halo 1.3.1 sobre un corpus de 1.528 mercados con cero filtración temporal, en el marco de la competición White Circle Halo (pista ft-inkling).

El modelo resuelve un problema concreto: dada una pregunta sobre un evento binario, sus criterios de resolución, una fecha de corte estricta (as_of_date) y entre 3 y 5 fuentes web congeladas en el tiempo (obtenidas mediante búsqueda dual con Linkup Rewind y excluyendo dominios de mercados de predicción y apuestas), el modelo razona paso a paso y emite un objeto JSON compacto con una probabilidad calibrada, citas textuales verificables, un cálculo aritmético en Python ejecutable y una nota de incertidumbre.

Es relevante porque aborda el problema de la previsión causal sin filtración de información futura, un requisito crítico para evaluar modelos de pronóstico de forma honesta. El modelo combina razonamiento con protocolo aritmético calc-first, citas byte-exactas y calibración de probabilidades, lo que lo sitúa como una herramienta específica para investigación y análisis de eventos, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (inkling2_loop), transformer con atención eager |
| Parametros totales | 26.386.412.544 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con max_length de 8192) |
| Tipos de cuantizacion | no disponible (pesos en BF16, 13 shards) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 13 shards) |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini emplea una arquitectura MoE con bucles (inkling2_loop), un diseño que repite módulos del transformer para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El fine-tuning se realizó con LoRA de rango 32 y alpha 64 sobre los módulos de atención .linear, con packing activado, longitud máxima de 8192, tasa de aprendizaje de 8e-5 y 3 épocas, completando el entrenamiento en 3.021 segundos sobre una única GPU NVIDIA H200. El checkpoint final (checkpoint-285) se fusionó en 13 shards BF16 en 229 segundos.

El corpus de entrenamiento consta de 776 trazas ciegas equilibradas YES/NO generadas con un protocolo calc-first, producidas por openai: gpt-5.4 viendo exclusivamente las fuentes congeladas en as_of_date, sin valores extremos fuera del rango [0,15, 0,85]. Se añadieron 119 trazas de validación ciegas sin filtrar. El corpus completo (hsilvosa/rewindcast-v1) contiene 1.528 mercados con separación estricta entre train (1.202 filas, hasta 2025-09-16), val (120 filas, hasta 2026-01-31) y test (206 filas, con cierre en 2026). La pérdida de evaluación mostró una progresión monótona de 0,4208 a 0,4078 y finalmente 0,4059. El modelo incorpora un protocolo de razonamiento interno con etiquetas think y un protocolo aritmético calc-first que exige verificar la probabilidad emitida mediante un cálculo Python de una línea con tolerancia de 0,025.

## Capacidades

- Pronóstico binario causal con fecha de corte estricta: genera una probabilidad calibrada, una dirección y una banda de confianza (low, moderate, high) vinculada estrictamente a |p - 0,5|.
- Extracción de evidencias verificables: produce entre 1 y 4 citas textuales byte-exactas (mínimo 20 caracteres) copiadas de las fuentes congeladas, etiquetadas como PRO_YES, PRO_NO o CONTEXT.
- Verificación aritmética ejecutable: emite un script Python de una línea (base, pro_yes, pro_no, p) que debe coincidir con la probabilidad declarada con tolerancia de 0,025.
- Razonamiento paso a paso con etiquetas think y protocolo calc-first.
- Salida estructurada en JSON compacto con campos base_rate, probability, direction, confidence_band, evidence, python_calc, key_drivers y uncertainty_note.
- Capacidad de investigación fundamentada: analiza fuentes web congeladas en el tiempo y sintetiza argumentos a favor y en contra.
- Capacidades generales preservadas: GSM8K-40 al 100,0 % y Format-IF-20 al 100,0 % (frente al 95,0 % del base).
- Soporte de ejecución de código en sandbox (Daytona): 59/60 scripts ejecutados correctamente y 58/60 coincidentes en el conjunto de test.
- Capacidad multimodal de entrada (pipeline image-text-to-text), aunque el uso documentado es texto.
- No se documenta soporte de tool calling genérico ni de agentes multi-paso más allá del flujo de pronóstico descrito.

## Casos de uso

- Pronóstico de eventos con información congelada: el modelo recibe fuentes con fecha de corte y emite una probabilidad calibrada con citas verificables, adecuado para investigación retrospectiva y auditoría de decisiones pasadas sin filtración de información futura.
- Análisis de investigación fundamentado: dado un conjunto de 3 a 5 fuentes web, el modelo extrae citas textuales exactas y las clasifica como evidencia a favor, en contra o contextual, lo que permite construir informes auditables.
- Evaluación de calibración de modelos de pronóstico: la banda de confianza y el Brier Score permiten medir la calidad probabilística en pipelines de evaluación, con resultados documentados de Brier 0,2514 y ROC AUC 0,6165.
- Verificación aritmética automatizada: el campo python_calc puede ejecutarse en un sandbox (Daytona) para validar que la probabilidad emitida es coherente con las evidencias, con una tasa de coincidencia del 96,67 % en test.
- Generación de informes estructurados en JSON: la salida compacta y validada por esquema (99,51 % de validez JSON) facilita la integración en pipelines de datos y sistemas de alerta.
- Auditoría de sesgo temporal: el modelo se ha evaluado con 412 llamadas a la API de eventos y 0 marcas de hindsight temporal, lo que lo hace adecuado para verificar que un sistema de pronóstico no utiliza información posterior a la fecha de corte.
- Análisis de mercados de predicción (con cautela): aunque entrenado excluyendo dominios de apuestas, puede emplearse para contrastar probabilidades de mercado con probabilidades derivadas de evidencias, si bien su Brier (0,2514) aún supera al de la multitud de Polymarket (0,2021).

## Benchmarks y rendimiento

Evaluación en el benchmark retenido de 2026 (n = 206, 3 semillas: 42, 43, 44, GPU Modal H200). Todas las preguntas de test cierran estrictamente en 2026, con cero solapamiento con train o val y cero URLs de mercados de predicción.

| Modelo | Presupuesto (effort) | Strict Grounded Pass ↑ | JSON válido ↑ | Esquema válido ↑ | PyCalc Match ↑ | Citas exactas ↑ | Brier ↓ | Log Score ↓ | Dir Acc ↑ | ROC AUC ↑ | Latencia p50 ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini | 768 (0,2) | 4,53 % | 5,83 % | 5,50 % | 5,66 % | 4,85 % | 0,2550* | 0,7071 | 3,07 % | — | 8,16 s |
| Base Inkling-2-Mini | 1536 (0,1) | 76,21 % | 96,12 % | 84,79 % | 94,66 % | 88,03 % | 0,2567 | 0,7167 | 54,69 % | — | 14,71 s |
| RewindCast SFT v3 | 768 (0,2) | 89,81 % ± 2,22 % | 99,51 % | 99,51 % | 97,90 % | 91,42 % | 0,2514 (0,2494 cons.) | 0,7011 | 57,77 % | 0,6165 | 7,13 s |

\*El base con 768 no completó el JSON en el 94,2 % de las filas y recurrió a 0,50 por defecto, por lo que el base con 1536 (effort=0,1) es la comparación justa.

Guardarraíles de capacidad general: GSM8K-40 = 100,0 % (frente a 100,0 % del base) y Format-IF-20 = 100,0 % (frente a 95,0 % del base, +5,0 pp). Sandbox Daytona: 59/60 (98,33 %) de ejecución y 58/60 (96,67 %) de coincidencia en scripts python_calc de test, 50/50 en scripts de train y 60/60 en scripts de test de SMPO v1. Auditoría de 3 políticas White Circle: 0/206 marcas de hindsight temporal en 412 llamadas. Ablación de calibración y SMPO v1 (n = 187): la etapa 2 SMPO v2 mejoró monótonamente sobre SFT v2 (Strict Pass 89,1 % → 90,6 %, JSON 100,0 %, PyCalc 99,64 %, ECE 0,1702 → 0,0853, Brier 0,2678 → 0,2563).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (26,4 mil millones de parámetros) se requieren aproximadamente 52,8 GB solo para los pesos, más overhead de activaciones y contexto; el repo ocupa 52,8 GB en 13 shards. Con cuantización a 8 bits se reduciría a unos 26-27 GB, y a 4 bits a unos 13-14 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el modelo se entrenó y evaluó en NVIDIA H200; para inferencia en BF16 se necesita una GPU con 80 GB (H100, A100 80GB, H200). En consumer GPU no cabe en BF16.
- Cabe en consumer GPU solo con cuantización agresiva (4 bits) en GPUs de 16-24 GB (RTX 4090, RTX 3090), aunque no hay cuantizaciones publicadas ni validación documentada.
- Opciones de despliegue: transformers con atención eager y el parche apply_inkling2_patches de Halo. El modelo base inkling2_loop no está soportado aún en vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia p50 de 7,13 s en H200 con effort=0,2 (frente a 8,16 s del base con 768 y 14,71 s del base con 1536). No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Strict Grounded Pass | Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RewindCast Inkling-2-Mini | ~26,4 mil millones | no disponible | 89,81 % | 0,2514 | Apache 2.0 | Hugging Face |
| Base Inkling-2-Mini (1536) | ~26,4 mil millones | no disponible | 76,21 % | 0,2567 | no disponible | Hugging Face |
| Multitud de Polymarket (referencia) | no aplica | no aplica | no disponible | 0,2021 | no aplica | no aplica |

La comparación principal es con su modelo base, sobre el que mejora el Strict Grounded Pass en 13,6 puntos porcentuales, la validez JSON en 3,4 pp y reduce el Brier de 0,2567 a 0,2514. Frente a la multitud de Polymarket, el modelo aún queda por detrás en Brier (0,2514 frente a 0,2021), aunque opera sin precios de libro de órdenes en vivo. No se dispone de datos de otros modelos de pronóstico comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés sobre mercados de eventos binarios con p_market en [0,12, 0,88] y 3-5 fragmentos web congelados; sin precios de libro de órdenes en vivo ni agregadores de encuestas, el Brier (0,2514) aún supera al de la multitud de Polymarket (0,2021).
- La etapa 2 SMPO v3 sobre SFT v3 se omitió por agotamiento de créditos de GPU promocionales de Modal; la ablación v1 de SMPO v2 sugiere que una etapa on-policy adicional reduciría el ECE un 49,9 % y elevaría el Strict Grounded Pass al 90,6 %.
- El modelo base inkling2_loop no está soportado en vLLM, por lo que la inferencia usa transformers con atención eager (7,13 s p50 en H200), lo que limita el throughput en producción.
- Riesgo de alucinación en las citas: aunque el modelo se evalúa con citas byte-exactas (91,42 % en test), un 8,58 % de las citas no son exactas, lo que puede comprometer la verificabilidad en entornos productivos.
- Dependencia de la calidad y cobertura de las fuentes congeladas: el pronóstico está acotado a las 3-5 fuentes proporcionadas; fuentes sesgadas o incompletas degradan la calibración.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini puede tener condiciones adicionales no detalladas en la información disponible.
- El modelo está especializado en pronóstico binario y no debe usarse como modelo de propósito general; sus capacidades generales se limitan a los guardarraíles evaluados (GSM8K-40 y Format-IF-20).
- No se documentan sesgos específicos más allá de la limitación al inglés y al dominio de mercados de eventos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/rewindcast-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/hsilvosa/rewindcast-v1
- Framework Halo (apply_inkling2_patches): no disponible en la información proporcionada
- Linkup Rewind (búsqueda point-in-time): no disponible en la información proporcionada
- Daytona (sandbox de ejecución): no disponible en la información proporcionada
- Competición White Circle Halo: no disponible en la información proporcionada

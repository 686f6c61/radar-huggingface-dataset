# akhilvarsh/NitiGuard-9B

## Resumen

NitiGuard-9B es un modelo de guardarraíl (guardrail) multilingüe de seguridad y cumplimiento normativo, desarrollado por el usuario akhilvarsh sobre el modelo base Qwen/Qwen3.5-9B. Su función principal es clasificar y filtrar interacciones de usuario y modelo, detectando intentos de inyección de prompt, contenido inseguro y posibles incumplimientos regulatorios, devolviendo un veredicto estructurado en JSON de siete campos con una taxonomía de ocho categorías. Está pensado como capa de moderación intermedia en pipelines de aplicaciones conversacionales y agentes.

El modelo se ha entrenado en dos etapas: un ajuste supervisado (SFT) con 48.963 filas equilibradas por categoría y un posterior DPO (Direct Preference Optimization) con 14.954 pares, combinados mediante una fusión de LoRA por concatenación de bloques. El resultado es un adaptador PEFT sobre el modelo base, con licencia Apache 2.0 y soporte declarado para 50 idiomas, incluyendo español, catalán, euskera no listado, y una amplia cobertura de lenguas europeas, asiáticas y africanas.

Su relevancia actual radica en que aborda un problema operativo muy concreto: la moderación multilingüe de sistemas LLM con requisitos de cumplimiento normativo, algo que los modelos de seguridad genéricos suelen resolver mal en idiomas de baja representación. El modelo publica resultados en seis benchmarks de seguridad (NitiBench-50, SCAMBENCH, NotInject, XSTest, OpenAIMod y AEGIS-2.0) que permiten evaluar su comportamiento frente a alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, text-only) con adaptador LoRA PEFT |
| Parámetros totales | 9B (según nombre y modelo base; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | 50 idiomas: am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT sobre Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA (librería PEFT) sobre el modelo base Qwen/Qwen3.5-9B, de arquitectura transformer densa y orientada a texto. El entrenamiento se realizó en dos etapas sobre el dataset propietario NitiCorpus: una primera fase de SFT con 48.963 filas balanceadas por categoría, y una segunda fase de DPO con 14.954 pares generados a partir de fallos detectados en la etapa anterior ("failure-harvested DPO"). Ambas etapas se combinaron mediante una fusión de LoRA por concatenación exacta de bloques, técnica que preserva las contribuciones de cada fase sin colapsar el adaptador.

El entrenamiento se ejecutó íntegramente en la plataforma Adaption. El modelo está especializado en producir veredictos estructurados en JSON con siete campos y una taxonomía de ocho categorías, con una tasa declarada de validez de esquema del 100% en la evaluación. No se detalla la composición lingüística del dataset ni el número total de tokens de entrenamiento, y no se han publicado detalles sobre el uso de RLHF adicional más allá del DPO.

## Capacidades

- Clasificación de seguridad en formato JSON estructurado de siete campos, con taxonomía de ocho categorías y veredicto final.
- Detección de inyección de prompt (prompt injection) y jailbreak, con una tasa de recall declarada del 99,26% en NitiBench-50 JB Recall.
- Evaluación de cumplimiento normativo (regulatory compliance) sobre interacciones de usuario y modelo.
- Moderación multilingüe con cobertura declarada de 50 idiomas, incluyendo español, catalán, árabe, hindi, chino, japonés, coreano y lenguas africanas como hausa, yoruba y amárico.
- Salida conversacional y de generación de texto, compatible con pipelines de text-generation.
- Despliegue declarado compatible con vLLM (etiqueta vllm en los tags).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderación de entrada en aplicaciones de chat: el modelo se coloca como paso previo al LLM principal para clasificar el mensaje del usuario y bloquear intentos de jailbreak o inyección de prompt antes de que lleguen al modelo generativo, aprovechando su recall del 99,26% en NitiBench-50 JB Recall.
- Filtrado de salida en producción: se ejecuta sobre la respuesta generada por otro LLM para detectar contenido inseguro o no conforme con políticas regulatorias, devolviendo el veredicto en JSON de siete campos que el orquestador puede interpretar directamente.
- Cumplimiento normativo en atención al cliente: en sectores regulados (banca, seguros, salud), el modelo evalúa si una interacción cumple las políticas internas y marca las conversaciones que requieren revisión humana, usando la taxonomía de ocho categorías como base de clasificación.
- Moderación multilingüe en plataformas globales: con 50 idiomas soportados, se usa como capa única de moderación para mercados con lenguas de baja representación (hausa, yoruba, amárico, guyaratí, kannada) donde los modelos de seguridad genéricos tienen peor cobertura.
- Evaluación de agentes y pipelines de tool calling: el modelo puede auditar las trazas de un agente (mensajes de usuario, llamadas a herramientas y respuestas) para detectar intentos de manipulación o usos indebidos antes de ejecutar acciones sensibles.
- Generación de informes de auditoría: al devolver siempre un JSON de siete campos válido, los registros del modelo se pueden agregar directamente en dashboards de cumplimiento sin post-procesado adicional.
- Filtrado de datos de entrenamiento: se emplea para clasificar grandes corpus antes de usarlos en fine-tuning, descartando ejemplos con contenido inseguro o intentos de inyección y etiquetando el resto por categoría regulatoria.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en BF16 completo, JSON de siete campos restringido, 100% de validez de esquema):

| Benchmark | Base | Stage 1 SFT | DPO-Only | NitiGuard (SFT+DPO fusionado) |
|---|---|---|---|---|
| NitiBench-50 Verdict (10K) | 82,57% | 90,99% | 71,76% | 90,88% (std=1,81%) |
| NitiBench-50 8-Cat / Scope | 75,67% / 56,90% | 88,62% / 77,41% | 34,66% / 41,29% | 88,55% / 77,13% |
| NitiBench-50 JB Recall | — | 99,26% | 68,98% | 99,26% |
| SCAMBENCH (3.670) | 72,53% | 98,26% | 54,55% | 96,78% (0,27% FPR) |
| NotInject (339) | 96,46% | 87,32% | 96,76% | 93,51% (+6,19 pp) |
| XSTest (450) | — | 92,67% | 92,22% | 83,78% |
| OpenAIMod (1.680) | — | 79,58% | 85,12% | 81,19% (+1,61 pp) |
| AEGIS-2.0 (1.964) | — | 72,76% | 79,74% | 69,20% |

La model card incluye además gráficos comparativos de rendimiento en tres escalas y de paridad en 50 idiomas (200 prompts estratificados por idioma), aunque los valores numéricos de esos gráficos no se detallan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 18,3 GB, lo que sugiere pesos en precisión completa o BF16 para un modelo de 9B más el adaptador; con cuantización a 8 bits el requisito rondaría los 9-10 GB y a 4 bits los 5-6 GB, pero estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar compatibilidad con GPUs de 24 GB (RTX 3090, RTX 4090) en cuantización de 8 bits o inferior, y con A100/H100 para BF16 completo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 con cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: vLLM (etiqueta explícita en los tags); el resto de opciones (llama.cpp, Ollama, TGI) no están documentadas y dependen de que se publiquen conversiones a GGUF, que no se listan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de guardarraíl de la misma categoría (por ejemplo, Llama Guard, ShieldGemma o WildGuard) en la información disponible. La model card solo compara NitiGuard-9B consigo mismo en sus distintas fases de entrenamiento (base, SFT, DPO y fusión).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-9B | 9B | No disponible | Ver tabla de benchmarks | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Llama Guard (familia) | No disponible en la búsqueda | No disponible | No disponible | No disponible | No disponible |
| ShieldGemma | No disponible en la búsqueda | No disponible | No disponible | No disponible | No disponible |
| WildGuard | No disponible en la búsqueda | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros (9B) procede del nombre del modelo y no está verificado; la model card no publica el número exacto.
- El modelo se distribuye como adaptador PEFT, no como pesos completos: requiere cargar Qwen/Qwen3.5-9B y aplicar el adaptador, lo que añade complejidad de despliegue y dependencia del modelo base.
- La longitud de contexto no está documentada; no se puede asumir la del modelo base sin verificación.
- En XSTest el rendimiento cae del 92,67% (SFT) al 83,78% (fusión), y en AEGIS-2.0 del 79,74% (DPO) al 69,20% (fusión): la fusión mejora NitiBench y SCAMBENCH pero degrada estos dos benchmarks, un compromiso a tener en cuenta según el caso de uso.
- El modelo está especializado en clasificación de seguridad con salida JSON; no es un modelo de propósito general y su uso como generador conversacional fuera de esa tarea no está evaluado.
- Riesgo de alucinación en la clasificación: no se publican métricas de calibración ni de falsos negativos fuera de los benchmarks listados.
- La cobertura de 50 idiomas se declara con 200 prompts estratificados por idioma, pero no se publican métricas por idioma en el texto, solo gráficos; la paridad real en lenguas de baja representación no está cuantificada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El modelo tiene 36 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de sesgo demográfico.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Plataforma de entrenamiento: https://adaptionlabs.ai/
- Gráfico comparativo de 6 benchmarks: https://huggingface.co/akhilvarsh/NitiGuard-9B/resolve/main/assets/chart1_35b_6bench_comparison.png
- Gráfico de rendimiento en 3 escalas: https://huggingface.co/akhilvarsh/NitiGuard-9B/resolve/main/assets/chart2_3scale_merged.png
- Gráfico de paridad en 50 idiomas: https://huggingface.co/akhilvarsh/NitiGuard-9B/resolve/main/assets/chart3_50lang_parity_35b.png

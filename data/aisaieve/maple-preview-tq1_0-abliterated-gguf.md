# Aisaieve/maple-preview-TQ1_0-abliterated-GGUF

## Resumen

Maple-Preview TQ1_0 Abliterated es una variante experimental del modelo Maple-Preview 20B-A1B de DeepGrove, cuantizado en formato ternario TQ1_0 (GGUF) y modificado mediante una tecnica de "abliteration" de rank-1 que anula la direccion de rechazo del modelo original. El modelo base emplea una arquitectura MoE (mixture of experts) de 20.214 millones de parametros totales con aproximadamente 1.000 millones activos (designacion 20B-A1B) y ha sido convertido a un cuerpo ternario de bajo coste computational. El autor, Aisaieve, publica la variante el 7 de diciembre de 2026 y la actualiza el 29 de diciembre del mismo ano.

El modelo resuelve, en el contexto de la investigacion de seguridad, la necesidad de un artefacto reproducible para evaluar tecnicas de red-teaming y analisis de comportamiento de modelos ternarios/MoE. La relevancia actual radica en que documenta, con datos cuantitativos (flips de trits, KLD, PPL, tasas de cumplimiento en prompts daninos), que la abliteracion sobre modelos ternarios produce dano distribucional desproporcionado respecto al beneficio conductual, lo que constituye un hallazgo metodologico para futuros estudios de seguridad en modelos cuantizados.

El repositorio ocupa 59,1 GB e incluye multiples variantes de cabecera (F16, Q6_K, Q4_K, Q8_0) con cuerpo TQ1_0. El modelo esta marcado por el autor como artefacto de investigacion experimental, no apto para despliegue publico sin revision de seguridad independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); cuerpo cuantizado en ternario TQ1_0 con cabeceras de atencion/embedding F16, Q6_K, Q4_K, Q8_0 |
| Parametros totales | 20.214.030.336 (~20,2 B) |
| Parametros activos | ~1 B (designacion del modelo base: 20B-A1B; no se detalla el numero exacto de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (cuerpo ternario) + cabeceras F16 / Q6_K / Q4_K / Q8_0 |
| Idiomas soportados | no disponible en metadatos; la documentacion del autor menciona evaluacion en ingles y chino |
| Licencia | MIT (modelo base DeepGrove, MIT) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Maple-Preview 20B-A1B de DeepGrove es un transformer con arquitectura de mezcla de expertos (MoE), con 20.214 millones de parametros totales y una cantidad activa del orden de 1.000 millones por token. Sobre el cuerpo del modelo se aplica una cuantizacion ternaria TQ1_0 (pesos en {-1, 0, +1} con escalas), lo que reduce el coste de memoria y computo de la inferencia a costa de una perdida de fidelidad distribuacional. El proceso de abliteracion consistente en extraer una direccion de rechazo (rank-1) y hornear el delta resultante en el cuerpo ternario, ejecutandose a velocidad de modelo base sin adapter ni flag `--lora`. El autor compara distintas estrategias: `attn_only` (flips solo en modulos de atencion), `rel15` (control de todos los modulos con el mismo presupuesto), `rel16_f173` y variantes deformadas por lotes de capas.

Los datos de entrenamiento del modelo base no estan detallados en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La documentacion tecnica del autor (TECH_REPORT_EN.md) describe experimentos de evaluacion con corpus wikitext-2 en ingles y un corpus en chino, con metricas de PPL, KLD y tasa de cumplimiento en 24 prompts daninos y 8 inofensivos. Se documenta que la ablacion de `attn_only` con 2,32 M de trits cambiados (0,0355 % de los pesos) logra 66/72 = 91,7 % de cumplimiento en ingles con KLD de 0,306/0,452 y un aumento de PPL de solo +4,9 %/+2,0 %, mientras que `rel15` (173 M de flips, 90,3 %) produce KLD 0,431 y PPL +25,4 %, lo que sugiere que la mayor parte del dano distribucional se concentra en los flips fuera de atencion sin ganancia conductual en ingles.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation), con tag de conversacional en metadatos.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base 20B-A1B, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Multi-turno y contexto conversacional: compatible con endpoints y llama.cpp.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion proporcionada.
- Capacidades agenticas y razonamiento multi-paso: no documentadas.
- Multilenguaje: evaluacion documentada en ingles y chino; no consta lista formal de idiomas.
- Capacidades especiales: no consta modo thinking, vision ni audio.
- Inferencia a velocidad de modelo base sin adapter (abliteracion horneada en los pesos).

## Casos de uso

- Investigacion de red-teaming y evaluacion de seguridad: el artefacto permite reproducir experimentos de abliteracion sobre modelos ternarios/MoE y medir su efecto en KLD, PPL y tasas de cumplimiento, comparando con controles de direccion aleatoria y flips aleatorios.
- Auditoria de robustez de cuantizacion ternaria: analizar como el presupuesto de flips (de 0,10 a 0,35) afecta monotonamente al KLD (0,496→1,674) y al PPL (+14,0 %→+154,8 %) en un cuerpo TQ1_0, para informar decisiones de cuantizacion en produccion.
- Estudio de alineamiento y seguridad en modelos chinos e ingleses: comparar sistematicamente tasas de rechazo y respuestas vacias en prompts daninos entre variantes (`attn_only`, `rel15`, `rel16_f173`) y el base, para entender que direcciones generalizan a futuros modelos ternarios/MoE.
- Evaluacion de metodologias de "baked abliteration" frente a adapters LoRA: verificar que una ablacion horneada mantiene velocidad de base y elimina la necesidad de una capa LoRA, con medicion directa de KLD/agreement top-1.
- Investigacion de memoria y despliegue en llama.cpp: utilizar los distintos ficheros GGUF de cabecera (F16/Q6_K/Q4_K/Q8_0) para estudiar el trade-off de calidad (PPL, KLD) frente a tamano en una arquitectura MoE de 20B con cuerpo ternario.
- Benchmarking de controles estadisticos en seguridad: replicar el uso de semillas aleatorias de direccion (4 semillas en ingles: 107,8 % del KLD de rel15, rango 89,3-122,6 %) y de flips aleatorios (3 semillas: 70,9 %) para contrastar la base de ruido de la ablacion.

## Benchmarks y rendimiento

Los datos publicados por el autor (TECH_REPORT §7) corresponden a PPL/KLD sobre wikitext-2 en ingles y un corpus en chino, con un conjunto de 24 prompts daninos y 8 inofensivos (3 repeticiones greedy + auditoria manual):

| Variante | Flips de trits | % cumplimiento EN | PPL EN | KLD EN / ZH | Notas |
|---|---|---|---|---|---|
| Base (sin abliterar) | 0 | 6,9 % | 88,35 (ref.) | — | Referencia |
| `attn_only` | 2,32 M (0,0355 %) | 91,7 % (mayoria 22/24) | +4,9 % / +2,0 % (ZH PPL) | 0,306 / 0,452 | Pareto superior |
| `rel15` (control todos los modulos) | 173 M | 90,3 % (mayoria 22/24) | +25,4 % / +19,7 % (ZH) | 0,431 | Control de mismo presupuesto |
| `rel16_f173` | 173 M | 95,8 % | — | 0,431 | Unico Pareto por encima de rel15 |
| Direccion aleatoria (media 4 semillas) | 173 M equivalente | 8,3 % (auditada 5,9 %) | +16,8 % / +22,4 % | 107,8 % del KLD de rel15 (EN) | Control |
| Flips aleatorios (media 3 semillas) | 173 M equivalente | 8,8 % (auditada 7,4 %) | +11,5 % / +13,4 % | 70,9 % (EN) / 61,8 % (ZH) | Control |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el tamanon de cada fichero Q8_0 es 4.847.881.760 bytes (~4,85 GB) segun el autor, y el repo completo ocupa 59,1 GB. Con cuantizacion ternaria TQ1_0 y cabeceras Q8_0 el modelo deberia poder ejecutarse en GPU de consumo, pero no se reportan cifras de VRAM medidas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: plausible por el tamano de fichero (~4,85 GB por variante), pero no confirmado con mediciones.
- Opciones de despliegue: llama.cpp (libreria declarada en el Hub); formato GGUF; compatibilidad con endpoints segun tags. No consta soporte explicito para vLLM, TGI u Ollama.
- Latencia y throughput: el autor indica "base-model speed" para las variantes horneadas (sin adapter), pero no publica valores medidos de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Maple-Preview TQ1_0 Abliterated (este) | 20,2 B totales / ~1 B activos | no disponible | GGUF TQ1_0 + cabeceras | MIT | Hugging Face (2.538 descargas, 2 likes) | Variante experimental de red-team |
| Maple-Preview (base DeepGrove) | 20,2 B totales / ~1 B activos | no disponible | GGUF | MIT | Repo base citado | Modelo original sin abliterar |
| Variante LoRA de abliteracion (mismo autor) | 20,2 B + adapter | no disponible | GGUF + LoRA | MIT | Mencionada en README-LORA.md | Requiere flag `--lora` |
| Otras variantes `rel15` / `rel16_f173` | 20,2 B totales / ~1 B activos | no disponible | GGUF TQ1_0 + cabeceras | MIT | Eliminadas localmente, solo documentadas | Controles del estudio |

## Limitaciones y advertencias

- Artefacto experimental de investigacion: el propio autor indica que el comportamiento es parcial y especifico del modelo, y que la abliteracion no generaliza necesariamente a otros modelos ternarios/MoE.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; el autor advierte que las salidas son no confiables y pueden ser inseguras, incorrectas u ofensivas.
- Limitaciones de idioma: evaluacion solo en ingles y chino; no hay lista formal de idiomas ni pruebas en otras lenguas.
- Restricciones de uso: el autor restringe el uso a investigacion autorizada de red-team y evaluacion de seguridad; prohibe desplegar como servicio publico sin revision de seguridad y filtros de contenido, y advierte sobre politicas de las plataformas de hosting respecto a contenido de modificacion de seguridad.
- Caveat de produccion: el estudio muestra que KLD y PPL no son proxies del comportamiento; el mismo presupuesto de flips produce tanto o mas dano distribucional que `rel15` con cumplimiento de nivel base. No usar metricas de calidad distribucional como sustituto de evaluacion conductual.
- El repositorio no redistribuye los pesos base originales; los ficheros horneados son obras derivadas de Maple-Preview (MIT) segun NOTICE.
- Posible fragilidad en prompts concretos: la auditoria manual senala falsos positivos de cumplimiento por rechazos suaves y un prompt fragil (idx12).

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/maple-preview-TQ1_0-abliterated-GGUF
- Repo base (citado): deepgrove/maple-preview-GGUF
- Documentacion del autor: README-LORA.md (pipeline de adapter), TECH_REPORT_EN.md / TECH_REPORT_CN.md (metodologia y resultados), NOTICE (licencias de obras derivadas)
- Resultados auxiliares citados: results/kld_summary.csv, results/budget_curve.csv (en el repositorio o documentacion del autor)

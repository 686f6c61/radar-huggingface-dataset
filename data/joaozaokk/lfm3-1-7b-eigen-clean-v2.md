# JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2

## Resumen

`LFM3-1.7B-Eigen-Clean-v2` es un fine-tune completo en BF16 del modelo `LiquidAI/LFM3-1.7B`, publicado por el usuario JoaoZaokk en Hugging Face. El modelo base pertenece a la familia LFM3 de LiquidAI, orientada a inferencia en el borde (edge), con arquitectura líquida y un tamaño nominal de 1,7 mil millones de parametros. El autor describe el ajuste como una transferencia nativa de pesos ("Native Cassandra Transfer") que internaliza en los pesos la disciplina de parada y anti-bucle de un controlador de razonamiento denominado Cassandra.

El fine-tune se realizo durante 70 pasos sobre 273 trayectorias on-policy (368K tokens) en una unica RTX 3090, sin profesor externo, usando ponderacion focal de etiquetas think (30x), destilacion de estados ocultos C2H, unlikelihood de balbuceo y anclaje KL k3. El modelo esta disenado para tareas de razonamiento con presupuestos de tokens ajustados (768-2048) y para reducir el numero de tokens de pensamiento en modo thinking.

Es relevante porque demuestra que un ajuste muy corto y de bajo coste puede mejorar de forma estadisticamente significativa (McNemar exacto) el rendimiento del modelo base en un suite de 1.102 preguntas, manteniendo el soporte multilingue (8 idiomas) y publicando pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LFM3 de LiquidAI, familia "liquid"; el tag `custom_code` indica codigo personalizado en transformers) |
| Parametros totales | 1,7B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks se ejecutan con presupuestos de 768-2048 y 4096 tokens |
| Tipos de cuantizacion | GGUF (incluido en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | en, pt, es, fr, de, zh, ja, ko |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`, enlace a LICENSE en el repo) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM3-1.7B` pertenece a la familia LFM3 de LiquidAI, etiquetada como "liquid" y orientada a despliegue en el borde. La informacion disponible no detalla la arquitectura interna (transformer, SSM o hibrida), por lo que ese dato queda como no disponible. El repo incluye el tag `custom_code`, lo que implica que la carga en transformers requiere codigo personalizado.

El fine-tune es un ajuste completo en BF16 de 70 pasos sobre 273 trayectorias on-policy y 368K tokens, ejecutado en 3,5 minutos en una RTX 3090 y sin profesor externo. Las tecnicas declaradas son: ponderacion focal de etiquetas think con factor 30x, destilacion C2H de estados ocultos (con un profesor con AUROC 0,9987), unlikelihood para penalizar balbuceo y anclaje KL k3. El autor compara el resultado con un control ConvSFT de coste computacional identico (273 ejemplos, 372K tokens, 70 pasos, entropia cruzada estandar). El control ConvSFT no muestra mejora significativa frente al base (p = 0,228), mientras que Eigen-Clean-v2 si lo hace.

## Capacidades

- Generacion de texto conversacional en 8 idiomas (en, pt, es, fr, de, zh, ja, ko).
- Razonamiento con modo thinking: la model card menciona etiquetas think y un controlador opcional Cassandra que interviene en la generacion.
- Reduccion del numero de tokens de pensamiento: en el suite de 4.096 tokens, la media de tokens think baja de 1.999 (base) a 1.528 (Eigen-Clean-v2 sin Cassandra), una reduccion del 23,5%.
- Generacion de codigo: evaluado en HumanEval y MBPP-Sanitized.
- Matematicas: evaluado en GSM8K, MATH-500 y AIME 2026.
- Tool calling en formato JSON: evaluado con un benchmark propio de 60 casos (98,3%-100% segun configuracion).
- Seguimiento de instrucciones estrictas: evaluado en IFEval (strict).
- Capacidad de razonamiento de dominio cientifico: evaluado en GPQA Diamond.
- No se mencionan capacidades de vision, audio ni agentes multi-paso fuera del tool calling JSON.

## Casos de uso

- Razonamiento en dispositivos de borde con presupuesto de tokens limitado: el modelo esta optimizado para presupuestos de 768-2048 tokens, donde mejora al base en +12,98 puntos ponderados sin controlador, lo que lo hace adecuado para entornos con latencia y memoria restringidas.
- Asistentes conversacionales multilingues: soporta 8 idiomas y puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada de forma explicita.
- Generacion de codigo asistida: con 90,2% en HumanEval (4.096 tokens, sin Cassandra) y 86,7% en MBPP-Sanitized, es util para autocompletado y generacion de funciones en pipelines de desarrollo.
- Tool calling y function calling en JSON: con 100% en el benchmark ToolCall JSON a 4.096 tokens, puede integrarse en flujos de agentes que invocan APIs estructuradas.
- Resolucion de problemas matematicos de nivel escolar y competicion moderada: 92,0% en GSM8K y 76,7% en MATH-500 a 4.096 tokens; en AIME 2026 alcanza 20,0% sin Cassandra.
- Seguimiento de instrucciones con formato estricto: 86,0% en IFEval (strict) a 4.096 tokens, util para generacion de informes con formato fijo o extraccion estructurada.
- Evaluacion de tecnicas de transferencia de razonamiento: el modelo y su control ConvSFT sirven como caso de estudio reproducible para investigar destilacion de disciplina de parada en modelos pequenos.

## Benchmarks y rendimiento

Resultados del suite de presupuesto ajustado (768-2048 tokens, greedy T=0, N=1.102 por brazo):

| Benchmark | N | Base OFF | ConvSFT OFF | Eigen OFF | Base + Cass | ConvSFT + Cass | Eigen + Cass |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPQA Diamond | 198 | 9,1% | 8,6% | 16,2% | 25,8% | 29,3% | 37,9% |
| IFEval (strict) | 200 | 18,5% | 19,0% | 44,5% | 75,0% | 74,5% | 79,5% |
| HumanEval (Full) | 164 | 41,5% | 41,5% | 64,6% | 88,4% | 89,0% | 91,5% |
| MBPP-Sanitized | 150 | 60,0% | 63,3% | 74,0% | 88,0% | 86,7% | 90,0% |
| MATH-500 | 150 | 60,0% | 61,3% | 64,0% | 72,7% | 72,7% | 70,7% |
| GSM8K | 150 | 70,0% | 73,3% | 78,0% | 86,7% | 90,0% | 90,7% |
| AIME 2026 | 30 | 0,0% | 3,3% | 3,3% | 0,0% | 13,3% | 16,7% |
| ToolCall JSON | 60 | 100,0% | 100,0% | 98,3% | 100,0% | 100,0% | 98,3% |
| Ponderado | 1.102 | 42,47% | 43,65% | 55,44% | 70,51% | 71,78% | 74,86% |
| Macro (8 bench) | - | 44,88% | 46,30% | 55,37% | 67,06% | 69,44% | 71,90% |

Resultados con presupuesto de 4.096 tokens y muestreo oficial de LiquidAI (seed=42):

| Benchmark | N | Base @4096 (OFF) | ConvSFT @4096 (OFF) | Eigen @4096 (OFF) | Eigen @4096 (ON) |
|---|---:|---:|---:|---:|---:|
| GPQA Diamond | 198 | 23,2% | 27,8% | 32,3% | 35,4% |
| IFEval (strict) | 200 | 75,5% | 79,0% | 86,0% | 87,0% |
| HumanEval (Full) | 164 | 88,4% | 84,1% | 90,2% | 92,1% |
| MBPP-Sanitized | 150 | 82,0% | 89,3% | 86,7% | 88,7% |
| MATH-500 | 150 | 72,0% | 74,7% | 76,7% | 74,7% |
| GSM8K | 150 | 91,3% | 90,7% | 92,0% | 90,7% |
| AIME 2026 | 30 | 13,3% | 10,0% | 20,0% | 3,3% |
| ToolCall JSON | 60 | 96,7% | 100,0% | 100,0% | 100,0% |
| Ponderado | 1.102 | 70,05% | 72,23% | 75,59% | 75,95% |
| Macro (8 bench) | - | 67,81% | 69,45% | 72,99% | 71,47% |

Las diferencias frente al base se reportan con McNemar exacto: +12,98 pp (p = 1,15e-28) en el suite ajustado sin Cassandra y +5,54 pp (p = 9,40e-08) a 4.096 tokens sin Cassandra. El autor indica que Eigen-Clean-v2 gana en 8 de 8 benchmarks frente al base a 4.096 tokens sin Cassandra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El recuento de parametros del repo (10,4 GB) no esta verificado y no debe usarse para inferir VRAM.
- GPU recomendadas: no se indican; el entrenamiento se realizo en una unica RTX 3090 (3,5 minutos, 70 pasos).
- Cabe en GPU de consumo: el modelo base es de 1,7B y el fine-tune se entreno en una RTX 3090, lo que sugiere que la inferencia en BF16 o cuantizada cabe en GPUs de consumo con VRAM suficiente, aunque no se aportan cifras concretas.
- Opciones de despliegue: transformers (libreria declarada, con `custom_code`), GGUF (formato incluido en el repo, compatible con llama.cpp/Ollama). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. Si se reporta el tiempo de entrenamiento (3,5 minutos en RTX 3090) y la media de tokens think por configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 4.096, ponderado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | 70,05% | lfm1.0 | Hugging Face |
| ConvSFT Control (mismo autor) | 1,7B | No disponible | 72,23% | lfm1.0 | No publicado como repo independiente en la informacion disponible |
| Eigen-Clean-v2 (este modelo) | 1,7B | No disponible | 75,59% (OFF) / 75,95% (ON) | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de 1,7B comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al control ConvSFT del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se cuantifica; el autor menciona unlikelihood de balbuceo como tecnica de entrenamiento, pero no aporta metricas de factualidad.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados son 8, sin datos de rendimiento por idioma.
- Restricciones de licencia: licencia lfm1.0 (`license: other`), que puede imponer condiciones para uso comercial; debe revisarse el archivo LICENSE del repo antes de desplegar en produccion.
- Caveat importante: con Cassandra activado y `hes_limit=5` a 4.096 tokens, el rendimiento en AIME 2026 cae de 20,0% a 3,3% porque las interrupciones cortan demostraciones de Olimpiada. El autor recomienda usar el modelo sin Cassandra para matematicas de Olimpiada con presupuestos de 4.096 o superiores.
- El modelo requiere `custom_code` en transformers, lo que anade complejidad de despliegue y posibles incompatibilidades con versiones de la libreria.
- El recuento de parametros del repo no esta verificado; no debe usarse para estimar VRAM.
- El modelo tiene 511 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (archivo LICENSE en el repo): https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-Clean-v2/blob/main/LICENSE
- Imagen de auditoria del autor: assets/v2_lfm3_closure_2x2_sft_4096.png (en el repo)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

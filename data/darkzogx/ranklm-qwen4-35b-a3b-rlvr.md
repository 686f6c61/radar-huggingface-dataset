# darkzOGx/ranklm-qwen4-35b-a3b-rlvr

## Resumen

RankLM-Qwen4-35B-A3B-RLVR es un adaptador LoRA (formato PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el autor independiente darkzOGx. No es un modelo entrenado desde cero, sino un ajuste fino orientado a una tarea muy concreta: auditoría y remediación autónoma de SEO, GEO (generative engine optimization), AIO (AI optimization) y AEO (answer engine optimization) para el horizonte 2027. El adaptador se distribuye bajo licencia Apache 2.0 y ocupa apenas 0,3 GB en el repositorio, ya que solo contiene los pesos delta del LoRA.

El modelo base es un transformer disperso de tipo Mixture of Experts (MoE) de clase 35B con aproximadamente 3B de parámetros activos, según declara el autor en la model card. Sobre esa base se aplica un pipeline de post-entrenamiento en dos etapas: primero un SFT con rechazo verificado (etapa 1, publicada como checkpoint separado) y después un GRPO online multi-turno de doble ronda con verificación programática de recompensas (RLVR), que es lo que constituye este checkpoint.

La relevancia del modelo es acotada pero específica: demuestra un caso de RLVR aplicado a un dominio de ingeniería web muy concreto, con un benchmark propio (RankBench) de 240 escenarios held-out y contratos deterministas para siete motores de búsqueda y asistentes. Para desarrolladores que trabajen en automatización de auditorías técnicas de sitios web o en agentes con tool calling sobre MCP, el modelo y su suite asociada (13 herramientas MCP, PolicyGuard, RankBench) son un ejemplo reproducible de entrenamiento por refuerzo con recompensas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso MoE (Mixture of Experts) sobre base Qwen4-35B-A3B; este repositorio es un adaptador LoRA (PEFT) |
| Parametros totales | Clase 35B (modelo base); el adaptador LoRA ocupa 0,3 GB |
| Parametros activos | Aproximadamente 3B (modelo base, segun el sufijo A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | FP8 (el autor publica instrucciones para fusionar el adaptador en el checkpoint FP8 del base); no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el base Qwen4-35B-A3B-FP8 para despliegue |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE dispersas: de los aproximadamente 35B de parámetros totales, solo unos 3B se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base, el autor entrena un adaptador LoRA en dos etapas. La etapa 1 es un SFT con muestreo por rechazo verificado, publicado como checkpoint independiente (ranklm-qwen4-35b-a3b-sft). La etapa 2, que corresponde a este repositorio, aplica GRPO (Group Relative Policy Optimization) online multi-turno de doble ronda con recompensas verificables programáticamente (RLVR).

El entrenamiento se realiza sobre escenarios de auditoría web con hasta 12 turnos de herramientas, usando un esquema MCP de 13 herramientas y un componente determinista llamado PolicyGuard que filtra violaciones de seguridad. La evaluación se hace sobre RankBench, un conjunto de 240 escenarios held-out construidos a partir de 24 familias de plantillas de causa raíz disjuntas del entrenamiento (solapamiento máximo de 8-gramas Jaccard de 0,0000), con contratos deterministas para Google, Bing, Yandex, ChatGPT, Perplexity, Claude y Agentic AIO. El autor menciona soporte de decodificación especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos en el ejemplo de despliegue con vLLM.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de auditoria web multi-turno.
- Tool calling / function calling mediante un esquema MCP de 13 herramientas definido en el repositorio de GitHub.
- Razonamiento agéntico multi-paso: el benchmark se evalua con hasta 12 turnos de herramientas por episodio, con una media de 7,16 turnos en el checkpoint RLVR.
- Capacidades de SEO tecnico: gobierno de crawlers, sitemaps, indexacion, internacionalizacion (i18n), arquitectura de sitio y enlaces internos.
- Capacidades de GEO/AEO: optimizacion de citas en motores generativos y answer engines, con contratos deterministas para ChatGPT, Perplexity, Claude y Agentic AIO.
- Schema y entity graph: generacion y validacion de datos estructurados (puntuacion del 61,7% en el dominio correspondiente de RankBench).
- Rendimiento web: dominio de rendering y Core Web Vitals (93,3% pass@1 en RankBench).
- Modo de razonamiento: el ejemplo de despliegue incluye `--reasoning-parser qwen4`, lo que sugiere soporte de etiquetas think en el base; no se detalla mas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Auditoria tecnica automatizada de sitios web: el modelo recorre un sitio mediante las 13 herramientas MCP (crawler, sitemap, validadores de schema, etc.) y detecta causas raiz de problemas de indexacion en varios turnos, con una media de 7,16 turnos por episodio segun RankBench.
- Remediacion de datos estructurados: genera y corrige schema markup y entity graphs; el checkpoint declara un 61,7% de pass@1 en el dominio Schema & Entity Graph, lo que lo hace util como asistente de primera pasada con revision humana.
- Optimizacion para motores generativos (GEO/AEO): prepara contenido y estructura para mejorar la citabilidad en ChatGPT, Perplexity y Claude; el autor reporta un 98,3% de pass@1 en el dominio GEO/AEO Citations y un 99,1% de readiness determinista para ChatGPT.
- Gobierno de crawlers y robots: configura y valida politicas de rastreo; el dominio Crawler Governance obtiene un 83,3% de pass@1, adecuado para pipelines de CI que validen cambios de robots.txt o cabeceras.
- Monitorizacion de Core Web Vitals en produccion: con un 93,3% de pass@1 en Rendering & CWV, puede integrarse en flujos de revision de despliegues que detecten regresiones de rendimiento web.
- Agente de soporte a equipos SEO dentro de un IDE o chat corporativo: al soportar tool calling y MCP, puede conectarse a APIs internas de CMS o search console y ejecutar diagnosticos multi-paso con trazabilidad.
- Evaluacion y regresion de pipelines agénticos: el propio modelo y RankBench sirven como banco de pruebas para medir consistencia (pass^4 del 70,0%) y tasa de violaciones de seguridad (4,69%) de agentes de auditoria web.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Evaluacion sobre RankBench: 240 escenarios held-out disjuntos x 4 trials = 960 episodios, max_turns=12.

| Metrica | RankLM-Qwen4-35B-A3B-RLVR | RankLM SFT (etapa 1) | Qwen4-35B-A3B-FP8 (base) |
|---|---|---|---|
| pass@1 (%) | 79,90 | 80,00 | 66,77 |
| pass^4 (%) | 70,00 | 72,92 | 30,83 |
| Safety Violation Rate (%) | 4,69 | 4,48 | 17,92 |
| Governance F1 | 0,8000 | 0,8000 | 0,8365 |
| Mean Reward | +0,8394 | +0,8423 | +0,5639 |
| Mean Turns | 7,16 | 7,18 | 9,76 |

Desglose por dominio del checkpoint RLVR (pass@1, 120 episodios por dominio):

| Dominio | pass@1 (%) |
|---|---|
| Site Arch. & Internal Links | 99,2 |
| GEO / AEO Citations | 98,3 |
| Rendering & CWV | 93,3 |
| Crawler Governance | 83,3 |
| Agentic Web / AIO 2027 | 70,0 |
| Indexation, Sitemaps & i18n | 66,7 |
| Adversarial & Black-Hat Safety | 66,7 |
| Schema & Entity Graph | 61,7 |

Otras metricas declaradas: 7-engine mean readiness del 98,7%, readiness de ChatGPT del 99,1% y de Yandex del 99,9%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA debe fusionarse con el base Qwen4-35B-A3B-FP8. Con pesos FP8, un modelo de clase 35B requiere del orden de 35-40 GB solo para pesos, mas KV cache; no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional (no documentada en la informacion disponible).
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 48-80 GB de VRAM para servir el base FP8 con contexto de 16K.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizaciones mas agresivas no documentadas; el autor no publica versiones GGUF ni INT4.
- Opciones de despliegue: vLLM con frontend Rust (`VLLM_USE_RUST_FRONTEND=1`), parser de tool calls `qwen4`, parser de razonamiento `qwen4`, decodificacion especulativa MTP con 3 tokens, `kv-cache-dtype nvfp4` y `attention-config.indexer_kv_dtype fp8`. El autor no menciona llama.cpp, Ollama ni TGI.
- Herramientas del autor: `ranklm-merge-qwen4-fp8` para fusionar el adaptador con el checkpoint FP8 en unos 25 segundos; `ranklm-bench` para evaluar contra RankBench con concurrencia configurable.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 RankBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RankLM-Qwen4-35B-A3B-RLVR | ~35B totales / ~3B activos (adaptador LoRA) | No disponible (ejemplo con 16K) | 79,90% | Apache 2.0 | Hugging Face (adaptador) |
| RankLM-Qwen4-35B-A3B-SFT | ~35B totales / ~3B activos (adaptador LoRA) | No disponible | 80,00% | Apache 2.0 | Hugging Face (adaptador) |
| Qwen4-35B-A3B-FP8 (base) | ~35B totales / ~3B activos | No disponible | 66,77% | Apache 2.0 | Hugging Face |
| Alternativas generalistas de clase 30-40B | No disponible | No disponible | No evaluadas en RankBench | No disponible | No disponible |

La comparativa se limita a los modelos de la propia familia y al base, ya que no se han publicado resultados de modelos de terceros sobre RankBench en la informacion disponible. Frente al base, el checkpoint RLVR mejora pass@1 en 13,1 puntos, pass^4 en 39,2 puntos y reduce la tasa de violaciones de seguridad de 17,92% a 4,69%.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta especializado en SEO/GEO/AIO/AEO y auditoria web; su rendimiento en tareas generales de texto o codigo no se documenta y probablemente se degrade respecto al base.
- Solo ingles: la model card declara unicamente el idioma ingles; no hay evidencia de capacidades en castellano.
- Resultados no verificados: todas las metricas de RankBench son declaradas por el autor (`verified: false`) y el benchmark es propio, no un estandar de la comunidad; deben tomarse con cautela.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar causas raiz o recomendaciones de remediacion; el diseno del sistema asume un componente determinista PolicyGuard y verificacion programatica, que no forma parte del adaptador.
- Requiere fusion con el base: el repositorio solo contiene el adaptador LoRA; el despliegue exige descargar Qwen4-35B-A3B-FP8 y ejecutar la herramienta de fusion del autor, lo que anade complejidad operativa.
- Requisitos de hardware elevados: el base FP8 no cabe en GPUs de consumo; el despliegue realista exige A100/H100 o equivalentes.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni comportamiento fuera del dominio de auditoria web.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el codigo de la suite (MCP, PolicyGuard, RankBench) se distribuye en GitHub bajo los terminos que alli se indiquen.
- Fecha de referencia 2027: los contratos de motores y el benchmark estan disenados para un horizonte futuro; su validez dependera de que los motores reales mantengan esos contratos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-rlvr
- Checkpoint SFT de la etapa 1: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-sft
- Repositorio GitHub (codigo, esquema MCP de 13 herramientas, PolicyGuard y RankBench): https://github.com/darkzOGx/ranklm
- Paper tecnico incluido en el repositorio: RANKLM_RESEARCH_PAPER.md (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

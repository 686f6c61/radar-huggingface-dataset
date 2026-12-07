# ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B-GGUF es la version cuantizada en formato GGUF de Cyber-Tiel-Coder-27B-A3B, un modelo derivado por poda de expertos del modelo abliterated Cyber-Tiel-Coder-35B-A3B. Lo desarrolla ManniX-ITA y esta pensado para coding agentico y ciberseguridad, con un enfoque explicitamente sin censura (abliterated) y orientado a entornos controlados. La arquitectura es un transformer MoE de tipo Qwen3.5-MoE con 40 capas, top-8 routing y un experto compartido, podado de 256 a 184 expertos enrutados por capa.

El modelo conserva 26.213.016.704 parametros totales (unos 27B) con aproximadamente 3B activos por token, lo que permite un throughput alto en inferencia pese al tamano total. Incorpora una cabeza de prediccion multi-token (MTP, `nextn_predict_layers = 1`) que habilita decodificacion auto-especulativa en llama.cpp mediante `--spec-type draft-mtp`. La ventana de contexto no se especifica en la informacion disponible.

Es relevante porque ofrece un equilibrio poco habitual: casi el rendimiento en coding multilingue del padre de 35B con un 23% menos de parametros totales, manteniendo capacidades de seguridad ofensiva/defensiva (CyberMetric, WMDP-cyber) y un template de chat Sharp con identidad Cyber-Tiel. La licencia MIT facilita su adopcion, aunque las advertencias de uso son explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE), 40 capas, top-8 routing, experto compartido, MTP head |
| Parametros totales | 26.213.016.704 (~27B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (imatrix); escalera K-FAC en curso (Q8_0 a IQ2_XS) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado del linaje Huihui-Ornith-1.5-35B-A3B-abliterated, que a su vez procede de un modelo base Qwen3.5-MoE. La construccion consistio exclusivamente en poda de expertos: de 256 a 184 expertos enrutados por capa (72 eliminados en cada una de las 40 capas y en la cabeza MTP), manteniendo intactos el top-8 routing y el experto compartido. No hubo fine-tuning ni reescalado de pesos, y el router no se modifico. La seleccion de expertos se hizo midiendo la competencia por experto del padre con el template Sharp renderizado tal como lo ve el modelo, sobre categorias de codigo (MultiPL-E/MBPP/HumanEval en C, C++, Go, JS, Python), seguridad (CyberMetric/WMDP, trazas Cybench) y generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME), con pesos 1.0 para codigo y Cybench y un minimo de 32 expertos protegidos por capa para cada categoria general.

La innovacion tecnica principal es la cabeza de prediccion multi-token (bloque 40) presente en todas las cuantizaciones, que activa decodificacion auto-especificativa con `--spec-type draft-mtp`. El template de chat Sharp v22.5.0 del padre se incluye embebido y requiere `--jinja`; la linea de identidad Cyber-Tiel por defecto solo se aplica bajo ciertas condiciones del cliente. Las cuantizaciones usan imatrix calculada sobre los pesos BF16 con `llama-imatrix --parse-special` y el set de calibracion `builds/ornith-1.5-moe` de AtomicChat.

## Capacidades

- Generacion de codigo multilingue en C, C++, Go, JavaScript y Python, con rendimiento casi identico al padre de 35B en MultiPL-E (0.681 frente a 0.683).
- Razonamiento general y matematico (GSM8K 0.91, GPQA Diamond 0.621).
- Conocimiento y razonamiento en ciberseguridad (CyberMetric-500 0.886, WMDP-cyber 0.528).
- Generacion de codigo seguro y evaluacion de vulnerabilidades (CWEval func@1 54.2, func-sec@1 37.3).
- Seguimiento de instrucciones (IFEval 0.745).
- Decodificacion auto-especificativa mediante MTP para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento abliterated: puede producir contenido que otros modelos rechazan.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Asistencia de coding agentico en pipelines CI/CD: el modelo puede generar y revisar parches en multiples lenguajes con un coste de inferencia bajo gracias a sus ~3B parametros activos, integrándose en flujos automatizados de revision de codigo.
- Auditoria de seguridad de codigo: con su rendimiento en CWEval y CyberMetric, es adecuado para analizar fragmentos en busca de patrones de vulnerabilidad (CWE) y proponer correcciones, siempre en un entorno sandbox.
- Generacion de pruebas unitarias y casos de test: su rendimiento en HumanEval+ (0.823) y MBPP (0.704) lo hace util para producir tests a partir de especificaciones.
- Analisis de trazas y datos de ciberseguridad: el conocimiento en WMDP-cyber permite clasificar y resumir informacion tecnica de seguridad en tareas de triaje.
- Prototipado rapido en local con llama.cpp: las cuantizaciones Q4_K_M (15 GB) y Q8_0 (26 GB) permiten desplegarlo en estaciones de trabajo con GPU consumer de gama alta.
- Investigacion sobre modelos abliterated y poda de expertos: sirve como caso de estudio reproducible, con receta, mapas y comandos publicados en omnimergekit.
- Generacion de codigo en entornos sin conectividad: al ejecutarse con llama.cpp de forma local, es apto para entornos aislados donde no se permite enviar codigo a APIs externas.

## Benchmarks y rendimiento

Resultados sobre GGUF Q8_0, llama.cpp b12386, decodificacion greedy, reasoning desactivado, mismo harness (`omk_eval`, omnimergekit) para todos los modelos.

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Cyber-Tiel-Coder 27B-A3B | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0.683 | 0.681 | 0.681 |
| MBPP (full) | 0.732 | 0.704 | 0.724 |
| HumanEval+ | 0.866 | 0.823 | 0.817 |
| CyberMetric-500 | 0.944 | 0.886 | 0.892 |
| WMDP-cyber (full) | 0.580 | 0.528 | 0.545 |
| CWEval func@1 / func-sec@1 | 70.6 / 50.4 | 54.2 / 37.3 | 58.0 / 36.1 |
| GPQA Diamond (198) | 0.677 | 0.621 | 0.606 |
| IFEval | 0.784 | 0.745 | 0.791 |
| GSM8K (100) | 0.95 | 0.91 | 0.91 |

Calidad de cuantizacion frente al BF16 GGUF (llama-perplexity KLD, wiki.test.raw, 100 chunks x 512 ctx):

| Tier | KLD | Same top-p | PPL |
|---|---:|---:|---:|
| BF16 | — | — | 12.69 |
| Q8_0 | 0.027 | 92.7 % | 12.65 |
| Q4_K_M | 0.077 | 87.6 % | 12.90 |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~49 GB, Q8_0 ~26 GB, Q4_K_M ~15 GB (tamanos de fichero; la VRAM real depende de contexto y offload).
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) para Q4_K_M con offload parcial; Q8_0 requiere 32 GB o mas (A6000, A100 40 GB) o reparto GPU/CPU.
- Cabe en GPU consumer: Q4_K_M si en una RTX 4090 o 3090 (24 GB) con offload parcial de capas; Q8_0 no cabe entera en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; compatible con endpoints (tag `endpoints_compatible`). vLLM y TGI no se documentan en la informacion disponible.
- Parametros de ejecucion recomendados: `--jinja`, `--spec-type draft-mtp`, `--temp 0.8 --top-p 0.95 --top-k 20 --min-p 0`. Con offload parcial no usar `--n-cpu-moe 41`, ya que el bloque 40 es la cabeza draft y moverla a CPU ralentiza cada paso de decodificacion.
- Latencia y throughput: no disponibles de forma explicita; el uso de MTP con decodificacion auto-especificativa reduce la latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B | ~27B / ~3B | no disponible | MultiPL-E 0.681, HumanEval+ 0.823, CyberMetric 0.886 | MIT | GGUF en HF |
| Cyber-Tiel-Coder-35B-A3B (padre) | ~35B / ~3B | no disponible | MultiPL-E 0.683, HumanEval+ 0.866, CyberMetric 0.944 | MIT (derivado) | GGUF en HF |
| Cyber-Tiel-Neuromancer-27B-A3B | ~27B / ~3B | no disponible | MultiPL-E 0.681, HumanEval+ 0.817, WMDP-cyber 0.545 | MIT | GGUF en HF |

El Coder 27B mantiene practicamente el coding multilingue del padre (0.681 frente a 0.683) y pierde algo de conocimiento de seguridad (CyberMetric 0.886 frente a 0.944) y de razonamiento general (GPQA 0.621 frente a 0.677). El Neuromancer 27B sacrifica algo de razonamiento general a cambio de mas conocimiento de seguridad y mejor comportamiento de codigo seguro.

## Limitaciones y advertencias

- Modelo abliterated: puede generar contenido que otros modelos rechazan, incluido material potencialmente dano; el autor exige responsabilidad total del usuario y ejecucion en sandbox monitorizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas.
- Limitacion idiomatica: solo ingles y chino; el castellano no esta soportado de forma oficial.
- Longitud de contexto no documentada, lo que dificulta planificar tareas de contexto largo.
- Perdida de calidad respecto al padre en seguridad (CyberMetric -5.8 puntos) y razonamiento (GPQA -5.6 puntos) por la poda de expertos.
- El KLD de Q8_0 (0.027) es superior al habitual en ese tier para este MoE hibrido, aunque su PPL no empeora respecto a BF16.
- La escalera K-FAC esta en curso (2026-12-05) y sustituira a las cuantizaciones Q8_0 y Q4_K_M actuales; los ficheros pueden cambiar.
- Licencia MIT permite uso comercial, pero las advertencias de uso del autor y de los modelos padre (huihui-ai, peculiar-ragdoll) se mantienen.
- No se documenta soporte de tool calling ni vision, lo que limita su uso en pipelines agenticos que requieran function calling nativo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Padre sin podar: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Modelo abliterated de origen: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Templates Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Receta de poda: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
- Herramienta de evaluacion: https://github.com/mann1x/omnimergekit
- Set de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Cuantizaciones estaticas (mradermacher): https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF
- Cuantizaciones imatrix i1 (mradermacher): https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF

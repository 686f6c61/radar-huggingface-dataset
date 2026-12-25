# lamonster87/sciencebot-8b-gguf

## Resumen

ScienceBot 8B es un ajuste fino del modelo Qwen/Qwen3-8B orientado a razonamiento cientifico, verificado de codigo y resolucion de problemas STEM. Lo desarrolla el usuario lamonster87 dentro del proyecto SideQuestAI Lawrence, un cluster de investigacion autonoma compuesto por cuatro "cerebros" especializados (Meta-Brain, ScienceBot, CodeBot y MathWhiz). El modelo se distribuye unicamente en formato GGUF cuantizado Q4_K_M, con un peso de 5,03 GB por generacion, y esta pensado para ejecutarse en GPU de consumo.

El repositorio incluye dos generaciones del modelo: Mk6, entrenada sobre trayectorias de experimentos cientificos verificados, demostraciones formales de MathWhiz, pares DPO de analisis dimensional en unidades SI y trazas de razonamiento contrastivas con etiquetas think; y Mk7, entrenada en cuatro fases (SFT, DPO, GRPO/RLVR) de forma integramente local sobre una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1. Segun el autor, Mk7 se emplea en produccion sobre catalogos cientificos reales como GWOSC (LIGO strain), BlackCAT, SMBH, CERN, SuperCon y Pantheon+.

Su relevancia actual reside en que demuestra un flujo de ajuste fino completo (SFT, DPO y RL con verificacion) ejecutado en hardware de consumo AMD, y publica resultados comparativos frente al Qwen3-8B base en tareas STEM, matematicas y fisica universitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-8B); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; las evaluaciones se realizaron con `num_ctx=8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5,03 GB por generacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

ScienceBot 8B parte del modelo denso Qwen/Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parametros. El ajuste fino se realizo en el marco del cluster Lawrence 4-Brain de SideQuestAI, que coordina cuatro modelos especializados mediante un Meta-Brain de 5.825 parametros entrenado con RL entre dominios y un enrutador de "tensiones" entre areas.

La generacion Mk6 se entreno sobre trayectorias de experimentos cientificos verificados, demostraciones formales del prover MathWhiz, pares DPO centrados en analisis dimensional con unidades del Sistema Internacional y trazas de razonamiento cientifico contrastivas con etiquetas think. La generacion Mk7 incorpora un pipeline completo de cuatro fases (SFT, DPO, GRPO/RLVR) ejecutado integramente en local sobre una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1. El autor reporta una mejora de 6,7 puntos porcentuales en MMLU College Mathematics de Mk7 frente a Mk6. El numero total de tokens de entrenamiento, la composicion exacta de los datasets y la existencia de RLHF adicional no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento cientifico estructurado, incluyendo modo de pensamiento (etiquetas think) activable mediante el parametro `think=True` en Ollama.
- Resolucion de problemas de fisica, astrofisica (agujeros negros, catalogos SMBH), matematicas y estadistica.
- Verificacion de codigo cientifico y analisis dimensional en unidades SI.
- Razonamiento matematico de competicion y problemas de enunciado (GSM8K, MATH-500).
- Capacidad conversacional multi-turno (tag `conversational`, pipeline `text-generation`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explicitamente, aunque el entrenamiento con GRPO/RLVR sugiere optimizacion para tareas verificables.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de investigacion en fisica y astrofisica: el modelo puede analizar datos de catalogos como GWOSC (strain de LIGO), BlackCAT o Pantheon+ y generar hipotesis o resumenes tecnicos, aprovechando su ajuste especifico sobre trayectorias experimentales verificadas.
- Tutor de fisica universitaria: con un 93,3% en MMLU College Physics (Mk6), es adecuado para resolver y explicar problemas de fisica a nivel de grado, incluyendo analisis dimensional en SI.
- Verificacion de codigo cientifico: el ajuste incluye verificacion de codigo y analisis dimensional, por lo que puede revisar scripts de simulacion o calculo numerico en busca de errores de unidades o formulas.
- Resolucion de problemas matematicos de enunciado: con un 92% en GSM8K, puede integrarse en pipelines de generacion de soluciones paso a paso para problemas de aritmetica y algebra.
- Prototipado de agentes cientificos en local: al ejecutarse en GGUF Q4_K_M de 5,03 GB, cabe en GPU de consumo y puede desplegarse con Ollama para construir agentes de investigacion sin depender de la nube.
- Educacion STEM y generacion de preguntas tipo test: su rendimiento en ARC-Challenge (96% en Mk6) lo hace util para generar y validar preguntas de ciencias a nivel escolar y preuniversitario.
- Analisis de literatura cientifica tecnica: puede resumir y contrastar articulos de fisica, matematicas o estadistica, aunque sin garantia de verificacion factual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados en local sobre AMD Radeon RX 9060 XT 16 GB con Ollama (`num_ctx=8192`, `think=True`, `temperature=0.1`, cuantizacion Q4_K_M):

| Benchmark | Split / protocolo | sciencebot-mk6-8b | sciencebot-mk7-8b | Qwen3-8B base | sciencebot-mk3 (4B) |
|---|---|---|---|---|---|
| ARC-Challenge | allenai/ai2_arc (50 test) | 96,0% (48/50) | 92,0% (46/50) | 90,0% (45/50) | 68,0% (34/50) |
| GSM8K | openai/gsm8k (50 test) | 92,0% (46/50) | 90,0% (45/50) | 84,0% (42/50) | 84,0% (42/50) |
| MMLU-STEM (combinado) | cais/mmlu (60 test) | 68,3% (41/60) | 66,7% (40/60) | 66,7% (40/60) | 53,3% (32/60) |
| MMLU College Physics | college_physics (15 test) | 93,3% (14/15) | 80,0% (12/15) | 66,7% (10/15) | 66,7% (10/15) |
| MATH-500 | MATH-500 (50 test, limite 2200 tokens) | 38,0% | No disponible | No disponible | No disponible |

Nota: las metricas de Mk7 en el model-index aparecen truncadas en la informacion proporcionada; los valores de Mk7 en la tabla proceden de la tabla comparativa de la model card. El autor indica que Mk7 mejora en 6,7 puntos porcentuales a Mk6 en MMLU College Mathematics, aunque el dato concreto de esa metrica no figura en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con la cuantizacion Q4_K_M de 5,03 GB, mas el overhead de contexto (las evaluaciones usaron `num_ctx=8192`).
- GPU recomendadas: el autor evalua sobre AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1. Cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RX 7600/9060 XT, entre otras).
- Opciones de despliegue: Ollama (empleado por el autor), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor menciona que Mk6 ofrece la "latencia de razonamiento mas rapida" entre las generaciones, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento STEM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciencebot-mk6-8b | 8,19B | No disponible (evaluado a 8192) | ARC-C 96,0%; GSM8K 92,0%; MMLU-STEM 68,3%; College Physics 93,3% | Apache 2.0 | GGUF Q4_K_M |
| sciencebot-mk7-8b | 8,19B | No disponible (evaluado a 8192) | ARC-C 92,0%; GSM8K 90,0%; MMLU-STEM 66,7%; College Physics 80,0% | Apache 2.0 | GGUF Q4_K_M |
| Qwen3-8B (base) | 8,19B | No disponible | ARC-C 90,0%; GSM8K 84,0%; MMLU-STEM 66,7%; College Physics 66,7% | Apache 2.0 | Multiples formatos (safetensors, GGUF) |
| sciencebot-mk3 (4B) | 4B (aproximado) | No disponible | ARC-C 68,0%; GSM8K 84,0%; MMLU-STEM 53,3%; College Physics 66,7% | No disponible | GGUF Q4_K_M (2,5 GB) |

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados (`verified: false`) y se evaluan sobre muestras muy pequenas (50-60 items), por lo que la varianza estadistica es alta y los resultados no son directamente comparables con evaluaciones completas.
- Riesgo de alucinacion: como todo modelo de 8B, puede generar afirmaciones cientificas plausibles pero incorrectas; la verificacion de codigo y el analisis dimensional no garantizan correccion factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto nativa de Qwen3-8B no se detalla en la ficha y los idiomas soportados no estan declarados; las evaluaciones se limitaron a 8192 tokens y a contenido en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de los datasets de entrenamiento.
- Caveats para produccion: el repositorio tiene 1 descarga y 0 likes, lo que indica una adopcion practicamente nula y ausencia de validacion externa. El modelo se distribuye solo como GGUF Q4_K_M, sin versiones en safetensors ni cuantizaciones alternativas. La model card mezcla dos generaciones en un mismo repositorio, lo que puede complicar la trazabilidad de versiones. El autor recomienda Mk6 por rendimiento STEM y latencia, pero Mk7 incorpora entrenamiento RLVR adicional; la eleccion entre ambas debe validarse en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/lamonster87/sciencebot-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Proyecto SideQuestAI: https://sidequestai.org
- Telemetria del proyecto: https://sidequestai.org/stats.json
- Lawrence Meta-Brain: https://huggingface.co/lamonster87/lawrence-metabrain
- CodeBot 8B: https://huggingface.co/lamonster87/codebot-8b-gguf
- MathWhiz Prover: https://huggingface.co/lamonster87/mathwhiz-prover
- ScienceBot 4B (Mk3): https://huggingface.co/lamonster87/sciencebot-4b-gguf

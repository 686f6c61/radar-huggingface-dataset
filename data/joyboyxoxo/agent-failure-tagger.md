# JoyboyXoXo/agent-failure-tagger

## Resumen

Agent Failure Tagger (v3) es un modelo pequeno de atribucion de fallos en trazas de agentes de IA, desarrollado por el usuario JoyboyXoXo (repositorio en GitHub de Sudarsh3301). Su funcion es leer una traza ya finalizada de un agente (una secuencia de pasos) y devolver cuatro salidas: la probabilidad de que exista un paso erroneo (`has_error`), el primer paso erroneo con probabilidad por paso (`first_error_step`), una lista corta de pasos candidatos (`candidate_steps`) calibrada por cobertura conformal, y un indicador de fallo global (`flag`).

El modelo parte de `jaredpalmer/kev-0.8b`, recortado a sus primeras 12 capas, al que se anade un adaptador LoRA de rango 16 (20 MB) entrenado en una unica GPU de escritorio de 6 GB. La motivacion es reducir el coste de revision humana: segun el autor, la lista corta localiza el primer error en 3,7 pasos de media frente a 15,2 pasos leyendo la traza desde el principio, lo que supone una reduccion de lectura de aproximadamente 4x.

Es relevante porque aborda un problema poco cubierto en el ecosistema abierto: la evaluacion post-hoc y la atribucion de fallos en agentes, con resultados medidos en conjuntos de prueba de dominio (AgentProcessBench, CodeTraceBench) y en un framework no visto en entrenamiento (Terminus2). Se presenta explicitamente como prueba de concepto, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone `jaredpalmer/kev-0.8b` recortado a las primeras 12 capas) + adaptador LoRA (rango 16) + cabezas de scoring en `joblib` (clasificador TF-IDF y pila Flag) |
| Parametros totales | 0,8B en el backbone; adaptador LoRA de 20 MB; cabezas de scoring no cuantificadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (las trazas mas largas pierden los tokens mas antiguos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `lora.pt` (checkpoint personalizado, no carpeta PEFT), `tagger.joblib`, `config.json`, `conformal.json` |

## Arquitectura y entrenamiento

El modelo combina un backbone transformer pequeno (`jaredpalmer/kev-0.8b`, recortado a 12 capas) con un adaptador LoRA de rango 16 aplicado sobre esas capas. Sobre las representaciones del backbone se montan cabezas de scoring almacenadas en `tagger.joblib`: un vectorizador TF-IDF sobre el texto de los pasos, un clasificador de texto que opera sobre los dos ultimos pasos y una pila (`Flag`) que fusiona la senal del modelo con la del clasificador. Los umbrales de la lista corta se almacenan por fuente en `conformal.json`, lo que permite fijar coberturas del 80 % o del 90 %.

El entrenamiento se realizo en una GPU de escritorio de 6 GB y los datos provienen de cuatro conjuntos: `LulaCola/AgentProcessBench` (MIT), `NJU-LINK/CodeTraceBench` (MIT, con las ejecuciones de Terminus2 reservadas solo para test), `Leoxx/whowhen_pro` (CC-BY-4.0, junto con la version publica antigua) y `Kevin355/Who_and_When` (licencia no declarada por los autores del dataset). No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. El modelo no es un generador de texto: es un clasificador y rankeador de pasos de traza.

## Capacidades

- Prediccion de existencia de error en una traza (`has_error`), con probabilidad por paso.
- Localizacion del primer paso erroneo (`first_error_step`) mediante ranking de pasos.
- Generacion de listas cortas de pasos candidatos calibradas por cobertura (80 % o 90 %) mediante umbrales conformales por fuente.
- Indicador de fallo global (`flag`) que combina el modelo con un clasificador de texto sobre los dos ultimos pasos.
- Soporte de seleccion de fuente (`agentprocessbench`, `codetracebench`, `who_and_when`, `who_and_when_pro`) para ajustar el comportamiento; las listas cortas solo se devuelven para las dos fuentes de codigo.
- No dispone de generacion de texto, razonamiento libre, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento. La model card no menciona etiquetas think.
- Solo ingles.

## Casos de uso

- Triage de trazas de agentes de codigo: un revisor humano o un agente de QA abre las ejecuciones marcadas por `flag` y empieza por los pasos de `candidate_steps`, reduciendo la lectura de 15,2 a 3,7 pasos de media en 187 ejecuciones de prueba de CodeTraceBench.
- Revision post-mortem en pipelines de evaluacion continua: tras ejecutar un lote de tareas con un agente, el modelo puntua cada traza y prioriza las que tienen mayor probabilidad de fallo, permitiendo centrar el analisis en el subconjunto relevante (AUROC de 0,82 en la prediccion de fallo global).
- Analisis de chats multiagente cercanos a Who&When: el modelo identifica que agente o paso introduce el error en conversaciones multi-turno, aunque en este dominio un clasificador TF-IDF simple obtiene resultados comparables (Start@2 0,851 frente a 0,866).
- Deteccion de regresiones en agentes propios: si se dispone de trazas etiquetadas de un framework nuevo, se puede reentrenar la capa de scoring (segun el repositorio de GitHub) y usar el modelo como base para localizar el primer paso erroneo.
- Auditoria de ejecuciones en entornos de investigacion: con 6 GB de VRAM y un backbone de 0,8B, el coste de inferencia es bajo y permite procesar lotes de trazas en una GPU de escritorio.
- Filtrado previo en revisiones humanas de conjuntos de datos de agentes: las listas cortas con cobertura del 80 % o 90 % sirven para que un anotador verifique un numero acotado de pasos por traza en lugar de revisar la traza completa.
- No es adecuado para deteccion en vivo (mid-run): la model card indica explicitamente que no esta pensado para detectar fallos mientras la ejecucion esta en curso.

## Benchmarks y rendimiento

| Metrica | Resultado | Comparacion | Conjunto |
|---|---|---|---|
| Pasos leidos para encontrar el primer error | 3,7 de media | 15,2 leyendo desde el principio (77 % vs 79 % de ejecuciones) | CodeTraceBench, 187 ejecuciones |
| Hit@1 del primer paso erroneo | 50 % | 34 % de la heuristica de saltar al primer paso que menciona error | AgentProcessBench, 111 ejecuciones |
| Hit@1 del primer paso erroneo | 45 % | 12 % de la misma heuristica | CodeTraceBench, 137 ejecuciones |
| AUROC de fallo global (`flag`) | 0,82 | 0,72 de la version anterior (+0,096 [+0,044, +0,152]) | 379 ejecuciones agregadas |
| AUROC de fallo global | 0,78 | 0,74 de v2 (+0,042 [+0,003, +0,081]) | AgentProcessBench |
| AUROC de fallo global | 0,84 | 0,70 de v2 (+0,140 [+0,049, +0,246]) | CodeTraceBench |
| AUROC por paso en Terminus2 | 0,78 (0,75-0,82) | framework no visto en entrenamiento | 186 trazas con error |
| Hit@1 del primer paso erroneo en Terminus2 | 0,20 (0,14-0,27) | +0,054 [+0,006, +0,103] frente a v2 | Terminus2 |
| Start@2 en Who&When Pro | 0,866 | 0,851 de un TF-IDF (+0,015 [-0,004, +0,033], sin cambio) | Who&When Pro |
| Hit@1 en Who&When Pro | 0,793 | 0,827 de un TF-IDF | Who&When Pro |
| Top-3 en mitad antigua de Who&When (n=87) | 0,47 | 0,59 de v2 (-0,115 [-0,207, -0,023], peor) | Who&When antiguo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es un generador de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 6 GB es suficiente segun la model card; requiere maquina Linux o WSL con GPU NVIDIA.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 6 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, con 6 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 2070 o superiores).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El uso previsto es mediante los scripts del repositorio (`scripts/tag_trace.py`) y el paquete `joblib` para las cabezas de scoring; el backbone se descarga de Hugging Face en el primer uso.
- Latencia y throughput estimados: no disponible. El modelo declara entrenamiento en una unica GPU de 6 GB, pero no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Failure Tagger v3 | 0,8B (backbone) + LoRA 20 MB | 8.192 tokens | Atribucion de fallos en trazas de agentes | MIT | Hugging Face y GitHub |
| Agent Failure Tagger v2 | no disponible | no disponible | Atribucion de fallos en trazas de agentes | no disponible | Version anterior del mismo proyecto |
| Clasificador TF-IDF sobre texto de pasos | no disponible (baseline) | no aplica | Localizacion de paso erroneo | no disponible | Baseline del propio autor |
| Heuristica "primer paso que menciona error" | no disponible (baseline) | no aplica | Localizacion de paso erroneo | no disponible | Baseline del propio autor |

No se identifican en la informacion disponible otros modelos abiertos comparables especializados en atribucion de fallos en trazas de agentes; las alternativas documentadas son las versiones anteriores del mismo proyecto y baselines simples.

## Limitaciones y advertencias

- En Who&When Pro, un clasificador TF-IDF simple sobre el texto de los pasos iguala o supera al modelo (Start@2 0,851 frente a 0,866; Hit@1 0,827 frente a 0,793). El autor no reclama esta diferencia como habilidad del modelo.
- En la mitad antigua del conjunto de test de Who&When (n=87), el paso correcto aparece en el top 3 con menos frecuencia que en v2 (0,47 frente a 0,59; -0,115 [-0,207, -0,023]); las causas no se han investigado.
- La senal `flag` ayuda a predecir "la ejecucion ha fallado", pero no "la traza contiene un error": en esta ultima tarea no mejora a v2 (agregado -0,015 [-0,038, +0,007]) y la salida directa `has_error` es algo mas debil en v3 (agregado -0,030 [-0,047, -0,013]).
- Rendimiento debil en frameworks de agentes nuevos sin ejemplos etiquetados de ese framework: en Terminus2 encuentra el primer error exacto en aproximadamente 1 de cada 5 trazas.
- Conjuntos de test pequenos e intervalos de confianza amplios; los resultados deben interpretarse con cautela.
- Las trazas largas pierden los tokens mas antiguos a partir de 8.192 tokens.
- No esta pensado para deteccion en vivo (mid-run), solo para analisis de trazas finalizadas.
- Solo soporta ingles.
- Riesgos de sesgo: no se documentan sesgos especificos, pero el modelo hereda los del backbone `jaredpalmer/kev-0.8b` y los de los cuatro conjuntos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las probabilidades por paso pueden estar mal calibradas en dominios fuera de distribucion (ver el resultado de Terminus2).
- Licencias: el modelo es MIT, pero el dataset `Kevin355/Who_and_When` no declara licencia y el autor recomienda verificar antes de reutilizacion comercial. Las licencias de los backbones (Kev-0.8B y Qwen3.5-0.8B-Base) no fueron verificadas por el autor.
- Los pesos incluidos no son una carpeta PEFT estandar: `lora.pt` es un checkpoint personalizado que requiere los scripts del repositorio.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; el proyecto se presenta como prueba de concepto.

## Enlaces

- Hugging Face: https://huggingface.co/JoyboyXoXo/agent-failure-tagger
- Repositorio GitHub: https://github.com/Sudarsh3301/agent-failure-tagger
- Model card completa: https://github.com/Sudarsh3301/agent-failure-tagger/blob/main/MODEL_CARD.md
- Dataset AgentProcessBench: https://huggingface.co/datasets/LulaCola/AgentProcessBench
- Dataset CodeTraceBench: https://huggingface.co/datasets/NJU-LINK/CodeTraceBench
- Dataset Who&When: https://huggingface.co/datasets/Kevin355/Who_and_When
- Dataset Who&When Pro: https://huggingface.co/datasets/Leoxx/whowhen_pro
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b

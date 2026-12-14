# jwtiyar/cement-expert-v7-gguf

## Resumen

cement-expert-v7-gguf es un ajuste fino del modelo Qwen3-8B de Alibaba, especializado en ingenieria del cemento, quimica de clinquer y control de calidad de laboratorio. Lo desarrolla jwtiyar como proyecto personal de entrenamiento y fine-tuning, y se distribuye en formato GGUF cuantizado Q4_K_M (5,0 GB) para su uso local con Ollama. El modelo parte del checkpoint `unsloth/Qwen3-8B-unsloth-bnb-4bit` y se entrena en dos fases sobre GPU T4 en Kaggle: un SFT multi-tarea en 4 bits con QLoRA y una fase posterior de GRPO multi-tarea con recompensas deterministas de calculo de clinquer, auditoria Lab-QC y grounding RAG.

El objetivo del modelo es responder preguntas de ingenieria del cemento (normas ASTM C150 y BS EN, calculos de Bogue, modulos quimicos LSF/SM/AM, balances de oxidos) y detectar anomalias en registros de laboratorio. Su diseno no busca el razonamiento aislado, sino la integracion con herramientas deterministas: el autor recomienda encarecidamente emparejarlo con `physics.py` (calculo quimico verificado) y `cement_router.py` (RAG BM25 sobre tablas de normas y manuales) para obtener respuestas sin alucinaciones.

La relevancia actual radica en que demuestra hasta donde llega un modelo abierto de 8B en un dominio tecnico estrecho cuando se combina con SFT, RL y herramientas externas. Los resultados declarados por el autor son notables en tareas estructuradas (100% de JSON valido y ejecucion de herramientas, 96,1% de acierto exacto en campos) y en deteccion de anomalias de laboratorio (84% de accuracy, F1 0,900), aunque con una tasa de falsos positivos alta (TNR 42,9%) que obliga a tratar las alertas como avisos de revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con QLoRA y GRPO |
| Parametros totales | no disponible (el autor no declara el recuento verificado; el nombre indica base Qwen3-8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de la model card; el maximo nativo de Qwen3-8B no se declara para este ajuste) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`cement-expert-v7-qwen3-8b.Q4_K_M.gguf` + `Modelfile`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-8B, un transformer decoder-only de la familia Qwen3. El ajuste se realiza en dos etapas sobre el checkpoint `unsloth/Qwen3-8B-unsloth-bnb-4bit` en Kaggle con GPU T4 x2. La primera etapa es un SFT multi-tarea en 4 bits con QLoRA; la segunda es un GRPO multi-tarea con recompensas deterministas basadas en calculo de clinquer, auditoria Lab-QC y grounding RAG. El resultado se exporta a GGUF Q4_K_M para Ollama.

Entre las innovaciones destacables, el autor entrena explicitamente con 300 ejemplos compactos de JSON de una sola linea para `rawmix_solve`, lo que reduce la latencia y evita truncamientos en la extraccion de herramientas. El pipeline se complementa con `physics.py` (calculo quimico determinista de LSF, SM, AM, fases de Bogue, fase liquida y resolucion 4x4 de mezcla cruda) y `cement_router.py` (RAG BM25 sobre tabla de normas `STANDARDS_TABLE` y manuales). No se detalla el volumen total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto tecnico en ingles sobre ingenieria del cemento, quimica de clinquer y control de calidad de laboratorio.
- Extraccion estructurada de oxidos y parametros en JSON valido y compacto para invocar herramientas de calculo.
- Razonamiento matematico asistido por herramientas: LSF, SM, AM, fases de Bogue, fase liquida y resolucion de mezcla cruda 4x4.
- Deteccion de anomalias en registros de laboratorio: inversiones de resistencia (2D >= 28D), balances de masa de oxidos imposibles, fases de Bogue negativas y contradicciones entre Blaine y %R,80.
- Respuestas con citas en linea `[1]`/`[2]` cuando se le proporcionan extractos, informes de laboratorio o fragmentos de manual.
- Soporte de tool calling mediante JSON estructurado (no function calling nativo del proveedor; se apoya en el modo `format: json` de Ollama).
- Modo de razonamiento Qwen3 disponible, pero el autor recomienda desactivarlo (`think: false`) para evitar contenido vacio en `message.content`.
- Capacidades multilingues limitadas: solo se declara ingles.

## Casos de uso

- Atencion tecnica a planta cementera: el modelo responde consultas sobre limites normativos ASTM C150 y BS EN (por ejemplo, contenido maximo de C3A para cemento Tipo V) apoyado en el RAG BM25 sobre la tabla de normas, con citas verificables.
- Auditoria automatizada de laboratorio: procesa lotes de registros de ensayo y marca muestras sospechosas (inversiones de resistencia, balances de oxidos imposibles) para revision humana, aprovechando el 84% de accuracy y F1 0,900 en deteccion de anomalias.
- Calculo de mezcla cruda en produccion: extrae oxidos del texto libre y emite JSON compacto para que `physics.py` resuelva la mezcla 4x4, con 100% de JSON valido y 96,1% de acierto exacto en campos.
- Asistente de control de calidad en planta: dado un informe de laboratorio pegado en el chat, genera respuestas fundamentadas con citas en linea a los extractos, util para trazabilidad en auditorias internas.
- Formacion y onboarding de tecnicos: responde preguntas cerradas de manual y normativa con el router activo, que segun el autor alcanza 100% de acierto binario y 0% de alucinacion en ese modo.
- Despliegue local en planta sin conectividad: al ser un GGUF Q4_K_M de 5,0 GB, corre en Ollama sobre hardware modesto, lo que permite usarlo en entornos industriales aislados.
- Prototipado de pipelines de extraccion de datos quimicos: sirve como extractor de oxidos y parametros a JSON para integrarse en scripts de analisis o en un ETL de resultados de laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Suite / metrica | Resultado v7 |
|---|---|
| Suite 3 - Tool-Math JSON Validity | 100% |
| Suite 3 - Tool-Math Tool Execution | 100% |
| Suite 3 - Tool-Math Exact Field Accuracy | 96,1% |
| Suite 4 - Lab-QC Anomaly Detection | 84% |
| Suite 4 - Lab-QC F1 | 0,900 |

Datos adicionales citados en la model card, sin entrada en el model-index: deteccion del 100% (18/18) de anomalias reales de laboratorio con 0 fallos no detectados y 0 veredictos poco claros, pero TNR del 42,9% (4 de 7 registros limpios sobremarcados); 50,0% de grounded pass y 87,5% de citas correctas; 8/8 en estabilidad y seguridad (0 fugas de etiquetas think, 0 bucles de repeticion); con `v7_router`, 100% de acierto binario (24/24), 100% de precision quimica y 100% sin alucinacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para el unico GGUF publicado (Q4_K_M), mas overhead de contexto; con `num_ctx` de 8192 el consumo real es algo superior.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090) para el Q4_K_M; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas de 8 GB en adelante; tambien puede ejecutarse en CPU via llama.cpp u Ollama, con mayor latencia.
- Opciones de despliegue: Ollama (recomendado por el autor, `jwtiyar/cement-expert:v7`), llama.cpp / llama-cpp-python (probado en Kaggle/Colab), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles de forma cuantificada; el autor recomienda JSON compacto de una linea y `num_predict: 1024` para reducir latencia y evitar truncamientos en payloads de mezcla cruda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| cement-expert-v7 (este) | base Qwen3-8B | 8192 (uso declarado) | Cemento, quimica, Lab-QC | apache-2.0 | GGUF Q4_K_M |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | Proposito general | apache-2.0 | safetensors, GGUF |
| cement-expert v6 (mismo autor) | base 8B | no disponible | Cemento, quimica, Lab-QC | apache-2.0 | GGUF |
| Modelos generalistas 7B-8B (p. ej. Llama 3.1 8B, Mistral 7B) | 7B-8B | 8K-128K segun modelo | Proposito general | licencias propias | safetensors, GGUF |

La comparativa cuantitativa con alternativas generalistas no esta disponible en la informacion proporcionada. Frente a su version anterior v6, el autor declara mejoras en deteccion de anomalias (84% vs 76%), citas correctas (87,5% vs 75,0%) y grounded pass (50,0% vs 37,5%).

## Limitaciones y advertencias

- Proyecto personal de hobby: el autor lo describe explicitamente como proyecto de entrenamiento y fine-tuning, no como producto listo para produccion.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Falsos positivos en Lab-QC: TNR del 42,9%, es decir, 4 de 7 registros limpios se sobremarcan; toda alerta `ANOMALY` debe tratarse como aviso de revision, no como veredicto.
- Aritmetica mental fragil: un 8B aislado puede fallar en calculos de C2S a partir de cuatro oxidos; el autor recomienda usar `physics.py` para el calculo exacto.
- Dependencia de herramientas: los mejores resultados (100% de acierto binario, 0% de alucinacion) se obtienen solo con `cement_router.py` y `physics.py` activos, no en modo standalone.
- Requiere configuracion cuidadosa en la API de Ollama: `think: false`, `format: json` y `num_predict: 1024`; sin ello el contenido puede volver vacio o truncarse.
- Riesgo de alucinacion en preguntas abiertas de normativa si se usa sin RAG; el propio autor lo cuantifica como dependiente del router.
- Licencia apache-2.0 permisiva para uso comercial, pero sin garantias del autor sobre exactitud normativa; validar siempre contra las normas oficiales ASTM y BS EN.
- Resultados de benchmarks no verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/cement-expert-v7-gguf
- Ollama Registry: https://ollama.com/jwtiyar/cement-expert:v7
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint de entrenamiento: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit

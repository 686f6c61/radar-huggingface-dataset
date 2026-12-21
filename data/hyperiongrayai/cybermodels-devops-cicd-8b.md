# HyperionGrayAI/cybermodels-devops-cicd-8b

## Resumen

cybermodels-devops-cicd-8b es un adaptador LoRA (PEFT) de rango 4 sobre el modelo base Qwen/Qwen3-8B, desarrollado por HyperionGrayAI dentro de la familia Cybermodels v0.3. Su objetivo es especializar el modelo base en conocimiento tecnico de seguridad defensiva y sistemas, concretamente en el ambito de DevOps, CI/CD y automatizacion de infraestructura, a partir de preguntas y respuestas de alto voto de DevOps StackExchange (pipelines CI/CD, Docker, Kubernetes, Terraform y observabilidad).

El adaptador se entrena con una metodologia denominada GPUless native averaged MeZO + pTPU VNNI, con adaptacion sparse de rank 4 en la capa `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. Su relevancia radica en la evaluacion publicada: con recuperacion FTS5 (RAG) sobre un indice SQLite offline, el modelo alcanza un 94,17% de Top-1 en el conjunto de prueba retenido, ligeramente por encima del modelo base (93,97%), con una NLL de 0,497 frente a 0,515.

El repositorio incluye artefactos listos para produccion: pesos del adaptador en safetensors, configuracion PEFT, un indice de referencia SQLite FTS5, puntuaciones de evaluacion y un LoRA en formato GGUF v3 nativo para llama.cpp. La licencia es Apache 2.0 y el alcance declarado es estrictamente defensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; rango 4 sparse en `lm_head` |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se debe inferir del tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y LoRA GGUF v3) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF v3 LoRA (adapter.gguf), adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 aplicado sobre Qwen/Qwen3-8B, con adaptacion sparse concentrada en la capa `lm_head`. El entrenamiento se realizo con una tecnica propietaria denominada GPUless native averaged MeZO (Zero-Order optimization) combinada con pTPU VNNI, lo que permite entrenar sin GPU dedicada. El conjunto de datos procede de preguntas y respuestas de DevOps StackExchange con mas votos, cubriendo pipelines CI/CD, Docker, operaciones con Kubernetes, Terraform y observabilidad.

La evaluacion publicada se diseno para evitar fuga de pasajes entre entrenamiento y test. Se reportan dos condiciones: `test-closed` (solo pregunta, 1564 tokens) y `test-rag` (con recuperacion FTS5, 1956 tokens). En `test-closed` el LoRA obtiene 48,59% Top-1 frente al 48,53% del base; en `test-rag` alcanza 94,17% frente al 93,97%. Las mejoras son marginales pero consistentes en NLL (3,147 vs 3,156 en cerrado; 0,497 vs 0,515 con RAG). El repositorio incluye tambien un indice SQLite FTS5 offline (`references.sqlite`) para la recuperacion.

## Capacidades

- Generacion de texto tecnico especializado en DevOps, CI/CD e infraestructura.
- Conocimiento de pipelines CI/CD, Docker, Kubernetes, Terraform y observabilidad.
- Soporte de recuperacion aumentada (RAG) mediante indice FTS5 incluido en el repositorio.
- Capacidades heredadas del modelo base Qwen3-8B (razonamiento, codigo, matematicas, tool calling, agentes), aunque la ficha no las documenta de forma explicita.
- Capacidad multilingue limitada al ingles segun la model card.
- Enfoque estricto en seguridad defensiva y ingenieria de sistemas.

## Casos de uso

- Asistente de operaciones CI/CD: el adaptador responde consultas sobre configuracion de pipelines, runners y estrategias de despliegue, apoyandose en el indice FTS5 incluido para recuperar referencias de StackExchange y reducir alucinaciones.
- Generacion de manifiestos de infraestructura: produce y corrige ficheros de Terraform, Dockerfiles y manifiestos de Kubernetes a partir de descripciones en lenguaje natural, con conocimiento especifico del dominio.
- Soporte a equipos de SRE y plataforma: responde preguntas operativas sobre observabilidad, alertas y troubleshooting de clusteres, con recuperacion de Q&As verificadas.
- Integracion en pipelines de documentacion: genera documentacion tecnica y runbooks a partir de configuraciones existentes, manteniendo terminologia consistente con las practicas de DevOps.
- Formacion interna: sirve como tutor tecnico para onboarding de desarrolladores en practicas de CI/CD, Docker y Kubernetes, con respuestas respaldadas por referencias indexadas.
- Auditoria defensiva de configuraciones: revisa configuraciones de infraestructura en busca de malas practicas de seguridad, dentro del alcance defensivo declarado del modelo.
- Base para RAG en produccion: el adaptador y el indice SQLite FTS5 pueden desplegarse juntos en un servicio de preguntas y respuestas tecnicas sin dependencia de servicios externos.

## Benchmarks y rendimiento

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 1564 | 48,53% | 48,59% | 3,156 | 3,147 |
| With FTS5 retrieval (`test-rag`) | 1956 | 93,97% | 94,17% | 0,515 | 0,497 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Qwen3-8B y de la cuantizacion elegida; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: no especificadas en la ficha. El entrenamiento se realizo sin GPU (GPUless MeZO), pero la inferencia del modelo base requiere hardware adecuado a un modelo de 8B.
- Capacidad en GPU de consumo: no disponible de forma explicita; el modelo base Qwen3-8B es desplegable en GPUs de consumo con cuantizacion, pero la ficha no lo confirma.
- Opciones de despliegue: llama.cpp (se incluye `adapter.gguf` v3 nativo), PEFT con Transformers (se incluye `adapter_model.safetensors` y `adapter_config.json`). Otras opciones (vLLM, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-devops-cicd-8b | Adaptador LoRA sobre Qwen3-8B | No disponible | 48,59% / 94,17% Top-1 en evaluacion propia | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B (modelo base) | No disponible en la ficha | 48,53% / 93,97% Top-1 en la misma evaluacion | Apache 2.0 | Hugging Face |
| Otros especialistas DevOps | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base es marginal (0,06 puntos en `test-closed` y 0,20 puntos en `test-rag`); el valor principal reside en el indice FTS5 incluido y en el empaquetado de artefactos.
- El modelo esta orientado exclusivamente al ingles; no se garantiza rendimiento en castellano u otros idiomas.
- El alcance declarado es estrictamente defensivo; usos ofensivos quedan fuera del proposito del modelo y pueden no estar cubiertos por el entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la evaluacion con RAG sugiere que el uso del indice FTS5 reduce significativamente la NLL, pero no la elimina.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La evaluacion se limita a un conjunto retenido propio (1564 y 1956 tokens); no hay benchmarks publicos independientes.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-devops-cicd-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

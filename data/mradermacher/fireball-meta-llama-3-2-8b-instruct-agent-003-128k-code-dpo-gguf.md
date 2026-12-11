# mradermacher/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-GGUF

## Resumen

Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-GGUF es la version cuantizada en formato GGUF del modelo EpistemeAI/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO, un ajuste fino de Meta Llama 3.2 8B Instruct orientado a tareas de agente, generacion de codigo y contextos largos (hasta 128k tokens). El modelo original lo desarrolla EpistemeAI, mientras que esta publicacion corre a cargo de mradermacher, especialista en generar cuantizaciones GGUF de modelos abiertos.

El modelo parte de la arquitectura Llama 3.2 (transformer decoder-only denso de 8.030 millones de parametros) e incorpora un entrenamiento adicional con DPO (Direct Preference Optimization) sobre el modelo instructivo base, buscando mejorar el comportamiento en tareas de agente y generacion de codigo. El nombre del modelo indica especializacion en flujos de agente (agent-003), soporte de contexto de 128k y enfasis en codigo.

Esta publicacion concreta es relevante porque ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o similares, manteniendo la licencia Apache 2.0 del modelo base. Es una opcion practica para desarrolladores que quieren probar un modelo de 8B afinado para agentes y codigo sin infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), denso |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128k tokens (segun nombre del modelo; no verificado en la model card) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.2 con 8.030 millones de parametros y arquitectura densa (no MoE). Sobre el checkpoint instructivo de Llama 3.2 8B Instruct, EpistemeAI aplica un ajuste fino adicional combinado con DPO, segun se deduce del sufijo "code-DPO" del nombre. El nombre "agent-003" sugiere una iteracion orientada a comportamiento de agente, aunque la model card disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni la configuracion exacta del DPO.

La model card de esta publicacion GGUF es puramente tecnica sobre el proceso de cuantizacion y no aporta informacion sobre el entrenamiento del modelo original. No se dispone de datos sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla de las inherentes a la arquitectura Llama 3.2. Tampoco se documenta el proceso de RLHF/DPO mas alla de lo que indica el nombre del modelo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y asistencia de codigo (el nombre del modelo indica especializacion en code).
- Comportamiento orientado a agentes y razonamiento multi-paso (sufijo "agent").
- Manejo de contextos largos de hasta 128k tokens (segun el nombre del modelo).
- Ajuste con DPO para alinear preferencias en tareas de codigo y agente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistencia de programacion en local: el modelo puede integrarse en editores o CLI para autocompletar y generar codigo en ingles, ejecutandose en GGUF sobre llama.cpp u Ollama en una GPU de consumo, gracias a las cuantizaciones Q4_K_M de 5,0 GB.
- Agentes de automatizacion de tareas de desarrollo: su entrenamiento orientado a agente permite encadenar pasos de razonamiento para resolver tareas de refactorizacion o generacion de tests, siempre que el orquestador gestione el estado y las herramientas.
- Analisis de repositorios con contexto largo: con una ventana de hasta 128k tokens (segun el nombre), puede procesar archivos y fragmentos extensos de codigo en una sola pasada, util para revisiones o resumenes de modulos grandes.
- Prototipado rapido de chatbots tecnicos en ingles: al ser un modelo instructivo afinado, sirve para construir asistentes de dominio tecnico sin infraestructura dedicada, usando cuantizaciones Q4 o Q5.
- Evaluacion comparativa de modelos 8B: util como punto de comparacion frente a Llama 3.1 8B Instruct u otros derivados, por su licencia Apache 2.0 y su disponibilidad en multiples cuantizaciones.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (3,3 GB) e IQ3_XS (3,6 GB) permiten ejecucion en equipos con poca VRAM o incluso CPU, para pruebas de concepto y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 3,3 GB (Q2_K), 4,8-5,0 GB (Q4_K_S / Q4_K_M), 5,7-5,8 GB (Q5_K_S / Q5_K_M), 6,7 GB (Q6_K), 8,6 GB (Q8_0) y 16,2 GB (f16). A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 o f16 se recomienda RTX 4090 (24 GB) o GPUs de datacenter como A100 o H100 si se necesita contexto muy largo.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2 a Q6; Q8_0 requiere al menos 10-12 GB de VRAM y f16 al menos 16-18 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun tags), y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO (este) | 8,03B | 128k (segun nombre) | Apache 2.0 | GGUF, safetensors | Ajuste DPO orientado a agente y codigo |
| Meta Llama 3.2 8B Instruct | 8B | 128k | Llama 3.2 Community License | safetensors, GGUF | Modelo base oficial, sin ajuste DPO adicional |
| Meta Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | safetensors, GGUF | Generacion anterior, sin especializacion en agente |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Alternativa especializada en codigo con licencia permisiva |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de codigo donde puede inventar APIs o funciones inexistentes.
- La longitud de contexto de 128k se deduce del nombre del modelo y no esta verificada en la model card; el rendimiento real en contextos muy largos puede degradarse.
- El ajuste DPO y el entrenamiento de agente no estan documentados en detalle, lo que dificulta evaluar su calidad real frente al modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Llama 3.2 de Meta y de los datos de entrenamiento utilizados por EpistemeAI antes de un uso comercial.
- El repositorio ocupa 82,8 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- No hay evidencia de benchmarks publicados que respalden las capacidades declaradas en el nombre del modelo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento en tareas de codigo y razonamiento.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-GGUF
- Modelo base en Hugging Face: https://huggingface.co/EpistemeAI/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

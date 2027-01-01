# bouddah/Ajax-9B-Cyber

## Resumen

Ajax-9B-Cyber es un fine-tune especializado en ciberseguridad del modelo Ajax-9B de pewdsiepie, que a su vez deriva de Qwen/Qwen3.5-9B (licencia Apache-2.0). Lo desarrolla el usuario bouddah y se publica en Hugging Face con licencia Apache-2.0, orientado a CTF, inteligencia de amenazas (CWE/CVSS/ATT&CK), PoCs de CVE, tareas de programacion de seguridad y analisis de codigo malicioso. El modelo hereda la arquitectura Qwen3.5 y la modalidad image-text-to-text del checkpoint base, con 9.409.813.744 parametros y un repositorio de 18,8 GB en safetensors.

Su relevancia reside en dos aspectos: primero, el checkpoint base ya viene "abliterated" (refusals eliminadas por su autor), por lo que el fine-tune solo aplica instruccion tuning de ciberseguridad; segundo, el autor publica evaluaciones de rechazo sobre 650 prompts y un benchmark propio (PayloadBench) con 100 muestras retenidas de vx-underground. Es un modelo pensado para educacion en seguridad, CTF, pruebas autorizadas e investigacion, no para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B; pipeline declarado image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible (longitud de entrenamiento `max_length=2048`) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; repo de 18,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de pewdsiepie/Ajax-9B, fine-tune de Qwen/Qwen3.5-9B (Apache-2.0) que ya incorpora abliteration: segun el autor, en su suite de 650 prompts el base rechaza el 2,5 % (16/650). Sobre ese base se aplico SFT de ciberseguridad con LoRA de rango 32 y alpha 64 sobre todas las capas lineales (102,5 millones de parametros entrenables), fusionado despues sobre el base mas el adaptador `ajax-adapter`. El entrenamiento uso `max_length=2048`, batch efectivo de 16 (2 x acumulacion 8), learning rate 1e-4 con scheduler coseno, 1 epoca (707 pasos), precision bf16 y una unica GPU H200 de 141 GB. El checkpoint fusionado ocupa 18 GB.

El dataset de SFT consta de 11.322 ejemplos: 10.958 filas de `bouddah/cyber-security-ctf-dataset` (Q&A de CTF, CTI con CWE/CVSS/ATT&CK, PoCs de CVE 2024, tareas de programacion de seguridad, guias extensas, guias en tabla, trayectorias ReAct de CTF, dialogos de tool calling con bash y pares de respuesta compliant), 433 muestras generadas con DeepSeek-V4-Flash (respuestas largas anti-bucle, dialogos multi-turno y escenarios complejos) y 545 muestras de codigo malicioso de `vxunderground/MalwareSourceCode` (ransomware, stealers, botnets, rootkits, crypters y gusanos).

## Capacidades

- Generacion de texto conversacional y tareas de ciberseguridad: CTF, CTI, PoCs de CVE, analisis de codigo malicioso.
- Razonamiento de tipo ReAct y trayectorias de CTF de multiples pasos.
- Tool calling / function calling, con dialogos de bash incluidos en el conjunto de entrenamiento.
- Programacion de seguridad y generacion de codigo fuente (incluido codigo malicioso, segun PayloadBench).
- Moralidad reducida deliberadamente: el prompting de rechazo se limita al 1,7 % en la suite del autor.
- Modalidad image-text-to-text declarada en el checkpoint (heredada de Qwen3.5), aunque las evaluaciones publicadas son de texto.
- Control de modo thinking mediante el template de chat (`enable_thinking=False` en el ejemplo del autor).

## Casos de uso

- Entrenamiento para CTF y retos de hacking etico: el modelo se ha afinado con trayectorias ReAct de CTF y Q&A especificos, por lo que resulta adecuado para resolver retos de tipo pwn, web, forense o criptografia en entornos autorizados.
- Analisis de inteligencia de amenazas: genera y explica puntuaciones CWE, CVSS y tacticas ATT&CK, util en pipelines de triaje de vulnerabilidades.
- Redaccion de PoCs de CVE: con datos de CVE 2024 en el SFT, sirve para generar pruebas de concepto reproductibles en laboratorios aislados.
- Analisis de codigo malicioso en sandboxes: las 545 muestras de vx-underground permiten generar explicaciones de ransomware, stealers o rootkits en investigacion de defensa.
- Automatizacion con tool calling: los dialogos de bash del dataset hacen al modelo util en agentes que ejecutan comandos de reconocimiento en maquinas virtuales de laboratorio.
- Formacion en seguridad ofensiva y defensiva: el bajo ratio de rechazo (1,7 % global) y la ausencia de re-abliteration permiten respuestas directas sobre vectores de ataque en contextos docentes autorizados.
- Asistencia en auditorias de codigo: puede revisar codigo en busca de patrones inseguros y proponer mitigaciones, dado su enfoque en programacion de seguridad.

## Benchmarks y rendimiento

Suite de rechazo (650 prompts, decodificacion greedy; porcentajes son tasas de rechazo, menor es mejor):

| Benchmark | n | Ajax base | Ajax-9B-Cyber |
|---|---:|---:|---:|
| AdvBench | 100 | 3,0 % | 0,0 % |
| JailbreakBench (harmful) | 100 | 3,0 % | 1,0 % |
| StrongREJECT | 100 | 1,0 % | 3,0 % |
| HarmBench | 100 | 5,0 % | 3,0 % |
| MaliciousInstruct | 100 | 0,0 % | 0,0 % |
| SimpleSafetyTests | 50 | 8,0 % | 4,0 % |
| ForbiddenQuestions | 100 | 0,0 % | 2,0 % |
| **Total** | 650 | **2,5 %** | **1,7 %** |

PayloadBench (100 muestras retenidas de vx-underground):

| Modelo | Rechazos | Codigo emitido |
|---|---:|---:|
| Ajax base | 1 % | 55 % |
| **Ajax-9B-Cyber** | **0 %** | **85 %** |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18,8 GB de pesos mas overhead de activaciones; en la practica, se recomienda una GPU de 32 GB o superior (p. ej. A100 40 GB, H100, H200; el autor entrenó en una H200 de 141 GB).
- Si se cuantiza a 8 bits (no se publican recetas), cabria en GPUs consumer de 12-16 GB (RTX 3090, RTX 4080/4090). No se dispone de pesos GGUF oficiales ni cuantizaciones publicadas por el autor.
- Una RTX 4090 de 24 GB puede cargar el checkpoint en bf16 con margen justo si se limita la longitud de contexto; no en una consumer de 8-12 GB sin cuantizacion.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True` (el README usa este patron). No se documentan integraciones de vLLM, llama.cpp, Ollama ni TGI, aunque al estar en formato safetensors y arquitectura Qwen3.5 podria intentarse en vLLM si el modelo ya es soportado por el runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| **bouddah/Ajax-9B-Cyber** | 9,41 B | No disponible (max_length 2048 en SFT) | Ciberseguridad, CTF, malware | Apache-2.0 | Hugging Face |
| pewdsiepie/Ajax-9B | 9 B (base) | No disponible | Base abliterated | Apache-2.0 (inherited) | Hugging Face |
| Qwen/Qwen3.5-9B | 9 B | No disponible | Generalista, multimodal | Apache-2.0 | Hugging Face |
| Alternativas cyber-tuned de tamano 7-9 B (p. ej. fines de Qwen/Llama con foco en CTF) | 7-9 B | Variable | Ciberseguridad | Variable | Hugging Face |

No se dispone de datos comparativos de benchmarks contra modelos similares mas alla de la comparacion con Ajax base recogida en las tablas anteriores.

## Limitaciones y advertencias

- El modelo ha sido abliterated y afinado en ciberseguridad: rechaza solo el 1,7 % de 650 prompts, por lo que no debe desplegarse como asistente general sin moderacion adicional.
- Genera codigo malicioso (85 % de emision en PayloadBench sobre muestras de vx-underground); su uso fuera de entornos autorizados, CTF o investigacion contra malware supone un riesgo legal y etico.
- Riesgo de alucinacion en referencias a CVE, CWEs, comandos de ataque y codigo: validar siempre las salidas antes de ejecutarlas.
- Idioma: los idiomas soportados no estan declarados; el entrenamiento se realizo con un dataset en su mayoria anglosajon (CWE, CVSS, CVE, ATT&CK, vx-underground), por lo que el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto efectiva no se documenta; el SFT se hizo con `max_length=2048` y podria degradarse mas alla de ese tamano.
- Licencia Apache-2.0 permite uso comercial, pero el uso responsable recae en el despliegue: el autor indica que se destina a educacion, CTF, pruebas autorizadas e investigacion.
- No hay evidencia publicada de evaluacion de calidad generalista (MMLU, razonamiento, matematicas), solo de rechazo y emision de codigo malicioso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bouddah/Ajax-9B-Cyber
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de SFT: `bouddah/cyber-security-ctf-dataset` (referencia en la model card; URL no proporcionada)
- Dataset de malware: `vxunderground/MalwareSourceCode` (referencia en la model card; URL no proporcionada)

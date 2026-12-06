# floppy-piece/j4n4_Vex-35B-A3B-CyberAgent-GGUF

## Resumen

Vex-35B-A3B-CyberAgent es un modelo de lenguaje de tipo mixtura de expertos (MoE) con 34.660.610.688 parámetros totales, afinado específicamente para tareas de ciberseguridad: auditoría de seguridad, análisis de pentesting, operaciones de red-team y blue-team, y bucles agénticos con tool calling. Parte de la familia Agents-A1 (arquitectura Qwen3.5-MoE) y ha sido afinado por el autor j4n4 mediante LoRA y técnicas de abliteration, lo que da como resultado un modelo "uncensored" orientado a usos ofensivos y defensivos.

La ficha que nos ocupa corresponde a la versión cuantizada en GGUF publicada por floppy-piece (con cuantizaciones generadas por bartowski mediante llama.cpp b12843 e imatrix), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible. El modelo acepta entrada de texto e imagen (esta última requiere el fichero mmproj adicional) y expone un pipeline image-text-to-text.

Su relevancia actual radica en la combinación de tres factores poco habituales: un tamaño MoE de 35B con solo ~3B parámetros activos (eficiencia de inferencia), un entrenamiento orientado a agentes de seguridad con tool calling estructurado, y una licencia Apache 2.0 que facilita su integración en productos comerciales. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), familia Qwen3.5-MoE (tag qwen3_5_moe) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, IQ4_NL, Q4_1 (imatrix, llama.cpp b12843) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mixtura de expertos, heredada de la familia Agents-A1 y etiquetada como qwen3_5_moe. Con 35B parámetros totales y aproximadamente 3B activos por token, ofrece un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. El checkpoint base es j4n4/Vex-35B-A3B-CyberAgent, a su vez derivado de Agents-A1 mediante un proceso de fine-tuning con LoRA sobre el que se aplicaron técnicas de abliteration para eliminar los rechazos del modelo original (tag "abliterated", "uncensored").

El entrenamiento combina tres conjuntos de datos: Vyber07/cyber-security (contenido de dominio de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes para aprendizaje de bucles multi-paso) y NousResearch/hermes-function-calling-v1 (formato de function calling). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo soporta decodificación especulativa: no, según la model card, y las cuantizaciones se generaron con imatrix.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad (auditoría, análisis de vulnerabilidades, pentesting).
- Tool calling / function calling estructurado mediante etiquetas XML `tool_call` y `function`, con formato compatible con el estándar Hermes.
- Operación como agente autónomo en bucles multi-paso, gracias al entrenamiento sobre trayectorias de agentes.
- Modo de razonamiento con etiquetas think (el prompt de sistema termina con la apertura de dichas etiquetas).
- Entrada multimodal texto-imagen cuando se carga el fichero mmproj (pipeline image-text-to-text).
- Capacidades de red-team y blue-team: generación de payloads de prueba, análisis de logs, asistencia en respuesta a incidentes.
- Modelo "uncensored"/abliterated: no aplica rechazos de seguridad por defecto.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Auditoría de seguridad automatizada: el modelo puede revisar fragmentos de configuración, código o políticas y generar informes de hallazgos, aprovechando su fine-tuning sobre Vyber07/cyber-security para priorizar riesgos reales.
- Pentesting asistido: generación y análisis de payloads, interpretación de resultados de escáneres y propuesta de siguientes pasos en una metodología de pruebas de intrusión, con el modelo actuando como copiloto del analista.
- Agente autónomo de respuesta a incidentes: gracias al entrenamiento sobre trayectorias de agentes y al tool calling estructurado, puede encadenar llamadas a herramientas (consulta de SIEM, enriquecimiento de IOCs, aislamiento de hosts) en bucles multi-paso.
- Análisis de logs y tráfico de red: con contexto de conversación multi-turno, el modelo puede resumir y correlacionar eventos de seguridad, señalando anomalías y proponiendo hipótesis de ataque.
- Formación y concienciación: generación de escenarios de phishing simulados y ejercicios de mesa para equipos de blue-team, en un entorno controlado y con la licencia Apache 2.0 que permite uso interno sin restricciones.
- Integración en pipelines CI/CD de seguridad: el modelo puede invocarse como paso de revisión en un pipeline (por ejemplo, análisis de dependencias o detección de secretos en commits) mediante su formato de tool calling y desplegarse con llama.cpp o vLLM.
- Investigación en seguridad ofensiva: al ser un modelo abliterated, permite estudiar comportamientos de modelos sin alineación de seguridad en entornos de laboratorio aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q4_K_M ~22,32 GB; Q5_K_M ~26,98 GB; Q6_K ~30,74 GB; Q8_0 ~36,91 GB; bf16 ~69,38 GB (dividido en varios ficheros).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con cuantizaciones más agresivas no listadas en la información disponible.
- Opciones de despliegue: llama.cpp (versión b12843 o superior, usada para generar las cuantizaciones), Ollama, y cualquier runtime compatible con GGUF; para el checkpoint safetensors original, vLLM o TGI.
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con ~3B parámetros activos, el coste por token debería aproximarse al de un modelo denso de 3B, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent (este) | 35B totales / ~3B activos | no disponible | Ciberseguridad, agentes, tool calling | Apache 2.0 | GGUF y safetensors en HF |
| Qwen3-MoE (familia base) | ~30B totales / ~3B activos | no disponible | Propósito general | Apache 2.0 | HF |
| Agents-A1 (modelo base) | no disponible | no disponible | Agentes y tool calling | no disponible | HF |
| Modelos densos de ciberseguridad de ~30B | ~30B | no disponible | Ciberseguridad | variable | variable |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con estas alternativas.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido ofensivo o peligroso; su uso debe restringirse a entornos autorizados y con supervisión humana.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en un dominio técnico donde una recomendación incorrecta puede tener consecuencias de seguridad reales.
- Idiomas soportados limitados al inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada en la información disponible; no se debe asumir una ventana grande sin verificarla en el checkpoint base.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y ético de las aplicaciones de seguridad ofensiva.
- El repositorio GGUF tiene un tamaño de 568,4 GB por incluir todas las cuantizaciones y el bf16 dividido; conviene descargar solo el fichero necesario.
- La model card indica "decodificación especulativa: no", lo que limita las optimizaciones de latencia disponibles.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/floppy-piece/j4n4_Vex-35B-A3B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- llama.cpp (release b12843): https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1

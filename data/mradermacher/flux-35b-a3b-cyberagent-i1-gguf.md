# mradermacher/Flux-35B-A3B-CyberAgent-i1-GGUF

## Resumen

Flux-35B-A3B-CyberAgent-i1-GGUF es una distribucion de cuantizaciones GGUF, generada por mradermacher, del modelo j4n4/Flux-35B-A3B-CyberAgent, un modelo de lenguaje especializado en ciberseguridad (red-team, blue-team, pentesting y auditoria de seguridad) con capacidades de razonamiento agentico y tool calling. El modelo subyacente parte de una arquitectura MoE de tipo Qwen4 (etiquetada como qwen4_moe) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos, afinada mediante LoRA sobre el modelo base y con tecnicas de "abliteration" que eliminan los rechazos de contenido (uncensored).

Este repositorio no contiene el modelo original en precision completa, sino un conjunto de cuantizaciones con imatrix (etiquetadas i1) que van desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB), pensadas para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. La relevancia actual radica en que permite desplegar localmente un modelo especializado en seguridad ofensiva y defensiva con capacidades agenticas, sin depender de APIs externas, lo que resulta critico para entornos de laboratorio, CTF y auditoria con datos sensibles.

El modelo esta entrenado principalmente en ingles, se distribuye bajo licencia Apache 2.0 y esta etiquetado como modelo de vision (los ficheros mmproj residen en el repositorio estatico hermano). Su combinacion de modo de pensamiento hibrido, soporte de tool calling y ausencia de censura lo posiciona como una herramienta para investigadores de seguridad que necesitan asistencia tecnica detallada sin filtros de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetada qwen4_moe), con modo de pensamiento hibrido y MTP |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; version estatica en repositorio hermano |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamano del repositorio | 697,8 GB |
| Descargas | 6.930 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, construido sobre una arquitectura etiquetada como qwen4_moe. Incorpora un modo de pensamiento hibrido (hybrid-thinking), soporte de multi-token prediction (MTP) y capacidad de vision, segun las etiquetas y la nota del repositorio sobre ficheros mmproj. El ajuste se realizo mediante LoRA sobre el modelo base, con tecnicas de abliteration que eliminan la alineacion de rechazo, dando lugar a un modelo uncensored.

Los datos de entrenamiento declarados incluyen cinco datasets: oyildirim/cyberstrike-sft-120k (120.000 muestras de SFT en ciberseguridad), Vyber07/cyber-security, pyromind/agentic-tool-call-dataset-12k (12.000 ejemplos de tool calling agentico), NousResearch/hermes-function-calling-v1 y cx-cmu/agent_trajectories (trayectorias de agentes). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La combinacion de datos de seguridad, tool calling y trayectorias agenticas explica el enfoque del modelo hacia tareas de pentesting y auditoria automatizada.

Las cuantizaciones i1 de mradermacher aplican un fichero imatrix para ponderar la cuantizacion, lo que mejora la calidad respecto a las cuantizaciones estaticas a igual tamano. El repositorio incluye un fichero imatrix de 0,5 GB para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto y razonamiento tecnico especializado en ciberseguridad (red-team, blue-team, pentesting, auditoria).
- Tool calling y function calling, con soporte para integracion en pipelines agenticos.
- Razonamiento agentico multi-paso, entrenado con trayectorias de agentes (cx-cmu/agent_trajectories).
- Modo de pensamiento hibrido (hybrid-thinking), con etiquetas think para razonamiento explicito.
- Capacidad de vision (modelo etiquetado como vision; ficheros mmproj en el repositorio estatico).
- Modelo uncensored/abliterated: sin rechazos de contenido, orientado a investigacion de seguridad.
- Soporte de multi-token prediction (MTP) para acelerar la decodificacion.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede analizar configuraciones, codigo y politicas de seguridad, generar informes de vulnerabilidades y proponer remediaciones, gracias a su entrenamiento en datasets de seguridad y su capacidad de razonamiento multi-paso.
- Pentesting asistido en laboratorio: con tool calling, puede orquestar herramientas de reconocimiento y explotacion en entornos controlados (CTF, labs), encadenando pasos de forma agentica.
- Analisis de trafico y logs de red: el modelo procesa grandes volumenes de texto tecnico y puede correlacionar eventos para detectar patrones de ataque, integrandose en pipelines de SIEM mediante function calling.
- Generacion de reglas de deteccion (blue-team): a partir de descripciones de amenazas, el modelo redacta reglas Sigma, YARA o Snort y las valida contra ejemplos, aprovechando su entrenamiento en defensa.
- Automatizacion de respuesta a incidentes: como agente, puede consultar APIs de ticketing, ejecutar playbooks y documentar acciones, con el modo de pensamiento hibrido para decisiones que requieren razonamiento explicito.
- Formacion y concienciacion en seguridad: genera escenarios de ataque simulados y explicaciones tecnicas detalladas sin restricciones de contenido, util para entrenar equipos en entornos aislados.
- Investigacion de malware: el modelo puede describir tecnicas de ofuscacion y comportamiento de muestras, apoyandose en su capacidad de vision para analizar capturas o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, en GB): IQ1_S 20,8; IQ2_M 25,0; IQ3_M 28,2; IQ4_XS 32,0; Q4_K_M 37,0; Q5_K_M 41,9; Q6_K 52,0. A estos valores hay que sumar el overhead de contexto y el fichero mmproj para vision.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una GPU de 48 GB (A6000, L40S, A100 80 GB) o dos GPU de 24 GB (RTX 4090) en configuracion multi-GPU. Para IQ2/IQ3, una unica RTX 4090 (24 GB) resulta insuficiente en la mayoria de los casos; se requiere al menos 32 GB (RTX 5090 si esta disponible) o CPU offloading.
- Cabe en GPU de consumo: parcialmente. Las cuantizaciones IQ1/IQ2 (20,8-25,0 GB) pueden caber en GPU de 24 GB con contexto reducido o con offloading parcial a RAM; las cuantizaciones Q4 en adelante requieren 32-48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; para el modelo base en safetensors, vLLM o TGI (verificar soporte de la arquitectura qwen4_moe).
- Latencia y throughput: no disponibles. Como referencia, un MoE con 3.000 millones de parametros activos ofrece throughput alto en comparacion con modelos densos de 35B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent (este) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Ciberseguridad, agentico, uncensored |
| Modelos densos de seguridad de 7-13B | 7-13B | variable | variable | Seguridad general, sin MoE |
| Modelos generalistas MoE de ~30B | ~30B totales / ~3B activos | variable | variable | Proposito general, con alineacion |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas concretas. La principal diferencia frente a modelos generalistas es su especializacion en seguridad y la ausencia de censura, a costa de un soporte multilingue limitado al ingles.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: no aplica filtros de seguridad, por lo que puede generar contenido peligroso o ilegal; su uso debe restringirse a entornos controlados y con supervision humana.
- Entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en detalles tecnicos (CVE, sintaxis de exploits, comandos), especialmente en cuantizaciones de baja precision (IQ1, IQ2).
- Las cuantizaciones por debajo de Q4 sufren perdida de calidad notable; la propia model card advierte que IQ1_S es "para desesperados" y Q2_K_S es "muy baja calidad".
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas de ciberseguridad; la responsabilidad recae en el usuario.
- Longitud de contexto no documentada; verificar antes de desplegar en tareas de contexto largo.
- El repositorio ocupa 697,8 GB; la descarga selectiva de una sola cuantizacion es imprescindible.
- No se han publicado benchmarks; el rendimiento real debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-i1-GGUF
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Flux-35B-A3B-CyberAgent-i1-GGUF
- Dataset cyberstrike-sft-120k: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset agentic-tool-call-dataset-12k: https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories

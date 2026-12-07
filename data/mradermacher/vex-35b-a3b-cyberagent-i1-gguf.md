# mradermacher/Vex-35B-A3B-CyberAgent-i1-GGUF

## Resumen

Vex-35B-A3B-CyberAgent es un modelo de lenguaje especializado en ciberseguridad, desarrollado por j4n4 y cuantizado en formato GGUF por mradermacher. Se construye sobre una arquitectura MoE (mezcla de expertos) del tipo qwen3_5_moe, con aproximadamente 34.660 millones de parámetros totales y 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). El modelo está afinado mediante LoRA sobre el modelo base, con un conjunto de datos centrado en seguridad ofensiva y defensiva, trayectorias de agentes y function calling.

La especialización principal es el dominio de ciberseguridad: red-team, blue-team, pentesting y auditoría de seguridad. Además, incorpora capacidades de tool calling y comportamiento agéntico, lo que lo hace adecuado para flujos multi-paso donde el modelo debe invocar herramientas externas. El modelo ha sido sometido a un proceso de "abliteration" y se distribuye como "uncensored", lo que implica la eliminación de mecanismos de rechazo en las respuestas.

Esta ficha cubre la versión cuantizada i1-GGUF publicada por mradermacher, que ofrece un amplio abanico de cuantizaciones (desde IQ1_S hasta Q6_K) con el objetivo de facilitar el despliegue en hardware de consumo. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parámetros totales | 34.660.610.688 (~34,66 B) |
| Parámetros activos | ~3 B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 34.660 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento computacional cercano a un modelo denso de 3 B pero con la capacidad representacional de un modelo mucho mayor. La arquitectura subyacente se identifica como qwen3_5_moe, lo que sugiere una variante de la familia Qwen con enrutamiento de expertos.

El entrenamiento parte del modelo j4n4/Vex-35B-A3B-CyberAgent, que a su vez se afina mediante LoRA (Low-Rank Adaptation) sobre una base Qwen. Los conjuntos de datos utilizados incluyen Vyber07/cyber-security (dominio de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (function calling). El modelo ha sido sometido a "abliteration", un proceso que elimina la dirección de rechazo en el espacio de activaciones, resultando en un modelo "uncensored". No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en ciberseguridad: análisis de vulnerabilidades, redacción de informes de pentesting, explicación de técnicas de ataque y defensa.
- Razonamiento técnico en dominios de seguridad: interpretación de trazas, logs y configuraciones.
- Tool calling / function calling: soporte para invocación de herramientas externas, entrenado con el dataset hermes-function-calling-v1.
- Comportamiento agéntico: capacidad de razonamiento multi-paso y ejecución de trayectorias de agente (dataset agent_trajectories).
- Red-team: generación de escenarios de ataque, payloads y estrategias de explotación (con las advertencias éticas y legales correspondientes).
- Blue-team: análisis defensivo, detección de indicadores de compromiso y recomendaciones de mitigación.
- Pentesting: asistencia en enumeración, explotación y post-explotación.
- Auditoría de seguridad: revisión de configuraciones y cumplimiento.
- Modo "uncensored": sin mecanismos de rechazo, lo que permite respuestas directas en contextos de seguridad ofensiva.
- Multilingüe: no disponible (declarado únicamente inglés).

## Casos de uso

- Auditoría de seguridad automatizada: el modelo puede analizar configuraciones de servidores, políticas de firewall y ficheros de infraestructura como código para identificar malas prácticas y desviaciones respecto a estándares, gracias a su especialización en security-auditing.
- Asistente de pentesting: durante una prueba de penetración autorizada, el modelo puede sugerir vectores de ataque, comandos de enumeración y técnicas de escalada de privilegios, actuando como copiloto del auditor.
- Análisis de tráfico y logs: interpretación de trazas de red, logs de aplicación y alertas SIEM para generar resúmenes y hipótesis de incidente, aprovechando su entrenamiento en ciberseguridad.
- Generación de informes de red-team: redacción estructurada de hallazgos, vectores explotados, impacto y recomendaciones de remediación a partir de notas de una prueba de intrusión.
- Agente autónomo de reconocimiento: integrado en un pipeline agéntico, el modelo puede orquestar herramientas (nmap, nuclei, etc.) mediante tool calling y razonar sobre los resultados en varios pasos.
- Formación y concienciación: generación de escenarios de phishing simulados y materiales de formación en seguridad, con la ventaja de un modelo sin restricciones de contenido para cubrir casos realistas.
- Análisis de malware (estático): descripción y clasificación de muestras a partir de características extraídas, ayudando a analistas junior a priorizar el triaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - i1-IQ1_S: ~7,6 GB
  - i1-IQ2_M: ~11,8 GB
  - i1-IQ3_M: ~15,5 GB
  - i1-Q4_K_M: ~21,3 GB (recomendada por el autor como equilibrio velocidad/calidad)
  - i1-Q5_K_M: ~24,8 GB
  - i1-Q6_K: ~28,6 GB
- GPU recomendadas: al ser un MoE con ~3 B activos, el modelo es sorprendentemente ligero en cómputo; una RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4_K_M y Q5_K_S con comodidad. Para Q6_K se recomienda una RTX 3090/4090 de 24 GB o superior, o bien A100/H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 12-24 GB según cuantización (RTX 3060 12 GB para IQ2/IQ3, RTX 4070 Ti/4080/4090 para Q4-Q6).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI (siempre que soporten la arquitectura qwen3_5_moe).
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Especialización |
|---|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent (este) | ~34,7 B | ~3 B | no disponible | Apache 2.0 | Ciberseguridad, agentes, tool calling |
| Qwen3-30B-A3B | ~30 B | ~3 B | 32 K (típico en la familia) | Apache 2.0 | Propósito general |
| Mixtral 8x7B | ~46,7 B | ~12,9 B | 32 K | Apache 2.0 | Propósito general |
| WhiteRabbitNeo / modelos de seguridad | variable | denso | variable | variable | Ciberseguridad |

La comparativa con modelos de seguridad especializados es limitada porque muchos no publican parámetros activos ni contexto de forma consistente. La ventaja principal de este modelo frente a alternativas densas de seguridad es su eficiencia computacional (solo ~3 B activos) manteniendo una huella de parámetros totales elevada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica rechazos de seguridad, lo que puede generar contenido peligroso si se usa de forma irresponsable. Requiere supervisión humana y uso ético y legal (pruebas de penetración autorizadas).
- Riesgo elevado de alucinación en dominios técnicos: como todo LLM, puede inventar CVEs, comandos o referencias; verificar siempre contra fuentes primarias.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible: no se puede confirmar la ventana máxima soportada, lo que limita la planificación de casos con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el uso ofensivo puede infringir legislación local (por ejemplo, en España, el Código Penal y la LOPDGDD); la responsabilidad recae en el usuario.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; el autor recomienda Q4_K_M o superior para producción.
- No se han publicado benchmarks: no hay evidencia cuantitativa de rendimiento frente a modelos comparables.
- El repositorio ocupa 371 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Vex-35B-A3B-CyberAgent-i1-GGUF
- Modelo base: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Vex-35B-A3B-CyberAgent-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Vex-35B-A3B-CyberAgent-i1-GGUF
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

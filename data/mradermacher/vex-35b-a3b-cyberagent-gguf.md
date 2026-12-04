# mradermacher/Vex-35B-A3B-CyberAgent-GGUF

## Resumen

Vex-35B-A3B-CyberAgent es un modelo de lenguaje especializado en ciberseguridad, distribuido en formato GGUF por mradermacher a partir del modelo original j4n4/Vex-35B-A3B-CyberAgent. Se trata de un ajuste fino (fine-tuning) mediante LoRA sobre una arquitectura Qwen3.5 MoE (mezcla de expertos), con aproximadamente 34.660 millones de parametros totales y alrededor de 3.000 millones de parametros activos por token, orientado a tareas de red-team, blue-team, pentesting y auditoria de seguridad.

El modelo ha sido entrenado con datasets especificos del dominio (Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1) e incorpora capacidades de tool calling y comportamiento agentico. Ademas, las etiquetas indican que ha sido "abliterated" (es decir, se ha eliminado el mecanismo de rechazo), lo que lo convierte en un modelo sin censura (uncensored), un aspecto relevante tanto para su utilidad en seguridad ofensiva como para los riesgos asociados.

Esta publicacion concreta de mradermacher ofrece cuantizaciones estaticas en formato GGUF (desde Q2_K hasta Q8_0, ademas de IQ4_XS y los ficheros mmproj para el componente multimodal), lo que facilita su despliegue en llama.cpp, Ollama y otras herramientas compatibles con GGUF. La licencia es Apache 2.0 y el modelo esta pensado principalmente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia qwen3_5_moe |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | ~3 B (indicado por el sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repo i1 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamano del repo | 238,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de transformer con mezcla de expertos (MoE) de la familia qwen3_5_moe, con unos 34,7 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. El ajuste se realizo mediante LoRA sobre el modelo base j4n4/Vex-35B-A3B-CyberAgent, empleando la infraestructura de Unsloth (segun las etiquetas). Los datasets de entrenamiento incluyen Vyber07/cyber-security (dominio de ciberseguridad), cx-cmu/agent_trajectories (trayectorias agenticas) y NousResearch/hermes-function-calling-v1 (tool calling).

El modelo ha sido sometido a un proceso de "abliteration", que elimina el mecanismo de rechazo del modelo base, dando lugar a una variante sin censura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La publicacion de mradermacher incluye ficheros mmproj (Q8_0 y f16), lo que sugiere la presencia de un componente multimodal en el modelo base, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de texto en ingles con especializacion en ciberseguridad (red-team, blue-team, pentesting, auditoria de seguridad).
- Tool calling / function calling, entrenado explicitamente con el dataset de Hermes.
- Comportamiento agentico y razonamiento multi-paso (entrenado con trayectorias de agentes).
- Capacidades multimodales (se distribuyen ficheros mmproj para el componente de vision/proyeccion).
- Modo sin censura (abliterated): no aplica rechazos por defecto ante peticiones sensibles.
- Soporte de conversacion multi-turno (etiqueta conversational).
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede analizar configuraciones, codigo y politicas para identificar vulnerabilidades, aprovechando su entrenamiento especifico en security-auditing y su capacidad de tool calling para consultar escaneres.
- Red-team asistido: generacion de hipotesis de ataque, tecnicas de evasion y planes de prueba de penetracion en entornos controlados, gracias a su entrenamiento en red-team y su ausencia de rechazos.
- Analisis de trayectorias de agentes: al haberse entrenado con cx-cmu/agent_trajectories, puede razonar sobre secuencias de acciones y planificar pasos multi-etapa en pipelines de respuesta a incidentes.
- Automatizacion de triaje SOC: clasificacion y enriquecimiento de alertas con llamadas a herramientas (APIs de threat intelligence, SIEM) mediante function calling.
- Asistente de pentesting interactivo: conversaciones multi-turno para guiar pruebas, interpretar resultados de herramientas y proponer siguientes pasos, desplegable en local con llama.cpp u Ollama.
- Generacion de reglas y firmas de deteccion: redaccion de reglas YARA, Sigma o Snort a partir de descripciones de comportamiento malicioso.
- Formacion y simulacros: escenarios de concienciacion y ejercicios de mesa con un modelo que no rechaza contenido sensible dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q2_K ~13 GB, Q3_K_M ~17 GB, IQ4_XS ~19 GB, Q4_K_M ~21 GB, Q5_K_M ~25 GB, Q6_K ~29 GB, Q8_0 ~37 GB. Anadir overhead de contexto KV cache.
- Al ser un MoE con ~3 B parametros activos, el throughput por token es comparativamente alto frente a un denso de 35 B, aunque el modelo completo debe residir en memoria.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas con contexto largo; RTX 4090 (24 GB) permite Q4_K_M o IQ4_XS con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4 o inferiores; en 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent (este) | ~34,7 B totales / ~3 B activos | no disponible | Apache 2.0 | Especializado en ciberseguridad, abliterated, GGUF |
| Qwen3 MoE (base de la familia) | variable | no disponible | Apache 2.0 | Modelo generalista subyacente; sin especializacion ni abliteration |
| Modelos de seguridad genericos | no disponible | no disponible | variable | No se dispone de comparativas publicadas en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: puede generar contenido ofensivo, instrucciones de ataque o material sensible sin rechazo; requiere controles de uso y supervision humana.
- Entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en detalles tecnicos (versiones, CVEs, comandos) inherente a los modelos de lenguaje; verificar siempre en fuentes primarias.
- Longitud de contexto no documentada en la informacion disponible.
- Uso dual: las capacidades de red-team pueden emplearse de forma maliciosa; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, por lo que la responsabilidad legal recae en el desplegador.
- El modelo es una cuantizacion GGUF de un fine-tuning comunitario (j4n4), no un modelo oficial; la calidad depende del modelo base y del proceso de cuantizacion.
- No se han publicado evaluaciones de sesgo ni de robustez.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/Vex-35B-A3B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Vex-35B-A3B-CyberAgent-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Vex-35B-A3B-CyberAgent-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1

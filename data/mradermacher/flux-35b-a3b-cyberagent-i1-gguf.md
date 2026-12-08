# mradermacher/Flux-35B-A3B-CyberAgent-i1-GGUF

## Resumen

Flux-35B-A3B-CyberAgent-i1-GGUF es una cuantizacion en formato GGUF del modelo Flux-35B-A3B-CyberAgent, publicada por mradermacher. El modelo original, desarrollado por el usuario j4n4, es un ajuste fino (fine-tuning) orientado a ciberseguridad, red team, blue team, pentesting y auditoria de seguridad, construido sobre una arquitectura MoE de la familia Qwen4 (etiquetada como qwen4_moe en la model card). El nombre indica 35B de parametros totales con 3B activos por token, aunque el dato de parametros reales en safetensors del repositorio de cuantizacion es de 97.310.637, lo que sugiere que el campo de parametros del repo GGUF no refleja el modelo completo.

El modelo incorpora capacidades de razonamiento hibrido (hybrid-thinking), tool calling, comportamiento agentico y soporte multimodal (la model card lo describe como vision model, con archivos mmproj en el repositorio estatico). Ademas, esta marcado como abliterated y uncensored, es decir, con las capas de rechazo eliminadas, lo que tiene implicaciones importantes para su uso en produccion.

Esta publicacion concreta es una coleccion de cuantizaciones con imatrix (weighted/imatrix quants) generadas por mradermacher, que permiten ejecutar el modelo en hardware mas modesto mediante llama.cpp y formatos GGUF. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4 (qwen4_moe), transformer con capacidades de vision |
| Parametros totales | 35B (segun denominacion); 97.310.637 en safetensors del repo GGUF (dato no representativo del total) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino LoRA (la model card incluye la etiqueta lora) sobre una arquitectura MoE de la familia Qwen4, con 35B de parametros totales y 3B activos por token. Incorpora soporte multimodal (vision) y un modo de razonamiento hibrido (hybrid-thinking), ademas de MTP (multi-token prediction, segun la etiqueta mtp). El modelo ha sido sometido a un proceso de abliteration, eliminando los mecanismos de rechazo, y se distribuye como uncensored.

Los datos de entrenamiento declarados incluyen varios datasets de ciberseguridad y de tool calling: oyildirim/cyberstrike-sft-120k, Vyber07/cyber-security, pyromind/agentic-tool-call-dataset-12k, NousResearch/hermes-function-calling-v1 y cx-cmu/agent_trajectories. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. Esta publicacion concreta no entrena el modelo, sino que genera cuantizaciones GGUF con imatrix (weighted/imatrix quants) a partir del modelo original.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad (red team, blue team, pentesting, auditoria de seguridad).
- Tool calling y function calling, con datasets especificos de llamadas a herramientas en el entrenamiento.
- Comportamiento agentico y razonamiento multi-paso (agent, agentic, agent_trajectories).
- Modo de razonamiento hibrido (hybrid-thinking) con etiquetas think.
- Capacidades de vision (modelo multimodal; archivos mmproj en el repositorio estatico).
- Multitoken prediction (MTP).
- Modelo abliterated y uncensored: no aplica rechazos de seguridad predefinidos.
- Soporte unicamente en ingles.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede analizar configuraciones, codigo y politicas para detectar vulnerabilidades, aprovechando su entrenamiento especifico en security-auditing y su capacidad de razonamiento multi-paso.
- Asistente de pentesting: puede generar y razonar sobre comandos, payloads y flujos de explotacion en entornos controlados, gracias a su entrenamiento en red-team y tool calling.
- Analisis de alertas en blue team: con contexto largo (no confirmado) y capacidad agentica, puede correlacionar eventos y proponer respuestas ante incidentes.
- Automatizacion de tareas de seguridad con agentes: su soporte de function calling y trayectorias agenticas permite integrarlo en pipelines que invocan herramientas externas (escaneo, consulta de logs, enriquecimiento de IOCs).
- Analisis de capturas de pantalla o interfaces en tareas de seguridad: la capacidad de vision permite revisar paneles, dashboards o configuraciones visuales.
- Generacion de informes tecnicos de seguridad: redaccion de hallazgos, resumenes de vulnerabilidades y recomendaciones en ingles.
- Investigacion en seguridad ofensiva y formacion: al ser uncensored, sirve para estudiar tecnicas de ataque en laboratorios y entornos de formacion controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un MoE de 35B totales y 3B activos, las cuantizaciones Q4_K_M rondarian los 20-22 GB y las Q2_K los 12-14 GB, aunque estos valores son estimaciones y no datos confirmados por el autor.
- GPU recomendadas: no disponible. Para cuantizaciones altas (Q5/Q6) se requeriria una GPU de 24 GB o superior (RTX 3090/4090, A100, H100); las cuantizaciones bajas (IQ2/IQ3) podrian caber en GPUs de 12-16 GB.
- Cabe en consumer GPU: previsiblemente si, en cuantizaciones bajas y medias, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) por el formato GGUF; el modelo base en safetensors seria compatible con transformers, vLLM y TGI (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ciberseguridad, MoE 35B-A3B) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica rechazos de seguridad, lo que supone un riesgo elevado de generar contenido danino si se usa sin supervision.
- Orientado a ciberseguridad ofensiva: su uso para pentesting debe limitarse a entornos autorizados; el uso malicioso puede tener implicaciones legales.
- Solo soporta ingles; no hay soporte declarado de castellano ni otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios tecnicos donde los detalles importan.
- La longitud de contexto no esta disponible, lo que impide garantizar conversaciones multi-turno largas.
- El dato de parametros en safetensors del repo GGUF (97.310.637) no coincide con la denominacion 35B; conviene verificar el modelo base antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay benchmarks publicados que permitan validar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Pagina de resumen del modelo de mradermacher: https://hf.tst.eu/model#Flux-35B-A3B-CyberAgent-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset cyberstrike-sft-120k: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset agentic-tool-call-dataset-12k: https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories

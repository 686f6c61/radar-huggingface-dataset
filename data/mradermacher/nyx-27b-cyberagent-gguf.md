# mradermacher/Nyx-27B-CyberAgent-GGUF

## Resumen

Nyx-27B-CyberAgent es un modelo de lenguaje de 27.320 millones de parámetros especializado en ciberseguridad, desarrollado originalmente por el usuario j4n4 y publicado en formato GGUF por mradermacher. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen 3.5/3.8 (según las etiquetas de la model card), orientado a tareas de red team, blue team, pentesting y auditoría de seguridad, con capacidades de tool calling y comportamiento agéntico. El modelo ha sido "abliterated" (eliminación de mecanismos de rechazo) y se distribuye como "uncensored", lo que implica que no aplica filtros de contenido en sus respuestas.

El modelo se ha entrenado mediante QLoRA sobre el modelo base, utilizando tres conjuntos de datos: Vyber07/cyber-security (dominio específico de seguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (function calling). Esta combinación sugiere un enfoque híbrido entre conocimiento de dominio y capacidades de agente autónomo.

La versión aquí descrita es la cuantización GGUF realizada por mradermacher, que ofrece un abanico de cuantizaciones desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB), además de un módulo multimodal (mmproj) que sugiere capacidades de visión. La licencia es Apache 2.0 y el modelo está pensado para uso en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen 3.5/3.8, según etiquetas) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de la familia Qwen 3.5/3.8, según las etiquetas de la model card. El ajuste fino se realizó mediante QLoRA (quantized low-rank adaptation) sobre el modelo base j4n4/Nyx-27B-CyberAgent, que a su vez deriva de un modelo Qwen. La model card menciona las herramientas unsloth y qlora en las etiquetas, lo que confirma el uso de QLoRA para el entrenamiento eficiente en memoria.

Los datos de entrenamiento provienen de tres fuentes: Vyber07/cyber-security (dataset de dominio específico de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes para razonamiento multi-paso y uso de herramientas) y NousResearch/hermes-function-calling-v1 (ejemplos de function calling). No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La designación "abliterated" indica que se ha aplicado una técnica de eliminación de la dirección de rechazo en el espacio de activaciones, lo que resulta en un modelo que no se niega a responder a peticiones que otros modelos rechazarían. El módulo mmproj incluido en el repositorio sugiere que el modelo base incorpora un proyector multimodal para visión, aunque no se detalla en la model card.

## Capacidades

- Generación de texto en inglés con conocimiento especializado en ciberseguridad (red team, blue team, pentesting, auditoría de seguridad).
- Tool calling / function calling, gracias al entrenamiento con el dataset hermes-function-calling-v1.
- Comportamiento agéntico y razonamiento multi-paso, derivado del dataset cx-cmu/agent_trajectories.
- Capacidades multimodales (visión) inferidas por la presencia de los archivos mmproj Q8_0 y f16 en el repositorio, aunque no se detallan en la model card.
- Modo "uncensored" / abliterated: no aplica rechazos de contenido, lo que permite respuestas sin filtros en contextos de seguridad ofensiva.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Auditoría de seguridad automatizada: el modelo puede analizar configuraciones, políticas y código en busca de vulnerabilidades, aprovechando su entrenamiento específico en security-auditing y su capacidad de tool calling para consultar bases de datos de CVE o ejecutar escáneres.
- Pentesting asistido: dado su carácter uncensored y su formación en red team, puede generar payloads de prueba, explicar técnicas de explotación y ayudar a redactar informes de penetración en entornos controlados y con autorización.
- Análisis de tráfico y logs de seguridad (blue team): el modelo puede interpretar logs, correlacionar eventos y proponer reglas de detección, integrándose en pipelines de SIEM mediante function calling.
- Agente autónomo de respuesta a incidentes: gracias a su entrenamiento con trayectorias de agentes, puede orquestar pasos multi-paso (identificar, contener, erradicar, recuperar) invocando herramientas externas.
- Generación de scripts de automatización de seguridad: puede producir scripts en Python/Bash para tareas de reconocimiento, escaneo o hardening, con la ventaja de su conocimiento de dominio.
- Formación y concienciación: puede generar escenarios de simulación de phishing o ejercicios de mesa para equipos de seguridad, sin las restricciones de contenido de modelos alineados.
- Asistente de investigación en vulnerabilidades: puede ayudar a redactar PoCs y análisis técnicos de CVEs, con la cautela de que requiere verificación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,3 GB (cabe en GPU de 12 GB, con margen ajustado).
  - Q3_K_S / Q3_K_M / Q3_K_L: ~12,4–15,0 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: ~15,8–17,1 GB (recomendado Q4_K_M para calidad/velocidad).
  - Q5_K_S / Q5_K_M: ~19,1–19,7 GB.
  - Q6_K: ~22,5 GB.
  - Q8_0: ~29,1 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB). Para Q2_K–Q3_K, una RTX 4070 Ti Super (16 GB) o RTX 4080 (16 GB) puede funcionar.
- ¿Cabe en consumer GPU? Sí: las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 12–24 GB; Q5 y Q6 requieren 24 GB; Q8_0 requiere GPU profesional o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), TGI (si se convierte a safetensors). El módulo mmproj permite despliegue multimodal en llama.cpp.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Formato |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent (este) | 27,3 B | no disponible | Apache 2.0 | Ciberseguridad, uncensored, agéntico | GGUF |
| Qwen 3.5/3.8 base (referencia) | ~27 B (según etiqueta) | no disponible | Apache 2.0 (habitual en Qwen) | Generalista | safetensors, GGUF |
| Modelos de seguridad genéricos (p. ej. WhiteRabbitNeo) | variable | variable | variable | Ciberseguridad ofensiva/defensiva | GGUF, safetensors |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: no aplica filtros de contenido, lo que supone un riesgo elevado de generar contenido dañino, ilegal o éticamente cuestionable. No debe desplegarse en entornos sin supervisión humana ni en aplicaciones de cara al público.
- Riesgo de alucinación: como todo LLM, puede inventar CVEs, técnicas o comandos incorrectos; en ciberseguridad esto puede tener consecuencias graves (p. ej. comandos destructivos).
- Idiomas: solo inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que dificulta planificar su uso en análisis de documentos largos o logs extensos.
- Licencia Apache 2.0: permite uso comercial, pero el carácter uncensored traslada al desplegador toda la responsabilidad legal y ética sobre el uso.
- El modelo base es un fine-tuning de Qwen 3.5/3.8; las limitaciones del modelo original (sesgos, conocimiento desactualizado) persisten.
- No se documentan sesgos específicos ni evaluaciones de seguridad del propio modelo.
- La cuantización Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- El uso en ciberseguridad ofensiva debe realizarse exclusivamente en entornos autorizados y con fines legítimos (pentesting contratado, investigación, formación).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nyx-27B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Nyx-27B-CyberAgent-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Nyx-27B-CyberAgent-GGUF
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

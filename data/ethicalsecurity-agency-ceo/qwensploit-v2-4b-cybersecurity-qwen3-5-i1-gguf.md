# EthicalSecurity-Agency-ceo/Qwensploit-V2-4B-CyberSecurity-Qwen3.5-i1-GGUF

## Resumen

Qwensploit-V2-4B-CyberSecurity-Qwen3.5-i1-GGUF es una compilación de cuantizaciones GGUF (formato i1, generadas con imatrix ponderada) del modelo Qwensploit-V2-4B-CyberSecurity-Qwen3.5, un ajuste fino de Qwen3.5 de 4.000 millones de parámetros especializado en ciberseguridad ofensiva y defensiva. El ajuste original lo publica xtools-at y esta compilación la distribuye el usuario EthicalSecurity-Agency-ceo, con el trabajo de cuantización atribuido a mradermacher según la model card.

El modelo está orientado a tareas de red team, pentesting, investigación de vulnerabilidades, análisis de seguridad y retos CTF, e incluye capacidades de razonamiento e instruction tuning. La model card indica además que el modelo base es multimodal (visión), con ficheros mmproj disponibles en el repositorio estático del cuantizador. El repositorio ocupa 39,2 GB y ofrece 15 cuantizaciones GGUF distintas, desde i1-Q2_K (2,1 GB) hasta i1-Q6_K (3,7 GB), lo que permite desplegarlo en hardware muy variado.

La relevancia de esta ficha radica en que, pese a estar etiquetado como modelo de 4B, el recuento de parámetros no está verificado en el repositorio, la licencia es "other" sin detalle público y no se han publicado benchmarks: cualquier uso en producción exige validación propia y revisión legal de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4B según el nombre del modelo; recuento no verificado en el repositorio |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1: Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5 de 4B de parámetros, entrenado con instruction tuning y técnicas de razonamiento. La model card cita el uso de LoRA y PEFT, así como el tag "mtp" (multi-token prediction), y menciona que el ajuste se realizó con Unsloth. No se detallan la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

Los datasets citados en la model card son PentesterFlow/OffsecCyber, ChaoticNeutrals/Cybersecurity-ShareGPT, Voidreaper2026/cybersec-master-dataset, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, saidutta69/CyberSec-Reasoning-Premium, saidutta69/qwen3.8-max-distillation-50k-clean y xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x. Esta combinación sugiere una mezcla de instrucciones de seguridad ofensiva, trazas de razonamiento y datos de destilación, aunque no se publica la proporción ni el volumen total. La model card indica que el modelo base es multimodal (visión), con ficheros mmproj en el repositorio estático del cuantizador.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ciberseguridad (análisis de vulnerabilidades, red team, pentesting).
- Soporte de instruction tuning para seguir instrucciones complejas de análisis de seguridad.
- Capacidades de razonamiento multi-paso, según los tags "reasoning" y "instruction-tuning".
- Capacidad multimodal (visión) declarada en la model card del cuantizador, con ficheros mmproj en el repositorio estático.
- Soporte de conversación multi-turno (tag "conversational").
- Compatibilidad con text-generation-inference y endpoints (tags "text-generation-inference" y "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo de idiomas.

## Casos de uso

- Análisis de vulnerabilidades en entornos controlados: el modelo puede recibir descripciones de CVE, fragmentos de código o configuraciones y generar hipótesis de explotación y mitigación, aprovechando su ajuste específico en seguridad ofensiva.
- Soporte a equipos de red team en laboratorios: generación de payloads de prueba, ideas de enumeración y guiones de ataque en entornos autorizados, con la ventaja de que el modelo cabe en GPU de consumo gracias a sus cuantizaciones de 2-3 GB.
- Resolución de retos CTF: el ajuste sobre datasets de CTF y razonamiento permite asistir en la resolución de desafíos de reversing, criptografía o web, con modo de razonamiento paso a paso.
- Triaje de alertas de seguridad: integrado en pipelines SOC, el modelo puede resumir y clasificar alertas y proponer pasos de investigación, siempre con validación humana.
- Generación de documentación de seguridad: redacción de informes de pentesting, descripciones de hallazgos y recomendaciones de remediación a partir de notas estructuradas.
- Análisis de código en busca de patrones inseguros: revisión de fragmentos de código y configuraciones para detectar malas prácticas, con la ventaja de un despliegue local sin dependencia de la nube.
- Formación y concienciación: generación de escenarios de phishing simulado y ejercicios de seguridad para entrenamiento interno, en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): aproximadamente 2,5-3 GB para i1-Q2_K, 3-3,5 GB para i1-Q4_K_M y 4-4,5 GB para i1-Q6_K, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque las GPU de datacenter están sobredimensionadas para un modelo de 4B.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650 4 GB, RTX 3050, RTX 4060). Las cuantizaciones Q2 y Q3 pueden ejecutarse incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwensploit-V2-4B-CyberSecurity-Qwen3.5-i1-GGUF | 4B (no verificado) | no disponible | Ciberseguridad, red team, CTF | other | GGUF en HF |
| Qwen3.5-4B (base) | 4B | no disponible | Generalista | según Qwen | safetensors y GGUF |
| Modelos de seguridad de 7B-8B (por ejemplo, ajustes sobre Llama o Mistral) | 7-8B | variable | Ciberseguridad | variable | GGUF en HF |

La comparativa se limita a la familia Qwen3.5 y a ajustes de seguridad de tamaño similar; no se dispone de datos de rendimiento comparativos en la información proporcionada. La ventaja principal de esta compilación es el tamaño reducido (2-3 GB en cuantizaciones bajas), que permite ejecución local en hardware modesto.

## Limitaciones y advertencias

- Licencia "other" sin términos públicos: es imprescindible revisar la licencia del modelo base (Qwen3.5) y del ajuste antes de cualquier uso comercial.
- Riesgo de alucinación: como todo modelo de 4B, puede generar comandos, exploits o referencias a CVE inexistentes; toda salida debe validarse en entornos aislados.
- Sesgos conocidos: no disponibles en la información proporcionada; los datasets de ciberseguridad pueden sobrerrepresentar técnicas ofensivas.
- Limitaciones de idioma: solo inglés; el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: no se especifica la longitud de contexto; el ajuste puede degradar el rendimiento en conversaciones muy largas.
- Uso dual: el modelo está orientado a seguridad ofensiva; su uso debe restringirse a entornos autorizados y con supervisión.
- El recuento de parámetros no está verificado en el repositorio; el tamaño real de los pesos debe comprobarse antes de planificar el despliegue.
- No hay benchmarks publicados, por lo que el rendimiento real frente a modelos generalistas de 4B es desconocido.
- La model card del cuantizador advierte de que el modelo base es multimodal; los ficheros mmproj están en el repositorio estático y deben descargarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwensploit-V2-4B-CyberSecurity-Qwen3.5-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwensploit-V2-4B-CyberSecurity-Qwen3.5
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwensploit-V2-4B-CyberSecurity-Qwen3.5-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Qwensploit-V2-4B-CyberSecurity-Qwen3.5-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

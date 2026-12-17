# mradermacher/Cyber-Frost-35B-RR-i1-GGUF

## Resumen

Cyber-Frost-35B-RR-i1-GGUF es la coleccion de cuantizaciones GGUF con imatrix del modelo Cyber-Frost-35B-RR, publicada por el usuario mradermacher. El modelo original, desarrollado por firelzrd, es un modelo de tipo MoE (mixture of experts) orientado a ciberseguridad, sin censura ("uncensored") y con etiquetas que indican problemas conocidos de repeticion y bucles de razonamiento ("thinking-loops"). El paquete incluye mas de veinte variantes de cuantizacion, desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB), generadas con el metodo imatrix de llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano (56.376.690.560 parametros totales segun los metadatos del Hub) en hardware de consumo mediante cuantizacion agresiva, algo especialmente util para investigadores que necesitan evaluar modelos especializados en seguridad sin acceso a infraestructura de datacenter. La licencia Apache 2.0 facilita su uso comercial.

El modelo base esta etiquetado como "qwen4", lo que sugiere que deriva de la familia Qwen, y la model card indica que se trata de un modelo con capacidad de vision (los ficheros mmproj se encuentran en el repositorio estatico). El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), etiquetada como "qwen4" |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un MoE (mixture of experts) con 56.376.690.560 parametros totales, etiquetado como "qwen4", lo que apunta a una arquitectura derivada de la familia Qwen. No se dispone de datos sobre el numero de parametros activos por token, el numero de expertos, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

La model card no documenta el proceso de entrenamiento (numero de tokens, datos utilizados, si hubo RLHF, DPO o fine-tuning supervisado). Las etiquetas del repositorio indican que el modelo ha sido modificado para eliminar censura ("uncensored") y que presenta comportamiento de repeticion y bucles de razonamiento ("repetition", "thinking-loops"), lo que sugiere que el ajuste realizado sobre el modelo base introduce artefactos de generacion. El autor de las cuantizaciones, mradermacher, aplica cuantizacion con imatrix (metodo i1) sobre el modelo original de firelzrd, generando variantes de 20,1 GB a 51,8 GB.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento especializado en ciberseguridad (etiqueta "cybersecurity").
- Capacidad de vision: la model card indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico.
- Modo sin censura ("uncensored"): responde sin filtros de contenido, lo que facilita tareas de analisis de seguridad ofensiva y defensiva.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explicito ni capacidades de audio.
- Multilingue: solo ingles declarado.

## Casos de uso

- Analisis de vulnerabilidades y redaccion de informes de seguridad: el modelo puede generar descripciones tecnicas de fallos, vectores de ataque y mitigaciones sin las restricciones habituales de modelos censurados, util en entornos de pentesting autorizado.
- Investigacion en seguridad ofensiva: evaluacion de tecnicas de explotacion en laboratorios controlados, donde la ausencia de filtros permite obtener respuestas tecnicas detalladas.
- Generacion de reglas y firmas de deteccion: redaccion de reglas YARA, Sigma o Snort a partir de descripciones de comportamiento malicioso.
- Analisis de trafico y logs: interpretacion de eventos de red y registros de sistema para identificar indicadores de compromiso, aprovechando la ventana de contexto (no documentada) para procesar lotes de eventos.
- Formacion y concienciacion: generacion de escenarios de phishing y ejercicios de simulacion para equipos de seguridad, con la advertencia de que el modelo no tiene filtros.
- Evaluacion de modelos en hardware de consumo: las cuantizaciones IQ4_XS (31,6 GB) o Q4_K_M (36,7 GB) permiten ejecutar el modelo en GPU de 48 GB o en configuraciones multi-GPU, facilitando la comparacion con otros modelos de seguridad.
- Asistencia en revision de codigo con foco en seguridad: identificacion de patrones inseguros en codigo fuente, aunque sin garantia de soporte de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. IQ1_S requiere aproximadamente 20,1 GB; IQ4_XS, 31,6 GB; Q4_K_M, 36,7 GB; Q6_K, 51,8 GB. Hay que anadir el overhead de contexto y el fichero mmproj si se usa vision.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB para las cuantizaciones mayores con contexto largo; RTX 4090 (24 GB) solo admite las cuantizaciones mas agresivas (IQ1_S a IQ2_M, 20,1-24,4 GB) con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con cuantizaciones IQ1/IQ2, a costa de calidad; en GPUs de 48 GB (RTX A6000, L40S) con IQ4_XS o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros son compatibles con endpoints (tag "endpoints_compatible").
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-RR-i1-GGUF | 56,4 B totales (MoE) | no disponible | Apache 2.0 | GGUF cuantizado | Especializado en ciberseguridad, sin censura |
| Cyber-Frost-35B-RR (original) | 56,4 B totales (MoE) | no disponible | Apache 2.0 | Pesos completos en HF | Modelo base sin cuantizar |
| Cyber-Frost-35B-RR-GGUF (estatico) | 56,4 B totales (MoE) | no disponible | Apache 2.0 | GGUF estatico | Incluye ficheros mmproj para vision |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored": no aplica filtros de contenido, lo que implica riesgo de generar contenido danino o ilegal si se usa sin supervision.
- Etiquetas explicitas de "repetition" y "thinking-loops": el modelo puede entrar en bucles de generacion repetitiva, especialmente en modo de razonamiento, lo que degrada la calidad en produccion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto, lo que impide planificar tareas de contexto largo con garantias.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida (la propia model card las describe como "for the desperate" o "mostly desperate"); no son aptas para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede heredar restricciones de la familia Qwen no documentadas en esta ficha.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- El repositorio ocupa 687,6 GB por incluir todas las variantes; la descarga selectiva es imprescindible.
- La fecha de creacion (2026-12-14) y el reducido numero de likes (1) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyber-Frost-35B-RR-i1-GGUF
- Modelo base: https://huggingface.co/firelzrd/Cyber-Frost-35B-RR
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Cyber-Frost-35B-RR-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Cyber-Frost-35B-RR-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

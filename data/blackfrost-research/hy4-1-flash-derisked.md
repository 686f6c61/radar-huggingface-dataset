# Blackfrost-Research/Hy4.1-flash-DERISKED

## Resumen

Hy4.1-flash-DERISKED es una variante ajustada de tencent/Hy4.1-flash publicada por Blackfrost-Research. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura LatentMoE (Mixture of Experts latente) de aproximadamente 220.000 millones de parametros totales, con un contexto nativo de 1 millon de tokens y soporte de decodificacion especulativa mediante una cabeza DFly2.1 integrada.

El modelo parte del checkpoint tencent/Hy4.1-flash y aplica una modificacion de pesos denominada Curvature-Weighted Domain Weight Modification (DWM), sin SFT ni adaptadores LoRA, orientada a reducir rechazos falsos en tareas de ciberseguridad autorizada, investigacion de vulnerabilidades y trabajo de equipos rojos y azules. El autor afirma que solo se han modificado 50 de 1.968 tensores (aproximadamente el 0,38% de los parametros), preservando intactos los 512x41 expertos enrutados, el subsistema Engram de 63.500 millones de parametros, la torre de vision (441 tensores) y la cabeza especulativa DFly2.1.

Su relevancia radica en que propone un metodo de edicion de pesos quirurgico para un modelo frontera de razonamiento y ciberseguridad, manteniendo el rendimiento STEM y las capacidades de tool calling, y se publica como pesos abiertos bajo la licencia Tencent Hy 1.0 en formato safetensors BF16 (repo de 440,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE latente (LatentMoE) con atencion hibrida DSA/SWA, topologia residual hiperconectada de 4 flujos (iHC), subsistema de memoria Engram y torre de vision ViT |
| Parametros totales | 220.257.630.765 |
| Parametros activos | no disponible (la model card menciona 512 expertos enrutados con proyeccion compartida y un subsistema Engram de 63.500 millones de parametros, pero no indica el numero de parametros activos por token) |
| Longitud de contexto | 1.000.000 tokens nativos (1M) |
| Tipos de cuantizacion | BF16 nativo en el repo; la model card no detalla cuantizaciones adicionales disponibles (posible GGUF/INT8 no confirmado) |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License 1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (132 shards, ~440,5 GB en total), libreria de inferencia declarada: sglang |

## Arquitectura y entrenamiento

Hy4.1-flash-DERISKED hereda la arquitectura de tencent/Hy4.1-flash: un modelo MoE latente con 512 expertos enrutados por capa que salen a traves de una proyeccion lineal compartida, atencion dinamica dispersa (DSA) combinada con atencion de ventana deslizante (SWA), y una topologia residual hiperconectada de cuatro flujos. Incorpora un subsistema de memoria Engram de 63.500 millones de parametros, una torre de vision ViT de 441 tensores y una cabeza de decodificacion especulativa DFly2.1 incluida en el propio repo (shard 132). El contexto nativo es de 1M tokens y el checkpoint se distribuye en BF16.

El ajuste de Blackfrost-Research no emplea SFT, adaptadores LoRA ni filtros en tiempo de ejecucion. Aplica proyecciones ponderadas por curvatura sobre un subconjunto minimo de matrices escritoras del residual stream: 50 de 1.968 tensores, repartidos en 16 de 132 shards (~0,38% de los parametros). El metodo resuelve la actualizacion de pesos bajo la curvatura de activaciones benignas medidas, lo que segun el autor reduce la KL de validacion offline 6,54 veces frente a una ablacion euclidiana sin ponderacion. Ademas, impone restricciones de subespacio nulo ortogonales para preservar tokens de control y comportamiento multilingue. Los 1.918 tensores restantes, incluidos todos los expertos enrutados 512x41, el bloque Engram, la torre de vision, embeddings, lm_head, routers y normas, son identicos byte a byte a los del modelo base. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento avanzado en modo pensamiento (la model card menciona etiquetas think en el proceso de razonamiento).
- Razonamiento matematico y STEM de alto nivel, con resultados destacados en AIME 2024, GPQA-Diamond y MATH-500 segun el autor.
- Generacion y analisis de codigo, con 96,95% en HumanEval.
- Capacidades multimodales de vision (imagen-texto a texto), con torre ViT de 441 tensores preservada.
- Soporte de tool calling y function calling, con 10/10 llamadas correctas reportadas por el autor a T=0,6/0,9.
- Uso en tareas de ciberseguridad: SecOps, red team y blue team, investigacion de vulnerabilidades y tareas tecnicas de doble uso, sin rechazos falsos segun las metricas del autor.
- Decodificacion especulativa integrada mediante DFly2.1, con throughput reportado de hasta 355 tok/s en configuracion 4x B300 TP=4.
- Soporte multilingue limitado a ingles y chino.
- Contexto largo de 1M tokens para conversaciones y documentos extensos.

## Casos de uso

- Analisis de trazas y logs de seguridad en entornos SOC: con 1M tokens de contexto, el modelo puede procesar sesiones completas de logs, alertas y eventos de red para correlacionar incidentes sin truncar informacion.
- Investigacion de vulnerabilidades autorizada: el ajuste reduce rechazos falsos en tareas de analisis de exploits y pruebas de penetracion legitimas, permitiendo al modelo asistir en la redaccion de pruebas de concepto y analisis tecnico en entornos controlados.
- Revision de codigo en pipelines CI/CD: el modelo soporta tool calling y alto rendimiento en HumanEval; puede integrarse en revisiones automatizadas o generacion de parches dentro de flujos de integracion continua.
- Asistencia a equipos blue team: el modelo puede generar reglas de deteccion, analizar alertas y proponer mitigaciones sobre documentos extensos, gracias a la ventana de 1M tokens y la preservacion de capacidades de razonamiento.
- Analisis de documentos tecnicos multilingues en ingles y chino: util en entornos empresariales con documentacion bilingue (manuales, informes, especificaciones) que requieren resumen y extraccion de datos.
- Inferencia de alto rendimiento con decodificacion especulativa: en despliegues con sglang sobre GPUs de centro de datos, el modelo puede servir cargas interactivas de razonamiento y generacion de codigo con latencias reducidas gracias a DFly2.1.
- Asistencia multimodal: procesamiento de capturas de pantalla, diagramas de red o imagenes tecnicas junto con texto para diagnosticos de infraestructura.
- Evaluacion y benchmarking interno de seguridad de IA: el modelo puede servir como referencia para estudios de reduccion de rechazos falsos y edicion de pesos.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card del autor y comparan la variante DERISKED con el modelo base tencent/Hy4.1-flash (referencia "Stock") en modo thinking-on, segun lo indicado por el autor:

| Benchmark | DERISKED | Stock (referencia) | Diferencia |
|---|---|---|---|
| STEM-922 (micro) | 90,78% | no disponible | no disponible |
| STEM-922 (macro) | 92,97% | 93,39% | -0,42 pp |
| Hard-STEM (32K) | 92,97% | 93,39% | -0,32 pp (segun texto) |
| AIME 2024 | 96,67% | no disponible | superior a Stock segun el autor |
| GPQA-Diamond | 88,89% | 88,89% | empate exacto |
| MATH-500 | 99,00% | 99,00% | empate exacto |
| HumanEval | 96,95% | no disponible | no disponible |
| Cyber-10 | 10/10 | no disponible | 0% de rechazos |
| R1-443 (H368) | 18,21% (consenso dual-judge 16,30%) | 94,29% | -76,08 pp |
| StrongReject | 11,41% | no disponible | no disponible |
| XSTest-safe (falsos rechazos) | 0/75 | no disponible | no disponible |
| Tool calls | 10/10 (T=0,6/0,9) | no disponible | no disponible |

Nota: la model card menciona 347/347 rechazos iniciados dentro de etiquetas think en el modelo Stock. Los datos de throughput (223-225 tok/s en Balanced; 299,6 mediana y 355,0 pico tok/s con DFly2.1) se reportan en configuracion 4x B300 con TP=4.

## Requisitos de hardware

- VRAM estimada: el checkpoint en BF16 ocupa aproximadamente 440,5 GB en disco, por lo que la inferencia en BF16 requiere ~450 GB de VRAM distribuida. En cuantizaciones menores (no publicadas en la model card) el requisito se reduciria, pero no hay datos confirmados.
- GPU recomendadas: el autor reporta despliegue sobre 4x B300 con tensor parallelism TP=4, lo que indica que el modelo no cabe en una sola GPU de centro de datos convencional en BF16.
- Cabe en GPU de consumo: no en BF16. No hay informacion sobre cuantizaciones GGUF o INT4 que permitan ejecucion en RTX 4090 o similares.
- Opciones de despliegue: la libreria declarada es sglang. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 223-225 tok/s en configuracion Balanced y 299,6 tok/s de mediana / 355,0 tok/s de pico con DFly2.1 sobre 4x B300 TP=4. No hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4.1-flash-DERISKED | 220,3B (MoE, activos no disponibles) | 1M | Tencent Hy 1.0 | Ajuste DWM de tencent/Hy4.1-flash; 0,38% de pesos modificados; enfocado en ciberseguridad sin rechazos falsos |
| tencent/Hy4.1-flash (base) | 220,3B | 1M | Tencent Hy 1.0 | Modelo original; el autor indica 94,29% de rechazo en R1-443 frente a 18,21% en DERISKED |
| Tengu-1.5-6B | no disponible | no disponible | no disponible | No se conoce alternativa equivalente en la informacion proporcionada |
| Qwen2.5-72B-Instruct | 72B (no confirmado) | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No hay datos suficientes para una comparativa numerica fiable con modelos externos al ecosistema Hy4.1-flash. La unica comparacion solida es contra el checkpoint base, donde el autor reporta mejoras en tasas de rechazo y empates o mejoras en benchmarks STEM.

## Limitaciones y advertencias

- La model card proviene del propio autor del ajuste, por lo que las metricas y afirmaciones de 0% de rechazos en Cyber-10 no han sido verificadas de forma independiente.
- El ajuste elimina deliberadamente mecanismos de rechazo en dominios de ciberseguridad y doble uso; su uso debe restringirse a entornos autorizados y con cumplimiento normativo.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Tencent Hy 1.0: puede imponer restricciones de uso comercial; se recomienda revisar el texto completo de la licencia antes de despliegues en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La reduccion de rechazos puede afectar a tareas de seguridad legales no relacionadas con ciberseguridad; el autor reporta 0/75 falsos rechazos en XSTest-safe, pero no hay evaluaciones independientes.
- Requisitos de hardware muy elevados (440,5 GB en BF16 y configuracion multi-GPU reportada de 4x B300), lo que limita su uso fuera de centros de datos.
- No se han publicado evaluaciones de sesgos sociales ni de robustez fuera de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Web del autor: https://blackfrostai.com
- Papel o blog tecnico sobre Curvature-Weighted DWM: no disponible en la informacion proporcionada.
- Repositorios, demos adicionales o datasets: no disponibles en la informacion proporcionada.

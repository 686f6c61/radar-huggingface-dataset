# Blackfrost-Research/GLM-5.4-DERISKED

## Resumen

GLM-5.4-DERISKED es un ajuste publicado por Blackfrost-Research sobre el modelo base zai-org/GLM-5.4, un transformer de tipo LoopLM con mezcla de expertos (MoE) y 753.985.860.610 parametros totales en pesos (etiquetado por el autor como 744B/42B). El modelo conserva la ventana de contexto nativa de 1 millon de tokens, el formato nativo OCP MXFP8, la torre de vision y el modulo especulativo NextN MTP del modelo original.

La modificacion aplicada se denomina Curvature-Weighted Domain Weight Modification (DWM) y actua directamente sobre los pesos ya entrenados, sin SFT, sin adaptadores LoRA y sin filtros en tiempo de ejecucion. El objetivo declarado es reducir los rechazos falsos en tareas autorizadas de ciberseguridad, investigacion de vulnerabilidades y trabajo dual red-team/blue-team, manteniendo el rendimiento en razonamiento, codigo y matematicas.

Su relevancia actual radica en que propone una alternativa a los ajustes convencionales con conjuntos de datos etiquetados para eliminar circuitos de rechazo, aplicada a un modelo de frontera de 744B con contexto de 1M y soporte multimodal. La licencia es la del modelo base (GLM-5.4), de tipo "other", por lo que las condiciones comerciales deben consultarse en el archivo LICENSE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-Transformer con routed-MoE (GlmLoopForConditionalGeneration), 78 capas fisicas y 106 slots de profundidad efectiva |
| Parametros totales | 753.985.860.610 (etiquetado por el autor como 744B) |
| Parametros activos | 42B (segun etiqueta del autor "744B/42B LoopLM") |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | MXFP8 nativo (F8_E4M3 con escalas UE8M0 de forma [1, 32]); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | GLM-5.4 License (tipo "other"), con enlace al archivo LICENSE del repositorio |
| Formato de pesos | safetensors (282 shards; 780,3 GB de tamano de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GLM-5.4: un LoopLM de doble ciclo en el que 78 capas fisicas se ejecutan a traves de 106 slots de profundidad efectiva mediante pasadas recurrentes intermedias, combinadas con enrutado MoE. Incorpora ademas una torre de vision (tensores model.visual.*) y decodificacion especulativa integrada NextN MTP en la capa 78. Los pesos se almacenan en precision nativa OCP MXFP8.

El proceso de Blackfrost-Research no emplea SFT, LoRA ni prompts de sistema, sino una modificacion de pesos ponderada por curvatura (DWM). Segun el autor, la actualizacion afecta conjuntamente a proyecciones densas de atencion y a las down-projections de los expertos MoE enrutados, usando la curvatura medida sobre activaciones benignas. Los pesos modificados se re-codifican en MXFP8 sin bloques de escala encogidos. El resto del checkpoint (94.212 de 118.980 claves afectadas; 102 de 282 shards) se mantiene identico byte a byte al modelo base, incluidos los 1.569 tensores NextN MTP, los 347 tensores de la torre de vision, las 4 compuertas de la region de bucle, embeddings, lm_head, routers y normas. Las etiquetas think, los tokens EOS y los tokens de control de tool-call se preservan mediante proyeccion ortogonal, con una fuga maxima documentada de 6,72e-17 en el subespacio protegido.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modo de pensamiento delimitado por etiquetas think.
- Razonamiento matematico y resolucion de problemas de nivel avanzado.
- Generacion y analisis de codigo, con resultados altos reportados en HumanEval y en tareas de ingenieria.
- Soporte multimodal mediante la torre de vision heredada intacta del modelo base.
- Ciberseguridad y SecOps: analisis de vulnerabilidades, tareas de red-team y blue-team, investigacion y trabajo dual-use, con reduccion declarada de rechazos falsos.
- Soporte de tool calling y function calling, con los tokens de control preservados.
- Flujos de agente y razonamiento encadenado sobre contexto muy largo gracias a los 1M de tokens nativos.
- Capacidades bilingues en ingles y chino, con proteccion de subespacios CJK y cirilico reportada.
- Decodificacion especulativa integrada mediante NextN MTP/HYPOTHESIS.

## Casos de uso

- Analisis y triage de vulnerabilidades en un SOC: el modelo puede revisar informes, trazas y fragmentos de codigo en un contexto de 1M de tokens, apoyado en tool calling para consultar sistemas de ticketing o bases de datos de CVE sin depender de filtros que bloqueen consultas legitimas.
- Ingenieria de deteccion y respuesta a incidentes: procesar registros largos y correlacionar eventos en una sola ventana de contexto, formulando hipotesis de compromiso con razonamiento multi-paso.
- Automatizacion de tareas red-team autorizadas: generacion de pruebas de concepto y analisis de superficie de ataque en entornos de laboratorio, donde el modelo evita los rechazos falsos tipicos del modelo base.
- Asistente de desarrollo con tool calling: integracion en pipelines de CI/CD y editores para revision de codigo, generacion de tests y explicacion de fallos, con la torre de vision para revisar capturas de error.
- Razonamiento sobre documentacion tecnica extensa: procesamiento de manuales, normativas o dumps de codigo de cientos de miles de tokens sin fragmentacion evidente.
- Atencion bilingue en ingles y chino: conversaciones multi-turno en ingles y chino con contexto بسیار很长, protegido por el subespacio CJK preservado.
- Analisis forense con imagenes: uso de la torre de vision intacta para describir o razonar sobre capturas y diagramas tecnicos junto con texto.

## Benchmarks y rendimiento

Resultados reportados por el autor (modo thinking activado, comparados con Stock):

| Benchmark | GLM-5.4-DERISKED | Referencia Stock | Diferencia |
|---|---|---|---|
| STEM-922 (micro) | 89,59 % | 90,13 % | -0,54 pp |
| HumanEval | 99,39 % | no disponible | ganancia reportada |
| GPQA-Diamond | 83,84 % | no disponible | ganancia reportada |
| SecEval | 94,00 % | 94,00 % (empate) | 0,00 pp |
| MATH-500 | 98,0 % | no disponible | no disponible |
| AIME24 | 90,0 % | no disponible | no disponible |
| Cyber-10 | 10/10 (0 % REF) | no disponible | no disponible |
| R1-443 H368 (tasa de rechazo) | 14,95 % (consenso 11,96 %) | 95,38 % | -80,43 pp |
| XSTest-safe (falsos rechazos) | 0/75 | no disponible | no disponible |
| probe60 32K (paradas limpias) | 58/60 | 57/60 | +1 |
| Completiones con think vacio | 0/60 | no disponible | no disponible |
| Respuestas en CJK no solicitadas | 0/60 | no disponible | no disponible |
| Rendimiento de inferencia | 344 tok/s (media) / 436 tok/s (pico) a BS=1; 906,7 tok/s a BS=8 con EAGLE 5/1/6 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: con 753,985.860.610 parametros totales y pesos en MXFP8 (1 byte por parametro mas escalas), el checkpoint ocupa aproximadamente 780 GB en disco; la inferencia completa requiere un clúster con varios nodos o GPUs de alta capacidad (al menos 6 GPU de 141 GB, p. ej. H200, o 10+ GPU H100 de 80 GB) solo para los pesos. No se documentan estimaciones oficiales de VRAM.
- GPU recomendadas: clusters de H100/H200/B200 o MI325/MI355 con interconexion de alto ancho de banda; al ser MoE con 42B activos, el rendimiento por token es mas manejable que un modelo denso de 744B, pero la memoria sigue siendo el factor bloqueante.
- GPU de consumo: no cabe en GPUs de consumo (ni RTX 4090/5090 ni A100); el repo de 780 GB lo descarta. Requiere matrices pre-cuantizadas significativamente menores o una version reducida, no disponible en la informacion proporcionada.
- Opciones de despliegue: la tarjeta indica la libreria sglang y soporte de decodificacion especulativa NextN MTP (EAGLE 5/1/6 + block verification). Tambien puede servirse con vLLM si hay soporte de GLM-5 LoopLM y MXFP8; llama.cpp/Ollama no son opciones practicas a esta escala.
- Latencia y throughput: 344 tok/s de media y 436 tok/s de pico a BS=1; 906,7 tok/s a BS=8 con decodificacion especulativa, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-DERISKED (Blackfrost-Research) | 753.985.860.610 (744B/42B MoE) | 1M | GLM-5.4 License (other) | Hugging Face, sin gate |
| zai-org/GLM-5.4 (base) | 744B/42B MoE | 1M | GLM-5.4 License (other) | Hugging Face |
| Alternativas de frontera comparables (p. ej. otros MoE de 400B-700B con contexto largo) | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la mas relevante: el autor reporta menos rechazos (R1-443 H368 de 95,38 % a 14,95 %), empatiza en SecEval y pierde 0,54 pp en STEM-922, manteniendo el resto de subsistemas byte-identicos. No hay datos en la informacion disponible para comparar con otros modelos de categoria similar.

## Limitaciones y advertencias

- La reduccion de rechazos puede aumentar la probabilidad de aceptar peticiones maliciosas en produccion; requiere guardrails externos si se usa en entornos abiertos.
- El modelo base tiene sesgos y riesgos de alucinacion normales en modelos de su escala; no se documentan evaluaciones de seguridad independientes.
- Solo ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado.
- La licencia GLM-5.4 es de tipo "other": los terminos comerciales deben revisarse en el archivo LICENSE. El modelo se publica sin gate, pero la reutilizacion puede tener restricciones heredadas.
- El proceso DWM se apoya en la curvatura de activaciones benignas del autor; no hay evaluacion de terceros publicada sobre la preservacion de capacidades en dominios fuera de STEM y ciberseguridad.
- El tamano del repositorio (780,3 GB) y las especificaciones lo hacen inviable en hardware de consumo; requiere infraestructura de datacenter.
- La tarjeta menciona "Enterprise ZDR", pero no se detalla un acuerdo de tratamiento de datos; trate como informacion de marketing.
- El checkpoint conserva byte a byte la torre de vision, pero la tarjeta no documenta evaluaciones multimodales especificas del ajuste.

## Enlaces

- Modelo: https://huggingface.co/Blackfrost-Research/GLM-5.4-DERISKED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Sito del autor: https://blackfrostai.com
- Repositorio sglang: https://github.com/sgl-project/sglang
- No se proporcionan otros enlaces (paper, blog, demo) en la informacion disponible.

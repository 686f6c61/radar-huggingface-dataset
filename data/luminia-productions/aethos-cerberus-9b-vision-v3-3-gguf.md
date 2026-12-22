# Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF

## Resumen

AETHOS-Cerberus-9B-Vision-v3.3 es un modelo multimodal image-text-to-text de 9.197 millones de parametros desarrollado por Luminia Privacy Labs (Luminia-productions), distribuido en formato GGUF con cuantizacion Q8_0 y un proyector de vision en F16. Su propuesta se centra en la vision forense y la verificacion tecnica: analisis de imagenes con detalle fino (diagramas, capturas de pantalla, mapas de entropia, espectrogramas, heatmaps de ELA), auditoria de codigo linea a linea y verificacion de afirmaciones de otros modelos.

El modelo se presenta como una alternativa de "cero alucinacion visual" orientada a ciberseguridad y forense digital, con enfasis en reportar solo aquello que es directamente legible en la imagen. Soporta tres idiomas (ingles, neerlandes y frances) y cuenta con una ventana de contexto de 32.768 tokens segun la configuracion de ejemplo publicada. La licencia es Apache 2.0 y los pesos se distribuyen como Research Preview experimental.

Su relevancia actual radica en la combinacion de un tamano contenido (9B) con precision Q8_0 (sin cuantizacion Q4) y un proyector visual F16, lo que permite desplegarlo en GPUs de 12-16 GB manteniendo fidelidad visual alta, algo poco comun en la categoria de modelos de vision de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (transformer con proyector de vision F16) |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de despliegue) |
| Tipos de cuantizacion | Q8_0 para pesos; F16 para el proyector de vision (mmproj); sin Q4 |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos Q8_0) + mmproj F16 |
| Tamano del repo | 10.7 GB (9.79 GB pesos Q8_0 + 0.92 GB proyector F16) |

## Arquitectura y entrenamiento

La model card describe un modelo multimodal de 9B parametros con un proyector visual mantenido en F16 sin cuantizacion, lo que preserva la fidelidad de la informacion visual. La arquitectura base concreta (familia de transformer, atencion, etc.) no se detalla en la informacion disponible. El despliegue de referencia usa `llama-server` con `-ngl 99`, `-c 32768`, `-ctk q8_0`, `-ctv q8_0`, `-fa on` y `--jinja`, lo que confirma soporte de atencion flash y cache KV cuantizado.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card menciona calibracion explicita para "disciplina visual sin bluff" (reportar solo lo legible) y verificacion determinista con temperatura 0.0, pero no detalla el proceso de entrenamiento o ajuste que produce ese comportamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text.
- Vision forense: analisis de mapas de calor de Error Level Analysis (ELA), esteganografia LSB, vistas de planos de bits, mapas de entropia BinVis y espectrogramas RF.
- Micro-zoom foveado y diffing visual: deteccion de regresiones de UI, deltas de pixel y anomalias en salidas de terminal.
- Interpretacion de diagramas de arquitectura densos, PDFs y capturas de pantalla.
- Auditoria de codigo linea a linea (defectos con indice de linea 1-based) en C11, Rust y Python.
- Verificacion de afirmaciones de seguridad con veredictos estructurados (`VERDICT: FALSE POSITIVE`).
- Auditoria de trazas de agentes autonomos multi-paso.
- Razonamiento matematico criptografico y algebra lineal cuantica (segun evaluaciones del autor).
- Salida JSON estricta para esquemas de seguridad.
- Capacidades multilingues en ingles, neerlandes y frances.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y modo conversacional.

## Casos de uso

- Forense digital y analisis de imagenes manipuladas: el modelo interpreta heatmaps de ELA, vistas de planos de bits y mapas de entropia para asistir en la deteccion de manipulacion, aprovechando su calibracion para no inventar artefactos no visibles.
- Auditoria de codigo en pipelines de CI/CD: puede revisar diffs y ficheros C11, Rust o Python reportando defectos con linea exacta, integrándose como paso de revision automatizada antes del merge.
- Triaje de alertas de seguridad: con salida JSON estricta y veredictos de falso positivo, reduce la fatiga de alertas en colas de revision de vulnerabilidades.
- Revision de regresiones visuales en QA de frontend: el micro-zoom y diffing visual permiten comparar capturas de UI y detectar cambios de pixel o anomalias en terminales.
- Verificacion de trazas de agentes autonomos: audita cadenas de razonamiento multi-paso para detectar saltos logicos o suposiciones no verificadas antes de ejecutar acciones.
- Analisis de documentacion tecnica y diagramas: extrae informacion de PDFs y diagramas de arquitectura densos para documentacion o revision de disenos.
- Analisis de senales y espectrogramas RF: interpretacion de espectrogramas en entornos de laboratorio o investigacion de radiofrecuencia.
- Asistente local con privacidad: al caber en GPUs de 12-16 GB y distribuirse en GGUF, puede ejecutarse on-premise sin enviar imagenes sensibles a APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor (pass@1, temp=0.0, verificados por compilador/SMT/vision):

| Dominio verificado | Resultado | Notas |
|---|---|---|
| Sondas de vision multimodal (--mmproj-f16) | 4/4 (100%) | Verificacion de cuadrante, color y ground-truth visual |
| Matematicas criptograficas | 5/5 (100%) | Derivaciones modulares y criptograficas exactas |
| Verificacion cripto Z3 / SMT | 3/3 (100%) | Verificado mecanicamente con Z3 |
| Esquema JSON estricto de seguridad | 3/3 (100%) | Sin errores de esquema ni fugas de etiquetas |
| Algebra lineal cuantica | 8/10 (80%) | Razonamiento exacto de matrices y hamiltonianos |
| Multilingue y autoverificacion (EN/NL/FR) | 4/4 (100%) | Sin alucinacion, veredictos estructurados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones internas del autor sobre dominios especificos y no comparables directamente con benchmarks generales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10.7 GB para pesos Q8_0 (9.79 GB) mas proyector F16 (0.92 GB), sin contar cache KV; con `-c 32768` y cache KV q8_0 el consumo total se situa en el rango de 12-16 GB.
- GPU recomendadas: el autor indica que cabe en cualquier GPU de 12-16 GB; GPUs de 24 GB (RTX 4090, A5000) o superiores (A100, H100) ofrecen margen para contextos largos y concurrencia.
- Cabe en GPU consumer: si, en GPUs de 12 GB o mas (por ejemplo RTX 3060 12GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: `llama-server` (llama.cpp) con `--mmproj` para el proyector F16; compatible con endpoints; Ollama y vLLM no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el modelo compite en la franja de modelos multimodales de ~9B en GGUF, pero no hay cifras verificables de alternativas concretas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AETHOS-Cerberus-9B-Vision-v3.3 | 9B | 32.768 | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de ~9B multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un Research Preview experimental: el autor lo declara explicitamente como build de evaluacion local y no como modelo de produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en EN/NL/FR, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: el autor afirma calibracion para evitar fabricar texto o artefactos no visibles, pero no hay evaluaciones independientes que lo confirmen.
- Cobertura de idiomas limitada a ingles, neerlandes y frances; el espanol no figura entre los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso del autor indica que los modelos flagship de produccion (AETHOS Forge-27B, stack PALAMEDES) no son publicos y que estos checkpoints son previews.
- El contexto de 32.768 tokens proviene del ejemplo de despliegue, no de una especificacion formal en la model card.
- La cuantizacion Q8_0 y el proyector F16 implican un tamano de repo de 10.7 GB, mayor que alternativas Q4 equivalentes, lo que puede limitar el despliegue en GPUs de 8 GB.
- No hay benchmarks estandar publicados que permitan comparar objetivamente con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Web del autor: https://luminiaproductions.com
- Plataforma: https://platform.luminiaproductions.com
- Contacto: https://luminiaproductions.com/contact/
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Eval harness: https://github.com/luminiaproductions-ai/aethos-eval-harness

# billy12151/mdeberta-v91-s1215-ep5-conflict

## Resumen

mdeberta-v91-s1215-ep5-conflict es un modelo de clasificación de texto en chino desarrollado por el usuario billy12151, derivado de la familia mDeBERTa (DeBERTa multilingüe) y ajustado para una tarea concreta: la detección binaria de conflictos entre dos fragmentos de texto normativo o de criterio. El modelo recibe dos textos separados por un token [SEP] y devuelve una etiqueta "conflict" o "no_conflict", con una línea de decisión de producción fijada en un umbral de probabilidad T=0,80.

Se trata de la versión de producción V91 del proyecto mini-clash, publicada el 17 de diciembre de 2026 como reemplazo de la versión anterior V90 (con huella sha8=37906575 frente a fe73b289). El modelo parte de una base mdeberta-nli-start y se entrenó con un conjunto de 14.000 filas, incorporando 500 ejemplos nuevos de diez familias de tipos de conflicto (ramas condicionales, nivel de detalle, negación citada, pares pregunta-respuesta, ediciones, pares clave-valor, diferencias terminológicas, polaridad sinonímica, valores numéricos y mismo término con distinto referente).

Su relevancia radica en el salto de rendimiento en la evaluación de tipos nuevos: pasa de un 64,7% (97/150) en V90 a un 91,3% (137/150) en el conjunto de retención S14, manteniendo prácticamente intacto el rendimiento en el conjunto antiguo (94,4% frente a 94,6%). Es un modelo especializado, de tamaño moderado (repo de 0,6 GB en fp16), con licencia Apache 2.0 y soporte únicamente para chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mDeBERTa (transformer encoder, base mdeberta-nli-start) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, fp16: `mdeberta-v91-s1215_ep5_fp16.pt`) |

## Arquitectura y entrenamiento

El modelo se basa en mDeBERTa, un encoder transformer de la familia DeBERTa adaptado a multilingüe, partiendo de un checkpoint denominado mdeberta-nli-start. Sobre esa base se realizó un ajuste fino con entrenamiento NLI en frío de 6 épocas, clasificación binaria, ponderación de ejemplos y rotación de dirección, con semilla 1215; se seleccionó la época 5 como versión final.

El conjunto de entrenamiento, pool_v91, contiene 14.000 filas: 13.500 procedentes de pool_v90 más 500 ejemplos nuevos de diez familias de tipos de conflicto (c5 con 600 ejemplos y n8 con 400, en proporción 1:1,5). Las diez familias cubren ramas condicionales, nivel de detalle, negación citada, pares pregunta-respuesta, ediciones, pares clave-valor, diferencias terminológicas, polaridad sinonímica, valores numéricos y mismo término con distinto referente, además de un centinela de intercambio de sujetos. El pipeline de calidad incluyó verificación automática, simetría estricta, detección de solapamiento y anclaje en cadena; el etiquetado ciego por dos anotadores alcanzó un acuerdo de 497/500 en el paquete de entrenamiento y 149/150 en el conjunto de retención, con revisión final sobre el conjunto dorado visible.

No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es un clasificador encoder estándar con una cabeza de clasificación binaria.

## Capacidades

- Clasificación binaria de conflicto entre dos textos: recibe text_a [SEP] text_b y devuelve "conflict" o "no_conflict".
- Detección de conflicto normativo o de criterio en textos en chino, con umbral de producción T=0,80.
- Manejo de diez familias de tipos de conflicto: ramas condicionales, nivel de detalle, negación citada, pares pregunta-respuesta, ediciones, pares clave-valor, diferencias terminológicas, polaridad sinonímica, valores numéricos y mismo término con distinto referente.
- Capacidad de distinguir conflicto real de no conflicto en pares con solapamiento léxico o sinónimos (con limitaciones conocidas, ver más abajo).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.

## Casos de uso

- Control de consistencia normativa en producción: el modelo compara dos versiones de una política, reglamento o criterio interno y señala si entran en conflicto, permitiendo bloquear publicaciones contradictorias antes de su despliegue.
- Validación de bases de conocimiento y documentación técnica: al ingerir pares de fragmentos de una wiki o manual, el clasificador detecta afirmaciones incompatibles entre secciones y genera alertas para revisión humana.
- Moderación de contenido en plataformas en chino: comparación de dos declaraciones o respuestas de usuarios para detectar contradicciones factuales o normativas en flujos de verificación.
- Auditoría de contratos y cláusulas: cotejo de dos cláusulas o condiciones contractuales para identificar incompatibilidades antes de la firma, con umbral ajustable según la tolerancia a falsos positivos.
- Sistemas de preguntas y respuestas con verificación: dado un par pregunta-respuesta y una fuente de referencia, el modelo comprueba si la respuesta contradice el documento, integrándose en pipelines de control de calidad.
- Detección de conflictos en bases de datos de políticas de RRHH o cumplimiento: comparación automática de directrices entre departamentos o países para señalar incoherencias.
- Filtrado previo en pipelines de anotación: como primera pasada para priorizar pares candidatos a conflicto antes de la revisión humana, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento

Los resultados de aceptación publicados en la model card comparan la versión V91 (s1215-ep5) con la versión de producción anterior V90:

| Conjunto | V90 (producción) | V91 (s1215-ep5) |
|---|---|---|
| Gran examen v3.4 (800, tipos antiguos) | 757/800 (94,6%) | 755/800 (94,4%; empate pareado [-1,75, +1,25]) |
| Retención S14 (150, tipos nuevos) | 97/150 (64,7%) | 137/150 (91,3%) |
| Recuperación c @0,8 (/466) | 423 | 426 |
| FP5 / FP14 / FP28 | 374 / 432 / 450 | 410 / 434 / 454 |
| dev 279 | 0,9068 (mismo criterio kd2e2) | rango 0,93 (candidatos ep3/5/6 superan al actual) |

Además, la sonda de producción de falsos positivos @0,8 se mantiene respecto a V90: 17 frente a 16 en la suma de los conjuntos locomo/v2det/zh. La model card señala como debilidad conocida los falsos positivos en el lado de no conflicto con sustituciones sinonímicas (pr/tm) y en casos de "cada uno habla de lo suyo" (ramas condicionales), que se abordarán en la siguiente iteración.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB en fp16, por lo que la inferencia cabe holgadamente en GPUs de consumo; no se dispone de cifras exactas de VRAM pico.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para esta tarea de clasificación.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: al ser un checkpoint PyTorch (.pt) de mDeBERTa, puede servirse con frameworks estándar de transformers (PyTorch, ONNX Runtime) o con servidores de inferencia como TGI o vLLM si se convierte a formato compatible; no se documentan integraciones específicas con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa disponible es con la versión anterior del mismo proyecto, V90 (mdeberta-v90-s42_ep6_fp16.pt, huella fe73b289), que se mantiene en local y en dos máquinas como opción de rollback.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdeberta-v91-s1215-ep5-conflict | no disponible | no disponible | 94,4% gran examen v3.4; 91,3% retención S14 | Apache 2.0 | Hugging Face |
| mdeberta-v90-s42_ep6_fp16 (V90) | no disponible | no disponible | 94,6% gran examen v3.4; 64,7% retención S14 | no disponible | rollback local, no publicado en HF |

## Limitaciones y advertencias

- Sesgos conocidos: falsos positivos en el lado de no conflicto cuando hay sustituciones sinonímicas (pr/tm) y en casos de "cada uno habla de lo suyo" con ramas condicionales; la model card los reconoce como debilidad pendiente de corregir en la siguiente versión.
- Riesgo de alucinación: al ser un clasificador binario, no genera texto; el riesgo se limita a falsos positivos y falsos negativos en la clasificación, no a contenido inventado.
- Limitaciones de contexto o idioma: solo soporta chino (zh); no se documenta longitud máxima de contexto, por lo que debe validarse el truncado en textos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la línea de decisión está fijada en T=0,80 y cualquier cambio de umbral debe recalibrarse; el modelo se publicó con 0 descargas y 0 likes, sin validación externa conocida; los pesos se distribuyen en fp16 con una verificación de puerta n=101 (max|Δprob|=0,001 y cero cambios en la línea 0,8), y se recomienda mantener la versión V90 como rollback.

## Enlaces

- Hugging Face: https://huggingface.co/billy12151/mdeberta-v91-s1215-ep5-conflict
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

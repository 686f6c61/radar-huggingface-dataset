# ant-intl/Shield-Jev-1.0-9B

## Resumen

Shield-Jev-1.0-9B es un modelo de decisión calibrado para dominios de gobernanza, gestión de riesgos y cumplimiento normativo (GRC, por sus siglas en inglés) desarrollado por Ant International. Se trata de un fine-tuning del modelo base baselabs/elephant-1, con 9.409.813.744 parámetros, orientado a tareas de evaluación y selección de opciones en listas de verificación empresariales en doce dominios GRC.

El modelo destaca por tres capacidades operativas: calibración nativa de probabilidades (0,0652 de ECE en GRC-Decision-Index, una reducción del 36,4 % respecto al modelo base sin escalado de temperatura posterior), puntuación multi-selección en una sola pasada (83,21 % de micro-F1 con 5,84 veces menos pasadas hacia delante que la puntuación opción por opción) y abstención fiel cuando ninguna opción candidata aplica o falta evidencia decisiva.

Su relevancia radica en que aborda un problema práctico de los sistemas GRC empresariales: la necesidad de decisiones calibradas y auditables, con capacidad de abstenerse ante incertidumbre, algo que los modelos de propósito general no ofrecen de forma nativa. La arquitectura CMDA (Calibrated Multi-Task Decision Adaptation) entrena adaptadores ligeros y una cabeza de lectura multi-selección manteniendo el backbone congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de baselabs/elephant-1 con adaptadores CMDA y cabeza de lectura multi-selección) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone baselabs/elephant-1 y aplica la metodología CMDA (Calibrated Multi-Task Decision Adaptation), que entrena adaptadores ligeros y una cabeza de lectura multi-selección mientras mantiene el backbone congelado. El objetivo es adaptar el modelo a tareas de decisión sobre listas de verificación en dominios GRC sin reentrenar el modelo completo.

La innovación técnica principal es la calibración nativa: el modelo produce distribuciones de probabilidad calibradas sin necesidad de escalado de temperatura posterior, lo que reduce el error de calibración esperado (ECE) un 36,4 % respecto al modelo base. Además, la cabeza de lectura multi-selección permite puntuar todas las opciones de una lista de verificación en una sola pasada hacia delante, reduciendo el coste computacional en un factor de 5,84 respecto a la puntuación opción por opción. El modelo también aprende a abstenerse cuando ninguna opción candidata es válida o falta evidencia decisiva. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decisión calibrada en doce dominios GRC (gobernanza, gestión de riesgos y cumplimiento normativo).
- Puntuación multi-selección en una sola pasada hacia delante sobre listas de verificación.
- Abstención fiel ante opciones ausentes o evidencia insuficiente.
- Evaluación de casos con estado textual y preguntas de tipo elección con criterios definidos.
- Salida con etiqueta seleccionada y distribución de probabilidad asociada.
- Soporte de evaluación mediante el pipeline Decision Index.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Auditoría de cumplimiento normativo: el modelo evalúa listas de verificación de cumplimiento en doce dominios GRC, seleccionando la opción correcta con probabilidades calibradas que permiten umbrales de decisión auditables.
- Verificación de discrepancias documentales: comparación de importes, fechas o referencias entre documentos (por ejemplo, factura frente a registro de pago) mediante preguntas de elección con criterios explícitos.
- Gestión de riesgos operativos: clasificación de incidentes o exposiciones en categorías de riesgo predefinidas, con abstención cuando la evidencia es insuficiente para decidir.
- Automatización de revisiones KYC/AML: evaluación de casos con múltiples opciones candidatas en una sola pasada, reduciendo el coste de inferencia frente a la puntuación opción por opción.
- Enrutamiento de casos a revisión humana: el modelo se abstiene cuando ninguna opción aplica o falta evidencia decisiva, permitiendo derivar automáticamente los casos ambiguos a analistas.
- Evaluación de políticas internas: comprobación de si una práctica cumple o no con criterios definidos, con distribución de probabilidad que informa el nivel de confianza de la decisión.
- Control de calidad en procesos financieros: verificación de coherencia entre estados y criterios de aceptación en flujos de aprobación.

## Benchmarks y rendimiento

Resultados en GRC-Decision-Index (macro accuracy y ECE):

| Metrica | Valor |
|---|---|
| Macro accuracy | 82,15 % |
| ECE | 0,0652 |
| Reducción de ECE vs. elephant-1 | 36,4 % |

Resultados de multi-selección (13.379 preguntas, 78.190 opciones; umbral 0,5):

| Modelo | Modo | Exact ACC | Micro-F1 | Miss | FPR |
|---|---|---:|---:|---:|---:|
| elephant-1 | Noul | 45,56 | 82,85 | 18,66 | 12,21 |
| StartLux | Noul | 42,77 | 81,59 | 21,08 | 11,83 |
| KnowLine | Noul | 40,51 | 79,41 | 24,35 | 12,11 |
| d3-flash | Noul | 38,83 | 79,14 | 23,35 | 13,89 |
| OneJev | Noul | 36,53 | 78,32 | 23,44 | 15,42 |
| Clef-Flash | Noul | 36,74 | 76,20 | 30,86 | 10,04 |
| Kev | Noul | 30,71 | 72,23 | 34,56 | 12,83 |
| Open-Jev-9B | Noul | 30,71 | 72,33 | 37,01 | 9,11 |
| Qwen3.5-9B | Noul | 27,58 | 68,19 | 44,09 | 6,57 |
| elephant-1 | 1× | 6,39 | 61,94 | 0,00 | 100,0 |
| Shield-Jev-1.0-9B | 1× | 45,50 | 83,21 | 16,92 | 13,52 |
| Shield-Jev-1.0-9B | Noul | 47,68 | 83,98 | 16,44 | 12,57 |

Resultados de abstención (conjunto de opción ausente, 1.200 pares):

| Modelo | Paired | Seen rules | Held-out rules | Held-out sources |
|---|---:|---:|---:|---:|
| elephant-1 | 41,17 | 55,85 | 35,17 | 9,73 |
| StartLux | 14,25 | 28,13 | 3,83 | 9,73 |
| KnowLine | 11,25 | 16,02 | 1,00 | 45,13 |
| d3-flash | 43,33 | 53,80 | 35,33 | 40,71 |
| OneJev | 13,75 | 17,86 | 12,67 | 1,77 |
| Clef-Flash | 9,67 | 17,25 | 5,00 | 1,77 |
| Kev | 17,83 | 25,46 | 14,67 | 1,77 |
| Open-Jev-9B | 3,25 | 4,31 | 1,83 | 6,19 |
| Qwen3.5-9B | 3,75 | 6,57 | 1,83 | 1,77 |
| Shield-Jev-1.0-9B | 61,58 | 89,73 | 44,50 | 30,97 |

En el conjunto de evidencia insuficiente (1.200 pares), Shield-Jev-1.0-9B alcanza un 75,00 % de éxito emparejado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros, en precisión completa (fp32) requeriría aproximadamente 37,6 GB, en bf16 unos 18,8 GB y en cuantización de 8 bits unos 9,4 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: el script de configuración apunta a la imagen `pytorch/pytorch:2.8.0-cuda12.8-cudnn9-devel` y requiere una GPU CUDA; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: no confirmado; por tamaño de parámetros, una GPU con 24 GB de VRAM podría alojar el modelo en bf16.
- Opciones de despliegue: el modelo se distribuye con un motor propio (`engine.py` con la clase `DecisionModel`) y el pipeline `decision_index`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor reporta una reducción de 5,84 veces en el número de pasadas hacia delante frente a la puntuación opción por opción, pero sin cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Exact ACC | Micro-F1 | Licencia |
|---|---|---:|---:|---:|---|
| Shield-Jev-1.0-9B | 9,4B | 1× | 45,50 | 83,21 | no disponible |
| Shield-Jev-1.0-9B | 9,4B | Noul | 47,68 | 83,98 | no disponible |
| elephant-1 | no disponible | Noul | 45,56 | 82,85 | no disponible |
| StartLux | no disponible | Noul | 42,77 | 81,59 | no disponible |
| KnowLine | no disponible | Noul | 40,51 | 79,41 | no disponible |
| Qwen3.5-9B | 9B (según nombre) | Noul | 27,58 | 68,19 | no disponible |

Shield-Jev-1.0-9B supera al modelo base elephant-1 en exactitud exacta (47,68 frente a 45,56 en modo Noul) y en micro-F1 (83,98 frente a 82,85), y lo hace además en modo de una sola pasada (1×) con 45,50 de exactitud y 83,21 de micro-F1, donde elephant-1 cae a 6,39 y 61,94. Frente a Qwen3.5-9B, la ventaja en exactitud exacta es de aproximadamente 20 puntos. No se dispone de datos de contexto ni de licencia de los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para tareas de decisión con opciones cerradas y abstención, pero no se documentan garantías formales frente a errores de clasificación; la tasa de falsos positivos en modo 1× es del 13,52 % y la tasa de falsos negativos del 16,92 %.
- Limitaciones de contexto e idioma: solo se declara soporte de inglés; la longitud de contexto no está disponible.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Caveat para producción: el modelo requiere un entorno específico con una GPU CUDA y un script de configuración que reinicia los checkouts locales de OneJev y Decision Index; el despliegue está orientado al motor propio del autor y no a servidores de inferencia estándar.
- El rendimiento en abstención cae notablemente en reglas no vistas (44,50 % en held-out rules y 30,97 % en held-out sources), lo que indica menor fiabilidad ante dominios o fuentes no cubiertas en el entrenamiento.
- El modelo no está pensado para generación de texto libre ni para tareas generales; su uso fuera de los doce dominios GRC evaluados no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Paper arXiv: https://arxiv.org/abs/2612.21442
- HF Paper: https://huggingface.co/papers/2612.21442
- GitHub: https://github.com/ant-intl/Shield-Jev-1.0
- Informe técnico (PDF incluido en el repositorio): Shield_Jev_1_0_Technical_Report.pdf

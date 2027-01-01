# aiwithdave/Qwen3-8B-CTI-v2-GGUF

## Resumen

Qwen3-8B-CTI-v2-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3-8B de Alibaba, ajustada mediante LoRA por el usuario aiwithdave para clasificar descripciones de vulnerabilidades de software según su tipo de debilidad (CWE, Common Weakness Enumeration). El modelo parte de la arquitectura transformer densa de 8.190.735.360 parámetros de Qwen3-8B y se distribuye en tres ficheros GGUF (BF16, Q8_0 y Q4_K_M) listos para llama.cpp, LM Studio y Ollama.

El problema que resuelve es concreto: dado el texto libre de una descripción de vulnerabilidad (por ejemplo, extraída de un CVE), el modelo devuelve una etiqueta CWE única con el formato `Answer: CWE-<número>`. Los equipos de seguridad pueden así ordenar y priorizar hallazgos sin enviar descripciones sensibles a servicios externos, ya que cabe en un equipo doméstico. Es relevante porque demuestra que un ajuste LoRA ligero sobre un modelo generalista de 8B mejora de forma estadísticamente significativa la clasificación CWE frente al modelo base y frente a un ajuste previo del mismo autor.

La ficha se circunscribe a lo publicado por el autor: no hay documentación oficial de Qwen sobre esta variante ni resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para el modelo ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-8B); ajuste LoRA en todas las proyecciones de atención y MLP |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada por el autor; el ejemplo de ejecución usa `-c 8192` y el entrenamiento usó longitud máxima de 640 tokens |
| Tipos de cuantización | BF16 (16,4 GB), Q8_0 (8,7 GB), Q4_K_M (5,0 GB); sin matriz de importancia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B en el checkpoint `b968826d9c46dd6066d109eabc6255188de91218`. Sobre esa base se entrenó un adaptador LoRA en BF16 con rango 32, alpha 64 y dropout 0,05 aplicado a todas las proyecciones de atención y MLP: una época, 1.250 pasos, tamaño de lote efectivo 32, tasa de aprendizaje 2e-4 y longitud máxima de 640 tokens. La pérdida se calculó únicamente sobre la respuesta, y no se documenta entrenamiento con RLHF ni DPO en esta variante. Tras el entrenamiento, el adaptador se fusionó en BF16 con `merge_and_unload()` de PEFT y se convirtió y cuantizó con llama.cpp (commit `46974534e211561782ef15fe145db495d09871de`).

Los datos de entrenamiento son 40.000 registros públicos de CVE con su etiqueta CWE procedentes del dataset `stasvinokur/cve-and-cwe-dataset-1999-2025` (licencia CC0-1.0, origen NVD). De ellos, 21.333 son de 2024 (todos los que superaron los filtros de limpieza y solapamiento) y 18.667 de 2019 a 2023, muestreados para dar más peso a las debilidades menos frecuentes. El conjunto cubre 673 identificadores CWE distintos. Se reservaron 500 registros para validación y se eliminaron del entrenamiento los duplicados exactos, subcadenas y copias cercanas de los registros de test y validación. El ajuste se limita a nombrar el CWE; a diferencia de la versión de Fractalyze, no genera valoraciones CVSS.

## Capacidades

- Clasificación de vulnerabilidades de software por tipo de debilidad CWE a partir de una descripción en texto libre.
- Generación de texto conversacional (etiqueta `conversational` en el Hub) y respuesta en un formato fijo: `Answer: CWE-<número>`.
- Modo razonamiento activable (etiquetas think): los resultados publicados se obtuvieron con el razonamiento activado, temperatura 0 y semilla 1.
- Ejecución local con llama-server, LM Studio y Ollama; compatible con endpoints.
- Ingiriendo una descripción CVE y devolviendo una etiqueta CWE, produce salidas cortas (media de 29,9 tokens de finalización en Q4_K_M).
- Sin capacidad de visión, audio, tool calling ni razonamiento multi-paso documentada por el autor.
- Idiomas: inglés únicamente.

## Casos de uso

- Triage de vulnerabilidades en un SOC: el modelo recibe la descripción de un CVE y devuelve la etiqueta CWE para agrupar y priorizar hallazgos, con un acierto del 62,75 % en Q4_K_M sobre el test de 400 CVE de 2025.
- Análisis local de informes de vulnerabilidad: al pesar 5,0 GB en Q4_K_M, se ejecuta en un equipo doméstico y permite procesar descripciones confidenciales sin salir de la red local.
- Enriquecimiento de bases de datos internas de CVE: preetiquetar registros sin CWE asignado en un catálogo propio y revisar manualmente las etiquetas antes de persistirlas.
- Filtrado previo en pipelines de gestión de parches: clasificar boletines de proveedores por categoría CWE (por ejemplo, inyección, desbordamiento, control de acceso) para enrutar cada ticket al equipo correspondiente.
- Asistencia a auditores de código: dada la descripción de un hallazgo de análisis estático, sugerir una CWE candidata que el auditor confirma contra el catálogo NVD/CWE antes de cerrar el informe.
- Análisis de texto de bugs públicos: procesar descripciones de seguimientos de errores en inglés para detectar patrones de debilidad recurrentes en un proyecto y orientar revisiones de código.
- Etiquetado de datasets de seguridad: generar etiquetas CWE preliminares sobre corpus nuevos que después se validan, aprovechando el formato de salida fijo `Answer: CWE-<número>`.

## Benchmarks y rendimiento

Prueba del autor con 400 CVE de 2025 etiquetados según NVD, sin registros de test ni copias cercanas en el entrenamiento. Ajustes: razonamiento activado, temperatura 0, semilla 1, hasta 4.096 tokens nuevos, 8 peticiones simultáneas, NVIDIA L40S. Solo el Qwen3-8B original se ejecutó con razonamiento desactivado y límite de 512 tokens, por lo que su comparación no es con ajustes idénticos. Cada modelo se ejecutó una vez.

| Modelo | Aciertos exactos | CWE exacta | IC 95 % | Tokens medios de finalización |
|---|---:|---:|---|---:|
| Este modelo, Q4_K_M | 251 de 400 | 62,75 % | 57,91 % a 67,35 % | 29,9 |
| Este modelo, BF16 | 244 de 400 | 61,00 % | 56,14 % a 65,65 % | 29,9 |
| Ajuste previo del autor (v1), Q4_K_M | 234 de 400 | 58,50 % | 53,61 % a 63,23 % | 29,7 |
| Fractalyze Qwen3-8B-CTI, BF16 | 221 de 400 | 55,25 % | 50,35 % a 60,05 % | 355,8 |
| Qwen3-8B original, BF16, sin razonamiento | 148 de 400 | 37,00 % | 32,41 % a 41,83 % | 62,6 |

Comparaciones con bootstrap emparejado de 10.000 remuestreos: Q4_K_M frente a v1 Q4_K_M, +4,25 puntos (IC 95 % +1,25 a +7,25; p = 0,0054; 27 aciertos donde v1 falló y 10 en sentido contrario); Q4_K_M frente a Fractalyze BF16, +7,50 puntos (IC 95 % +4,25 a +10,75; p < 0,0001; 38 victorias y 8 derrotas); BF16 frente a v1 Q4_K_M, +2,50 puntos (IC 95 % -0,25 a +5,25; p = 0,082, no significativo); BF16 frente a Fractalyze BF16, +5,75 puntos (IC 95 % +2,75 a +9,00; p = 0,0002); Qwen3-8B sin razonamiento frente a Fractalyze BF16, -18,25 puntos (IC 95 % -22,50 a -14,00; p < 0,0001).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. El fichero Q8_0 no fue evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M unos 5,0 GB de pesos (más KV cache y overhead), Q8_0 unos 8,7 GB, BF16 unos 16,4 GB.
- GPU recomendadas: el autor evaluó en NVIDIA L40S; por tamaño, una A100, H100 o L40S sobran para cualquiera de los tres ficheros.
- GPU de consumo: Q4_K_M (5,0 GB) cabe en GPU de 8 GB (RTX 3060 Ti, RTX 4060, RTX 2060 Super) dejando margen para contexto; Q8_0 requiere al menos 12 GB (RTX 3060 12 GB, RTX 4070); BF16 queda fuera de la mayoría de GPU de consumo por debajo de 24 GB (RTX 3090, RTX 4090).
- Despliegue: llama.cpp (`llama-server -hf aiwithdave/Qwen3-8B-CTI-v2-GGUF:Q4_K_M --jinja --reasoning on -c 8192`), LM Studio y Ollama.
- Latencia y throughput: no disponibles de forma explícita; en la evaluación con L40S y 8 peticiones concurrentes, la longitud media de salida fue de 29,9 tokens en Q4_K_M y BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CWE exacta (test 400 CVE 2025) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-CTI-v2 GGUF (este) | 8,19 B | No especificada (ejemplo con 8.192) | 62,75 % (Q4_K_M) / 61,0 % (BF16) | Apache 2.0 | Hub: GGUF |
| Qwen3-8B-CTI-GGUF (Fractalyze, ajustado) | 8,19 B | No disponible | 55,25 % (BF16) | Apache 2.0 | Hub: GGUF; también valoraciones CVSS |
| Qwen3-8B original | 8,19 B | No disponible | 37,00 % (sin razonamiento) | Apache 2.0 | Hub: pesos originales y GGUF de terceros |
| Ajuste v1 del autor (no publicado como tal) | 8,19 B | No disponible | 58,50 % (Q4_K_M) | No disponible | Solo citado en la model card |

## Limitaciones y advertencias

- Tasa de error alta: más de una de cada tres respuestas CWE fue incorrecta en la propia prueba del autor (62,75 % de acierto). Revisar siempre cada etiqueta contra el catálogo CWE/NVD antes de usarla en producción.
- El uso declarado es defensivo; el modelo clasifica vulnerabilidades, no las explota ni genera exploits.
- Los resultados se obtuvieron con razonamiento activado y temperatura 0; los usos con otros ajustes o con razonamiento desactivado pueden degradar la precisión.
- Qué registro único (single-label) por descripción puede ser insuficiente cuando un CVE tiene varias CWE posibles.
- Solo inglés: las descripciones en otras lenguas no están cubiertas y es previsible un rendimiento inferior.
- El resultado de los ficheros y el test dependen de interacción LoRA→fusión en BF16; las métricas de Q8_0 no están publicadas.
- Licencia Apache 2.0 heredada de Qwen3-8B, con los deberes de atribución que apliquen; es un lanzamiento no oficial de Qwen.
- El autor advierte del peligro de sobreajuste a los datos de NVD: los datos vienen de NVD y 21.333 de los 40.000 registros son de 2024, por lo que el rendimiento en años futuros o en catálogos distintos no está validado.
- Se eliminaron duplicados exactos, subcadenas y copias cercanas, por lo que no se considera fuga de datos, pero solo se evaluó una vez cada modelo y la comparación con Qwen3-8B original no se hizo con ajustes idénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiwithdave/Qwen3-8B-CTI-v2-GGUF
- Repositorio relacionado (Fractalyze): https://huggingface.co/aiwithdave/Qwen3-8B-CTI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/stasvinokur/cve-and-cwe-dataset-1999-2025

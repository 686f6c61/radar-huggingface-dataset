# 13fragments/doc-decision-0.8b-GGUF

## Resumen

doc-decision-0.8b-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal doc-decision-0.8b, publicado por 13fragments. Se trata de un modelo especializado en triaje documental (pre-OCR y comprobaciones gruesas post-OCR) orientado a documentos historicos alemanes en escritura Kurrent y Fraktur, ademas de PDF modernos. El modelo base esta construido sobre la familia Qwen3.5, segun la etiqueta qwen3_5 de la model card, con 752.393.024 parametros totales y licencia Apache-2.0.

Su relevancia actual radica en que resuelve un problema muy concreto y costoso en digitalizacion de archivos: decidir, antes de lanzar un OCR caro, si una pagina esta en blanco, girada, duplicada o mal alineada, y enrutar correctamente el tipo de escritura. Al estar cuantizado en GGUF y acompanado de un proyector de vision en BF16, puede ejecutarse en CPU y en Apple Silicon de forma totalmente offline, lo que lo hace adecuado para pipelines de archivo sin GPU dedicada.

La distribucion incluye ficheros Q8_0 y Q4_K_M, con paridad medida frente a BF16 sobre 200 pruebas de validacion en 28 tareas. El autor recomienda Q8_0 por su paridad total (200/200) y menor latencia que Q4_K_M en ARM64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en la familia Qwen3.5, con torre de vision separada (mmproj) |
| Parametros totales | 752.393.024 (aprox. 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servidor usa `-c 12288` |
| Tipos de cuantizacion | Q8_0 (recomendada) y Q4_K_M; proyector de vision en BF16 |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text: combina un modelo de lenguaje de aproximadamente 0,8B parametros con una torre de vision que se distribuye como proyector separado (`mmproj-doc-decision-0.8b-bf16.gguf`, 207 MB en BF16). La model card etiqueta la base como qwen3_5, aunque no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

La innovacion principal no esta en la arquitectura sino en la especializacion de la tarea: el modelo esta entrenado para 28 tareas de triaje documental, incluyendo deteccion de paginas en blanco, orientacion en cuatro sentidos (0°, 90° horario, 180°, 90° antihorario), deteccion de dobles paginas (spreads), enrutado de escritura (Kurrent, Fraktur, moderna), deteccion de mobiliario de escaneo y comprobaciones post-OCR de bucles, repeticiones de pagina, desalineacion y omision de bloques. El autor reporta paridad de las cuantizaciones frente a PyTorch BF16 sobre 200 pruebas de validacion, con umbrales `T_noul = 0.7` y `T_choice = 0.8`.

## Capacidades

- Triaje pre-OCR de documentos: deteccion de paginas en blanco, orientacion en cuatro sentidos, spreads y mobiliario de escaneo.
- Enrutado de escritura historica: distingue Kurrent, Fraktur y layouts modernos.
- Analisis de imagenes de documento (image-text-to-text) mediante torre de vision.
- Comprobaciones gruesas post-OCR: bucles, paginas repetidas, alineacion incorrecta y omision de bloques importantes.
- Soporte de salida estructurada en JSON a traves del CLI `triage_docs.py` (`--json`).
- Capacidades multilingues limitadas a aleman e ingles.
- Ejecucion offline en CPU y Apple Silicon (Metal) mediante llama.cpp.
- No soporta prueba de OCR a nivel de linea (fuera de alcance declarado).

## Casos de uso

- Digitalizacion de archivos historicos: antes de lanzar un OCR especializado en Kurrent o Fraktur, el modelo clasifica cada pagina y descarta blancos y spreads, reduciendo el coste computacional del pipeline.
- Correccion de orientacion en escaneos masivos: detecta paginas giradas 90° o 180° y permite rotarlas automaticamente antes del OCR, evitando fallos de reconocimiento.
- Enrutado de modelos OCR: al distinguir entre escritura historica y moderna, permite enviar cada pagina al motor OCR adecuado (Kraken, Tesseract, etc.) en lugar de aplicar uno generico.
- Control de calidad post-OCR: detecta paginas repetidas, bucles y desalineaciones en el resultado OCR, marcando documentos para revision manual.
- Procesamiento en estaciones de trabajo sin GPU: al ejecutarse en CPU con llama.cpp y Q8_0, encaja en entornos de archivo con hardware modesto y requisito de confidencialidad offline.
- Integracion en LM Studio o llama-server: el modelo puede cargarse como servidor local y consumirse via API HTTP (`--server-url`), facilitando su inclusion en herramientas internas de catalogacion.
- Preprocesado en pipelines de preservacion digital: la salida JSON estructurada permite alimentar sistemas de gestion documental con metadatos de estado y tipo de pagina.

## Benchmarks y rendimiento

La model card proporciona datos de paridad de cuantizacion y latencia, no benchmarks academicos estandar (MMLU, HumanEval, etc.).

| Metrica | Q8_0 | Q4_K_M | BF16 referencia |
|---|---|---|---|
| Paridad 200 pruebas (28 tareas) | 200/200 (100,0%) | 199/200 (99,5%) | referencia |
| Diferencia media | 0,0032 | 0,0121 | 0,0000 |
| Tamano total | 1,02 GB | 0,74 GB | 1,71 GB |
| Latencia M1 Pro Metal (1q / 5q) | 1.220 ms / 3.388 ms | 1.251 ms / 3.457 ms | no disponible |
| Latencia M1 Pro CPU (1q / 5q) | 1.484 ms / 5.895 ms | 1.972 ms / 7.878 ms | no disponible |
| Latencia NVIDIA L40S | no disponible | no disponible | 278 ms (media 6,3 tareas) |

Dato adicional: el modelo base stock `ocr-decision-0.8b` en BF16 obtiene un macro score de 0,8335 frente a 0,9346 del modelo afinado. La tarea `fraktur_omit_2lines` obtiene 0,538 AUROC en BF16, lo que el autor situa fuera de alcance.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q8_0 ocupa 1,02 GB y Q4_K_M 0,74 GB; hay que sumar el proyector de vision BF16 de 207 MB, por lo que el total ronda 1,2 GB (Q8_0) o 0,95 GB (Q4_K_M).
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en memoria unificada de Apple Silicon.
- Ejecucion en CPU viable: latencias de 1,5 a 5,9 s por consulta en M1 Pro segun cuantizacion y numero de preguntas.
- GPU recomendadas para maxima velocidad: NVIDIA L40S (278 ms de referencia en BF16); A100 y H100 no estan documentadas pero son sobredimensionadas para este tamano.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, y el CLI `triage_docs.py` con autoarranque del servidor. Probado con llama.cpp 1.1.0-dev (commit c82b798).
- Contexto de servidor sugerido en el ejemplo: `-c 12288`.
- Throughput: no disponible de forma explicita; las latencias por consulta permiten estimar el rendimiento en lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doc-decision-0.8b-GGUF (este) | 0,75B | no disponible | Triaje documental historico, multimodal | Apache-2.0 | GGUF en HF, llama.cpp |
| ocr-decision-0.8b (stock) | 0,75B aprox. | no disponible | Triaje documental generico | no disponible | BF16 safetensors |
| Modelos OCR/VLM genericos (p. ej. Qwen2.5-VL, MiniCPM-V) | 2B-7B+ | 32k+ | Vision-lenguaje general | variable | safetensors, GGUF parcial |

No se dispone de datos publicados que permitan comparar este modelo con alternativas de la misma categoria en benchmarks estandar; la comparativa se limita al modelo stock del mismo autor, donde el afinado mejora el macro score de 0,8335 a 0,9346.

## Limitaciones y advertencias

- Fuera de alcance el OCR a nivel de linea: no debe usarse para detectar lineas omitidas o insertadas en manuscritos densos o broadsheets (AUROC 0,538 en `fraktur_omit_2lines`).
- Idiomas limitados a aleman e ingles; no se garantiza comportamiento en otras lenguas.
- Especializado en documentos historicos alemanes y layouts modernos; su rendimiento en otros dominios no esta documentado.
- Riesgo de alucinacion en tareas fuera de su distribucion de entrenamiento; las comprobaciones post-OCR son "gruesas", no sustitutivas de revision humana.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de las 200 pruebas de validacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La paridad de Q4_K_M es del 99,5%, por lo que en produccion con requisitos estrictos se recomienda Q8_0.
- Requiere cargar el proyector de vision `mmproj` de forma conjunta; sin el, el modelo no procesa imagenes.
- Probado unicamente con llama.cpp 1.1.0-dev (c82b798); otras versiones pueden presentar diferencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/doc-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/13fragments/doc-decision-0.8b
- Resultados de evaluacion: eval/RESULTS.md (en el repositorio)
- Procedencia: PROVENANCE.md y NOTICE (en el repositorio)
- CLI de triaje: triage_docs.py (en el repositorio)
- Coleccion "Historical German document triage": https://huggingface.co/collections/13fragments/historical-german-document-triage-6b0fdc785a162ae012005d7f
- Datos Pareto: eval/pareto_metrics.csv, eval/pareto_accuracy_vs_size.svg, eval/pareto_accuracy_vs_latency.svg (en el repositorio)

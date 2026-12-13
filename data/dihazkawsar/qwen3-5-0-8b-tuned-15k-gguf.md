# dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF

## Resumen

`qwen3.5-0.8b-tuned-15k-GGUF` es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo `dihazkawsar/qwen3.5-0.8b-tuned-15k`, un ajuste fino (SFT) sobre una base de la familia Qwen 3.5 con 752.393.024 parametros totales (aproximadamente 0,75 mil millones). Lo publica el usuario `dihazkawsar` bajo licencia Apache 2.0 y esta entrenado sobre el dataset `dihazkawsar/master-sft-15k-refined-v1`. El repositorio incluye tanto los pesos de texto en distintos niveles de cuantizacion como un proyector de vision (`mmproj`) que habilita entrada multimodal de imagenes.

El interes del repositorio no esta en el modelo base en si, sino en el trabajo de cuantizacion: cada variante ha pasado una "puerta anti-colapso" automatizada que descarta las cuantizaciones que degeneran en repeticiones o errores aritmeticos. El autor conserva ademas los tensores `token_embd` y `output` en `Q8_0` en las variantes de baja precision para preservar coherencia. Es, por tanto, un artefacto orientado a despliegue en hardware modesto (CPU, GPUs de consumo) con soporte de vision y razonamiento.

La relevancia practica es doble: por un lado demuestra un flujo de validacion de cuantizaciones reproducido en la model card con resultados por variante; por otro, ofrece un modelo pequeno con capacidades multimodales y de razonamiento que cabe en menos de 1 GB en `Q4_K_M` o `Q5_K_M`, ideal para prototipos locales y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; detalles internos no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, IQ1_M, IQ2_XXS, IQ2_M, Q2_K, IQ3_XS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (solo se conservan las que pasan la puerta anti-colapso: BF16, F16, Q3_K_M, Q4_K_M, Q5_K_M, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + `mmproj-BF16.gguf` / `mmproj-F16.gguf` (proyector de vision) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de aproximadamente 0,75 mil millones de parametros afinado mediante SFT sobre el dataset `dihazkawsar/master-sft-15k-refined-v1`, segun declara el autor. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; tampoco especifica innovaciones arquitectonicas concretas (atencion lineal, decodificacion especulativa, etc.). Los tags del repositorio indican capacidades de vision y razonamiento, y la presencia del fichero `mmproj` confirma que el modelo incorpora un torre de vision congelada en BF16 que se carga por separado.

El trabajo tecnico destacable del repositorio es el pipeline de cuantizacion: calibracion con imatrix, proteccion de los tensores de embedding y de salida en `Q8_0` para las variantes de baja precision, y una puerta de coherencia automatizada que evalua cada cuantizacion con el `mmproj-BF16.gguf` cargado. Las variantes que colapsan (repeticiones o errores aritmeticos como `3 * 7 + 5 = 21`) se marcan como descartadas y no se recomiendan. El autor conserva en el repositorio las variantes descartadas a efectos de trazabilidad, pero solo las marcadas como PASS son aptas para uso.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento de varios pasos (tag `reasoning`).
- Entrada multimodal de imagenes mediante el proyector `mmproj` (tag `vision`).
- Soporte de plantilla de chat Jinja (`--jinja` en `llama-server`), lo que habilita el formato de conversacion del modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite exponerlo mediante la API compatible de `llama-server`.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Tool calling / function calling: no disponible (no se documenta).
- Modo thinking explicito: no disponible (no se menciona en la model card).

## Casos de uso

- Prototipado local de asistentes conversacionales: con `Q4_K_M` (568,7 MB) o `Q5_K_M` (553,9 MB) el modelo cabe en CPU y en GPUs de consumo, permitiendo iterar sobre prompts y plantillas de chat sin coste de API.
- Descripcion de imagenes y VQA ligera: cargando `mmproj-BF16.gguf` junto al GGUF de texto se obtiene un pipeline multimodal de bajo coste para etiquetado, moderacion visual o extraccion de texto de capturas.
- Despliegue en dispositivos edge o entornos embebidos: `Q3_K_M` (508,6 MB) es la cuantizacion mas pequena que supera la puerta anti-colapso, adecuada para Raspberry Pi o mini-PC con RAM limitada.
- Servicio de inferencia compatible con OpenAI: `llama-server -hf ...:Q8_0 --jinja --port 8080` expone un endpoint HTTP que se puede integrar en aplicaciones existentes sin reescribir el cliente.
- Base para experimentos de SFT y evaluacion de cuantizaciones: el repositorio documenta el flujo de imatrix y la puerta de coherencia, util como referencia metodologica para quien cuantice modelos propios.
- Razonamiento aritmetico y tareas de logica sencilla: las variantes PASS mantienen coherencia en pruebas aritmeticas basicas, por lo que sirven para asistentes de calculo o tutoria educativa de baja complejidad.
- Generacion de texto en pipelines offline: al ser un GGUF de menos de 1 GB, se puede empaquetar en contenedores o binarios junto con `llama.cpp` para procesamiento por lotes sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta la puerta anti-colapso interna por cuantizacion:

| Cuantizacion | Tamano | Puerta anti-colapso | Observaciones |
|---|---:|---|---|
| BF16 | 1446,5 MB | PASS | 26 ok, uniq=12/16 |
| F16 | 1446,5 MB | PASS | 26 ok, uniq=12/16 |
| IQ1_M | 426,0 MB | Descartada | repetition_collapse (uniq=5/5) |
| IQ2_XXS | 437,9 MB | Descartada | repetition_collapse (uniq=10/109) |
| IQ2_M | 460,1 MB | Descartada | repetition_collapse (uniq=20/57) |
| Q2_K | 469,9 MB | Descartada | repetition_collapse (uniq=7/104) |
| IQ3_XS | 486,3 MB | Descartada | math_collapsed (`3 * 7 + 5 = 21`) |
| Q3_K_M | 508,6 MB | PASS | 26 ok, uniq=32/61 |
| IQ4_XS | 545,1 MB | Descartada | math_collapsed (`3 * 7 + 5 = 21`) |
| Q4_K_M | 568,7 MB | PASS | 26 ok, uniq=32/56 |
| Q5_K_M | 553,9 MB | PASS | 26 ok, uniq=12/16 |
| Q6_K | 600,6 MB | Descartada | math_collapsed (`3 * 7 + 5 = 21`) |
| Q8_0 | 774,2 MB | PASS | 26 ok, uniq=13/18 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,5 GB (`Q3_K_M`) y ~0,8 GB (`Q8_0`) para los pesos de texto; anadir ~0,2 GB si se carga el `mmproj` de vision.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en A100/H100 aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas y en muchas integradas; tambien en CPU pura.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. La model card documenta `llama-server -hf dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF:Q8_0 --jinja --port 8080` con autodescarga de texto y `mmproj`.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, idiomas, tool calling) que permitan una comparacion rigurosa con alternativas. A modo orientativo por tamano y categoria:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| `dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF` | 752 M | no disponible | Apache 2.0 | GGUF + mmproj | Vision y razonamiento; cuantizaciones validadas |
| Qwen2.5-0.5B / 1.5B (GGUF) | 0,5-1,5 B | 32k (tipico en la familia) | Apache 2.0 | GGUF | Sin vision en variantes pequenas |
| Llama 3.2 1B (GGUF) | 1,2 B | 128k | Llama 3.2 Community | GGUF | Vision solo en 11B |
| SmolLM2-1.7B (GGUF) | 1,7 B | 8k | Apache 2.0 | GGUF | Solo texto |

La comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano (752 M): capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de 7 B o superiores.
- Riesgo de alucinacion elevado en tareas abiertas y de conocimiento; conviene anclar respuestas con RAG o verificacion.
- Varias cuantizaciones del repositorio estan marcadas como colapsadas (IQ1_M, IQ2_XXS, IQ2_M, Q2_K, IQ3_XS, IQ4_XS, Q6_K); no deben usarse en produccion pese a estar publicadas.
- El autor no documenta idiomas soportados, longitud de contexto, ni presencia de tool calling; no se puede asumir su disponibilidad.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K); la unica validacion es la puerta anti-colapso interna del autor.
- El dataset de SFT (`master-sft-15k-refined-v1`) no esta descrito en la model card: se desconoce su composicion, posibles sesgos y calidad.
- Aunque la licencia es Apache 2.0, el modelo base Qwen 3.5 puede tener terminos adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- El soporte de vision depende de cargar el `mmproj` correcto; sin el, el modelo funciona solo como texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF
- Modelo base (SFT): https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k
- Dataset de entrenamiento: https://huggingface.co/datasets/dihazkawsar/master-sft-15k-refined-v1
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

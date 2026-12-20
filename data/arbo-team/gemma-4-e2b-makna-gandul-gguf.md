# arbo-team/gemma-4-e2b-makna-gandul-gguf

## Resumen

`arbo-team/gemma-4-e2b-makna-gandul-gguf` es un ajuste fino del modelo `google/gemma-4-E2B-it` publicado por el equipo arbo-team, especializado en la traducción y anotación de "makna gandul" (glosa interlineal en javanés de pesantren) de textos árabes clásicos, así como en el análisis gramatical (nahwu/i'rab) de obras de la tradición árabe-islamica, desde la Jurumiyah hasta la Mutammimah. El modelo se distribuye en formato GGUF cuantizado en Q4_K_M, pensado para su uso con `llama.cpp`.

El repositorio incluye tres variantes: una dedicada exclusivamente a makna gandul javanés de pesantren, y dos versiones multimodo (v4 y v5) para análisis nahwu. La versión v5, recomendada, cubre 1.197 frases de análisis gramatical abarcando desde la Jurumiyah hasta el capítulo final de la Mutammimah, con una pérdida de validación reportada de 0.2518. La relevancia del modelo radica en su nicho: ofrece una herramienta ligera (3.24 GB por fichero GGUF) para digitalización y traducción asistida de kitab kuning en entornos de pesantren, con soporte para árabe, javanés e indonesio.

El modelo se publica bajo licencia Gemma y declara compatibilidad con endpoints conversacionales. El tamaño del repositorio (17.2 GB) refleja la inclusión de los tres ficheros GGUF junto con otros artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-E2B-it`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (en los ficheros GGUF publicados) |
| Idiomas soportados | arabe (ar), javanes (jv), indonesio (id) |
| Licencia | Gemma |
| Formato de pesos | GGUF (safetensors como tag del repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-E2B-it` en la informacion proporcionada. El ajuste fino se ha realizado sobre ese modelo base y se distribuye exclusivamente en formato GGUF cuantizado en Q4_K_M para su ejecucion con `llama.cpp`.

El entrenamiento se ha orientado a dos tareas concretas: la generacion de makna gandul en javanes de pesantren a partir de matn arabe sin harakat, y el analisis nahwu/i'rab con distintos modos de operacion (`[MODE: FULL]` y `[MODE: PARSE]`). La version v5 se entreno con 1.197 frases de analisis gramatical, cubriendo desde la Jurumiyah hasta el capitulo final de la Mutammimah, e incluye materias adicionales como aqidah tanzih, fiqih muamalah/falak, hadis sanad y replay de makna gandul clasico. Se reporta una `val_loss` de 0.2518 para la version v5. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de makna gandul en javanes de pesantren a partir de matn arabe sin harakat (Mode 1, `[MODE: FULL]`).
- Traduccion al indonesio y analisis nahwu/i'rab a partir de matn arabe con harakat y makna gandul procedente de OCR (Mode 2, `[MODE: PARSE]`).
- Replay de makna gandul clasico mediante system prompt especifico (Mode 3).
- Cobertura gramatical amplia: jumlah ismiyyah y fi'liyyah, mubtada', khabar, idhofah, na'at-man'ut, athaf, taukid, badal, fa'il, na'ibul fa'il, maf'ul bih/muthlaq/li-ajlih/ma'ah, hal, tamyiz, nawasikh y awamil (`كان`, `إن`, `ظن`, huruf jar, nashab, jazm, syarat, `لا النافية للجنس`).
- Cobertura de `'Adad wa Ma'dud` (satuan, belasan 11-19, puluhan 20-90, ma'thuf 21-99, ratusan, ribuan, tahun/usia).
- Cobertura de capitulos avanzados de la Mutammimah: `الاشتغال`, `التنازع`, `الإغراء والتحذير`, `الاختصاص`, `الاستغاثة والندبة`, `التعجب`, `نعم وبئس`, `المعتل الآخر المجزوم بحذف حرف العلة`, `أسماء الأفعال`, `عمل المصدر والمشتقات`, `أفعل التفضيل`, `كم الخبرية والاستفهامية`, `الترخيم والتصغير`.
- Materias complementarias: aqidah tanzih, fiqih muamalah/falak, hadis sanad.
- Soporte conversacional y compatibilidad con endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de kitab kuning en pesantren: el modelo recibe matn arabe sin harakat (por ejemplo, procedente de OCR) y devuelve makna gandul en javanes, traduccion al indonesio y analisis nahwu en el mismo paso, lo que permite construir pipelines de transcripcion asistida de manuscritos clasicos.
- Generacion de makna gandul para material didactico: con el system prompt de kiai y el modo `[MODE: FULL]`, el modelo produce glosas interlineales que pueden revisarse y publicarse como apoyo docente en clases de nahwu.
- Analisis gramatical (i'rab) asistido: en modo `[MODE: PARSE]`, a partir de texto arabe con harakat y makna gandul previo, el modelo genera la traduccion al indonesio y el desglose nahwu, util para estudiantes que necesitan verificar su propio analisis.
- Integracion en pipeline OCR + Dual-TTS: segun la model card, la variante `gemma4_e2b_gandul_v3_q4_k_m.gguf` es la mas estable para pipelines que combinan OCR con sintesis de voz dual, lo que permite leer en voz alta el texto arabe y su glosa javanesa.
- Formacion de estudiantes de pesantren: el modelo cubre desde la Jurumiyah hasta la Mutammimah, por lo que puede usarse como tutor de refuerzo para practicar i'rab de fragmentos concretos y comprobar la correccion de las respuestas.
- Investigacion linguistica sobre javanes de pesantren: el modelo puede generar glosas consistentes sobre un corpus de matn arabe, facilitando estudios comparativos de terminologia y variantes de makna gandul.
- Despliegue en entornos con recursos limitados: al estar cuantizado en Q4_K_M (3.24 GB por fichero) y ser compatible con `llama.cpp`, puede ejecutarse en estaciones de trabajo modestas o en servidores sin GPU dedicada, algo relevante para instituciones con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la `val_loss` de la version v5 (`gemma4_e2b_nahwu_v5_q4_k_m.gguf`), con valor 0.2518.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros GGUF Q4_K_M ocupan 3.24 GB cada uno, por lo que un despliegue con `llama.cpp` requiere al menos esa cantidad de memoria mas el overhead del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no se especifica; el autor menciona como alternativa ligera para GPU de 2 GB el modelo `arbo-team/gemma-3-1b-makna-gandul-gguf` (Q6_K, 973 MB), lo que sugiere que el modelo de 3.24 GB no esta pensado para GPUs de 2 GB.
- Opciones de despliegue: `llama.cpp` (formato GGUF), endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `arbo-team/gemma-4-e2b-makna-gandul-gguf` | no disponible | no disponible | Gemma | GGUF (Q4_K_M) | Ajuste fino de `google/gemma-4-E2B-it` para makna gandul y nahwu; 3.24 GB por fichero |
| `arbo-team/gemma-3-1b-makna-gandul-gguf` | no disponible | no disponible | no disponible | GGUF (Q6_K) | Alternativa ligera (973 MB) para GPU de 2 GB, segun la model card del modelo principal |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Gemma | no disponible | Modelo base sobre el que se ha realizado el ajuste fino |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al tratarse de un ajuste fino sobre un modelo base Gemma, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se documenta en la model card; en tareas de analisis gramatical (i'rab) y traduccion de textos clasicos, conviene validar las salidas con un experto antes de su uso en produccion.
- Limitaciones de contexto o idioma: el modelo esta especializado en arabe, javanes e indonesio; no se documenta su comportamiento en otros idiomas. No se especifica la longitud de contexto soportada.
- Restricciones de licencia: licencia Gemma; deben respetarse los terminos de la licencia Gemma para uso comercial y redistribucion, que no se detallan en la informacion proporcionada.
- Caveats para produccion: el modelo se distribuye en GGUF Q4_K_M, por lo que la precision puede ser inferior a la de los pesos originales en safetensors; el autor recomienda la version v5 para los modos `[MODE: FULL]` y `[MODE: PARSE]`, y la variante `gandul_v3` para pipelines OCR + Dual-TTS. No se documentan tasas de error ni evaluaciones formales.
- El repositorio ocupa 17.2 GB, lo que incluye los tres ficheros GGUF (3.24 GB cada uno) y otros artefactos; conviene verificar el fichero descargado antes de su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Alternativa ligera: https://huggingface.co/arbo-team/gemma-3-1b-makna-gandul-gguf
- Dataset: https://huggingface.co/datasets/arbo-team/makna-gandul-jawa-pesantren

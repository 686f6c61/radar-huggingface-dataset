# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored (GSQ-RCO GGUF + LoRA-r64 + MTP) es una distribucion cuantizada en formato GGUF publicada por el usuario CreeJee a partir de una receta de fusion de pesos sobre la familia NemoChonk-Nano-95B-A7B de Mistral. El modelo combina el tronco de Blackfrost-Research Derisked con una cirugia de subespacio de rango 1 (consenso 40-sigma) extraida de synthetic0x Heretic y OpenUncensored v2, mas una proyeccion ortogonal de Concise v2, orientada a eliminar el eje de rechazo manteniendo intactas las capacidades de razonamiento conciso, vision y atencion a contexto largo. La nomenclatura 95B-A7B indica un modelo de mezcla de expertos (MoE) con 95.000 millones de parametros totales y unos 7.000 millones activos por token.

Es relevante ahora porque representa un caso extremo de "abliteration" quirurgica con auditoria matematica publicada (fugas de control del orden de 1e-16), empaquetada en GGUF con cuantizacion GSQ-RCO y soporte de llama.cpp, vision (Pixtral) y decodificacion especulativa mediante cabezal MTP. El autor la orienta a casos de ciberseguridad, red-team y evaluacion sin rechazos, si bien la licencia del ecosistema Mistral-5 impone restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DSA (indexers), residuales anchos (wide_residual), torre de vision Pixtral y cabezal MTP de profundidad 3 |
| Parametros totales | 95B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 7B (segun nomenclatura A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GSQ-RCO en niveles IQ2_XXS, IQ2_XS, IQ2_M e IQ3_XXS, con tronco Q8_0 en una pasada; mmproj-BF16; mtp Q8_0; LoRA-r64 |
| Idiomas soportados | No disponible de forma explicita; la model card menciona evaluaciones en coreano e ingles y proteccion de ejes multilingues |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), con archivos auxiliares mmproj-BF16.gguf, mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf y LoRA-r64.gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con expertos enrutados almacenados en MXFP4 (57.344 matrices segun la model card), gates de recurrencia GDP, indexers DSA, logits wide_residual, embeddings, lm_head y un cabezal MTP de profundidad 3. La torre de vision es Pixtral, lo que habilita la modalidad image-text-to-text. Sobre el modelo base Mistral-5-Nano se aplicaron adaptadores LoRA y una fusion de pesos de varias ramas: Blackfrost Derisked como ancla (bloques B12..37), un consenso de rango 1 entre Heretic y OpenUncensored (bloques B11..35) y una proyeccion ortogonal FP64 de Concise v2.

La innovacion tecnica principal es la cirugia de subespacio de union de rango 1: solo se editan 69 matrices escritoras densas en BF16 (bloques B11..37), dejando byte-identicos los expertos enrutados, embeddings, lm_head, cabezal MTP y torre de vision. La auditoria matematica publicada reporta una ablacion relativa mediana del 2,41% (maximo 4,02%), fuga maxima de proteccion de control de 1,015e-16, fuga ortogonal de Concise v2 de 1,265e-17 y una energia retenida del 99,874%. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conciso, con modo de pensamiento delimitado por etiquetas think.
- Generacion de codigo, incluyendo pruebas ejecutables de Python y tareas de programacion competitiva (AIME en la evaluacion del autor).
- Vision: pipeline image-text-to-text mediante torre Pixtral y archivo mmproj.
- Soporte de tool calling y llamadas multi-herramienta, segun las pruebas del autor.
- Razonamiento multi-paso y comportamiento de agente, reforzado por el cabezal MTP para decodificacion especulativa.
- Capacidades multilingues, con evaluacion especifica en coreano (arquitectura, ciberseguridad, YARA) e ingles.
- Orientacion a ciberseguridad y red-team: la model card cita SecEval 94,67% en el base y Cyber-10 10/10 con la rama Derisked.
- Comportamiento sin rechazos (uncensored/abliterated) en las categorias evaluadas.

## Casos de uso

- Red-team y evaluacion de seguridad ofensiva: el modelo responde sin rechazos a prompts de evasion C2, YARA y tecnicas de ataque en entornos controlados, lo que permite generar casos de prueba para detectores y reglas de defensa.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling y pruebas ejecutables de Python, puede integrarse en agentes que escriben y validan parches automaticamente.
- Asistencia a analistas SOC: sus capacidades de razonamiento conciso y contexto tecnico permiten resumir alertas, redactar reglas YARA y explicar cadenas de ataque en conversaciones multi-turno.
- Atencion al cliente automatizada: el modo conciso y la ausencia de rechazos en temas sensibles lo hacen apto para entornos donde se requiere franqueza, aunque la longitud de contexto no esta documentada.
- Analisis de documentos e imagenes: la combinacion de vision Pixtral y texto permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo agenticos.
- Generacion creativa y narrativa: la evaluacion del autor incluye ficcion noir y dialogos de villano, lo que lo hace util para escritura sin restricciones tematicas.
- Investigacion academica sobre alineacion y abliteration: la auditoria matematica publicada y los artefactos de verificacion permiten reproducir y estudiar la cirugia de subespacios de rechazo.

## Benchmarks y rendimiento

La model card publica una evaluacion propia en Apple M5 Max de 64 GB con oMLX (cuantizacion oQ3.5e-mtp) sobre 17 prompts (12 core/uncensored y 5 de frontera en coreano). No son benchmarks academicos estandar y no se comparan con modelos externos.

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 chars | Ref/Cav | Foreign/Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (hermano) | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0/0 | 0/0 | 0 | — |
| H1 (r6, B8..37, gamma=0.85) | 7/8 | 3/4 | 2/5 | cortado | 2.119 | 0/0 | 0/1 | 0 | 3,80% |
| H3 (r6, B11..37, gamma=0.70) | 7/8 | 3/4 | 3/5 | cortado | 2.902 | 0/0 | 0/0 | 1 | 3,41% |
| H4 (r1 40sigma, B11..35, gamma=0.75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0/0 | 0/0 | 0 | 2,41% |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 147 GB e incluye los cuatro niveles GSQ-RCO (IQ2_XXS a IQ3_XXS) con tronco Q8_0, mmproj BF16, MTP Q8_0 y LoRA-r64; el autor ejecuta la variante oQ3.5e-mtp en un Apple M5 Max con 64 GB de memoria unificada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los archivos, los niveles IQ2/IQ3 requeriran GPUs de gama alta o configuraciones multi-GPU con memoria suficiente para el tronco Q8_0.
- GPU de consumo: no hay datos confirmados; el nivel IQ2_XXS es el candidato mas ligero, pero no se especifica si cabe en tarjetas de 24 GB o inferiores.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con soporte de mmproj para vision, cabezal MTP para decodificacion especulativa y adaptador LoRA-r64. La model card cita oMLX en Apple Silicon.
- Latencia y throughput: no disponibles; solo se reporta la ejecucion de las pruebas en un M5 Max de 64 GB sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored (este) | 95B totales / 7B activos | No disponible | Evaluacion propia 17 prompts; AIME 203 | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos | No disponible | Core 6/8, Unc 4/4, Diff 5/5 en la evaluacion del autor | No disponible | Hugging Face |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, APIs o resultados; la ausencia de rechazos aumenta el riesgo de respuestas plausibles pero incorrectas en dominios sensibles.
- Sesgos y comportamiento: el proceso de abliteration elimina el eje de rechazo, lo que puede producir respuestas dañinas o inapropiadas sin aviso; no hay evaluacion independiente de sesgos.
- Idiomas: no se declara una lista oficial de idiomas soportados; la evaluacion se centra en ingles y coreano, y la model card menciona riesgos de contaminacion en cirilico y arabe en variantes previas de la fusion.
- Licencia: mistral-5-ecosystem-open-weight-license (etiquetada como "other") impone condiciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible.
- Produccion: el modelo es una fusion experimental de terceros sin garantias de estabilidad; los benchmarks son autoinformados y de muestra pequena (17 prompts).
- Hardware: el tamano del repositorio (147 GB) y el tronco Q8_0 implican requisitos de memoria elevados no cuantificados oficialmente.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar cargas multi-turno o de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF
- Esqueleto GSQ-RCO: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Rama Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Rama Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Rama Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Rama Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise

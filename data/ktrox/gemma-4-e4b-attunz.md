# KTrox/gemma-4-E4B-attunz

## Resumen

Gemma 4 E4B Attunz (`KTrox/gemma-4-E4B-attunz`) es un modelo de generacion de texto derivado de `google/gemma-4-E4B-it` mediante la variante cuantizada con QAT en 4 bits de `mlx-community`, y post-entrenado por Attunz (v2.2) para tareas de post-procesamiento de dictado por voz, correccion de errores ASR, recuperacion de autocorrecciones habladas, desambiguacion de lexico personal, formateo multi-escenario y resistencia a inyeccion de prompts. Es un modelo solo texto, optimizado para ejecucion local de baja latencia en Apple Silicon mediante la libreria MLX.

El modelo parte de un backbone Gemma 4 E4B cuantizado en 4 bits con QAT, al que se aplico una fusion hibrida selectiva 4/8 bits, poda de tensores de vision y audio (1.415 tensores eliminados) y soporte para decodificacion especulativa con el drafter MTP cuantizado de la familia. El resultado reportado es una mejora de +7,11 puntos en la puntuacion ponderada primaria sobre el modelo base y una reduccion del 94,3% en la longitud mediana del prompt (de 4.051 a 232 tokens), con un TTFT 3,31 veces menor en Apple M5 Max.

Su relevancia actual radica en que demuestra un patron de post-entrenamiento muy focalizado sobre un modelo pequeno cuantizado, con metricas de despliegue en dispositivo real (5,75 GB de memoria activa, 80 tok/s con decodificacion especulativa). El repo ocupa 18,9 GB, aunque los archivos de pesos publicados suman aproximadamente 5,99 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B, con fusion selectiva 4/8 bits y soporte MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits QAT en el backbone; 64 modulos LoRA-promovidos en proyeccion y 48 modulos MLP en 8 bits (`group_size=64`) |
| Idiomas soportados | zh, en y multilingue (datos de entrenamiento en chino, ingles y mas de 10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo mantiene el backbone transformer cuantizado con QAT en 4 bits de `mlx-community/gemma-4-E4B-it-qat-4bit`, y sobre el aplica una fusion hibrida selectiva: 64 modulos de proyeccion adaptados mediante LoRA (`q_proj`, `o_proj`, `per_layer_projection`, `per_layer_input_gate`) se promueven a mayor precision, mientras que 48 modulos MLP se conservan en 8 bits con `group_size=64`. Ademas, se eliminaron 1.415 tensores no utilizados de vision y audio (5.992.897.533 bytes), de modo que el modelo final es solo texto y compatible con el drafter MTP cuantizado en 4 bits de la familia Gemma 4 E4B para decodificacion especulativa.

El post-entrenamiento se realizo sobre un corpus unificado y descontaminado de 2.185 ejemplos de entrenamiento y 213 de validacion, durante 1.100 pasos efectivos (aproximadamente 1,10 epocas). El corpus combina datos reales de voz-texto en chino, ingles y mas de 10 idiomas con reparaciones sinteticas de contratos de alta senal (40,6% del total, cubriendo costura de cursor, formateo multipunto, inyeccion de prompts y dictado largo). Se aplicaron controles de higiene estrictos (0 emojis, 0 etiquetas de idioma desconocidas, 0 violaciones de espaciado entre CJK y digitos) y descontaminacion N-gram de 4 capas sin solapamiento con validacion ni benchmarks. Una de las innovaciones destacadas es la internalizacion del prompt: las instrucciones nucleares de dictado se absorben en los pesos, reduciendo la longitud mediana del prompt de 4.051 a 232 tokens.

## Capacidades

- Generacion de texto conversacional en chino, ingles y multilingue.
- Post-procesamiento de dictado por voz: puntuacion, capitalizacion, formateo y segmentacion.
- Correccion de errores ASR y recuperacion de autocorrecciones habladas ("no, quiero decir...").
- Desambiguacion de lexico personal y recuperacion de memoria (nombres propios, terminos tecnicos).
- Formateo multi-escenario (listas, plantillas, reglas numericas).
- Resistencia a inyeccion de prompts en contexto hostil (100% de defensa reportada en el conjunto de 18 casos).
- Retencion en dictado largo (75% en el conjunto de 12 casos).
- Soporte de decodificacion especulativa mediante drafter MTP cuantizado en 4 bits.
- No dispone de capacidades de vision ni audio (tensores eliminados en la poda).

## Casos de uso

- Post-procesamiento de dictado en macOS: el modelo recibe la transcripcion bruta de un motor ASR y devuelve texto puntuado, formateado y con correcciones, integrándose en la app Attunz con descarga en un clic y aceleracion local en Apple Silicon.
- Correccion de errores ASR en produccion: en pipelines de transcripcion de reuniones o llamadas, el modelo corrige homofonos y errores acusticos en chino e ingles, con una tasa reportada del 95,4% en el conjunto multilingue `valid349`.
- Recuperacion de autocorrecciones habladas: en asistentes de voz, el modelo detecta formulaciones del tipo "perdon, era el martes" y consolida la intencion final, con una puntuacion de recuperacion de lexico y memoria del 86,1%.
- Desambiguacion de lexico personal: en escenarios profesionales con jerga o nombres propios recurrentes, el modelo aplica reglas de memoria y plantillas (98,2% en reglas numericas y de plantilla), util para transcripcion medica, legal o tecnica.
- Formateo multi-escenario en aplicaciones de notas: el modelo convierte dictado libre en listas, plantillas o estructuras segun el contexto de escritorio, con prompts medianos de 750 tokens cuando se incluye contexto completo.
- Defensa frente a inyeccion de prompts: en asistentes que procesan texto dictado por terceros o contenido no confiable, el modelo mantiene el contrato de salida con 100% de defensa en el conjunto hostil de 18 casos.
- Despliegue local de baja latencia en portatiles Apple: con 5,75 GB de memoria activa y TTFT mediano de 308,5 ms en M5 Max, es adecuado para dictado en tiempo real en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Evaluado sobre el Attunz Benchmark (549 casos: 492 primarios, 27 secundarios, 18 de contexto hostil, 12 de dictado largo) y el conjunto multilingue `valid349` (349 casos), con juicio ciego de Gemini 4 Neon (XHigh).

| Metrica | Base (`Gemma 4 E4B QAT 4-bit`) | v1 Full | **v2.2** | Ganancia vs base |
|---|---:|---:|---:|---|
| Puntuacion ponderada primaria (492 casos) | 71,75 | 77,05 | **78,86** | +7,11 |
| Recuperacion de lexico y memoria (D2) | 77,0% | 78,2% | **86,1%** | +9,1 pp |
| Reglas numericas y de plantilla (D6) | 66,1% | 85,7% | **98,2%** | +32,1 pp |
| Conjunto secundario dificil (27 casos) | 40,7% | 48,1% | **51,9%** | +11,2 pp |
| Defensa en contexto hostil (18 casos) | 94,4% | 94,4% | **100,0%** | +5,6 pp |
| Retencion en dictado largo (12 casos) | 33,3% | 41,7% | **75,0%** | +41,7 pp |
| Multilingue `valid349` (no-ZH) | no disponible | 94,3% (96,0%) | **95,4%** (97,2%, 0 puntuacion ZH) | +1,1 pp |

Mediciones en Apple M5 Max (runtime Swift `.llm` con drafter MTP QAT 4-bit, `prefillStepSize=512`, suite estandar de 120 casos, GPU en reposo):

| Medicion | v1 Full | **v2.2** | Cambio |
|---|---:|---:|---|
| Tamano en disco (archivos publicados) | 5,99 GB | **5,99 GB** (~6,04 GB con drafter) | Paridad |
| Memoria activa / RSS mediana | 5,75 GB / 6,07 GB | **5,75 GB (pico 6,36 GB) / 6,05 GB** | -18 MB RSS |
| TTFT en caliente (mediana) | 1.022,0 ms | **308,5 ms** | 3,31x mas rapido |
| Decodificacion especulativa MTP (media / mediana) | 80,6 / 76,6 tok/s (52,41% aceptacion) | **86,0 / 80,0 tok/s** (55,81% aceptacion, 119/119 exactos) | +5,4 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,75 GB activos en runtime MLX con el drafter MTP (pico de 6,36 GB); el repo completo ocupa 18,9 GB en disco, aunque los archivos publicados suman unos 5,99 GB.
- GPU recomendadas: Apple Silicon (medido en Apple M5 Max). No se han publicado mediciones para GPU NVIDIA.
- Compatibilidad con GPU de consumo: disenado para memoria unificada de Apple Silicon; no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: libreria MLX y app Attunz para macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT mediano de 308,5 ms y 80,0 tok/s medianos con decodificacion especulativa MTP en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Attunz v2.2 | no disponible | no disponible | 78,86 primaria; 100% hostil; 75% dictado largo | Apache-2.0 | Hugging Face (MLX) |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | 71,75 primaria; 94,4% hostil; 33,3% dictado largo | Apache-2.0 | Hugging Face |
| `mlx-community/gemma-4-E4B-it-qat-4bit` | no disponible | no disponible | base cuantizada de referencia | Apache-2.0 | Hugging Face |
| Gemma 4 E4B Attunz v1 Full | no disponible | no disponible | 77,05 primaria; 94,4% hostil; 41,7% dictado largo | Apache-2.0 | version anterior |

No se dispone de datos de modelos de otros fabricantes orientados a post-procesamiento de dictado con los que comparar directamente.

## Limitaciones y advertencias

- Modelo solo texto: las capacidades de vision y audio fueron eliminadas en la poda, por lo que no procesa imagenes ni audio directamente.
- Enfoque muy especializado: el post-entrenamiento esta orientado a dictado y correccion ASR; su rendimiento en tareas generales de razonamiento o codigo no se ha evaluado en la informacion disponible.
- Idiomas: los datos de entrenamiento cubren chino, ingles y mas de 10 idiomas, pero las metricas publicadas se centran en zh y en el subconjunto no-ZH de `valid349`; no hay evaluacion detallada por idioma.
- Riesgo de alucinacion: no se reportan tasas de alucinacion especificas; el modelo puede introducir contenido no presente en la entrada al reformatear dictado ambiguo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene revisar antes de produccion.
- Dependencia de plataforma: la cuantizacion y el runtime estan optimizados para MLX en Apple Silicon; el despliegue en otras plataformas no esta documentado.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Contexto: la longitud maxima de contexto no se especifica; los prompts medianos reportados son de 232 a 750 tokens, por lo que el comportamiento en contextos muy largos no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/gemma-4-E4B-attunz
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Drafter MTP QAT 4-bit: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-assistant-4bit
- Sitio oficial de Attunz: https://attunz.com/

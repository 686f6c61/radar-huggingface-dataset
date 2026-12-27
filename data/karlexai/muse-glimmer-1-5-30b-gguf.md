# KarLexAI/Muse-Glimmer-1.5-30B-GGUF

## Resumen
Muse-Glimmer-1.5-30B-GGUF es la publicacion de cuantizaciones GGUF de baja precision del modelo meta-models/Muse-Glimmer-1.5-30B, elaborada por KarLexAI. Se trata de una familia de archivos de 2 bits (con mezcla interna de tipos de 2, 3 y 4 bits, al estilo de las dynamic quants de Unsloth) sobre un modelo denso de 30B con capacidad de vision, disenada para ejecucion local con llama.cpp.

El objetivo del autor es reducir la divergencia KL respecto al modelo original en BF16 hasta cifras de 0.0417-0.0650 (segun variante), sin aumentar el tamano ni el consumo de memoria frente a los archivos de Unsloth del mismo nombre. El modelo base incorpora razonamiento, modo conversacional y vision (pipeline image-text-to-text), lo que permite ejecutar tareas de razonamiento visual en hardware de consumo.

Es relevante ahora porque demuestra que las cuantizaciones de 2 bits con tecnicas guiadas por imatrix pueden acercarse al BF16 en tareas reales (precisions del 94-95 % en GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, 100 % en recuperacion de contexto largo hasta 128K) con archivos de 10,7-12,3 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capacidad de vision (el modelo base; arquitectura exacta no disponible) |
| Parametros totales | 27.854.794.240 segun metadatos del Hub (denominado "30B") |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens segun las pruebas del autor (configuracion de ejemplo: 32.768 tokens) |
| Tipos de cuantizacion | GGUF IQ2_XXS, IQ2_XS, IQ2_M (mezcla de 2, 3 y 4 bits por tensor, estilo "dynamic") |
| Idiomas soportados | No disponible en la model card; evaluado en ingles, chino, japones y frances |
| Licencia | Apache-2.0 (la insignia de la card menciona tambien una Usage Policy adicional) |
| Formato de pesos | GGUF (llama.cpp) + projector de vision `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de ~27,85 mil millones de parametros que soporta entrada multimodal de imagen y texto (pipeline `image-text-to-text`) y dispone de modo de razonamiento configurable ("reasoning effort"), usando etiquetas think en su plantilla de chat. La model card de esta cuantizacion no detalla la arquitectura del backbone, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o fases de refuerzo; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es la cuantizacion. KarLexAI aplica optimizacion guiada por imatrix para producir archivos KLX2 que, con exactamente los mismos tipos por tensor que los archivos de Unsloth del mismo nombre (mismo tamano y uso de memoria), logran mayor fidelidad al BF16: la divergencia KL media sobre 11 conjuntos de texto pasa de 0.0747 a 0.0650 en IQ2_XXS (-12,9 %), de 0.0545 a 0.0487 en IQ2_XS (-10,6 %) y de 0.0477 a 0.0417 en IQ2_M (-12,6 %). La mejora es consistente en 10 de 11 conjuntos (11 de 11 en IQ2_M); la excepcion es codigo Python en IQ2_XXS e IQ2_XS, donde Unsloth obtiene divergencias ligeramente inferiores.

## Capacidades
- Generacion de texto y modo conversacional multi-turno.
- Razonamiento explicito, controlable mediante "reasoning effort" en la plantilla de chat.
- Vision: comprension de imagenes, graficos (ChartQA), documentos (DocVQA) y texto en imagen (TextVQA) mediante el projector `mmproj`.
- Resolucion de problemas matematicos y razonamiento cuantitativo (GSM8K, MATH-500).
- Generacion y evaluacion de codigo (CRUXEval-O, conjunto de evaluacion de codigo Python).
- Tool calling y function calling (evaluado con BFCL v3 AST).
- Contexto largo: recuperacion de informacion con needle retrieval y seguimiento de variables a 32K, 64K y 128K tokens.
- Multilingue: evaluado en chino, japones y frances (traduccion/comprension), aunque la lista oficial de idiomas no esta disponible.
- Compatible con endpoints (`endpoints_compatible`) por el formato GGUF.

## Casos de uso
- Asistente local de razonamiento en estacion de trabajo: ejecutar el modelo IQ2_XS (~11,5 GB) con llama-server y un contexto de 32K para tareas de analisis, redaccion y resolucion matematica sin depender de la nube; su fidelidad al BF16 (KL 0.0487) permite obtener calidad cercana al modelo completo con recursos mucho menores.
- Analisis de documentos escaneados: con el projector mmproj en BF16, el modelo atiende preguntas sobre informes y tablas (DocVQA 94-97 % segun cuantizacion); util en oficinas legales o financieras locales donde no se pueden subir documentos a terceros.
- Agentes con tool calling: el soporte de function calling (BFCL v3 AST ~90-92 %) permite integrar el modelo en pipelines de automatizacion con acceso a busqueda, bases de datos o API internas mediante la plantilla de chat de llama.cpp.
- Revisión y generación de código asistida en local: el modelo se evaluo en CRUXEval-O (ejecucion de codigo Python) y funciona con llama.cpp integrado en editores; la divergencia en codigo indica una degradacion minima en IQ2_M (0.0269).
- Razonamiento sobre contextos largos: las pruebas de needle retrieval y variable tracking dan 100 % a 32K, 64K y 128K, lo que habilita resumen y preguntas sobre libros o registros extensos (se usaron libros de 32K tokens en la evaluacion KL).
- Despliegue en entornos con memoria limitada: las variantes de 10,7-12,3 GB permiten servir un modelo de 30B con vision en GPUs de 16 GB o en sistemas host con RAM suficiente, evitando el coste de una A100 o H100.
- Traduccion y atencion multilingue: hay evaluacion en chino, japones y frances para textos y chat; aunque la tarjeta no lista idiomas, la cobertura de esos conjuntos hace viable asistencia multilingue basica en produccion.

## Benchmarks y rendimiento
Resultados de tareas medidos por el autor (mayor es mejor), comparando BF16 frente a las variantes KLX2 y las de Unsloth del mismo tamano:

| Archivo | Accuracy | Tool calling | Contexto largo | Vision |
|---|---|---|---|---|
| BF16 | 95,50 | 91,25 | 100,00 | 79,07 |
| KLX2-IQ2_XXS / UD-IQ2_XXS | 94,00 / 94,33 | 90,50 / 91,00 | 100,00 / 100,00 | 79,65 / 79,28 |
| KLX2-IQ2_XS / UD-IQ2_XS | 94,58 / 94,33 | 92,25 / 91,25 | 100,00 / 100,00 | 79,72 / 79,64 |
| KLX2-IQ2_M / UD-IQ2_M | 95,25 / 95,00 | 90,75 / 90,75 | 100,00 / 100,00 | 77,94 / 79,62 |

Divergencia KL media frente a BF16 (menor es mejor):

| Archivo | Tamano | KLX2 | Unsloth equiv. |
|---|---|---|---|
| IQ2_XXS | 10,74 GB | 0,0650 | 0,0747 |
| IQ2_XS | 11,51 GB | 0,0487 | 0,0545 |
| IQ2_M | 12,25 GB | 0,0417 | 0,0477 |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K por separado; la metrica "Accuracy" agregada combina GSM8K, MATH-500, CRUXEval-O y MMLU-Pro (75 preguntas cada uno). La diferencia mayor frente a Unsloth es en vision para IQ2_M (-1,68 puntos, principalmente DocVQA: 94,15 frente a 97,53), no significativa al 95 %.

## Requisitos de hardware
- VRAM estimada: 10,74 GB (IQ2_XXS), 11,51 GB (IQ2_XS) y 12,25 GB (IQ2_M) solo para pesos; sumar ~1-2 GB para overhead de llama.cpp y la cache KV segun contexto.
- El projector de vision `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` anade una cantidad no especificada de memoria (es un archivo BF16 aparte).
- Cabe en GPU de consumo: RTX 4090 (24 GB) y RTX 3090 (24 GB) con holgura; puede caber en GPU de 16 GB con contexto reducido; en 12 GB solo IQ2_XXS con contexto muy corto.
- Opciones de despliegue: llama.cpp (`llama-server`), compatible con endpoints OpenAI; el repo esta marcado como `endpoints_compatible`. No se documentan otras herramientas (vLLM, Ollama, TGI).
- Ajustes recomendados: `-ngl 99 -c 32768 --jinja`, con `--mmproj` si se usan imagenes.
- El autor indica que la vision requiere un build de llama.cpp de diciembre de 2026 (commits probados: `59b716523` y `18e1bd7e5`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-KLX2 (este repo) | 27,85B denso | 128K | KL 0.0417-0.0650; Accuracy 94,00-95,25 | Apache-2.0 | GGUF |
| Muse-Glimmer-1.5-30B Unsloth Dynamic (referencia) | 27,85B denso | 128K | KL 0.0477-0.0747; Accuracy 94,33-95,00 | Apache-2.0 (segun modelo base) | GGUF |
| Muse-Glimmer-1.5-30B BF16 (modelo base) | 27,85B denso | 128K | Accuracy 95,50; KL referencia | Apache-2.0 | BF16 |

No se dispone de datos de otros modelos de 30B con vision en la informacion proporcionada.

## Limitaciones y advertencias
- Las cuantizaciones de 2 bits introducen divergencia respecto al BF16: la mayor incertidumbre aparece en chat multilingue (KL 0.0923-0.1448) y en texto web/Wikipedia; en codigo, las variantes IQ2_XXS e IQ2_XS son ligeramente peores que las de Unsloth.
- En vision, IQ2_M pierde 1,68 puntos frente a Unsloth, concentrado en DocVQA (94,15 frente a 97,53), lo relevante para extraccion de datos de documentos.
- El modelo puede razonar brevemente antes de responder; las pruebas con vision y contexto largo tuvieron que limitar el presupuesto de tokens (2.048 y 1.024) y usar razonamiento "low".
- Riesgo de alucinacion no medido en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- La lista oficial de idiomas no esta publicada; la evaluacion multilingue cubre solo chino, japones y frances.
- La insignia de la card indica "Apache-2.0 + Usage Policy": conviene revisar si el modelo base impone condiciones adicionales de uso antes de un despliegue comercial.
- Requiere un build reciente de llama.cpp (diciembre de 2026) para la ruta de vision; versiones anteriores pueden no cargar el projector.
- La medicion de KL cubre la eleccion de texto, no la variabilidad entre ejecuciones, segun el propio autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Archivo KLX2-IQ2_XXS: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-KLX2-IQ2_XXS.gguf
- Archivo KLX2-IQ2_XS: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-KLX2-IQ2_XS.gguf
- Archivo KLX2-IQ2_M: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-KLX2-IQ2_M.gguf

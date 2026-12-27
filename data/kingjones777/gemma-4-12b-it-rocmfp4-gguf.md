# kingjones777/Gemma-4-12B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-12B-it-ROCmFP4-GGUF es un conjunto de cuantizaciones GGUF de 4 y 8 bits del modelo multimodal `google/gemma-4-12b-it`, publicadas por el usuario kingjones777 para GPUs AMD con arquitectura RDNA3.5 (gfx1151, Strix Halo, Ryzen AI MAX+ 395). El repositorio ofrece cinco variantes de pesos con formatos propietarios ROCmFP4 y ROCmFPX, acompañadas de un proyector multimodal (`mmproj-BF16.gguf`) y una cabeza de borrador MTP (`mtp-gemma-4-12b-it-Q8_0.gguf`) para decodificación especulativa.

La relevancia de esta publicación radica en que los tipos de tensor ROCmFP4 (4,25 y 4,5 bits por peso) y ROCmFPX (6 y 8 bits) no existen en llama.cpp mainline: requieren un fork específico, ROCmFPX, para cargarse. Con 11.907.350.576 parámetros en los metadatos del Hub y un tamaño de repositorio de 50,3 GB, el modelo base es un transformador multimodal de 12B con vocabulario de 262.144 tokens y embeddings atados (`tie_word_embeddings: true`), lo que condiciona el diseño de las cuantizaciones.

La ficha se centra en las características técnicas documentadas por el autor: precisiones por archivo, rendimiento medido en un Strix Halo de 128 GB con ROCm 7.2.4, y las advertencias de compatibilidad con el fork ROCmFPX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); no se detalla la topología interna en la información disponible |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en las mediciones realizadas por el autor; no se especifica el máximo soportado por el modelo base |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits y 4,5 bits por peso), ROCmFPX 6 y 8 bits, Q4_0, Q6_K, Q8_0, BF16/FP32 (proyector) |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (variantes ROCmFP4 y ROCmFPX); mmproj en BF16/FP32; MTP draft head en Q8_0 |

Detalle de las cinco variantes incluidas en el repositorio:

| Archivo | Cuantización | BPW medio | Tamaño | Decode (sin draft) |
|---|---|---:|---:|---:|
| `gemma-4-12b-it-Q4_0_ROCMFP4_COHERENT.gguf` | 4 bits | 4,68 | 6,50 GiB (6,96 GB) | 26,95 t/s |
| `gemma-4-12b-it-Q4_0_ROCMFP4_FAST_COHERENT.gguf` | 4 bits | 4,45 | 6,18 GiB (6,62 GB) | 26,56 t/s |
| `gemma-4-12b-it-Q6_0_ROCMFPX_AGENT.gguf` | Mixta 6-8 bits | 7,52 | 10,43 GiB (11,19 GB) | 17,54 t/s |
| `gemma-4-12b-it-Q8_0_ROCMFPX.gguf` | 8 bits | 8,27 | 11,48 GiB (12,31 GB) | 16,39 t/s |
| `gemma-4-12b-it-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits | 8,41 | 11,67 GiB (12,51 GB) | 15,92 t/s |

## Arquitectura y entrenamiento

La información disponible corresponde a una cuantización derivada de `google/gemma-4-12b-it`; no se documentan en el repositorio los detalles de arquitectura interna, número de capas, dimensión de atención ni el proceso de entrenamiento (dataset, número de tokens, RLHF o DPO) del modelo base. Los datos estructurales que sí aparecen en la model card son: `n_embd` de 3840, vocabulario de 262.144 tokens, embeddings de entrada y salida atados (`tie_word_embeddings: true`, sin tensor `output.weight`) y pipeline `image-text-to-text` con proyector multimodal incluido.

Las innovaciones técnicas destacadas pertenecen a la capa de cuantización y al runtime:

- **ROCmFP4**: formato de 4 bits específico para GPUs AMD, con 4,25 bits por peso (una escala por cada 32 pesos) o 4,5 bits por peso (dos escalas por cada 32 pesos). Se aplica a capas feed-forward y de atención, mientras que la embedding de entrada se mantiene en Q6_K (6,56 bits) para proteger el head de salida al estar atado.
- **ROCmFPX**: formatos de 6 y 8 bits (6,5 y 8,25 bits por peso) aplicados igualmente a feed-forward y atención, con embedding en Q8_0.
- **Normas y escalas en FP32** en todas las variantes.
- **Cabeza MTP (Multi-Token Prediction)** como borrador para decodificación especulativa, con una ganancia anunciada de 1,46× sobre la decodificación sin draft.

Todas las variantes requieren un binario compatible con ROCmFPX; no cargan en llama.cpp mainline.

## Capacidades

- Generación de texto conversacional en modo instruct (`-it`) y multimodalidad image-text-to-text mediante el proyector BF16 incluido.
- Razonamiento explícito: el modelo es un "reasoner" y devuelve habitualmente la respuesta dentro del campo `reasoning_content` con `content` vacío, según la medición del autor. Los harness de evaluación que solo leen `content` puntúan como fallo respuestas correctas.
- Tool calling / function calling: verificado en trayectorias MTP con decodificación especulativa activa sobre el fork oficial ROCmFPX (24-31 tok/s con salida coherente y tool calling funcional).
- Decodificación especulativa mediante una cabeza MTP separada (`mtp-gemma-4-12b-it-Q8_0.gguf`, Q8_0, 0,45 GB).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento visible: sí, mediante `reasoning_content`, aunque la model card no documenta etiquetas think literales.

## Casos de uso

- Ejecución local en equipos con APU AMD Strix Halo (Ryzen AI MAX+ 395, 128 GB): las variantes de 4 bits (6,18-6,50 GiB) caben holgadamente en la memoria unificada y ofrecen ~27 tok/s en decodificación, adecuadas para asistentes conversacionales locales sin GPU discreta.
- Asistentes conversacionales con contexto de 4096 tokens: el modelo puede mantener diálogos multi-turno dentro de esa ventana, con el caveat de que se debe leer `reasoning_content` además de `content` en la integración.
- Pipelines de agentes y tool calling: la variante `Q6_0_ROCMFPX_AGENT` (etiquetada AGENT) y la `Q8_0_ROCMFPX_AGENT` están diseñadas para este escenario, con cuantización más agresiva en atención y feed-forward y embedding en Q8_0; el autor confirma tool calling operativo con la cabeza MTP.
- Procesamiento multimodal de imágenes y texto (documentos, capturas, descripciones): el proyector `mmproj-BF16.gguf` permite pasar imágenes y texto al modelo, aprovechando la ventana de 4096 tokens para consultas acotadas.
- Evaluación de cuantizaciones y benchmarking en hardware AMD RDNA3.5: el repositorio incluye mediciones robustas (12 muestras en las variantes de 4 bits) y verificación de integridad por tamaño en disco, útil como referencia para comparar rendimiento de tipos ROCmFP4 y ROCmFPX.
- Investigación sobre decodificación especulativa con MTP: la cabeza borrador Q8_0 y las instrucciones de compilación del fork oficial permiten reproducir el speedup de 1,46× y estudiar el comportamiento del runtime en gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u similares) en la información disponible. El autor sí documenta mediciones de corrección y throughput en un Ryzen AI MAX+ 395 (Strix Halo, 128 GB, ROCm 7.2.4), con `-ngl 999`, `-c 4096`, `-fa on`, `-fit off`, `-np 1`, generaciones de 300 tokens y sin cabeza de borrador:

| Cuantización | Corrección (3/3) | Decode mediano | Muestras |
|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 3/3 | 26,95 t/s | 12 |
| Q4_0_ROCMFP4_FAST_COHERENT | 3/3 | 26,56 t/s | 12 |
| Q6_0_ROCMFPX_AGENT | 3/3 | 17,54 t/s | 12 |
| Q8_0_ROCMFPX | 3/3 | 16,39 t/s | 5 |
| Q8_0_ROCMFPX_AGENT | 3/3 | 15,92 t/s | 5 |

La corrección se evaluó con tres preguntas: `17×23 → 391`, capital de Japón → `Tokyo` y días de 2024 → `366`, comprobando contenido más razonamiento y registrando `finish_reason`. Con la cabeza MTP activa en el fork oficial ROCmFPX se reportan 24-31 tok/s con salida coherente y tool calling funcional. No hay datos comparativos frente a otras cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M) en esta información.

## Requisitos de hardware

- VRAM/memoria necesaria: entre 6,62 GB (4 bits FAST_COHERENT) y 12,51 GB (Q8_0 AGENT), más 0,18 GB del proyector multimodal y 0,45 GB de la cabeza MTP si se activa. En sistemas con memoria unificada (Strix Halo) la carga reside en la RAM de la APU.
- GPU objetivo: AMD RDNA3.5, específicamente gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). No se documenta soporte para NVIDIA ni para otras arquitecturas AMD; ROCmFP4 y ROCmFPX son formatos específicos de AMD.
- Encaje en GPU de consumo: en gfx1151 sí; las variantes de 4 bits (6,18-6,50 GiB) caben sin dificultad en 128 GB de memoria unificada. No hay datos de rendimiento en otras GPUs de consumo (RTX 4090, RX 7900 XTX, etc.).
- Opciones de despliegue: llama.cpp con fork ROCmFPX (recomendado el repositorio oficial `https://github.com/ROCmFPX/ROCmFPX.git`); el repo incluye tags `endpoints_compatible`, pero no se detalla una configuración de servidor. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: decodificación de 15,92-26,95 tok/s según cuantización sin draft, y 24-31 tok/s con MTP activo en el fork oficial. La medición de 4 bits se hizo con 12 muestras por variante; las de 8 bits, con 5, porque una única muestra baja se absorbe en la mediana.
- Requisitos de compilación: la línea legacy `charlie12345/ROCmFPX` presenta cinco bugs encadenados en la ruta `draft-mtp` (reportados en Windows 11 / gfx1151 / HIP SDK 7.2, terminando en un desajuste de anchura de fila en el buffer de embedding del borrador). La solución es compilar el repositorio oficial ROCmFPX; la línea legacy en Linux no se ve afectada según la model card. Existe el parche PR #109 para la línea legacy.

## Comparativa con modelos similares

No se dispone en la información proporcionada de mediciones de modelos comparables (cuantizaciones estándar del mismo Gemma-4-12B-it en llama.cpp mainline, ni modelos de 12B de otros fabricantes). Los datos de referencia disponibles son únicamente las cinco variantes internas de este repositorio:

| Aspecto | ROCmFP4 COHERENT (4b) | ROCmFP4 FAST (4b) | ROCmFPX AGENT (6-8b mixta) | ROCmFPX (8b) | ROCmFPX AGENT (8b) |
|---|---|---|---|---|---|
| BPW | 4,68 | 4,45 | 7,52 | 8,27 | 8,41 |
| Tamaño (GiB) | 6,50 | 6,18 | 10,43 | 11,48 | 11,67 |
| Decode (t/s) | 26,95 | 26,56 | 17,54 | 16,39 | 15,92 |
| Embedding | q6_K | q6_K | q8_0 | q8_0 | q8_0 |
| Uso sugerido | Equilibrio calidad-velocidad | Máxima velocidad en 4 bits | Agentes / tool calling con más precisión | Máxima calidad 8 bits | Agentes a 8 bits |

## Limitaciones y advertencias

- **Compatibilidad restringida**: los tipos ROCmFP4 y ROCmFPX no existen en llama.cpp mainline; sin un binario ROCmFPX no se pueden cargar los tensores. Solo están orientados a GPUs AMD gfx1151.
- **Etiquetas de precisión incorrectas en el Hub**: el propio autor advierte que Hugging Face no reconoce estos tipos de tensor y puede mostrar un número distinto al real; la tabla del repositorio se leyó de las cabeceras de los archivos.
- **Embeddings atados**: al no existir tensor `output.weight`, `--output-tensor-type` no tiene efecto y solo `--token-embedding-type` protege el head. Por eso la variante de 4 bits queda en 4,68 BPW en lugar de ~4,0.
- **Roles de razonamiento**: el modelo devuelve respuestas en `reasoning_content` con `content` potencialmente vacío; el harness debe leer ambos campos o puntuará como fallos respuestas correctas.
- **Bug de `draft-mtp` en la línea legacy**: afecta a Windows 11 con gfx1151 y HIP SDK 7.2 (cinco bugs encadenados). Requiere compilar el fork oficial ROCmFPX o aplicar el PR #109; no consta afectación en Linux sobre esa rama.
- **Licencia Gemma**: el uso comercial está sujeto a los términos de uso de Gemma, que incluyen condiciones y avisos de uso aceptable; debe revisarse antes de desplegar en producción.
- **Contexto**: las mediciones se realizaron con 4096 tokens; no se documenta el máximo real soportado por el modelo base ni su comportamiento con ventanas mayores.
- **Idiomas**: no se especifican los idiomas soportados ni la calidad por idioma.
- **Riesgo de alucinación y sesgos**: no hay información documentada en el repositorio; el modelo es un derivado de `google/gemma-4-12b-it` y hereda los sesgos y limitaciones de ese modelo base.
- **Integridad de archivos**: las variantes Q8_0 se midieron con 5 muestras en lugar de 12; el autor indica además que el delta constante de ~0,0075 MiB por archivo corresponde a la cabecera y que un delta variable sería señal de escritura truncada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Gemma-4-12B-it-ROCmFP4-GGUF
- Modelo base: google/gemma-4-12b-it (referenciado en los metadatos del repo; no se enlaza con URL en la información disponible)
- Fork ROCmFPX oficial: https://github.com/ROCmFPX/ROCmFPX.git
- Parche para la línea legacy: https://github.com/charlie12345/ROCmFPX/pull/109
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.

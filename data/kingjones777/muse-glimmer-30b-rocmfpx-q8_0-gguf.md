# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF es una cuantización de 8 bits en formato ROCmFPX del modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models), publicada por el usuario kingjones777 para hardware AMD Strix Halo (gfx1151). ROCmFPX es un formato de tensores propio del fork de llama.cpp desarrollado por el equipo de ROCmFPX, que añade tipos de cuantización ROCmFP4/ROCmFPX orientados a GPUs AMD con memoria unificada, como el Ryzen AI Max+ 395 con Radeon 8060S.

El modelo base es un modelo de imagen-texto a texto con alrededor de 27.850 millones de parámetros según los metadatos del Hub, contexto configurable hasta 131.072 tokens, soporte de tool calling, modo de razonamiento (thinking) y decodificación especulativa mediante un cabezal DFlash. Esta cuantización concreta pesa 26,85 GiB (8,28 bits por peso efectivos) y está pensada para ejecutarse íntegramente en memoria unificada de 128 GB, no en GPUs discretas convencionales.

Su relevancia radica en que permite ejecutar un modelo de ~28B con visión y contexto de 128K en un mini-PC con APU AMD, algo que requiere un runtime modificado: ni llama.cpp estándar ni el ROCmFPX upstream cargan este archivo sin el parche de arquitectura `muse-glimmer`. El autor distribuye ese parche completo (grafo de texto, proyector de visión y parser de chat) y un motor de inferencia propio, Super Roc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (arquitectura `muse-glimmer`, no soportada en llama.cpp upstream); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado y medido en Super Roc) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ggml ftype 111), 8,28 BPW efectivos; familia con ROCmFP4-FAST (ftype 103), ROCmFP4-STRIX (105) y Q8_0_ROCMFPX_AGENT (115) |
| Idiomas soportados | Inglés (según metadatos del Hub) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF (26,85 GiB; repo de 32,7 GB), más proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B emplea una arquitectura denominada `muse-glimmer`, que no forma parte de las arquitecturas soportadas por llama.cpp upstream. Según la model card, ejecutarlo de extremo a extremo requiere tres piezas independientes: el grafo de texto, el proyector de visión y el parser de chat, todas incluidas en el parche `patches/muse-glimmer-complete.patch` (20 archivos, 81.968 bytes) que el autor publica en su fork de ROCmFPX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización se realizó desde el GGUF en BF16 del modelo base (55.725.514.112 bytes, revisión `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`), no como recuantización de un archivo menor. La cabeza de salida y los embeddings de tokens se fijaron explícitamente en q8_0. La decodificación especulativa utiliza un cabezal DFlash (no MTP), con una longitud de aceptación medida de 2,65 tokens en código para esta variante de 8 bits. El proyector de visión se construye en BF16 en la etapa 2 del parche y requiere desactivar flash attention (`-fa off`) para funcionar.

## Capacidades

- Generación de texto conversacional en inglés, con parser de chat limpio (sin fugas de tokens de control).
- Razonamiento con modo thinking activable por petición mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo.
- Tool calling / function calling: medido en 1/8 llamadas en modo requerido y 0/8 en modo automático sobre el conjunto de prueba del autor.
- Capacidades de visión (pipeline image-text-to-text): verificación de colocación de imagen 256×256 superada con `-fa off`; no obstante, la build de Super Roc 0.20.2 reporta visión no soportada, por lo que el soporte depende del runtime.
- Decodificación especulativa con cabezal DFlash: 11,31 tok/s en prosa frente a 7,48 tok/s sin cabezal.
- Contexto largo de 131.072 tokens con caché de prompt (4.864 de 4.896 tokens reutilizados en el segundo turno).
- Multilingüe: solo inglés según los metadatos; no hay evidencia de otros idiomas.

## Casos de uso

- Asistente local de código en un Ryzen AI Max+ 395: el modelo genera código a 7,4 tok/s (media de dos prompts) con 26,85 GiB en memoria unificada y contexto de 128K, adecuado para editar repositorios completos sin salir del equipo.
- Atención al cliente automatizada en local: el contexto de 131.072 tokens y el parser de chat limpio permiten conversaciones multi-turno largas con historial extenso, con caché de prompt que reutiliza casi todo el prefijo entre turnos.
- Automatización con tool calling: el soporte de function calling (1/8 llamadas en modo requerido) permite integrarlo en flujos de agentes que consultan APIs o bases de datos, aunque la tasa de llamadas correctas exige validación en producción.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con proyector BF16 permite describir o extraer información de capturas y diagramas, siempre que el runtime active visión y se use `-fa off`.
- Razonamiento multi-paso con modo thinking: activable por petición, útil para tareas de planificación o matemáticas donde se prioriza exactitud sobre latencia.
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en un equipo con 128 GB de memoria unificada, los datos no salen de la máquina, lo que encaja en entornos sanitarios, legales o industriales.
- Investigación sobre cuantización ROCmFPX: la familia de archivos (4 y 8 bits, con y sin cabezal agente) permite comparar precisión y velocidad en gfx1151, con métricas publicadas de BPW, throughput y longitud de aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de inferencia propias en hardware AMD Ryzen AI Max+ 395 (128 GB, Radeon 8060S, gfx1151), Super Roc 0.20.2, una petición a la vez, medidas el 2026-11-24:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 19 s |
| Prompt processing (p1k) | 247,1 tok/s |
| Prompt processing (p8k) | 257,8 tok/s |
| Generación (p1k) | 6,76 tok/s |
| Generación (p8k) | 5,68 tok/s |
| Generación de código | 7,4 tok/s (media de 2 prompts) |
| Decode sin cabezal (mediana de 3) | 7,48 tok/s (7,54 / 7,48 / 7,35) |
| Decode con DFlash, prosa | 11,31 tok/s |
| Aceptación especulativa (código) | 2,65 tokens |
| Tool calls (requerido / auto) | 1/8 / 0/8 |
| Caché de prompt turno 2 | 4864 / 4896 tokens |
| Contexto cargado | 131.072 tokens |
| Corrección | 3/3 (391 / Tokyo / 366) |
| Visión (256×256) | superada, requiere `-fa off` |

Comparativa interna de la familia (métricas del autor):

| Build | ftype | Tamano | BPW | Prosa (tok/s) | Code-transform (tok/s) | Aceptación (código) |
|---|---|---|---|---|---|---|
| ROCmFP4-FAST | 103 | 13,80 GiB | 4,25 | 15,07 | 39,35 | 7,12 |
| ROCmFP4-STRIX | 105 | 14,17 GiB | 4,39 | 14,96 | 37,55 | 6,80 |
| Q8_0_ROCMFPX | 111 | 26,85 GiB | 8,28 | 11,31 | — | 2,65 |
| Q8_0_ROCMFPX_AGENT | 115 | 27,23 GiB | 8,39 | 11,27 | — | 2,51 |

## Requisitos de hardware

- VRAM/memoria: 26,85 GiB para los pesos Q8_0 más el proyector mmproj en BF16 y la caché KV para 131.072 tokens; el autor lo ejecuta en 128 GB de memoria unificada. No hay datos de consumo exacto de caché KV.
- GPU objetivo: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151, Strix Halo). No está pensado para GPUs NVIDIA ni para GPUs AMD discretas sin ROCmFPX.
- GPU de consumo: no cabe en GPUs consumer convencionales de 24 GB en esta cuantización de 8 bits; las variantes ROCmFP4 (13,8–14,2 GiB) podrían caber en 16–24 GB, pero solo con el runtime ROCmFPX y presumiblemente en hardware AMD.
- Despliegue: exclusivamente llama.cpp fork ROCmFPX (repo `kingjones30/ROCmFPX`, rama main, compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`), motor Super Roc (comando `superroc serve` con `--mmproj` y `--context 131072`) y cliente Lemonade (`lemonade pull Muse-Glimmer-30B-ROCmFPX-Q8_0`). llama.cpp estándar no carga el archivo.
- Latencia y throughput: ver tabla de benchmarks (247,1 tok/s de prompt a 1K, 6,76 tok/s de generación, 11,31 tok/s con DFlash en prosa).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa más directa disponible es interna a la propia familia de cuantizaciones (ver tabla en la sección de benchmarks): las variantes ROCmFP4 ofrecen aproximadamente 3,5 veces el throughput de code-transform de las de 8 bits con menos de la mitad de tamaño, mientras que las Q8_0 priorizan número de bits sobre velocidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFPX-Q8_0 | 27,85B | 131.072 | other | GGUF en HF, solo runtime ROCmFPX |
| Muse-Glimmer-30B-ROCmFPX-Q8_0_AGENT | 27,85B | 131.072 | other | GGUF en HF, solo runtime ROCmFPX |
| Muse-Glimmer-30B-ROCmFP4-FAST | 27,85B | 131.072 | other | GGUF en HF, solo runtime ROCmFPX |
| Muse-Glimmer-30B-ROCmFP4-STRIX | 27,85B | 131.072 | other | GGUF en HF, solo runtime ROCmFPX |

## Limitaciones y advertencias

- Runtime obligatorio: llama.cpp estándar no carga el archivo; se necesita el fork `kingjones30/ROCmFPX` con el parche `muse-glimmer-complete.patch` aplicado, o Super Roc. Esto limita la portabilidad y complica el mantenimiento en producción.
- Hardware restringido: verificado únicamente en gfx1151 (Ryzen AI Max+ 395); no hay evidencia de funcionamiento en otras GPUs AMD o NVIDIA.
- Visión inconsistente: el README reporta visión funcional con `-fa off`, pero la medición de Super Roc 0.20.2 indica visión no soportada en esa build; el soporte depende del runtime concreto.
- Tool calling débil: 1/8 llamadas correctas en modo requerido y 0/8 en automático; no es fiable como agente autónomo sin validación o reintentos.
- Idioma: solo inglés según metadatos; rendimiento en castellano no verificado.
- Licencia "other": no se detallan los términos; es necesario consultar la licencia del modelo base antes de cualquier uso comercial.
- Cuantización de 8 bits: el propio autor recomienda las variantes de 4 bits si se busca velocidad (aproximadamente 3,5× en code-transform y menos de la mitad de tamaño); esta versión prioriza fidelidad de bits.
- Riesgo de alucinación: no hay datos publicados de evaluación de fidelidad; como cualquier modelo generativo, requiere verificación en tareas factuales.
- Repo de 32,7 GB y 26,85 GiB de pesos: requiere al menos 128 GB de memoria unificada para contexto completo, o reducir el contexto.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Fork ROCmFPX con arquitectura muse-glimmer: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md

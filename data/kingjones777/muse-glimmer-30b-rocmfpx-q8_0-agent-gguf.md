# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantización de 8 bits en formato GGUF del modelo multimodal Muse-Glimmer-30B, publicada por el usuario kingjones777. El modelo base procede de meta-models/Muse-Glimmer-30B y está orientado a tareas de imagen-a-texto con soporte de tool calling y razonamiento multi-paso. La particularidad de esta ficha es que no se trata de un GGUF estándar: emplea el formato de tensores ROCmFPX (tipos ROCmFP4), que solo existe en un fork de llama.cpp, y requiere además el soporte de la arquitectura `muse-glimmer`, que tampoco forma parte del llama.cpp upstream.

El paquete está diseñado específicamente para hardware AMD Strix Halo (gfx1151), en concreto el Ryzen AI Max+ 395 con GPU integrada Radeon 8060S y 128 GB de memoria unificada. Incluye decodificación especulativa mediante un cabezal DFlash (no MTP), lo que eleva el rendimiento en texto repetitivo y código, aunque el rendimiento en prosa libre es notablemente menor. El modelo tiene 27.854.794.240 parámetros y un tamaño de repo de 33,1 GB.

La relevancia de esta publicación es doble: por un lado, demuestra que es posible ejecutar un modelo multimodal de ~28B en hardware de consumo AMD con memoria unificada; por otro, expone las fricciones del ecosistema, ya que requiere compilar un fork concreto de llama.cpp y aplicar un parche de 20 ficheros para que la arquitectura funcione de extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (no disponible en detalle; requiere port específico en llama.cpp) |
| Parámetros totales | 27.854.794.240 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 4096`) |
| Tipos de cuantización | Q8_0_ROCMFPX_AGENT (ggml ftype 115), 8,39 BPW efectivos; familia ROCmFP4 (ftypes 103, 105) y Q8_0_ROCMFPX (ftype 111) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4 propietarios del fork ROCmFPX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-30B en la documentación proporcionada. La model card de esta cuantización se centra en el proceso de portabilidad a llama.cpp y no describe la estructura del transformer, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Lo que sí se documenta es que el modelo es multimodal: incluye un proyector de visión (`mmproj`) en BF16 y un parser de chat propio, y que la arquitectura requiere tres piezas independientes para funcionar (grafo de texto, proyector de visión y parser de chat), todas ellas incluidas en el parche `patches/muse-glimmer-complete.patch` (20 ficheros, 81.968 bytes).

El proceso de cuantización sí está detallado: se partió de un GGUF en BF16 de 55.725.514.112 bytes (revisión `a4e59da52a7bc87ae7251dd5545c0dd437c44b68` verificada por fetch), no de una recuantización de un fichero menor. La cabeza de salida y los embeddings de tokens se fijaron explícitamente a q8_0. El resultado son 29.235.965.312 bytes (27,23 GiB) con 8,39 BPW medidos. La innovación técnica destacable es el uso de decodificación especulativa con cabezal DFlash, que propone secuencias largas en texto repetitivo y código pero muy pocas en prosa libre.

## Capacidades

- Generación de texto conversacional multi-turno, con parser de chat que produce `content` limpio sin fugas de tokens de control.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`), con proyector de visión BF16; verificado con colocación de 256×256.
- Tool calling y function calling, indicado por el sufijo `AGENT` del build y las etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes.
- Generación y transformación de código, con throughput notablemente superior al de prosa gracias a la aceptación del draft DFlash.
- Decodificación especulativa mediante DFlash (no MTP), con longitud media aceptada de 2,51 a 7,12 tokens según el tipo de carga.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- No se documenta modo thinking ni soporte de audio.

## Casos de uso

- Asistente de código en local para hardware AMD Strix Halo: el modelo alcanza 39,35 tok/s en transformaciones de código con el build de 4 bits y aceptación de draft de 7,12 tokens, lo que lo hace viable para autocompletado y refactorización en un equipo de sobremesa sin GPU dedicada.
- Automatización de agentes con tool calling: el build `AGENT` está empaquetado con el parser de chat verificado y `--jinja`, lo que permite integrarlo en bucles de agente que invocan funciones externas sin fugas de tokens de control en la respuesta.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text con proyector de visión funcional en gfx1151 (requiere `-fa off`), sirve para extraer texto y estructura de capturas, formularios o diagramas en flujos de digitalización.
- Inferencia en memoria unificada de 128 GB: el fichero de 27,23 GiB más el proyector BF16 y el drafter caben holgadamente en un Ryzen AI Max+ 395, lo que permite servir el modelo completo sin offloading a CPU.
- Experimentación con cuantizaciones de 8 bits: para investigadores que necesitan medir el impacto del bit-count en calidad frente a los builds de 4 bits del mismo autor (13,80 y 14,17 GiB), este repo proporciona la referencia de 8,39 BPW.
- Servicio local con latencia aceptable en prosa: con el cabezal DFlash se obtienen 11,31 tok/s en prosa, suficiente para resúmenes y respuestas conversacionales en un endpoint `llama-server` en `127.0.0.1:8080`.
- Reproducción de ports de arquitectura: el parche completo de 20 ficheros sirve como referencia para portar otras arquitecturas no soportadas upstream a llama.cpp con tipos ROCmFP4.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del propio autor, no benchmarks académicos.

| Métrica | Resultado |
|---|---:|
| Tamaño del modelo | 27,23 GiB (29.235.965.312 bytes) |
| BPW efectivos | 8,39 |
| Fuente | GGUF BF16, 55.725.514.112 bytes |
| Decode sin cabezal draft | 7,22 tok/s (mediana de 3: 7,22 / 7,21 / 7,26) |
| Decode con DFlash, prosa | 11,31 tok/s |
| Decode con DFlash, sin él | caída de 11,62 a 7,65 tok/s (−34 %) |
| Corrección | 3/3 (391 / Tokyo / 366) |
| Visión (256×256) | pasa, requiere `-fa off` |
| Longitud aceptada media (código) | 2,51 tokens (build AGENT) |

Comparativa interna de builds del mismo autor:

| Build | ftype | Tamaño | BPW | Prosa (tok/s) | Code-transform (tok/s) | Accept len (código) |
|---|---:|---:|---:|---:|---:|---:|
| ROCmFP4-FAST | 103 | 13,80 GiB | 4,25 | 15,07 | 39,35 | 7,12 |
| ROCmFP4-STRIX | 105 | 14,17 GiB | 4,39 | 14,96 | 37,55 | 6,80 |
| Q8_0_ROCMFPX | 111 | 26,85 GiB | 8,28 | 11,31 | no disponible | 2,65 |
| Q8_0_ROCMFPX_AGENT | 115 | 27,23 GiB | 8,39 | 11,27 | no disponible | 2,51 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 27,23 GiB para el fichero principal, más el proyector de visión BF16 y el drafter DFlash; el conjunto cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395.
- GPU verificada: Radeon 8060S integrada en Ryzen AI Max+ 395, arquitectura gfx1151 (Strix Halo).
- No se documenta funcionamiento en GPU NVIDIA ni en GPUs de consumo tipo RTX 4090; el formato ROCmFP4 es específico del fork ROCmFPX con backend HIP.
- Despliegue: exclusivamente mediante el fork `kingjones30/ROCmFPX` de llama.cpp, compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. llama.cpp upstream no carga el fichero.
- Flags críticos: `--model-draft` con el drafter DFlash, `-fa off` para la ruta de visión, `-fit off` por el comportamiento de autofit con `MemAvailable` en GPUs integradas, `-ngl 999`, `--jinja`.
- Throughput: 7,22 tok/s sin draft y 11,31 tok/s con DFlash en prosa; el rendimiento en código es sustancialmente mayor según los datos del build de 4 bits.
- Compilación verificada el 2026-08-27 en gfx1151: clon limpio, 0 errores de build, `llama-server` carga el GGUF y genera texto coherente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de arquitectura del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. La comparación más fiable disponible es interna, entre los distintos builds del mismo autor:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-30B ROCmFPX Q8_0 AGENT | 27,85B | no disponible | other | GGUF, fork ROCmFPX | 11,27 tok/s prosa |
| Muse-Glimmer-30B ROCmFP4-FAST | 27,85B (mismo base) | no disponible | other | GGUF, fork ROCmFPX | 15,07 tok/s prosa, 39,35 tok/s código |
| Muse-Glimmer-30B ROCmFP4-STRIX | 27,85B (mismo base) | no disponible | other | GGUF, fork ROCmFPX | 14,96 tok/s prosa, 37,55 tok/s código |

Comparativa con modelos de otros fabricantes: no disponible.

## Limitaciones y advertencias

- El fichero no carga en llama.cpp upstream: requiere compilar el fork `kingjones30/ROCmFPX` con soporte simultáneo de la arquitectura `muse-glimmer` y los tipos ROCmFP4.
- El autor advierte explícitamente de que el build de 8 bits no es la opción rápida: los builds de 4 bits ofrecen aproximadamente 3,5 veces el throughput en transformación de código y ocupan menos de la mitad.
- El rendimiento depende fuertemente de la carga: la longitud aceptada del draft varía de 2,5 a 7,1 tokens con el mismo binario y los mismos pesos, por lo que una cifra única de tok/s resulta engañosa.
- El sufijo `AGENT` no aporta ventaja en este modelo: la ruta AGENT mejora la aceptación del draft en modelos MTP, pero Muse-Glimmer usa DFlash.
- La visión en gfx1151 exige `-fa off`; con `-fa on` la ruta multimodal no funciona.
- `-fit off` es necesario porque el autofit de llama.cpp lee `MemAvailable` en GPUs integradas.
- `hf download` ignora silenciosamente `--include` cuando se le pasan varios patrones; hay que hacer una llamada por fichero.
- Idiomas: solo inglés según el campo de idiomas del repositorio.
- Licencia `other`: no se detallan los términos de uso comercial en la información disponible; es imprescindible revisar la licencia del modelo base antes de desplegarlo en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto: no especificada; el ejemplo de arranque usa 4096 tokens, lo que no debe interpretarse como el máximo del modelo.
- El repositorio tiene 688 descargas y 0 likes, con última actualización el 2026-11-24; se trata de una publicación de un tercero, no del autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Build Q8_0_ROCMFPX sin sufijo AGENT: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF
- Repositorio de builds de 4 bits con drafter y proyector: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Fork de llama.cpp con soporte completo: https://github.com/kingjones30/ROCmFPX
- Fork upstream con tipos ROCmFP4: https://github.com/charlie12345/ROCmFPX
- Modelo base: meta-models/Muse-Glimmer-30B (no se proporciona URL directa en la información disponible)

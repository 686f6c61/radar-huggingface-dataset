# kingjones777/K2-Horizon-3.7B-ROCmFP4-GGUF

## Resumen

K2-Horizon-3.7B-ROCmFP4-GGUF es una conversión a formato GGUF del modelo denso IFM/K2-Horizon-3.7B, realizada por el usuario kingjones777 y orientada específicamente a GPUs AMD con arquitectura gfx1151 (Strix Halo), usando los formatos de cuantización propietarios ROCmFP4 y ROCmFPX desarrollados por el propio autor. El modelo base es un decoder denso de 36 capas con atención GQA (32 cabezas de consulta, 8 de clave/valor), dimensión oculta de 2560, FFN de 10240, vocabulario de 250624 tokens y una ventana de contexto declarada de 524288 tokens. Su rasgo arquitectónico distintivo es la normalización RMS agrupada en dos grupos contiguos a lo largo de la dimensión oculta en los tres puntos de normalización.

La relevancia de este repositorio es doble: por un lado, ofrece cuantizaciones de 4 y 8 bits optimizadas para hardware AMD ROCm, terreno en el que el ecosistema GGUF está menos maduro que en CUDA; por otro, la arquitectura K2-Horizon no está soportada por la versión upstream de llama.cpp (issue ggml-org/llama.cpp#28361), de modo que el autor mantiene una implementación propia (fork ROCmFPX, rama `k2-horizon`), su propio grafo de cómputo y su propio pre-tokenizador BPE. El repositorio pesa 16,8 GB y contiene cuatro ficheros GGUF de entre 2,98 GB y 5,32 GB, con perplejidades medidas entre 15,989 y 17,857 frente a una referencia BF16 de 15,777.

Es importante señalar que estos GGUFs no son intercambiables con los publicados por el fabricante (IFM/K2-Horizon-3.7B-GGUF): estos ficheros aplican la permutación que espera `LLAMA_ROPE_TYPE_NORM` de llama.cpp, mientras que el GGUF oficial almacena q/k en el layout HF sin permutar. Con la construcción correcta, la diferencia de perplejidad en BF16 es abismal (15,777 frente a 125,65).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer denso, 36 capas, GQA 32 cabezas / 8 kv, head_dim 128, SwiGLU, RoPE theta 1e7, normalizacion RMS agrupada en 2 grupos |
| Parametros totales | 5.058.255.360 (metadatos del Hub); el nombre del modelo indica 3.7B, discrepancia no aclarada en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens declarados; el autor recomienda servir con `-c 131072` (19,3 GB de KV) porque el contexto completo asigna 72 GiB de KV |
| Tipos de cuantizacion | GGUF Q4_0/ROCmFP4 mixto (4,71-5,02 bpw), Q8_0/ROCmFPX 8 bits (8,31-8,42 bpw), con Q5_K/Q6_K/Q8_0 en embeddings y cabeza de salida; normas y escalas en FP32 |
| Idiomas soportados | no disponible (la model card no declara idiomas; las mediciones de perplejidad son sobre prosa en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuatro ficheros: STRIX_LEAN 2,98 GB, COHERENT 3,18 GB, ROCMFPX 5,26 GB, ROCMFPX_AGENT 5,32 GB) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer denso de 36 capas con atención agrupada por consultas (32 cabezas de consulta y 8 de clave/valor, `head_dim` de 128), FFN SwiGLU con dimensión intermedia 10240, dimensión oculta 2560, vocabulario de 250624 tokens y RoPE con theta 1e7. La innovación arquitectónica destacada es la normalización RMS agrupada (`attention.group_norm_groups` = 2): la norma se calcula dentro de dos grupos contiguos a lo largo de la dimensión oculta en lugar de sobre el vector completo, y esto se aplica en los tres puntos de normalización, incluida la norma final. Los pesos de normalización mantienen su anchura completa, por lo que esta agrupación no es visible en el checkpoint.

La model card no proporciona datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). En cuanto al proceso de conversión, el autor implementa la arquitectura en una rama propia de llama.cpp (fork ROCmFPX, rama `k2-horizon`), incluido el grafo de cómputo y el pre-tokenizador BPE, y define los formatos de cuantización ROCmFP4 (4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits con dos escalas por cada 32) y ROCmFPX de 8 bits (8,25 bits). El tokenizador declara `tokenizer.ggml.pre = k2-horizon`, con un separador que difiere del de llama3 en que el grupo de contracciones es insensible a mayúsculas y la secuencia de letras admite `\p{M}`, U+200C (ZWNJ) y U+200D (ZWJ); frente a la librería `tokenizers` de Hugging Face coincide en 48 de 50 casos de prueba, y las dos diferencias son entradas con marcas combinantes donde HF aplica normalización NFC y el camino BPE de llama.cpp no.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub) y compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Modo de razonamiento configurable mediante plantilla: `reasoning_effort` alto activa la etiqueta ifm|think, medio ifm|think_fast y bajo ifm|think_faster.
- Tool calling: verificado 3/3 con la opción `--jinja` de llama.cpp.
- Contexto largo: ventana declarada de 524.288 tokens, aunque en la práctica limitada por el coste en memoria KV (72 GiB a longitud máxima).
- Multilingüismo: no disponible; no se declaran idiomas soportados.
- Capacidades de visión, audio o multimodalidad: no disponibles; el pipeline es únicamente `text-generation`.

## Casos de uso

- Asistentes conversacionales multi-turno en local sobre GPUs AMD Strix Halo: con el fichero COHERENT (3,18 GB) o el Q8_0_ROCMFPX_AGENT (5,32 GB) el modelo cabe en la memoria unificada de un equipo con gfx1151 y puede servir un chat con `-c 131072` (19,3 GB de KV) sin depender de CUDA.
- Agentes con llamada a herramientas: el soporte de tool calling verificado con `--jinja` permite integrar el modelo en un bucle de agente que invoque APIs o funciones locales; el fichero AGENT está pensado para este perfil.
- Razonamiento con esfuerzo ajustable: la plantilla permite elegir entre tres niveles de razonamiento (`high`, `medium`, `low`), útil para equilibrar latencia y calidad en tareas de análisis o resolución de problemas según el presupuesto de cómputo del dispositivo.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto efectivos se pueden resumir o consultar manuales, contratos o bases de código extensas sin salir del equipo, siempre que se pase `-c` explícitamente.
- Evaluación e investigación de cuantización en ROCm: el repositorio publica perplejidades comparadas por fichero (15,989 en AGENT, 16,590 en ROCMFPX, 17,537 en COHERENT, 17,857 en STRIX_LEAN frente a 15,777 en BF16), lo que lo convierte en una referencia reproducible para estudiar la pérdida de calidad de formatos de 4 y 8 bits en AMD.
- Despliegue experimental en entornos sin soporte upstream: al incluir una implementación propia de la arquitectura y del pre-tokenizador, permite probar K2-Horizon en llama.cpp antes de que ggml-org/llama.cpp#28361 se resuelva.
- Generación de código y texto en pipelines de CI con hardware AMD: el formato GGUF y la compatibilidad con endpoints facilitan la integración con servidores `llama-server` en flujos automatizados, aunque no hay benchmarks de código publicados que respalden la calidad en esta tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El único dato cuantitativo es la perplejidad sobre 400 KB de prosa en inglés con `-c 512 --chunks 20`, descarga completa en GPU y el mismo binario y sesión:

| Fichero | Tamaño | Perplejidad | Bits por peso (media) |
|---|---:|---:|---:|
| K2-Horizon-3.7B-Q8_0_ROCMFPX_AGENT.gguf | 5,33 GB | 15,989 | 8,42 |
| K2-Horizon-3.7B-Q8_0_ROCMFPX.gguf | 5,26 GB | 16,590 | 8,31 |
| K2-Horizon-3.7B-Q4_0_ROCMFP4_COHERENT.gguf | 3,18 GB | 17,537 | 5,02 |
| K2-Horizon-3.7B-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 2,99 GB | 17,857 | 4,71 |
| Referencia BF16 (esta conversión) | — | 15,777 | 16 |
| IFM/K2-Horizon-3.7B-GGUF en BF16 (combinación incorrecta) | — | 125,65 | — |

## Requisitos de hardware

- VRAM/memoria para inferencia: entre 3 GB (STRIX_LEAN) y 5,3 GB (ROCMFPX_AGENT) solo para pesos; a eso hay que sumar la caché KV, que a 131.072 tokens consume 19,3 GB y a los 524.288 tokens declarados alcanza 72 GiB (77.309.411.328 bytes) y falla en hardware de 128 GiB.
- GPU recomendadas: el destino declarado es AMD Strix Halo con gfx1151 (memoria unificada) y ROCm 7.2.4. No se indican modelos concretos de datacenter; para CUDA no hay ficheros ni instrucciones en este repositorio.
- Cabe en GPU de consumo: sí, en equipos APU AMD con gfx1151 por la memoria unificada; no hay datos para GPUs de consumo NVIDIA porque el formato ROCmFP4/ROCmFPX está pensado para AMD.
- Opciones de despliegue: no funciona con llama.cpp upstream; requiere el fork `https://github.com/kingjones30/ROCmFPX` (rama `k2-horizon`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, y ofrece los binarios `llama-server`, `llama-quantize` y `llama-perplexity`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| K2-Horizon-3.7B-ROCmFP4-GGUF (este) | 5.058.255.360 según Hub (nombre 3.7B) | 524.288 declarados; 131.072 recomendados | Apache 2.0 | GGUF con permutación ROCmFP4/ROCMFPX para gfx1151; requiere fork propio de llama.cpp |
| IFM/K2-Horizon-3.7B (base) | igual al base | 524.288 declarados | no disponible en esta ficha | Pesos originales en formato HF; referencia BF16 con PPL 15,777 en esta conversión |
| IFM/K2-Horizon-3.7B-GGUF (fabricante) | igual al base | 524.288 declarados | no disponible en esta ficha | Layout q/k sin permutar en HF; pensado para el fork propio del fabricante; PPL 125,65 si se combina con la construcción de este repositorio |
| Otros modelos de ~4-8B | no disponible | no disponible | no disponible | No hay datos en la información proporcionada para comparar con alternativas de la misma categoría |

## Limitaciones y advertencias

- Los ficheros no son intercambiables con los GGUF del fabricante: estos aplican la permutación esperada por `LLAMA_ROPE_TYPE_NORM`; usar cada versión con su construcción correspondiente o la perplejidad se dispara (125,65 frente a 15,777).
- No funciona con llama.cpp upstream: la arquitectura K2-Horizon está pendiente en ggml-org/llama.cpp#28361 y requiere el fork ROCmFPX.
- El contexto declarado de 524.288 tokens asigna 72 GiB de KV y falla en hardware de 128 GiB; hay que pasar `-c` explícitamente (el autor sirve con 131.072).
- La plantilla de chat del repositorio del modelo usa el test `sameas`, que el motor jinja (minja) de llama.cpp no implementa y provoca un error de análisis; estos ficheros incrustan la plantilla del GGUF del fabricante, pero cualquier conversión propia debe replicar ese cambio.
- La etiqueta de cuantización del Hub puede mostrar un número distinto al real, porque Hugging Face aún no reconoce los tipos de tensor ROCmFP4; los datos fiables están en las cabeceras de los ficheros.
- El fichero `STRIX_LEAN` se generó con `--output-tensor-type q6_K` (cabeza protegida) y no con el nivel bruto, por lo que su perplejidad no es directamente comparable con el resto de cuantizaciones del mismo nivel nominal.
- Riesgo de alucinación y sesgos: no hay información publicada; las mediciones de perplejidad se hicieron únicamente sobre prosa en inglés y no hay evaluación multilingüe ni de seguridad.
- Diferencia no aclarada entre el nombre comercial (3.7B) y los metadatos del Hub (5.058.255.360 parámetros); conviene verificar en el modelo base antes de dimensionar el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias de la construcción (ROCm, fork de llama.cpp) deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/K2-Horizon-3.7B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- GGUF del fabricante: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Fork ROCmFPX (rama `k2-horizon`): https://github.com/kingjones30/ROCmFPX
- Issue de soporte en llama.cpp: ggml-org/llama.cpp#28361

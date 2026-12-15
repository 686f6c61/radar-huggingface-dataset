# macncrash/Inkling-2-Small-NF3-BLACKFOLDX

## Resumen

Inkling-2-Small-NF3-BLACKFOLDX es una cuantización de precisión reducida del modelo multimodal `thinkingmachines/Inkling-2-Small`, publicada por el usuario `macncrash`. Se trata de un checkpoint en formato safetensors empaquetado con el esquema propietario `BF_NF3_G32` (3,25 bits por peso), diseñado específicamente para ejecutarse en modo Expert-Parallel (`EP=3`) sobre tres GPU NVIDIA RTX PRO 6000 Blackwell con 286,8 GiB de VRAM agregada. El objetivo del autor es reducir el peso del checkpoint original de 366,46 GiB a 238,68 GiB manteniendo intacta la torre de visión en BF16 y dejando margen para una ventana de contexto KV de 262.144 tokens en BF16.

El modelo base es una arquitectura MoE multimodal (pipeline `image-text-to-text`), aunque la model card de esta cuantización no detalla el número de parámetros totales ni activos del original. La relevancia de esta release es fundamentalmente de infraestructura: demuestra que es posible servir un modelo multimodal de gran tamaño con contexto de 256K en hardware Blackwell de gama profesional mediante un motor C++/CUDA propio (`blackfold.cpp`), a costa de perder compatibilidad con los motores estándar del ecosistema (vLLM, SGLang, llama.cpp).

La ficha se basa exclusivamente en la información publicada en la model card de la cuantización; los datos del modelo base no presentes en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (pipeline `image-text-to-text`); detalles del modelo base no disponibles |
| Parametros totales | No disponible (checkpoint cuantizado de 238,68 GiB en 24 shards) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (256K) en KV BF16 |
| Tipos de cuantizacion | `BF_NF3_G32` (3,25 bpw) en expertos core; NVFP4 (4,50 bpw, grupo-16 E4M3) en expertos de borde; BF16/F32 sin cambios en atención, normas, routers, embeddings y torre de visión; INT8 online opcional (`--q8-attn`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetado propietario `BF_NF3_G32` (formato 2), 24 shards, 1.802 tensores |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con torre de visión (`model.visual.*`, 422 tensores en BF16, 0,61 GiB). La cuantización reorganiza los expertos en tres bloques: los expertos de borde de la capa 0 se copian literalmente en NVFP4 desde el checkpoint original; los expertos de borde de la capa 47 se convierten de MXFP8 a NVFP4 con grupo-16 E4M3; y los expertos core de las capas 1 a 46 se comprimen a `BF_NF3_G32` (3,25 bpw), ocupando 212,86 GiB del total.

El esquema `BF_NF3_G32` utiliza un codebook simétrico signo-magnitud de 8 niveles (`c ∈ {0..7}`, con el bit 2 como signo y los bits 0-1 seleccionando `{0,095, 0,320, 0,600, 1,000}`), escalas por grupo de 32 elementos calculadas con 4 iteraciones de mínimos cuadrados alternos (ALS) y cuantizadas a `F8_E4M3` con `amax` en F32 por experto y `outer_scale_denominator = 448,0`. El empaquetado es de 3 bits little-endian secuencial: 32 pesos ocupan 12 bytes, con filas alineadas a 16 bytes (`[384, 4608, 1728]` para `w13` y `[384, 4608, 864]` para `w2`). No se dispone de información sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de modo thinking (separación limpia entre `reasoning_content` y `content`).
- Comprensión de imagen y texto: la torre de visión BF16 se conserva íntegra y procesa imágenes en el rango 0-1 normalizado; el autor verificó reconocimiento de color y disposición geométrica en PNG sintéticos de 160×160 y lectura exacta de tablas numéricas en capturas de pantalla densas.
- Razonamiento matemático y de código: las pruebas greedy de 4 categorías (Code, Math, Prose, Struct) se superaron con medias de 49,07 tok/s.
- Razonamiento de largo alcance: needles al 50% de profundidad superados en 16K, 64K, 128K y 200K tokens.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- No se documenta soporte de tool calling, function calling ni comportamiento agente en la información disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo mantiene 262.144 tokens de contexto KV en BF16, lo que permite ingerir contratos, informes o manuales completos junto con capturas y diagramas, y responder preguntas sobre ellos sin truncar el material.
- OCR de tablas y capturas densas: la torre de visión BF16 sin cuantizar y las pruebas de lectura exacta de tablas flotantes lo hacen adecuado para pipelines de extracción de datos de capturas de pantalla o PDF rasterizado.
- Asistente conversacional multimodal en local: con 3 GPU RTX PRO 6000 Blackwell se obtienen 49,07 tok/s en modo greedy no-think y 106-112 ms de TTFT, suficiente para atención interactiva con imágenes adjuntas.
- Razonamiento sobre código y matemáticas en modo thinking: el split limpio entre razonamiento y respuesta permite integrarlo en herramientas que muestran el proceso de pensamiento y filtran la respuesta final.
- Recuperación de información en contextos muy largos: las needles al 50% de profundidad superadas hasta 200K lo habilitan para tareas de "haystack" sobre corpus extensos, con throughput de prefill de 1.381-1.730 tok/s según longitud.
- Servicio OpenAI-compatible en infraestructura propia: el router `blackfold-router` expone la API en el puerto 8210, lo que permite sustituir endpoints en aplicaciones existentes sin cambiar el cliente.
- Evaluación de cuantizaciones de precisión extrema: el checkpoint incluye SQNR medido por componente (15,65-16,02 dB en expertos core, 20,43-20,47 dB en borde, 46,22 dB en Q8 online), útil como referencia para investigar el impacto de NF3 en modelos MoE multimodales.

## Benchmarks y rendimiento

| Metrica | Resultado medido |
|---|---|
| Tests unitarios de kernel CUDA (`blackfold_inkling2_nf3_test`) | PASS: `NF3_G32` (rows=1/4/48) `max_abs=0,00000`, 55,44-55,79 dB; `Q8_ROW`: 46,22 dB |
| Huella VRAM con KV BF16 256K y visión BF16 | GPU 0: 96.870/97.887 MiB (83,83 GiB pesos + 8,24 GiB KV + 0,82 GiB visión); GPU 1: 94.258 MiB; GPU 2: 94.776 MiB |
| 4-Cat Greedy Mean (No-Think, 192 tok) | 49,07 tok/s (Code 49,4 / Math 49,0 / Prose 48,9 / Struct 49,0), TTFT 106-112 ms; 2,54× más rápido que 4× DGX Spark (19,29 tok/s) |
| 5-Problem QA | 5/5 PASS (1591, Canberra, W, Yes, O(log n)) |
| Thinking-ON Reasoning Split | PASS (46,8 tok/s, split limpio `reasoning_content`/`content`) |
| Visión (PNG sintético 160×160) | PASS (238 ms TTFT, 45,5 tok/s; reconocimiento exacto de color y geometría) |
| Visión (OCR de tabla densa en captura) | PASS (1,73 s TTFT, 45,7 tok/s; lectura exacta de tabla flotante) |
| Needles al 50% de profundidad (`ORION-*`) | 4/4 PASS: 16K (9,25 s, 1.730 pf tok/s, 43,9 dec), 64K (38,95 s, 1.643 pf, 43,0 dec), 128K (84,49 s, 1.515 pf, 39,3 dec), 200K (144,79 s, 1.381 pf, 35,0 dec) |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 238,68 GiB de pesos repartidos en 3 GPU (83,83 GiB en GPU 0, aproximadamente 94-95 GiB en GPU 1 y 2 con KV y visión), más 8,24 GiB de KV BF16 para 256K de contexto.
- GPU recomendadas: 3× NVIDIA RTX PRO 6000 Blackwell (286,8 GiB agregados), con arquitectura `sm_120a` o `sm_121a` y CUDA 13.
- No cabe en GPU de consumo: el checkpoint completo requiere más de 238 GiB de VRAM, muy por encima de cualquier RTX 4090 (24 GiB) o similar.
- Opciones de despliegue: exclusivamente `blackfold.cpp` (C++20/CUDA 13), con `blackfold-worker`, `blackfold-router` y `blackfold-inkling2-cli`. No es cargable directamente en vLLM, SGLang ni llama.cpp.
- Latencia y throughput medidos: 49,07 tok/s en decodificación greedy no-think, 46,8 tok/s en thinking, TTFT 106-112 ms en texto y 238 ms en imagen; prefill de 1.381-1.730 tok/s según longitud de contexto.
- Optimizaciones de memoria: `--q8-attn` ahorra 3,80 GiB/GPU; los rangos seguidores (rank 1-2) omiten `unembed.weight` (1,73 GiB/GPU) y `model.visual.*` (el rank 0 codifica imágenes y difunde embeddings BF16 `[T, 4608]` antes del splice de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Small-NF3-BLACKFOLDX | No disponible (238,68 GiB cuantizados) | 262.144 | Apache-2.0 | HF, motor `blackfold.cpp` |
| thinkingmachines/Inkling-2-Small (base) | No disponible (366,46 GiB en BF16/MXFP8/NVFP4) | No disponible | Apache-2.0 | HF, motores estándar |
| 4× DGX Spark (referencia del autor) | No disponible | No disponible | No aplica | 19,29 tok/s, 2,54× más lento |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `BF_NF3_G32` solo lo carga `blackfold.cpp`; no funciona en vLLM, SGLang ni llama.cpp, lo que limita su integración en infraestructuras existentes.
- Hardware muy específico: requiere GPU Blackwell `sm_120a`/`sm_121a` y CUDA 13; no es ejecutable en Ampere, Hopper ni en GPU de consumo.
- Pérdida de precisión medible: los expertos core tienen SQNR de 15,65-16,02 dB, lo que implica una degradación numérica no despreciable frente al modelo base; el autor no publica comparativas de calidad frente al original.
- Riesgo de alucinación: no se documenta evaluación de tasas de alucinación; el modelo base es de tipo conversacional y no se dispone de datos de seguridad.
- Idiomas: no disponibles; no se puede confirmar cobertura multilingüe ni calidad por idioma.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo.
- Licencia Apache-2.0: permite uso comercial, pero la licencia del modelo base debe verificarse por separado (la model card solo enlaza Apache-2.0).
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado el 15 de diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El tamaño de 238,68 GiB y el requisito de 3 GPU profesionales implican un coste de infraestructura elevado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/macncrash/Inkling-2-Small-NF3-BLACKFOLDX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio del motor: https://github.com/macncrash/blackfoldx.cpp
- Herramienta de recuantización: https://github.com/macncrash/blackfoldx.cpp/blob/main/tools/requant_inkling2_nf3.cpp
- Receta de despliegue EP=3: https://github.com/macncrash/blackfoldx.cpp/blob/main/recipes/inkling2-small/rtx-pro-6000-ep3-vision/README.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

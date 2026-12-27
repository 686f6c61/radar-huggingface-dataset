# kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Esta ficha describe una cuantización GGUF de 8 bits del modelo Mistral-Small-4-119B-A6.5B, publicada por el usuario kingjones777. Se trata de una mezcla de expertos (MoE) con 118.972.826.624 parámetros totales y 6.500 millones de parámetros activos por token, derivada del modelo base `mistralai/Mistral-Small-4-119B-2603` en formato BF16 (222 GiB de origen). La cuantización emplea un formato propietario denominado ROCmFPX, orientado a GPUs AMD (gfx1151, Strix Halo, Ryzen AI MAX+ 395) y ejecutable mediante una bifurcación de llama.cpp.

El artefacto ocupa 116,15 GiB con 8,39 bits por peso, distribuidos en 579 tensores: expertos, expertos compartidos, cabezal de salida, embedding de entrada y atención en Q8_0 (8,5 bpw); parte de expertos y atención en ROCmFPX de 8 bits (8,25 bpw); y los routers en FP32 (32 bpw). Incluye 108 tensores de expertos compartidos tratados con la sobreescritura `shexp=q8_0`.

Su relevancia es limitada pero específica: proporciona una fuente de 8 bits generada directamente desde BF16 (sin recuantización desde un build de menor precisión) para equipos con más de 128 GiB de memoria direccionable o para inferencia parcial en CPU. El propio autor advierte de que el build no cabe en un Strix Halo de 128 GB y que forzar `-ngl 999` provoca un bloqueo duro del equipo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, según etiquetas `moe` y `mistral4` |
| Parámetros totales | 118.972.826.624 (~119B) |
| Parámetros activos | ~6,5B (A6.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (8,5 bpw), ROCmFPX 8-bit (8,25 bpw), routers en FP32; media 8,39 bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF v3, 579 tensores, 59 pares KV; ftype `Q8_0_ROCMFPX_AGENT` (115) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una mezcla de expertos de tipo Mistral 4, con 119B de parámetros totales y 6,5B activos por token. La cuantización conserva la topología del modelo fuente: 579 tensores y 59 pares KV coinciden con la estructura original. Los routers que seleccionan expertos se mantienen en FP32 (76 MB), mientras que el resto del modelo se almacena en Q8_0 o ROCmFPX de 8 bits. Los 108 tensores de expertos compartidos se cuantizaron específicamente con la regla `shexp=q8_0`.

El proceso de cuantización parte del BF16 original (222 GiB) con el comando `--output-tensor-type q8_0 --token-embedding-type q8_0 --tensor-type shexp=q8_0`. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La verificación estructural confirma GGUF v3 con 579 tensores y 59 pares KV; la verificación funcional se limitó a pruebas en CPU con `-ngl 0` (17×23 → 391, capital de Japón → Tokio, carga en 256 s desde disco).

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmético básico y conocimiento factual verificados en pruebas de humo en CPU.
- Soporte de mezcla de expertos con 6,5B de parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 119B.
- Capacidad de ejecución en llama.cpp mediante la bifurcación ROCmFPX (tipos GGML 111 y 115).
- Capacidades de agente sugeridas por el sufijo `AGENT` del ftype, aunque no se han realizado pruebas de tool calling ni de razonamiento multi-paso.
- No se documentan capacidades de visión, audio, ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia en equipos con más de 128 GiB de memoria unificada o dedicada: el build de 116,15 GiB cabe en máquinas con esa capacidad, permitiendo ejecutar un MoE de 119B con calidad cercana a 8 bits.
- Inferencia parcial en CPU: el autor indica que el build está pensado también para offload parcial o ejecución íntegra en CPU (`-ngl 0`), útil en servidores sin GPU AMD compatible.
- Evaluación de cuantizaciones ROCmFPX: sirve como referencia de 8 bits generada desde BF16 para comparar perplejidad y calidad frente al build de 4 bits (63,07 GiB) del mismo autor.
- Investigación sobre MoE en hardware AMD: el modelo permite estudiar el comportamiento de routers en FP32 y expertos compartidos en Q8_0 sobre GPUs gfx1151.
- Desarrollo de pipelines de cuantización GGUF: el repositorio documenta el uso de `--tensor-type shexp=q8_0` y la verificación del recuento de tensores coincidentes, útil como plantilla para otros MoE.
- Pruebas de estabilidad de llama.cpp en ROCm: el caso documentado de livelock SVM (`svm_range_cpu_invalidate_pagetables`) con `-ngl 999` sirve como referencia para reproducir y depurar fallos de memoria en Strix Halo.
- Generación de texto en inglés en entornos con requisitos de licencia permisiva (Apache 2.0), siempre que se cumpla la atribución al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay medición de decodificación en GPU (el build no cabe en su hardware), ni ejecución de perplejidad, ni comparación A/B de calidad contra la fuente, ni pruebas de contexto largo o tool calling. Solo se documentan dos pruebas de corrección en CPU: 17×23 = 391 y capital de Japón = Tokio, con carga en 256 s desde disco. Como referencia del mismo autor, el build de 4 bits alcanza 37,86 tok/s en un Strix Halo de 128 GB, pero ese dato no es aplicable a este build de 8 bits.

## Requisitos de hardware

- VRAM/memoria estimada: 116,15 GiB para el fichero GGUF; el autor indica que llama.cpp reporta 113,03 GiB direccionables en un Ryzen AI MAX+ 395, por lo que el build no cabe en Strix Halo de 128 GB.
- GPU recomendadas: GPUs AMD con soporte ROCm (gfx1151 documentado); para 8 bits se requiere más de 128 GiB de memoria unificada o dedicada, o bien offload parcial.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 24 GB) ni en Strix Halo de 128 GB. Para ese hardware el autor recomienda el build de 4 bits (63,07 GiB).
- Opciones de despliegue: llama.cpp con la bifurcación `charlie12345/ROCmFPX` (el llama.cpp estándar devuelve `invalid ggml type 103`). No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no medibles en el hardware del autor; no se cita cifra de tok/s. Carga en CPU: 256 s desde disco.
- Advertencia de hardware: `-ngl 999` provoca un livelock SVM en D-state (`svm_range_cpu_invalidate_pagetables`) que sobrevive a un reinicio de GPU y requiere ciclo de alimentación. `-fit off` no evita el fallo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-ROCmFPX-Q8_0-AGENT-GGUF (este) | 119B totales / 6,5B activos | No disponible | 8,39 bpw (116,15 GiB) | Apache 2.0 | Hugging Face, 165 descargas |
| Mistral-Small-4-119B-ROCmFP4-GGUF (mismo autor) | 119B / 6,5B | No disponible | 4,55 bpw (63,07 GiB) | Apache 2.0 | Hugging Face; 37,86 tok/s en Strix Halo |
| Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF (mismo autor) | 119B / 6,5B | No disponible | 8,26 bpw (114,38 GiB) | Apache 2.0 | Hugging Face |
| mistralai/Mistral-Small-4-119B-2603 (modelo base) | 119B / 6,5B | No disponible | BF16 (222 GiB) | Apache 2.0 | Hugging Face (modelo oficial) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no se ha evaluado perplejidad ni calidad frente al modelo base; las únicas pruebas son dos preguntas de humo.
- Limitaciones de contexto e idioma: solo se declara inglés (`en`); la longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; se requiere atribución a los autores originales.
- Caveat crítico de hardware: el build no cabe en un Strix Halo de 128 GB y forzar el offload completo (`-ngl 999`) bloquea el equipo de forma persistente.
- Dependencia de una bifurcación no estándar de llama.cpp (`charlie12345/ROCmFPX`); el llama.cpp oficial no reconoce los tipos GGML 103/111/115.
- Los comandos "Use this model" autogenerados por Hugging Face son incorrectos para este repositorio.
- Las etiquetas de Hugging Face pueden mostrar un bpw distinto al real; el dato fiable es la tabla de precisión leída de las cabeceras del fichero.
- No hay medición de tok/s, ni pruebas de tool calling, ni de contexto largo, pese al sufijo `AGENT`.
- 165 descargas y 0 likes: el artefacto no cuenta con validación comunitaria significativa.

## Enlaces

- Hugging Face (este build): https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-AGENT-GGUF
- Build de 4 bits del mismo autor: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFP4-GGUF
- Build de 8 bits plano del mismo autor: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Bifurcación de llama.cpp con tipos ROCmFPX: https://github.com/charlie12345/ROCmFPX

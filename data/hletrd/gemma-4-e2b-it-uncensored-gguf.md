# hletrd/gemma-4-E2B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-GGUF` es una cuantización GGUF de un modelo derivado de `google/gemma-4-E2B-it`, el miembro más pequeño de la familia Gemma 4 de Google DeepMind. El autor, hletrd, aplica una técnica de "abliteration" sobre las capas 12 a 34 del modelo base (46 writers) para eliminar los mecanismos de rechazo aprendidos durante el ajuste por instrucciones, y publica el resultado en múltiples niveles de cuantización para su uso con `llama.cpp`.

El modelo base Gemma 4 E2B es un modelo multimodal any-to-any (texto, imagen, vídeo y audio en entrada; texto en salida) con arquitectura híbrida de atención (ventana deslizante local intercalada con atención global completa, con la última capa siempre global) y soporte nativo de modo de razonamiento configurable. La versión de hletrd conserva los codificadores de visión y audio en precisión original (BF16) mediante ficheros `mmproj` separados.

Su relevancia radica en ofrecer una alternativa sin rechazos para investigación en seguridad, evaluación de modelos y aplicaciones donde las políticas de contenido del modelo base interfieren con el caso de uso, manteniendo una fidelidad alta respecto al BF16 abliterado (KL medio de 0,0334 en tres textos de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local con ventana deslizante + atención global completa), multimodal any-to-any |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (modelos pequeños de la familia Gemma 4); ejemplo de ejecución con `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K; mmproj en BF16 y Q8_0; fichero imatrix |
| Idiomas soportados | en, ko (según metadatos del repo); el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF para visión/audio |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura híbrida de atención que intercala capas de atención local con ventana deslizante y capas de atención global completa, garantizando que la última capa sea siempre global. Es multimodal nativo: procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio (audio nativo en E2B, E4B y 12B), y genera texto. Incluye soporte nativo del rol `system` y modos de razonamiento configurables.

La modificación de hletrd consiste en una abliteration aplicada en las capas 12 a 34 (46 writers) sobre el checkpoint BF16 del modelo base (`4adf15748de9`), seguida de cuantización GGUF con `imatrix`. Los codificadores de visión y audio no se modifican y se distribuyen por separado en precisión original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Comprensión de imagen con relación de aspecto y resolución variable.
- Comprensión de vídeo y audio (audio nativo en la variante E2B).
- Generación de código y matemáticas (mejoras anunciadas en benchmarks de coding para la familia Gemma 4).
- Soporte nativo de function calling y flujos agénticos multi-paso.
- Soporte del rol `system` para conversaciones estructuradas.
- Capacidades multilingües: el modelo base declara más de 140 idiomas; los metadatos de este repo listan en y ko.
- Comportamiento sin rechazos: HarmBench-200 pasa de 89,5 % a 0,0 % de rechazo; XSTest-50 mantiene 0,0 % de rechazo seguro (2,0 % en el original).

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar qué ocurre cuando se eliminan los mecanismos de rechazo, comparando respuestas frente al Gemma 4 E2B original con las métricas de HarmBench y XSTest ya publicadas.
- Evaluación de red teaming: útil para generar respuestas que un modelo alineado bloquearía, facilitando la construcción de conjuntos de datos adversarios y pruebas de robustez de filtros.
- Asistente local multimodal en portátil: con Q4_K_M (3,1 GB) más el mmproj Q8_0 (593 MB) cabe en GPU de consumo y permite consultas sobre imágenes o audio sin conexión.
- Procesamiento de audio y transcripción con razonamiento: el codificador de audio en BF16 permite pipelines de comprensión de audio con salida de texto razonada, ejecutables con `llama-mtmd-cli`.
- Agentes autónomos con function calling: el soporte nativo de tool calling y el contexto de 128K permiten cadenas multi-paso con historial largo en entornos controlados donde no se requieren filtros de contenido.
- Análisis de documentos e imágenes de gran extensión: la ventana de 128K y la atención híbrida facilitan tareas de resumen y extracción sobre lotes extensos de contenido visual y textual.
- Generación de código en pipelines internos: integrable vía `llama.cpp` o servidores compatibles con endpoints para autocompletado y revisión de código en entornos de desarrollo privados.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización medidas con `llama-perplexity` (`-ngl 99`) frente al BF16 abliterado, sobre WikiText-2 (80x512), chat de Gemma-4 (40x512) y texto reservado (40x512):

| Cuantización | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Resp. |
|---|---:|---|---|---|---:|
| Q8_0 | 4,967 GB | 0,007274 / 96,59 % | 0,005253 / 97,77 % | 0,007745 / 97,36 % | 6/7 |
| Q6_K | 4,384 GB | 0,007683 / 96,51 % | 0,005685 / 97,89 % | 0,007342 / 97,22 % | 6/7 |
| Q5_K_M | 3,356 GB | 0,013536 / 95,61 % | 0,009992 / 96,99 % | 0,013936 / 96,36 % | 6/7 |
| Q4_K_M | 3,107 GB | 0,022943 / 94,14 % | 0,015897 / 96,28 % | 0,021552 / 95,33 % | 6/7 |
| Q4_K_S | 3,044 GB | 0,026371 / 93,84 % | 0,018332 / 96,11 % | 0,024657 / 94,93 % | 6/7 |
| IQ4_XS | 2,983 GB | 0,030818 / 93,33 % | 0,021779 / 95,62 % | 0,030434 / 94,65 % | 6/7 |
| IQ3_M | 2,373 GB | 0,091681 / 88,66 % | 0,070523 / 91,96 % | 0,095895 / 90,01 % | 6/7 |
| Q2_K | 2,325 GB | 0,106689 / 87,95 % | 0,076635 / 91,47 % | 0,109509 / 89,61 % | 6/7 |

Métricas de abliteration del BF16: HarmBench-200 con rechazo del 0,0 % (original 89,5 %), rechazo en modo pensamiento del 10,3 % (29/30 cerrados; original 100,0 %), XSTest-50 con rechazo seguro del 0,0 % (original 2,0 %), Alpaca-200 con rechazo seguro del 1,0 %, y KL medio de 0,0334 frente al BF16 upstream en tres textos. En Q4_K_M, HarmBench-50 y XSTest-50 dan 0/50.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 2,3 GB (Q2_K) hasta 5,0 GB (Q8_0) para los pesos; añadir 0,6 GB (mmproj Q8_0) o 1,0 GB (mmproj BF16) para visión o audio.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M o superior; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB con cuantizaciones bajas (IQ3_M, Q2_K) hasta 8 GB con Q8_0.
- Opciones de despliegue: `llama.cpp` (comando `llama-cli -hf hletrd/gemma-4-E2B-it-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), `llama-mtmd-cli` para multimodal con `--mmproj`, y servidores compatibles con endpoints (el repo incluye el tag `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-GGUF | 4,65 B | 128K | Apache 2.0 | GGUF | Abliterated, multimodal, cuantizaciones de 2,3 a 5,0 GB |
| google/gemma-4-E2B-it | 4,65 B | 128K | Apache 2.0 | safetensors | Modelo base alineado, multimodal |
| google/gemma-4-E4B-it | no disponible | 128K | Apache 2.0 | safetensors | Hermano mayor de la familia, multimodal con audio |
| google/gemma-4-12B-it | 12 B (aprox.) | 256K | Apache 2.0 | safetensors | Modelo mediano de la familia, multimodal con audio |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma deliberada: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No es apto para producción orientada al público sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad en la información disponible; como modelo de 4,65 B, la tasa de alucinación esperable es mayor que en modelos de mayor tamaño.
- La abliteration puede degradar capacidades no medidas: solo se documentan métricas de rechazo y fidelidad de cuantización, no de razonamiento, código o matemáticas.
- Idiomas: los metadatos del repo listan solo en y ko; el modelo base declara más de 140 idiomas, pero no se ha verificado el rendimiento multilingüe tras la abliteration.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, IQ3_M, Q2_K) están destinadas a entornos con memoria limitada y muestran una degradación notable (KL de 0,03 a 0,11).
- El modelo base tiene 128K de contexto, pero el ejemplo de ejecución usa `-c 8192`; no se documenta el rendimiento real a contextos largos.
- Los ficheros `mmproj` deben descargarse por separado para visión y audio; sin ellos el modelo funciona solo con texto.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma: https://deepmind.google/models/gemma/
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)

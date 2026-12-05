# kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-GGUF es una colección de cuantizaciones de 4 bits en formato GGUF del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777. El modelo base es un transformer de mezcla de expertos (MoE) de arquitectura Qwen3.5 con 34.660.610.688 parámetros en los pesos de texto (35.107.181.936 contando la torre de visión), 40 capas y una ventana de contexto de 262.144 tokens. Esta build concreta está optimizada para GPUs integradas AMD Strix Halo (gfx1151, Radeon 8060S, Ryzen AI Max+ 395) mediante el formato ROCmFP4/ROCmFPX de llama.cpp.

El interés de esta publicación es doble. Por un lado, el autor upstream (nex-agi) no publica GGUF oficiales, de modo que estas cuantizaciones son una vía práctica para ejecutar el modelo en hardware de consumo. Por otro, el autor documenta con detalle métricas de calidad (divergencia KL frente a BF16, coincidencia de top-1, perplejidad) y de rendimiento (tokens/s de decodificación y prefill) medidas sobre un Ryzen AI Max+ 395, algo poco habitual en repositorios de cuantización.

Se ofrecen tres variantes de 4 bits (STRIX_LEAN, COHERENT y FAST) de entre 17,37 y 18,48 GiB, todas con el proyector de visión incluido y con `output.weight` en Q6_K. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text. No se ha publicado información sobre los idiomas soportados más allá de las etiquetas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen3.5: 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados con 8 activos |
| Parámetros totales | 34.660.610.688 (pesos de texto en GGUF); 35.107.181.936 incluyendo la torre de visión (446.571.248) |
| Parámetros activos | 8 de 256 expertos enrutados (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q4_0 con variantes ROCmFP4 (STRIX_LEAN, COHERENT, FAST); `output.weight` en Q6_K; existen builds con importance matrix en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.5 con 40 capas, de las cuales 30 emplean Gated DeltaNet (atención lineal) y 10 mantienen atención completa; el enrutamiento selecciona 8 de 256 expertos por token. Esta combinación híbrida reduce el coste de atención en contextos largos, lo que explica la ventana declarada de 262.144 tokens. El checkpoint incluye además una torre de visión de 446.571.248 parámetros, empaquetada en un fichero de proyector separado en esta build.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original. Un detalle técnico relevante: aunque `config.json` declara `mtp_num_hidden_layers: 1`, el checkpoint no incluye pesos `mtp.*` (el GGUF convertido a BF16 lee 0 tensores `nextn`), por lo que estas cuantizaciones no permiten decodificación especulativa. Las cuantizaciones están calibradas y evaluadas con llama.cpp sobre ROCm 7.2.4 y Vulkan en gfx1151; las métricas de calidad se calculan contra logits BF16 generados en CPU sobre wikitext-2 test, con 40 fragmentos de 1.023 tokens puntuados (40.920 tokens en total).

## Capacidades

- Generación de texto y razonamiento de múltiples pasos (etiquetado por el autor como modelo de razonamiento).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, con proyector de visión incluido en el repositorio).
- Generación de código, avalada por el prompt de referencia de 7.094–7.102 tokens usado en las mediciones (fragmento de `convert_hf_to_gguf.py` más instrucción).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.
- Sin decodificación especulativa: no hay cabecera MTP en estos ficheros.

## Casos de uso

- Asistencia de código en local sobre GPU integrada AMD: con 63,94 tokens/s de decodificación en ROCm0 tras un prompt de ~7.100 tokens, el modelo es viable para autocompletado y revisión de código en un Ryzen AI Max+ 395 sin GPU dedicada.
- Análisis de documentos largos: la ventana de 262.144 tokens permite cargar bases de código, expedientes o manuales completos en una sola pasada, aprovechando las 30 capas de atención lineal para contener el coste de memoria.
- Procesamiento de capturas y diagramas: al incluir el proyector de visión, puede extraer texto y describir interfaces, gráficos o diagramas de arquitectura dentro de un flujo de documentación técnica.
- Despliegue en estaciones de trabajo con memoria unificada: cada variante ocupa entre 17,37 y 18,48 GiB, de modo que cabe en los 128 GB de memoria compartida de un Ryzen AI Max+ 395 dejando espacio para el sistema y el contexto.
- Servidor de inferencia personal con llama.cpp: `llama-server` a `-c 65536` y `--parallel 1` ofrece 1.158–1.187 tokens/s de prefill en ROCm0, suficiente para iterar sobre prompts largos en un entorno de desarrollo individual.
- Evaluación de cuantizaciones en hardware AMD: las métricas publicadas (KLD, top-1, perplejidad) permiten comparar variantes de 4 bits antes de fijar una build para producción, algo útil para equipos que validan ROCmFP4 frente a Vulkan.
- Prototipado de asistentes multimodales con requisitos de licencia permisivos: la licencia Apache 2.0 facilita integrar el modelo en productos internos o comerciales sin revisión legal adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de calidad frente a BF16 y de velocidad medidas en un Ryzen AI Max+ 395 (ROCm 7.2.4, `llama-server` en `d3ca537`, contexto 65.536, una petición, greedy, 256 tokens generados tras un prompt de 7.094–7.102 tokens, mediana de 3 ejecuciones):

| Fichero | Tamaño | BPW | KLD vs BF16 | Top-1 igual | PPL (× BF16) | TG ROCm0 (tok/s) | TG Vulkan0 (tok/s) | PP ROCm0 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| STRIX_LEAN | 17,46 GiB | 4,32 | 0,1044 ± 0,0014 | 86,66 % | 6,4740 (×1,0393) | 63,94 | 68,16 | 1.158 |
| COHERENT | 18,48 GiB | 4,58 | 0,0971 ± 0,0013 | 87,29 % | 6,5617 (×1,0534) | 61,74 | 68,00 | 1.187 |
| FAST | 17,37 GiB | 4,30 | 0,1088 ± 0,0014 | 86,41 % | 6,5498 (×1,0515) | 63,31 | 68,62 | 1.157 |
| BF16 (referencia) | 64,61 GiB | 16,01 | 0 | 100 % | 6,2290 | — | — | — |

Las builds con importance matrix del mismo repositorio del autor reducen la KLD de forma consistente: STRIX_LEAN de 0,1044 a 0,0852 (-18,5 %), COHERENT de 0,0971 a 0,0769 (-20,7 %) y FAST de 0,1088 a 0,0890 (-18,2 %).

## Requisitos de hardware

- VRAM/memoria estimada: 17,37–18,48 GiB para los pesos de 4 bits, más el proyector de visión y la caché KV del contexto elegido. Con contexto de 65.536 tokens el conjunto cabe holgadamente en los 128 GB de memoria unificada de un Ryzen AI Max+ 395.
- GPU validadas: AMD Radeon 8060S (gfx1151, Ryzen AI Max+ 395) con ROCm 7.2.4 y con Vulkan. El formato ROCmFP4 está pensado para esta familia; no se documenta su uso en otras GPU AMD ni en NVIDIA.
- GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU discretas; el tamaño de 17–18 GiB encajaría en tarjetas de 24 GB, pero no se ha verificado el soporte del formato ROCmFP4 fuera de gfx1151.
- Despliegue: llama.cpp (`llama-server` sin parchear en el commit `d3ca537`); no se mencionan vLLM, TGI u Ollama.
- Rendimiento medido: 61,74–63,94 tokens/s de decodificación y 1.157–1.187 tokens/s de prefill en ROCm0; 68,00–68,62 tokens/s de decodificación en Vulkan0, con una sola petición simultánea (`--parallel 1`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-GGUF (esta build) | 34,66 B (texto) | 262.144 | Q4_0 ROCmFP4, 17,37–18,48 GiB | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Nex-N2.5-mini-ROCmFP4-imatrix-GGUF (mismo autor) | 34,66 B (texto) | 262.144 | Q4_0 ROCmFP4 con imatrix, KLD 18–21 % menor | Apache 2.0 | Hugging Face |
| julianmb/Nex-N2.5-mini-ROCmFP4-GGUF (tercero) | 34,66 B (texto) | 262.144 | `output.weight` en Q4_0_ROCMFP4_FAST, sin metadatos de imatrix | Apache 2.0 | Hugging Face |
| nex-agi/Nex-N2.5-mini (modelo base) | 35,11 B (con visión) | 262.144 | BF16 (64,61 GiB en GGUF) | Apache 2.0 | Hugging Face, sin GGUF oficial |

No se dispone de comparación con modelos de otras familias (Qwen, Llama, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Sin decodificación especulativa: el checkpoint no incluye pesos MTP pese a declararlo `config.json`, por lo que no se puede activar draft head para acelerar la generación.
- Pérdida de calidad medible frente a BF16: la variante más fiel (COHERENT) mantiene un 87,29 % de coincidencia en top-1 y una perplejidad un 5,3 % superior; STRIX_LEAN y FAST quedan por debajo en ambas métricas.
- Las builds estándar son inferiores a las de importance matrix del mismo autor en calidad (KLD entre un 18 % y un 21 % peor), por lo que conviene evaluar esas variantes antes de fijar una build.
- El formato ROCmFP4 está validado únicamente en gfx1151 (Strix Halo); no hay garantía de funcionamiento ni de rendimiento en otras GPU AMD o NVIDIA.
- Las mediciones se hicieron con una sola petición (`--parallel 1`); no se documenta el comportamiento con concurrencia.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura multilingüe ni el rendimiento en castellano.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son inherentes a un modelo de 34 B cuantizado a 4 bits y deben validarse en el dominio de uso.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base y sus datos de entrenamiento pueden arrastrar obligaciones adicionales no detalladas aquí.
- Fechas del repositorio (creación 2026-09-17, actualización 2026-11-23) y recuento de descargas (173) muy bajos: la build tiene poca validación por parte de la comunidad.

## Enlaces

- Repositorio de esta build: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Builds con importance matrix del mismo autor: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Build alternativa de terceros: https://huggingface.co/julianmb/Nex-N2.5-mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini

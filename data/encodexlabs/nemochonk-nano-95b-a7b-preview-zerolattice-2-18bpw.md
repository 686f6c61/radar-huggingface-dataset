# EncodexLabs/NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw es una cuantización de 2,18 bits por peso del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE híbrido de 95,2 mil millones de parámetros con 7 mil millones activos, publicada por EncodexLabs el 27 de diciembre de 2026. El objetivo de esta distribución no es solo reducir el tamaño de los pesos, sino hacer viable la inferencia del modelo completo en una única GPU de consumo de 32 GB (RTX 5090, arquitectura Blackwell sm_120a) sin descarga parcial de pesos a RAM del sistema.

La ficha se apoya en el motor C++20 propietario ZeroLattice (librería `zerolattice`, sin PyTorch) y en un formato de pesos propio (`safetensors` puro, sin ficheros pickle). El autor reporta 2,0 millones de tokens de contexto residentes en 31.421 MiB de VRAM mediante el esquema de KV cache rotada ZL2 a 2 bits, y velocidades de decodificación en torno a 320–333 tokens por segundo a lote 1.

Es relevante ahora porque combina tres elementos poco habituales en una sola publicación: cuantización agresiva (2,18 bpw) con preservación declarada de calidad de razonamiento y código, un motor nativo independiente de PyTorch orientado a SM_120a, y una ventana de contexto de dos millones de tokens que cabe íntegramente en memoria de tarjeta gráfica. Conviene tratar todas las cifras de rendimiento como declaraciones del autor, pendientes de verificación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`mistral5_nano_hybrid_moe`), según tags del repositorio |
| Parámetros totales | 95,2 B (según la model card); el recuento de parámetros del repositorio no está verificado |
| Parámetros activos | 7 B (indicado por el sufijo A7B del nombre) |
| Longitud de contexto | 2.097.152 tokens (2M), declarados residentes en VRAM con KV cache ZL2 a 2 bits |
| Tipos de cuantización | Pesos a 2,18 bpw (ZL2); KV cache a 2,125/2,225 bpw; borrador MTP a 1,125 bpw; sesgo tipo `UD-IQ2_XXS` no aplicable (no es GGUF) |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.0` (campo `license: other` en los metadatos del repositorio) |
| Formato de pesos | `safetensors` puro: 7 shards base (26,79 GiB) más `mtp_1bit.safetensors` (0,495 GiB); sin ficheros `.pt`, `.bin` ni pickle |

Otros datos del repositorio: tamaño del repositorio 29,3 GB, 95 descargas, 1 like, etiquetas que incluyen `blackwell`, `rtx-5090`, `sm_120a`, `mcp`, `openai-compatible`, `swe-bench`, `aime-2025`, `livecodebench` y referencia al preprint arXiv:2612.23892.

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Mistral 5 Nano y se describe en los tags como `mistral5_nano_hybrid_moe`: un transformer MoE híbrido de 95,2 B parámetros totales con 7 B activos por token. Esto implica que, aunque el almacenamiento requiera los 95,2 B, el coste de cómputo por token corresponde aproximadamente a un modelo de 7 B, lo que explica que una única GPU de 32 GB pueda sostener el modelo completo siempre que los pesos quepan en memoria. La model card también menciona un módulo MTP (multi-token prediction) de 0,495 GiB cuantizado a 1,125 bpw con RHT-128, empleado como borrador para decodificación especulativa.

No se dispone de información sobre el entrenamiento del modelo base: número de tokens, composición del dataset, ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento. La model card de esta distribución se centra íntegramente en la cuantización y en el motor de inferencia. Las innovaciones técnicas documentadas son propias de la distribución y del runtime: cuantización ZL2 con KV cache rotada y dispersa (empacando K, V y claves del indexador en 1.424 B/token), kernels específicos para Blackwell SM_120a, decodificación especulativa con el borrador MTP, y un runtime C++20 con API compatible con OpenAI, API Responses y MCP 2.x.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático de competición: el autor reporta 93,33 % en AIME 2025 (avg@16) y 96,3 % en MATH-500 nivel 5.
- Generación y edición de código: 89,33 % en LiveCodeBench v6 avg@3 (según el autor) y edición local de código a nivel de prompt con 1.830 tok/s declarados en modo especulativo.
- Resolución de incidencias sobre repositorios reales: 41/50 (82,0 %) en SWE-bench Verified con reintentos, según el autor.
- Modo de razonamiento extendido con etiquetas think (la model card referencia el token de cierre de think para delimitar la fase de edición de código).
- Contexto muy largo: 95,0 % en OpenAI-MRCR, 2M tokens de ventana con KV cache a 2 bits.
- Tool calling / function calling: 92,7 % en BFCL v3 con 0 fallos de JSON, según el autor.
- Uso como agente: licencia `mcp`, API compatible con OpenAI, soporte de MCP 2.x y razonamiento multi-paso mediante bucles de edición verificada.
- Idiomas distintos del inglés y del castellano: no disponible.

## Casos de uso

- Edición de código en producción sobre repositorios grandes: el modelo puede cargar un repositorio de cientos de miles de líneas dentro de la ventana de 2M tokens sin técnicas de chunking agresivo, y devolver ediciones puntuales con el modo especulativo de edición a ~1.800 tok/s declarados. Es adecuado porque combina contexto largo real (residente en VRAM) con capacidad de código medida en SWE-bench Verified y LiveCodeBench.
- Agente de software autónomo en bucles de test-fix: el soporte de tool calling (BFCL v3 92,7 %) y de MCP permite conectar el modelo a un shell, un gestor de ficheros y un runner de pruebas, ejecutando ciclos multi-paso de leer, editar, testear y repetir. El coste de cómputo de 7 B activos hace viable mantener el bucle largo tiempo en una sola GPU.
- Asistente de análisis de documentos extensos: contratos, expedientes o documentación técnica de hasta dos millones de tokens pueden permanecer en contexto sin re-indexado, con recuperación medida en OpenAI-MRCR (95,0 %). El uso de KV cache a 2 bits reduce el coste de memoria de forma que el usuario final no necesita infraestructura de centro de datos.
- Tutor o sistema de razonamiento matemático: con 93,33 % en AIME 2025 y 96,3 % en MATH-500 nivel 5, es utilizable para verificación de soluciones paso a paso y generación de problemas resueltos, siempre con validación humana por el riesgo de alucinación en cadenas de razonamiento.
- Despliegue local en estación de trabajo con tarjeta de consumo: un único RTX 5090 de 32 GB puede servir el modelo completo con API compatible con OpenAI, lo que permite montar un endpoint interno para desarrolladores sin clúster ni orquestación de modelos repartidos.
- Servicio de atención al cliente con contexto de historial largo: el modelo mantiene conversaciones multi-turno con historial extenso y function calling para consultar sistemas de pedidos o tickets, con latencias de prefill de ~10.000 tok/s a 2k declaradas, lo que acorta el tiempo de primera respuesta en prompts largos.
- Evaluación comparativa de motores de inferencia: el repositorio publica `benchmarks.json`, un dataset de benchmarks en Hugging Face y manifiesto de release, lo que permite a investigadores reproducir comparativas frente a llama.cpp en el mismo hardware (el autor reporta 1,58–1,64× en decodificación y 2,03× en prefill).

## Benchmarks y rendimiento

Los datos siguientes son los autodeclarados por el autor en la model card; no se ha verificado su reproducibilidad de forma independiente.

| Benchmark | Protocolo | Resultado declarado | Referencia comparativa |
|---|---|---|---|
| AIME 2025 | avg@16 (30×16) | 93,33 % (448/480) | `maj@16 = 29/30` |
| LiveCodeBench v6 | avg@3, conjunto oculto completo (19.611 tests) | 89,33 % | — |
| SWE-bench Verified | post-retry | 41/50 (82,0 %) | llama.cpp `UD-IQ2_XXS`: 42/50 (p = 1,0000), 1,28–1,54× más lento en wall-gen |
| OpenAI-MRCR | — | 95,0 % | — |
| BFCL v3 | — | 92,7 % (0 fallos de JSON) | — |
| MATH-500 | nivel 5 | 96,3 % | — |
| WikiText-2 PPL | sin calibrar, 16.384 tokens, arranque en frío | 6,4512 | llama.cpp: 6,1252 (8.184 tokens, arranque en caliente); modelo profesor: 5,5228 |

Rendimiento de inferencia en una RTX 5090 a 420 W de fábrica (declarado):

| Métrica | ZeroLattice | llama.cpp (`8899c49`, `UD-IQ2_XXS`) |
|---|---|---|
| Decodificación B=1 (FP8) | 320,43 tok/s motor; 332,90 tok/s con CUDA graph (mejor 335,68) | 202,98 ± 5,42 tok/s |
| Prefill 2k / 32k | 10.069,7 / 8.669,2 tok/s (8.441,7 con ZL2) | 4.952,9 / 4.525,0 tok/s |
| Concurrencia B=4 a 16k / B=8 idéntico | 882,01 / 1.745,58 tok/s agregados | — |
| Enjambre a 100k (B=8 / 16 / 32) | 867,58 / 943,11 / 965,66 tok/s agregados | — |
| Decodificación especulativa | 504,64 tok/s novela; 1.830,00 tok/s en edición de código | — |
| Huella de pesos | 26,79 GiB (7 shards base) + 0,495 GiB MTP | Con `-c 131072` deja 4,9 GiB libres |
| Residencia de contexto | 2.097.152 tokens en 31.421 MiB (30,68 GiB) | Probado hasta `-c 131072` con KV F16 |
| Prueba de estabilidad 25 min | 10/10 puertas, 3.382 peticiones, 0 errores, 0,0 MiB de deriva de VRAM, pico 65,42 °C | — |

## Requisitos de hardware

- VRAM estimada: el autor declara 26,79 GiB para los pesos base más 0,495 GiB del borrador MTP; con KV cache ZL2 a 2 bits, la residencia completa de contexto de 2M tokens ocupa 31.421 MiB (30,68 GiB) y deja 0 % de pesos descargados a RAM del sistema. No se ha verificado de forma independiente.
- GPU objetivo declarada: una única NVIDIA RTX 5090 de 32 GB (arquitectura Blackwell, `sm_120a`), alimentada a 420 W de fábrica. Los kernels del runtime se compilan específicamente para SM_120a.
- Otras GPU: no hay datos sobre comportamiento en A100, H100 u otras arquitecturas. El README no documenta soporte ni rendimiento fuera de SM_120a, por lo que deben considerarse no disponibles.
- ¿Cabe en GPU de consumo? Sí, según el autor, en una RTX 5090 de 32 GB. No hay datos para tarjetas de 24 GB o inferiores.
- Opciones de despliegue: motor propio ZeroLattice (C++20, librería `zerolattice`, v1.0.0) con API compatible con OpenAI, API Responses y MCP 2.x. La comparativa de la model card menciona llama.cpp (commit `8899c49`, cuantización `UD-IQ2_XXS`) como alternativa, pero los pesos de este repositorio están en formato `safetensors`/`zlbin`, no en GGUF, y no se documenta conversión a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: los valores declarados aparecen en la tabla de benchmarks. La model card advierte que la cifra separada de 2.235,13 tok/s en su apéndice C es un techo de reproducción del verificador, no un rendimiento extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Distribución |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview ZeroLattice 2.18 bpw | 95,2 B totales / 7 B activos | 2M tokens | AIME 2025 93,33 %, SWE-bench Verified 82,0 %, LiveCodeBench v6 89,33 % (autor) | `mitnc-1.0` | safetensors + motor C++20 propio; 1× RTX 5090 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B / 7 B activos | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | safetensors estándar |
| Misma pieza en llama.cpp `UD-IQ2_XXS` | 95,2 B / 7 B activos | Probado hasta 131.072 tokens con KV F16 | 202,98 tok/s B=1; SWE-bench 42/50 | Según el modelo base | GGUF, llama.cpp |
| Mistral 5 Nano nativo `MXFP4` | 95,2 B / 7 B activos | No disponible | 3,28 tok/s con descarga a RAM por PCIe | No disponible | MXFP4, 58,10 GB |

No se dispone en la información proporcionada de alternativas externas de la misma categoría (MoE de ~100 B con ~7 B activos y contexto ultra largo) con las que comparar de forma rigurosa; los únicos puntos de comparación documentados son el propio modelo base y las mismas cifras ejecutadas en otros runtimes.

## Limitaciones y advertencias

- Todas las cifras de rendimiento y calidad proceden de la model card del autor y de su propio conjunto de benchmarks (`benchmarks.json`, dataset `EncodexLabs/ZeroLattice-Benchmarks`). No se ha verificado su reproducibilidad de forma independiente.
- La cuantización a 2,18 bpw es agresiva; aunque el autor afirma preservar la calidad, la perplejidad en WikiText-2 es peor que la de llama.cpp (6,4512 frente a 6,1252), y el autor lo atribuye en parte a diferencias de protocolo (arranque en frío y BOS por fragmento). En tareas sensibles a precisión conviene validar contra el modelo base.
- La licencia `mitnc-1.0` es una licencia personalizada con nombre propio y campo `license: other`; remite a https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE. Su idoneidad para uso comercial, redistribución o productos derivados no se puede dar por hecha y debe revisarse antes de producción.
- El runtime ZeroLattice es un proyecto propio (C++20, sin PyTorch) con kernels específicos para SM_120a; no hay evidencia en la información disponible de soporte en A100, H100 ni GPU no Blackwell, ni soporte documentado en vLLM, TGI, Ollama o llama.cpp para estos pesos exactos.
- El tamaño de contexto de 2M tokens depende de la KV cache ZL2 a 2 bits; no se han publicado evaluaciones de calidad de recuperación en la totalidad de esa ventana más allá de OpenAI-MRCR (95,0 %) y de la prueba de estabilidad de 25 minutos.
- La licencia se define como `mitnc-1.0`, pero la model card usa también `license: other` en el frontmatter; la aparente contradicción en los metadatos es un riesgo documental a tener en cuenta por herramientas de cumplimiento automático.
- No hay datos sobre sesgos del modelo ni sobre rendimiento en idiomas distintos del inglés; la ficha de idiomas aparece como "no disponibles".
- Los riesgos habituales de alucinación en cadenas de razonamiento largo, especialmente en SAE y tareas matemáticas, no están cuantificados por el autor.
- La nota de la model card sobre el techo de verificación de 2.235,13 tok/s indica que ese número no representa rendimiento extremo a extremo; usar la cifra de edición de 1.830 tok/s con cautela y solo en ese modo concreto.
- El modelo se sirve con interfaz compatible con OpenAI y MCP 2.x; conviene auditar el servidor y las dependencias del motor propio antes de exponerlo en red.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EncodexLabs/NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor ZeroLattice (C++20, v1.0.0): https://github.com/EncodexLabs/ZeroLattice
- Preprint arXiv: https://arxiv.org/abs/2612.23892
- Paper en PDF: https://github.com/EncodexLabs/ZeroLattice/blob/main/paper/ZeroLattice_Paper.pdf
- Paper en HTML: https://github.com/EncodexLabs/ZeroLattice/blob/main/paper/index.html
- Kernels para Blackwell: https://github.com/EncodexLabs/zerolattice_test_kernels
- Dataset de benchmarks: https://huggingface.co/datasets/EncodexLabs/ZeroLattice-Benchmarks
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Ficheros de metadatos del repositorio (relativas al espacio del modelo): `llms.txt`, `benchmarks.json`, `RELEASE_MANIFEST.json`

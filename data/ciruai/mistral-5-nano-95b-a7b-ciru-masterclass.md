# ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS

## Resumen

Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS es una cuantización de terceros del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `ciruai` bajo la librería `hrx-loom`. Se trata de un modelo de mezcla de expertos (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos, equipado con una torre de visión Pixtral de 30 capas y una ventana de contexto de 1 millón de tokens. El release está optimizado específicamente para AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada), con kernels personalizados y decodificación especulativa MTP-2.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización agresiva (MXFP4 nativo para expertos enrutados, códecs G4/G6 para el tronco denso) que reduce el peso total a 53,72 GiB manteniendo una fidelidad verificada frente al oráculo BF16 (KLD OOD 8K de 0,01487, 99,95 % Top-5). Es un ejemplo de ingeniería de despliegue en hardware consumer con memoria unificada, no de un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión Pixtral ViT de 30 capas, H=2048, 16 cabezas, patch=14, RoPE 2D) |
| Parametros totales | 95B (aproximado, según nomenclatura del modelo base) |
| Parametros activos | 7B (aproximado, según nomenclatura A7B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados), G6U_Fscale (6,25 bpw), G4-vperm-Tier (4,14 bpw), BF16 (visión), F16 (KV cache), BF16 (indexer DSA) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Loom (librería `hrx-loom`, Wave32-SoA) |
| Tamano del repo | 57,7 GB (53,72 GiB de pesos: 50,61 LLM + 3,11 visión) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión fijada 9cd610c3f4de49ebdaed5ca745acee74757713d6) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas MoE y 512 expertos enrutados por capa, más una capa de borrador MTP (`blk.40`) para decodificación especulativa. La torre de visión es un Pixtral ViT de 30 capas con patch de 14 píxeles, RoPE 2D, PatchMerger 2×2 channel-major y un adaptador GELU-tanh de 2048→3072→3072, con intercalado exacto de tokens `[IMG_BREAK]`/`[IMG_END]`. El modelo incorpora además atención dispersa DSA (Deep Sparse Attention) con 8 capas MQA dispersas y un indexador BF16.

Esta release no entrena el modelo: aplica una receta de cuantización calibrada con Hessianos duales de 80K (`H_tech` + `H_gen`), rotación Walsh-Hadamard exacta de bloque 256 (`H_256`), GPTQ por bloques de 32 con descenso coordenado de Hessianos en 4 pasadas, pulido por niveles de ganancia y reajuste de escalas de fila `iso_blend`. Los 512 expertos enrutados se repackean sin recuantizar en MXFP4 nativo Wave32-SoA. El tronco denso usa G6U (6,25 bpw) en `latent`, `gdp_o`, `mqa` y `shared`, y G4 (4,14 bpw) en `gdp_qkvz`, las 4 FFN densas y `lm_head`. La decodificación especulativa MTP-2 emplea una lista corta de 128K tokens en ASCII y latino primero, con un kernel fusionado `@g4_dec_argmax_n131072_k3072` que calcula el argmax de 32 filas directamente en registros, eliminando la escritura de 512 KB de logits por ronda.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 1M tokens.
- Procesamiento de imagen: entrada de texto e imagen, soporte de una o varias imágenes hasta 1540×1540 (máximo 3.079 tokens de imagen).
- Razonamiento con modo de pensamiento: el runtime maneja `enable_thinking` y `reasoning_effort`, con formato nativo de etiquetas think.
- Tool calling / function calling con formato Mistral v15 (`[TOOL_CALLS]`) y guardrails estrictos de argumentos JSON.
- Capacidades de agente y razonamiento multi-paso mediante el runtime `program/control.loom`.
- Multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Decodificación especulativa MTP-2 con verificación sin pérdida por el tronco objetivo.
- Recuperación de aguja en pajar (NIAH) verificada de 4K a 256K con 5/5 aciertos.

## Casos de uso

- Atención al cliente multimodal: el modelo gestiona conversaciones multi-turno con imágenes adjuntas (capturas, documentos) y 1M de contexto, suficiente para mantener el historial completo de una sesión sin truncar.
- Análisis de documentos técnicos con imágenes: extracción y razonamiento sobre manuales, planos o diagramas hasta 1540×1540 píxeles, combinando la torre Pixtral con el tronco MoE para responder preguntas sobre el contenido visual y textual.
- Generación de código en producción: el soporte de tool calling con formato Mistral v15 y guardrails JSON permite integrarlo en pipelines de CI/CD para revisión de código, generación de parches o invocación de herramientas externas.
- Agentes autónomos multi-paso: el modo de pensamiento y el razonamiento multi-paso con `reasoning_effort` configurable lo hacen adecuado para tareas que requieren planificación y ejecución de herramientas encadenadas.
- Despliegue en estaciones de trabajo AMD Strix Halo: con 128 GB de memoria unificada, el modelo cabe íntegro (53,72 GiB) y ofrece 53,12 t/s en decodificación autoregresiva y hasta 81,0 t/s con MTP-2, lo que permite uso interactivo local sin GPU dedicada de datacenter.
- Procesamiento de contexto largo en investigación: la ventana de 1M tokens y la recuperación NIAH verificada hasta 256K permiten tareas de resumen de corpus extensos, análisis de repositorios completos o comparación de documentos largos.
- Servicio concurrente de bajo coste: con 116,5 t/s agregados a concurrencia 4 y 137,7–143,5 t/s a concurrencia 8, es viable para servir a varios usuarios simultáneos en un único nodo.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización y rendimiento de inferencia, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks académicos en la información disponible.

| Metrica | MASTERCLASS | CROWN | Referencia MXFP8 vs BF16 |
|---|---|---|---|
| WT2 4K KLD (vs BF16) | 0,00955 | 0,00129 | 0,00351 |
| OOD 8K KLD (vs BF16) | 0,01487 | 0,00874 | 0,01313 |
| Top-5 OOD 8K | 99,95 % | no disponible | 97,09 % Top-1 |
| Router overlap vs BF16 | 95,69 % | no disponible | no disponible |
| Decodificación AR C1 (d=0) | 53,12 t/s (pico 53,45) | 41,13 t/s | no disponible |
| MTP-2 C1 (d=2) | 69,8–81,0 t/s | 54,7–67,3 t/s | no disponible |
| Concurrencia C4 / C8 | 116,5 / 137,7–143,5 t/s | 85,9 / 106,7 t/s | no disponible |
| Prefill sin caché | hasta 1.768 t/s | no disponible | no disponible |
| Ancho de banda DRAM en frío | 227–236 GB/s | no disponible | no disponible |
| Fidelidad visión vs oráculo BF16 | 0,999951 coseno medio de fila, 7,2e-5 MAE | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 53,72 GiB de pesos (50,61 GiB LLM + 3,11 GiB visión) más KV cache F16 e indexador BF16; el repo completo ocupa 57,7 GB.
- GPU recomendadas: AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada, para el que están escritos los kernels personalizados. No se documentan requisitos para NVIDIA.
- Cabe en GPU consumer: sí, en AMD Strix Halo de 128 GB. No se indica compatibilidad con GPUs consumer NVIDIA de 24 GB o menos.
- Opciones de despliegue: librería `hrx-loom` (runtime propio con `program/control.loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,12 t/s en decodificación autoregresiva de un solo flujo, 69,8–81,0 t/s con MTP-2, 116,5 t/s a concurrencia 4, 137,7–143,5 t/s a concurrencia 8 y hasta 1.768 t/s en prefill sin caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) | Cuantización Loom para AMD Strix Halo, 53,72 GiB |
| Mistral-5-Nano-95B-A7B-Ciru-CROWN | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face | Variante de mayor fidelidad (55,13 GiB), 2,7× menor KLD WT2 que MXFP8 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1M (según release derivada) | licencia del modelo base | Hugging Face | Modelo base sin cuantizar; referencia BF16 |
| Stock HF MXFP8 (referencia de cuantización) | 95B totales / 7B activos | 1M | según modelo base | Hugging Face | WT2 4K KLD 0,00351, OOD 8K KLD 0,01313 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una cuantización del modelo base, hereda los sesgos de `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Riesgo de alucinación: no se proporcionan evaluaciones de alucinación; la cuantización introduce una degradación medible (KLD OOD 8K de 0,01487 frente a 0,01313 del MXFP8 de referencia), lo que puede aumentar ligeramente los errores en dominios fuera de distribución.
- Limitaciones de contexto e idioma: la ventana de 1M tokens está soportada por la arquitectura, pero la recuperación NIAH solo se verifica hasta 256K; los idiomas cubiertos son 10, sin datos de rendimiento por idioma.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; no se detallan en la información disponible las condiciones para uso comercial, por lo que debe revisarse el archivo `LICENSE.md` antes de producción.
- Caveats para producción: el modelo está optimizado exclusivamente para AMD Strix Halo (`gfx1151`) con kernels personalizados; no hay soporte documentado para NVIDIA ni para runtimes estándar como vLLM o llama.cpp. El repo tiene 0 descargas y 0 likes, lo que indica que es un release reciente sin validación comunitaria. La torre de visión está en BF16 (3,11 GiB) y no se cuantiza, lo que incrementa el peso total. El formato de pesos Loom es propietario de la librería `hrx-loom`, lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release compañera CROWN: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN
- Licencia: LICENSE.md (referenciado en la model card, sin URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

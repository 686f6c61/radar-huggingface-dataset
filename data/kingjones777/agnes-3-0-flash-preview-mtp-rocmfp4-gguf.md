# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF es una cuantización comunitaria en formato GGUF del checkpoint Preview de Agnes-3.0-Flash, un modelo multimodal (texto e imagen) de 33B parámetros densos desarrollado por Agnes AI. La conversión la firma el usuario kingjones777 y está específicamente optimizada para hardware AMD, en particular el SoC Ryzen AI Max+ 395 con GPU integrada Radeon 8060S (gfx1151, arquitectura Strix Halo), mediante el formato de cuantización propietario ROCmFP4/ROCmFPX y el runtime Super ROC, un fork de llama.cpp con soporte ROCm.

El modelo base emplea una arquitectura híbrida que combina capas de atención global con capas gated-delta-rule (una forma de atención lineal con estado recurrente), con una ventana de contexto de 262.144 tokens y soporte de visión mediante proyector incluido. La relevancia de esta ficha radica en que es la primera build ROCmFP4 de Agnes publicada en el Hub, e incorpora el cabezal MTP (multi-token prediction) empotrado en cada archivo para decodificación especulativa, lo que reduce el coste de almacenamiento del draft head de 1,91 GiB a 258-270 MiB.

Es importante señalar que se trata del checkpoint Preview: Agnes AI indica que su modelo de producción vía API (con contexto de 1M) es un checkpoint distinto y que los benchmarks publicados para ese modelo no aplican a estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas de atención global + capas gated-delta-rule (atención lineal); MLP SwiGLU paralelo plegado a MLP estándar `qwen35`; cabezal MTP integrado |
| Parametros totales | 33B (dense, según model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); 65.536 tokens en la configuración de ejemplo medida |
| Tipos de cuantizacion | ROCmFP4 (Q4_0-ROCmFP4-STRIX_LEAN, Q4_0-ROCmFP4-COHERENT), ROCmFPX (Q8_0-ROCmFPX, Q8_0-ROCmFPX-AGENT), Q8_0 para el sidecar MTP, BF16 de referencia |
| Idiomas soportados | No disponible (la metadata del repo no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Super ROC) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Flash combina dos tipos de capa: atención global estándar y capas gated-delta-rule, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en contextos largos. El MLP original presenta una rama SwiGLU paralela que, en esta build, se pliega de forma exacta (verificada bit a bit) en un MLP estándar del tipo `qwen35`, lo que permite cargar los pesos en llama.cpp sin parches específicos de Agnes. El modelo es multimodal: incluye proyector de visión para entrada de imagen junto a texto.

La cuantización se realizó con `llama-quantize --output-tensor-type q6_K` sobre un volcado BF16, y cada archivo GGUF lleva empotrado el bloque MTP (multi-token prediction) para decodificación especulativa. Existe también una variante con matriz de importancia (imatrix) publicada en un repositorio separado. No se dispone de detalles sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento controlable (`--think off` en los ejemplos).
- Procesamiento de imagen junto a texto (pipeline image-text-to-text), con proyector de visión incluido.
- Generación de código: la model card reporta mediciones específicas de generación de código (29,2 tok/s de media en 6 prompts).
- Tool calling / function calling: se reporta 7/7 aciertos con `tool_choice` en modo `required` y 7/7 en modo `auto`.
- Decodificación especulativa mediante cabezal MTP integrado o sidecar Q8_0 (`--mtp-model`), con 1086/1514 tokens draft aceptados en las pruebas.
- Conversacional multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en equipos Strix Halo: el modelo está calibrado para el Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde la build Q4_0-ROCmFP4-STRIX_LEAN (16,82 GiB) deja margen amplio para el sistema operativo y otras cargas, con 423 tok/s de prompt processing y 21,5-29,2 tok/s de generación.
- Asistente de código en estación de trabajo: con tool calling fiable (7/7 en las pruebas) y modo de razonamiento desactivable, puede integrarse en flujos de edición de código con contexto de 65.536 tokens, suficiente para repositorios medianos.
- Análisis de documentos e imágenes: el proyector de visión permite describir capturas, diagramas o documentos escaneados junto a preguntas en texto, útil en tareas de extracción de información.
- Agentes multi-paso: la combinación de tool calling, contexto largo (262.144 tokens en el base) y decodificación especulativa MTP lo hace adecuado para bucles de agente con múltiples llamadas a herramientas, donde la latencia de generación importa.
- Evaluación de cuantizaciones en hardware AMD: los datos de KLD, perplejidad y aceptación de draft permiten a investigadores comparar tiers (LEAN vs COHERENT vs Q8_0) y decidir el equilibrio calidad/velocidad para su caso.
- Servidor local compatible con API OpenAI: el flag `--served-model-name` y el tag `endpoints_compatible` permiten sustituir un endpoint remoto por inferencia local en prototipos y pruebas de integración.
- Procesamiento por lotes de código con decodificación especulativa: el sidecar MTP Q8_0 permite separar el cabezal de draft del tronco cuantizado, útil cuando se quiere reutilizar el mismo draft head entre distintas cuantizaciones del tronco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son de rendimiento y calidad de cuantización:

| Archivo | ftype | Tamano | BPW | KLD vs BF16 | Top-1 igual | PPL (x BF16) | TG MTP ROCm | TG MTP Vulkan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_0-ROCmFP4-STRIX_LEAN | 106 | 16,82 GiB | 4,42 | 0,0438 ± 0,0010 | 91,29 % | 6,4877 ± 0,0792 (x1,0250) | 26,64 tok/s | 27,31 tok/s |
| Q4_0-ROCmFP4-COHERENT | 102 | 17,77 GiB | 4,67 | 0,0385 ± 0,0009 | 91,39 % | 6,4290 ± 0,0780 (x1,0157) | 24,76 tok/s | 23,51 tok/s |
| Q8_0-ROCmFPX-AGENT | 115 | 31,91 GiB | 8,39 | 0,0074 ± 0,0007 | 96,73 % | 6,3014 ± 0,0758 (x0,9955) | 16,97 tok/s | 14,97 tok/s |
| Q8_0-ROCmFPX | 111 | 31,46 GiB | 8,27 | 0,0108 ± 0,0008 | 96,04 % | 6,3176 ± 0,0761 (x0,9981) | 16,42 tok/s | 16,17 tok/s |

Mediciones adicionales en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.2.4, una petición a la vez, temperatura 0 y caché de prompt fría: prompt processing de 423,0 tok/s con un prompt de 1566 tokens; generación de 21,5 tok/s tras ese prompt (hasta 256 tokens); generación de código de 29,2 tok/s de media (rango 23,4-32,0) en 6 prompts; y 1086/1514 tokens draft aceptados. La model card advierte que no hay medición de calidad registrada para el sidecar MTP Q8_0.

## Requisitos de hardware

- VRAM/memoria: entre 16,82 GiB (Q4_0-ROCmFP4-STRIX_LEAN) y 31,91 GiB (Q8_0-ROCmFPX-AGENT) para los pesos; el repo completo ocupa 109,3 GB. El proyector de visión y el cabezal MTP añaden unos 258-270 MiB en los archivos de 4 bits.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada, donde se midieron los números anteriores.
- Otras GPU AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1 de Super ROC; sin velocidades publicadas para esos chips.
- GPU NVIDIA: no disponible (la build está orientada a ROCm; no se reportan datos en CUDA).
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- Despliegue: Super ROC (fork de llama.cpp, https://github.com/kingjones30/superroc), con `llama-server` parcheado para que la caché de prompt funcione con MTP activo. Backend ROCm 7.2.4 y también Vulkan (velocidades ligeramente distintas, ver tabla).
- Latencia y throughput: ver tabla de benchmarks; en la configuración de ejemplo con `--context 65536 --speculative mtp -d 4 --min-draft-tokens 1` se obtienen los valores citados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de Agnes-3.0-Flash frente a alternativas en la información proporcionada. La comparación se limita a características estructurales:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agnes-3.0-Flash Preview (esta build) | 33B dense | 262.144 tokens | Apache-2.0 | Multimodal texto+imagen, híbrido atención global + gated-delta-rule, MTP integrado |
| Agnes-3.0-Flash (modelo de producción API) | No disponible | 1M tokens | No disponible | Checkpoint distinto; sus benchmarks no aplican a estos pesos |
| Otras cuantizaciones GGUF de Agnes | 33B dense | 262.144 tokens | Apache-2.0 | Builds imatrix en repo separado; sin datos comparativos de rendimiento en la información disponible |

No se identifican en la información proporcionada otros modelos de la misma categoría (33B multimodal con contexto >200K y licencia Apache-2.0) con los que comparar métricas.

## Limitaciones y advertencias

- Es el checkpoint Preview: Agnes AI advierte que su modelo de producción (API, 1M de contexto) es otro checkpoint y que los benchmarks publicados para ese modelo no son válidos para estos pesos.
- No hay medición de calidad registrada para el sidecar MTP Q8_0 publicado el 2026-10-25.
- La cuantización Q4_0-ROCmFP4-STRIX_LEAN tiene una divergencia KL de 0,0438 y un 91,29 % de coincidencia top-1 frente a BF16, con perplejidad un 2,5 % superior; para tareas sensibles a la precisión conviene usar las variantes Q8_0-ROCmFPX (KLD 0,0074-0,0108).
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); no hay datos para otras GPU AMD ni para NVIDIA.
- El soporte en otras GPU AMD es preview y no está validado en velocidad; el propio autor pide reportes en el issue #4 del repositorio.
- La caché de prompt con MTP activo requiere un parche de `llama-server` incluido en `recipe/patches/`; sin él, una build de esta línea ROCmFPX no reutiliza nada mientras el cabezal está cargado.
- Riesgo de alucinación y sesgos: no disponible (no hay evaluación publicada en la información proporcionada).
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe más allá de lo que indique el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero al ser una cuantización comunitaria conviene verificar la licencia del modelo base Agnes-AI/Agnes-3.0-Flash antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Build con imatrix: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4

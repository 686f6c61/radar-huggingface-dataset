# karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ es una cuantización GGUF de un modelo denso de 30B (27.854.794.241 parámetros reales según los metadatos del Hub) derivada de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicada por el usuario karwin7664. Su propósito no es entrenar un modelo nuevo, sino empaquetar el modelo base en recetas de cuantización específicas para GPUs Blackwell de consumo con 12 GB de VRAM bajo Windows WDDM (RTX 5070 12GB), de modo que un modelo de 30B quepa íntegramente en memoria de vídeo sin desbordamiento a CPU o PCIe.

El paquete incluye dos variantes de 12 GB (`win12g` y `win12g_dflash`) más un drafter comprimido de decodificación especulativa (`dflash2_vtq_t3`), con tamaños en disco de 10,44 GiB, 9,54 GiB y 1,24 GiB respectivamente. La receta combina pesos NVFP4 en embeddings, VTQ en cabeza y capas de atención/FFN, y un formato propietario orientado al runtime BlackwellXceed-Dense (`bxd`). Es relevante porque demuestra que un modelo denso de 30B puede ejecutarse con 0 % de offload en una GPU de 12 GB, alcanzando hasta 295,9 tok/s con decodificación especulativa en los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas según la receta de cuantización; detalles de atención no disponibles) |
| Parametros totales | 27.854.794.241 (metadatos del Hub; el nombre del repo indica 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en la variante `win12g` con KV INT8 (según los ejemplos de uso de la model card) |
| Tipos de cuantizacion | NVFP4 (embeddings), VTQ_T3, VTQ_T3P5, VTQ_T2P5; 3,22 bpw efectivos en `win12g`, 2,94 bpw en `win12g_dflash` |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime BlackwellXceed-Dense / `bxd`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de indicar que es denso y de 52 capas (52L Attn & FFN en la receta de cuantización). El trabajo publicado por karwin7664 es exclusivamente de cuantización y empaquetado: no se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO del modelo original.

La innovación técnica destacable está en la receta de cuantización: embeddings en NVFP4, cabeza en VTQ_T3P5 y capas de atención y FFN en VTQ_T3 (o VTQ_T2P5 en las FFN locales de la variante dflash), con métricas de calidad reportadas como SQNR de 16,18 dB (`win12g`) y 15,24 dB (`win12g_dflash`). La variante dflash añade un drafter de 5 capas y 1,24 GiB para decodificación especulativa, y el runtime convierte VTQ a MXFP8 para usar Tensor Cores en la fase de prefill.

## Capacidades

- Generación de texto en inglés y coreano, con soporte multilingüe declarado en los metadatos.
- Generación de código: los benchmarks del autor incluyen tareas como `binary_search` y generación de JSON.
- Salida estructurada: la model card reporta benchmarks con JSON libre y JSON guiado por JSON Schema (modo schema-lossless).
- Decodificación especulativa mediante el drafter DFlash-2 incluido (hasta 15,94 tokens aceptados por paso en tareas estructuradas).
- Ejecución 100 % en VRAM en GPUs Blackwell de 12 GB bajo Windows WDDM.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente local en RTX 5070 12GB: el paquete permite ejecutar un modelo denso de 30B íntegramente en VRAM (9,73 GiB en la variante `win12g`), útil para desarrolladores que quieren un modelo grande sin depender de la nube ni de offload a CPU.
- Generación de código en estación de trabajo: con el drafter DFlash-2 se reportan 159,96 tok/s en tareas de código en inglés y 270,94 tok/s en coreano sobre una RTX 5060 Ti, por lo que en una RTX 5070 (672 GB/s frente a 448 GB/s) el rendimiento sería aún mayor.
- Salida JSON para pipelines de datos: el modo JSON guiado por esquema (128,95 tok/s en inglés, 179,14 tok/s en coreano) lo hace adecuado para extracción estructurada de información en procesos batch locales.
- Procesamiento de documentos largos: la variante `win12g` admite contexto de hasta 32.768 tokens con KV en INT8, útil para análisis de documentos extensos o conversaciones multi-turno largas.
- Prototipado de agentes locales con latencia baja: la decodificación especulativa con hasta 15,94 tokens por paso en salidas estructuradas reduce la latencia percibida en flujos con formato predecible.
- Evaluación e investigación de cuantización: el paquete sirve como referencia reproducible de recetas VTQ/NVFP4 con métricas SQNR y bpw efectivos para investigadores que estudian el impacto de la cuantización agresiva en modelos densos de 30B.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con licencia Apache-2.0, es apto para escenarios donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RTX 5060 Ti (448 GB/s), temperatura 0,0 y mejor de 3 ejecuciones, con la variante `Win12G-DFlash + DFlash-2 VTQ_T3` (10,53 GiB de VRAM total, 0 % de offload):

| Benchmark | Idioma | Modo | Lossless (tok/s) | E[τ] | Adaptive Relax (tok/s) |
|---|---|---|---:|---:|---:|
| Win12G High-Q Pure AR | EN | to=user | 33,89 | 1,00 | — |
| structured_c1 (1→200) | EN | to=user | 295,93 | 15,94 | — |
| code_c1 (binary_search) | EN | to=user | 159,96 | 8,50 | 191,85 |
| prose_c1 (hash map) | EN | to=self | 74,74 | 3,59 | 88,50 |
| json_c1 (free JSON) | EN | to=user | 126,80 | 6,54 | 153,76 |
| json_guided_c1 (JSON Schema) | EN | to=user | 128,95 | 6,89 | — (schema-lossless) |
| structured_c1 | KO | to=user | 294,46 | 15,94 | — |
| code_c1 | KO | to=user | 270,94 | 14,33 | 270,60 |
| prose_c1 | KO | to=self | 58,00 | 2,74 | 66,77 |
| json_c1 | KO | to=user | 151,98 | 7,97 | 145,83 |
| json_guided_c1 (JSON Schema) | KO | to=user | 179,14 | 9,81 | — (schema-lossless) |

Prefill puro (VTQ → MXFP8 Tensor Core, RTX 5060 Ti):

| Variante | 4K | 16K | 32K |
|---|---:|---:|---:|
| Win12G High-Q | 1.568,4 tok/s | 1.473,6 tok/s | 1.380,2 tok/s |
| Win12G-DFlash | 1.570,1 tok/s | 1.473,9 tok/s | 1.380,6 tok/s |

El autor indica que la RTX 5070 12GB tiene 672 GB/s de ancho de banda (1,50× el de la RTX 5060 Ti), por lo que la decodificación escalaría aproximadamente 1,4–1,5× por encima de estas cifras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 9,73 GiB para `win12g`; 8,82 GiB para el target `win12g_dflash` más ~1,15 GiB del drafter (10,53 GiB en total). El modelo base en NVFP4 puro ocupa 14,61 GiB.
- GPU objetivo: RTX 5070 12GB (Blackwell, `sm_120a`) bajo Windows WDDM, con ~10,5–10,8 GiB de VRAM utilizable.
- Benchmarks medidos en RTX 5060 Ti (448 GB/s); el autor proyecta 1,4–1,5× más rendimiento en RTX 5070.
- No cabe en GPUs consumer de 8 GB ni en arquitecturas anteriores a Blackwell con este runtime.
- Despliegue: exclusivamente mediante BlackwellXceed-Dense (`bxd`); no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Throughput de decodificación: 33,89 tok/s en AR puro y hasta 295,93 tok/s con decodificación especulativa en tareas estructuradas (RTX 5060 Ti).
- Prefill: 1.380–1.570 tok/s entre 4K y 32K de contexto (RTX 5060 Ti).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ | 27,85B (denso) | Hasta 32K (KV INT8) | VTQ + NVFP4, 3,22 bpw | Apache-2.0 | GGUF vía `bxd` |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | 27,85B (denso) | No disponible | NVFP4/VTQ para 16 GB | Apache-2.0 | GGUF vía `bxd` |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 27,85B (denso) | No disponible | NVFP4 puro (14,61 GiB) | Apache-2.0 | Pesos base en el Hub |

No se dispone de datos de rendimiento de calidad para comparar con modelos de otros autores; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización es muy agresiva (2,94–3,22 bpw efectivos, SQNR de 15,24–16,18 dB), lo que puede degradar la calidad frente al modelo base; no se publican evaluaciones de calidad que lo cuantifiquen.
- El paquete depende de un runtime propio y no estándar (BlackwellXceed-Dense / `bxd`) y de la arquitectura Blackwell (`sm_120a`); no es portable a llama.cpp, vLLM u otros motores sin conversión.
- Los benchmarks corresponden a una RTX 5060 Ti y a tareas sintéticas del propio autor; no hay validación independiente.
- Soporte de idiomas limitado a inglés, coreano y multilingüe genérico; no se detalla la cobertura real del resto de idiomas.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones.
- El modelo tiene 63 descargas y 0 likes, con lo que la validación comunitaria es mínima.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar el archivo LICENSE del repo y las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ
- Variante 16 GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Repositorio del runtime: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Modelo base: meta-models/Muse-Glimmer-1.5-30B-NVFP4 (referenciado en los metadatos, sin URL directa en la información disponible)

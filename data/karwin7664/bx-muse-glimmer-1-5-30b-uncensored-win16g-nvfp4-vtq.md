# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ es una cuantización GGUF híbrida (NVFP4 + VTQ) del modelo Muse-Glimmer-1.5-30B-Uncensored, preparada por el usuario karwin7664 para ejecutarse íntegramente en VRAM en GPU Blackwell de consumo con 16 GB (RTX 5060 Ti 16GB, RTX 5080 16GB) bajo Windows WDDM. El objetivo declarado es encajar el modelo objetivo de 30B, un drafter especulativo DFlash-2 en NVFP4 y una caché KV INT8 en un total de 13,94 GiB a 4K de contexto, sin desbordamiento a CPU ni PCIe.

El modelo base es una variante "uncensored" (abliterada) de Muse-Glimmer-1.5-30B de Meta, publicada por OpenUncensored, en la que solo se modifican 104 matrices `self_attn.o_proj` y `mlp.down_proj` para eliminar rechazos; el resto de tensores permanece idéntico byte a byte a la release oficial QAT NVFP4 de Meta, incluyendo el codificador de visión de 50 capas y el drafter DFlash-2. La relevancia de esta ficha reside en que permite ejecutar un modelo de 30B multimodal con cuantización NVFP4 nativa de tensor cores Blackwell en hardware de gama consumidor con 16 GB de VRAM.

Los metadatos del Hub reportan 2.772.159.780 parámetros de pesos completos, un tamaño de repositorio de 18,3 GB, licencia Apache 2.0 y soporte declarado de inglés, coreano y multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (BlackwellXceed-Dense, tag `blackwellxceed-dense`), con codificador de visión de 50 capas y drafter especulativo DFlash-2 |
| Parámetros totales | 2.772.159.780 según metadatos del Hub (la denominación del modelo indica 30B; no disponible la cifra exacta de parámetros del modelo base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card menciona configuración de referencia a 4K de contexto) |
| Tipos de cuantizacion | NVFP4 (atención `o_proj`), VTQ_T3P5 (FFN `down_proj`), caché KV INT8, drafter DFlash-2 en NVFP4 |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, según la herramienta VTQ 1.0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Muse-Glimmer-1.5-30B, con un codificador de visión de 50 capas y un drafter especulativo DFlash-2 para decodificación especulativa. La cuantización híbrida combina NVFP4 en las proyecciones de atención `o_proj` (copia bit-exacta de la cuantización NVFP4 con proyección `v` restringida de melkorvp, con un error medio `|vᵀW|` del 1,00% respecto a la base, en un rango de 0,65% a 1,87%) y VTQ_T3P5 en el FFN (SQNR medio de 18,93 dB), con un residuo de `down_proj` a lo largo de `v` del 10,41% local y 10,95% global, en línea con el suelo de ruido isotrópico de Hadamard (11,3%) y sin sesgo direccional de rechazo. El proceso parte de la release oficial QAT NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`), pasa por la variante NVFP4 de melkorvp y se convierte a GGUF mediante la herramienta VTQ 1.0, un cuantizador vectorial/de retícula libre de calibración.

La variante sin censura se obtuvo mediante abliteración en el espacio de pesos: `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` edita únicamente 104 matrices `self_attn.o_proj` y `mlp.down_proj`, reduciendo las negativas de 99/100 a 5/100 tanto en esfuerzo de razonamiento `low` como `xhigh`, con MMLU sin cambios (87,7% a 87,7%) y una deriva KL en entradas inocuas de 0,017. El resto de tensores (`q/k/v/gate_proj`, `mlp.gate/up_proj`, `embed_tokens`, `lm_head`, el codificador de visión de 50 capas y las normas) permanece byte a byte idéntico a la release oficial, lo que mantiene la compatibilidad total con DFlash-2 y con el codificador de visión estándar. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la model card disponible.

## Capacidades

- Generación de texto y razonamiento en varios niveles de esfuerzo declarados (`low` y `xhigh`).
- Capacidades de visión mediante el codificador de visión de 50 capas conservado intacto respecto a la release oficial de Meta.
- Decodificación especulativa con el drafter DFlash-2 en NVFP4, incluido en el bundle.
- Soporte multilingüe declarado: inglés, coreano y otros idiomas.
- Comportamiento sin censura (abliterado): reducción de rechazos de 99/100 a 5/100 en los niveles de esfuerzo evaluados.
- Ejecución optimizada para GPU Blackwell (`sm_120a`) con tensor cores nativos NVFP4.
- Compatibilidad con los motores de inferencia del ecosistema Xceed (CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en RTX 5060 Ti 16GB o RTX 5080 16GB bajo Windows: el bundle está diseñado para caber en 13,94 GiB de VRAM a 4K de contexto con caché KV INT8 y drafter incluidos, sin desbordamiento a CPU ni PCIe, lo que permite usar el modelo en estaciones de trabajo con Windows WDDM (~14,0–14,5 GiB de VRAM utilizable).
- Inferencia multimodal de visión en escritorio: el codificador de visión de 50 capas se conserva byte a byte respecto a la release oficial, por lo que se puede usar para tareas de descripción de imagen, análisis de documentos o extracción de información visual sin reentrenamiento.
- Investigación sobre alineación y seguridad: la variante abliterada, con MMLU sin cambios (87,7%) y una deriva KL de 0,017 en entradas inocuas, sirve para estudiar el efecto de la abliteración selectiva de 104 matrices en el comportamiento de rechazo.
- Despliegue de cuantización híbrida NVFP4 + VTQ: útil para evaluar el rendimiento de la cuantización vectorial libre de calibración VTQ_T3P5 en FFN frente a NVFP4 en atención dentro de un mismo modelo, con SQNR medido de 18,93 dB.
- Servicio multilingüe en inglés y coreano: el modelo declara soporte para ambos idiomas, adecuado para aplicaciones de generación de texto en esos mercados.
- Integración en pipelines de la familia Xceed: los motores CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense y HopperXceed-Dense aportan rutas de ejecución para GPU Blackwell, Ada Lovelace y Hopper respectivamente, lo que permite reutilizar el mismo formato GGUF en distintos entornos (la ruta Ada convierte NVFP4 a FP8 mediante el puente QMMA; la Hopper usa W4A8-FP8 con WGMMA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos recogidos en la model card son:

| Métrica | Valor |
|---|---|
| MMLU (antes/después de abliteración) | 87,7% → 87,7% |
| Tasa de rechazos (antes/después) | 99/100 → 5/100 (en `low` y `xhigh`) |
| Deriva KL en entradas inocuas | 0,017 |
| SQNR medio de la FFN (VTQ_T3P5) | 18,93 dB |
| Error medio `|vᵀW|` en atención `o_proj` (NVFP4) | 1,00% (rango 0,65%–1,87%) |
| Residuo de `down_proj` a lo largo de `v` | 10,41% local / 10,95% global |

No hay resultados de HumanEval, GSM8K, MMLU-Pro ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,94 GiB totales para modelo + drafter DFlash-2 NVFP4 + caché KV INT8 a 4K de contexto, con 0% de desbordamiento a CPU/PCIe.
- GPU recomendadas: RTX 5060 Ti 16GB y RTX 5080 16GB (objetivo declarado con arquitectura Blackwell `sm_120a`); también soportado vía motores compatibles en B200, B300 Ultra, RTX PRO 6000, DGX Spark (`sm_100a/103a/120a/121a`), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, `sm_89`) y Hopper (H100 SXM5/PCIe/NVL, H200, GH200, `sm_90a`).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16GB y RTX 5080 16GB; también en GPU Ada y Hopper mediante los motores compatibles.
- Opciones de despliegue: CUDAXceed (hub unificado), BlackwellXceed-Dense (nativo Blackwell), AdaXceed-Dense (puente NVFP4 → FP8 QMMA), HopperXceed-Dense (W4A8-FP8 WGMMA), BlackwellXceed y AdaXceed/HopperXceed para modelos MoE + Dense. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La latencia se beneficia de la decodificación especulativa con DFlash-2, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 2.772.159.780 según metadatos Hub (denominación 30B) | No disponible (referencia a 4K) | MMLU 87,7%; tasa de rechazo 5/100 | Apache 2.0 | Hugging Face, 5.307 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | MMLU 87,7%; rechazos 5/100 | No disponible | Hugging Face (modelo base) |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B | No disponible | NVFP4 en `o_proj` con error medio 1,00% | No disponible | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | Release oficial QAT NVFP4 de Meta | No disponible | Hugging Face (modelo base) |

El resto de alternativas de la misma categoría (30B densos multimodal con cuantización de 16 GB de VRAM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la edición de 104 matrices suprime los mecanismos de rechazo (5/100 frente a 99/100), por lo que puede generar contenido que otros modelos rechazarían; requiere filtros y supervisión propios si se usa en producción.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de tasas de alucinación.
- Sesgos conocidos: no se documentan sesgos específicos en la model card; el soporte multilingüe declarado se limita a inglés, coreano y "multilingüe" sin detalle por idioma.
- Longitud de contexto: no disponible; el diseño apunta a 4K de contexto con caché KV INT8, y no se documenta la ventana máxima real del modelo base.
- Restricciones de licencia: Apache 2.0 para este artefacto; no se especifica la licencia de los modelos base (OpenUncensored, melkorvp, meta-models), lo que conviene verificar antes de uso comercial.
- Objetivo de plataforma muy específico: el rendimiento nativo está atado a GPU Blackwell (`sm_120a`) y a los motores de la familia Xceed; fuera de ellos no se documenta compatibilidad con motores estándar como llama.cpp, vLLM u Ollama.
- Cifra de parámetros conflictiva: los metadatos del Hub indican 2.772.159.780 parámetros mientras la denominación del modelo indica 30B; conviene verificar la arquitectura real antes de dimensionar despliegues.
- Dependencia de una cadena de conversiones (Meta QAT → melkorvp NVFP4 → OpenUncensored → VTQ GGUF) en la que solo se documenta la verificación bit-exacta de la atención `o_proj` y las métricas de SQNR del FFN, no una evaluación de extremo a extremo del modelo convertido.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Cuantización NVFP4 intermedia: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Release QAT oficial NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- BlackwelXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ/blob/main/README.ko.md
- X / Twitter: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

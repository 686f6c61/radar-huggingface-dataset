# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ

## Resumen
BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ es un bundle GGUF híbrido (NVFP4 + VTQ) de un modelo de lenguaje de 30B de parámetros derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez construido sobre la versión QAT oficial de Meta (meta-models/Muse-Glimmer-1.5-30B-NVFP4). Lo publica el usuario karwin7664 y está pensado para GPUs Blackwell de consumo (RTX 5060 Ti 16GB y RTX 5080 16GB) bajo Windows WDDM.

El objetivo del paquete es que el modelo objetivo de 30B sin censura, un drafter especulativo DFlash-2 en NVFP4 y una caché KV en INT8 quepan íntegramente en VRAM (13,90 GiB totales a 4K de contexto, sin offload a CPU ni PCIe). Incluye además un codificador de visión de 50 capas en MXFP8/NVFP4, por lo que cubre generación de texto y entrada multimodal.

Su relevancia radica en la combinación de cuantización NVFP4 nativa para sm_120a, cuantización VTQ en las capas FFN, decodificación especulativa y un pipeline de conversión reproducible mediante la herramienta BlackwellXceed-Dense (bxd). La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas) con codificador de visión de 50 capas; decodificación especulativa con drafter DFlash-2 (5 capas) |
| Parámetros totales | 30B (nombre del modelo); 2.772.159.780 según metadatos del Hub para los pesos del repo |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 192K en Windows WDDM y 256K en Linux 16GB en modo AR puro; 8K en Windows / 32K en Linux con DFlash-2 NVFP4; hasta 20K en Windows / 128K en Linux con DFlash-2 VTQ_T3 |
| Tipos de cuantización | NVFP4 (atención, LM head y embeddings), VTQ_T3P5 (FFN, 3,85 bpw efectivos), MXFP8/NVFP4 (visión), INT8 (caché KV) |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas con un codificador de visión de 50 capas. La versión de la que deriva, OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, aplica una ablación selectiva sobre 104 matrices `self_attn.o_proj` y `mlp.down_proj`, reduciendo las negativas de 99/100 a 5/100 tanto en esfuerzo de razonamiento `low` como `xhigh`, manteniendo MMLU en 87,7% y con una deriva KL de 0,017. El resto de tensores (q/k/v/gate_proj, mlp.gate/up_proj, embed_tokens, lm_head, codificador de visión y normas) permanecen idénticos byte a byte a la release QAT NVFP4 oficial de Meta.

La conversión a GGUF preserva la proyección `o_proj` en NVFP4 bit-exacta respecto a la versión de melkorvp (error medio |vᵀW| del 1,00%, rango 0,65%-1,87%). Las capas FFN se cuantizan con VTQ_T3P5, con un SQNR medio de 18,93 dB y un residuo de `down_proj` a lo largo de `v` del 10,41% local y 10,95% global, en línea con el suelo de ruido isotrópico de Hadamard (11,3%), sin sesgo direccional de rechazo. El paquete integra un drafter especulativo DFlash-2 de 5 capas con B=16 y un codificador de visión QAT MXFP8/NVFP4.

## Capacidades
- Generación de texto y razonamiento en inglés, coreano y otros idiomas multilingües.
- Modo de razonamiento con niveles de esfuerzo configurables (`low` y `xhigh` según la model card del upstream).
- Entrada multimodal de visión mediante el codificador de 50 capas incluido en el bundle.
- Decodificación especulativa sin pérdida con el drafter DFlash-2 NVFP4.
- Servidor compatible con la API de OpenAI y Web UI mediante `bxd serve`.
- Modo de visión en streaming para mantener 0 VRAM en reposo.
- Comportamiento sin censura (abliterated) con rechazos reducidos a 5/100.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Asistente local en GPU de consumo: el bundle cabe en 13,90 GiB de VRAM a 4K de contexto en una RTX 5060 Ti 16GB o RTX 5080 16GB bajo Windows WDDM, lo que permite ejecutar un modelo de 30B sin offload a CPU ni tráfico PCIe.
- Generación de código asistida: el ejemplo de la model card muestra la generación de una búsqueda binaria en Python con decodificación especulativa DFlash-2, adecuada para entornos de desarrollo local sin dependencia de la nube.
- Análisis de imágenes en local: el codificador de visión de 50 capas en MXFP8/NVFP4, con modo streaming, permite procesar entradas visuales manteniendo el presupuesto de VRAM bajo control.
- Servidor OpenAI-compatible para aplicaciones internas: `bxd serve` expone una API compatible con OpenAI y una Web UI, útil para integrar el modelo en herramientas propias sin reescribir clientes.
- Investigación sobre cuantización y decodificación especulativa: el bundle sirve como referencia reproducible de NVFP4 + VTQ + DFlash-2 sobre arquitecturas Blackwell sm_120a, con verificación bit-exacta documentada.
- Evaluación de modelos sin censura: para estudios comparativos sobre alineación y tasas de rechazo, con métricas publicadas (99/100 → 5/100) y MMLU sin degradación (87,7%).
- Despliegue en contextos con requisitos de privacidad: al ejecutarse íntegramente en local, evita el envío de datos a servicios externos.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son los del upstream y las métricas de cuantización:

| Métrica | Valor |
|---|---|
| MMLU (upstream, antes/después de ablación) | 87,7% → 87,7% |
| Tasa de rechazo (low y xhigh) | 99/100 → 5/100 |
| Deriva KL tras ablación | 0,017 |
| SQNR medio VTQ_T3P5 (FFN) | 18,93 dB |
| Error medio |vᵀW| en o_proj NVFP4 | 1,00% (rango 0,65%-1,87%) |
| Residuo down_proj a lo largo de v | 10,41% local / 10,95% global |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 11,78 GiB para el modelo principal, ~1,55 GiB para el drafter DFlash-2 NVFP4 y 1,61 GiB para el codificador de visión (o streaming); total 13,90 GiB a 4K de contexto con drafter activo en Windows WDDM.
- GPUs recomendadas: RTX 5060 Ti 16GB y RTX 5080 16GB (objetivo declarado, sm_120a). Para NVFP4 puro (14,61 GiB) se indica RTX 5090 32GB o Linux 16GB. Existe una variante Win12G para RTX 5070 12GB.
- Cabe en GPU de consumo: sí, en las RTX 5060 Ti 16GB, RTX 5080 16GB y RTX 5070 12GB (variante específica).
- Opciones de despliegue: herramienta BlackwellXceed-Dense (`bxd run`, `bxd serve`, `bxd plan`), con servidor OpenAI-compatible y Web UI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa sin pérdida con DFlash-2, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 30B (denso) | Hasta 192K AR / 8K con drafter (Win) | Apache-2.0 | GGUF en Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Apache-2.0 (según derivación) | Hugging Face |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B | No disponible | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del MMLU del upstream (87,7%) y las métricas de cuantización.

## Limitaciones y advertencias
- Modelo abliterated: la eliminación selectiva de rechazos implica que puede generar contenido que otros modelos alineados rechazarían; requiere políticas de uso y supervisión en producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual para esta variante cuantizada.
- Cuantización agresiva: las capas FFN en VTQ_T3P5 (3,85 bpw efectivos, SQNR 18,93 dB) introducen ruido de cuantización que puede afectar a tareas sensibles a precisión.
- Contexto efectivo limitado con drafter: en Windows WDDM el contexto con DFlash-2 NVFP4 baja a 8K, muy por debajo de los 192K en modo AR puro.
- Compatibilidad de hardware restringida: el formato NVFP4 y sm_120a están orientados a GPUs Blackwell; no se documenta soporte en arquitecturas anteriores.
- Dependencia de herramienta propia: el despliegue se documenta únicamente con BlackwellXceed-Dense (bxd), no con runtimes estándar.
- Idiomas: el soporte declarado se centra en inglés y coreano; el rendimiento en español no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card remite a `USAGE_POLICY.md`, cuyo contenido no está disponible en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Base NVFP4 (melkorvp): https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Base QAT oficial (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante 12GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Herramienta BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- README en coreano: README.ko.md (en el repositorio de Hugging Face)

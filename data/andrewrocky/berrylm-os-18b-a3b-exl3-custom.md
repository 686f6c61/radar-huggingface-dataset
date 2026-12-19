# AndrewRocky/BerryLM-OS-18B-A3B-exl3-custom

## Resumen

BerryLM-OS-18B-A3B-exl3-custom es una cuantización EXL3 (formato de ExLlamaV3) del modelo base rwb-ai/BerryLM-OS, un modelo de lenguaje de arquitectura híbrida MoE con aproximadamente 18,3 mil millones de parámetros totales y unos 3,2 mil millones activos por token. Lo publica el usuario AndrewRocky en Hugging Face y está pensado para servir el modelo mediante ExLlamaV3 y TabbyAPI con distintos niveles de compresión (desde 6,90 bpw hasta 1,70 bpw).

La relevancia de esta ficha radica en que el modelo base combina atención lineal KDA (Kernel-based Delta Attention) con atención completa en una proporción 3:1, además de Gated Block AttnRes, una arquitectura que reduce el coste de inferencia en contextos largos manteniendo capacidad de razonamiento. El modelo soporta ruso e inglés, dispone de modo de razonamiento activado por defecto mediante etiquetas think y de soporte de tool calling con formato Qwen3 Coder.

Esta publicación es una cuantización, no un modelo entrenado desde cero: hereda las capacidades, sesgos y limitaciones del modelo base rwb-ai/BerryLM-OS y añade una dependencia crítica de un fork personalizado de ExLlamaV3 (exl3-custom) para poder cargar la arquitectura BerryLMForCausalLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal KDA y atención completa en proporción 3:1, más Gated Block AttnRes |
| Parámetros totales | ~18,3 B |
| Parámetros activos | ~3,2 B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 (ExLlamaV3), ramas a 6,90 bpw, 6,70 bpw, 4,32 bpw y 1,70 bpw |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3); repo de 47,9 GB con múltiples ramas |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de ~18,3 B de parámetros totales con ~3,2 B activos. La arquitectura combina capas de atención lineal KDA con capas de atención completa en una proporción 3:1, lo que reduce el coste computacional del mecanismo de atención en secuencias largas. Incorpora además Gated Block AttnRes, una variante de atención residual por bloques con compuertas, y GQA-KDA con `in_proj_z` de rango completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Las cuantizaciones EXL3 se generaron con ExLlamaV3 usando codebook `mul1`, `out_scales=auto`, Hessians de afinidad de enrutamiento por experto (`--moe_affinity_eps 0.01`) y promoción `-hq` para atención, atención lineal KDA y expertos compartidos. Las ramas disponibles cubren desde 6,90 bpw (15,28 GB) hasta 1,70 bpw (4,60 GB), con expertos enrutados entre 1 y 7 bpw según la rama y capas de atención/KDA/expertos compartidos a 5-8 bpw. Esta publicación no modifica los pesos del modelo base más allá de la cuantización.

## Capacidades

- Generación de texto en ruso e inglés.
- Modo de razonamiento activado por defecto mediante etiquetas think, desactivable por petición con `enable_thinking: false`.
- Soporte de tool calling / function calling con formato `qwen3_coder` (XML `<tool_call><function=...><parameter=...>`).
- Razonamiento multi-paso y uso en agentes, gracias al modo thinking y al soporte de herramientas.
- Capacidades multilingües limitadas a ruso e inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en ruso e inglés: el modelo puede gestionar conversaciones multi-turno con razonamiento activado por defecto, útil para consultas que requieren descomposición de pasos antes de responder.
- Agentes con tool calling: el formato Qwen3 Coder permite integrar el modelo en pipelines que invocan funciones externas, adecuado para automatización de tareas con múltiples llamadas a herramientas.
- Generación de código asistida en entornos con GPU: la rama 4,32 bpw (9,94 GB) cabe en GPUs de consumo alto y permite servir un modelo de 18 B con solo 3,2 B activos por token.
- Despliegue en servidores con VRAM limitada: la rama 1,70 bpw (4,60 GB) permite ejecutar el modelo en GPUs de gama media, a costa de pérdida de calidad.
- Procesamiento de documentos largos en ruso: la combinación de atención lineal KDA y atención completa 3:1 está diseñada para reducir el coste en contextos extensos, aunque la longitud máxima de contexto no está documentada.
- Evaluación comparativa de cuantizaciones: las cuatro ramas publicadas permiten medir el compromiso calidad/memoria en un mismo modelo base para elegir el punto de operación en producción.
- Servicio vía TabbyAPI: el autor indica compatibilidad probada con TabbyAPI (commit 5a9afb1), lo que facilita integrar el modelo como backend compatible con API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según rama: 6,90 bpw ≈ 15,28 GB de pesos; 6,70 bpw ≈ 14,86 GB; 4,32 bpw ≈ 9,94 GB; 1,70 bpw ≈ 4,60 GB (más overhead de contexto y KV cache).
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos, las ramas de 4,32 bpw y 1,70 bpw son las únicas que caben en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB para la rama 4,32 bpw con margen, o GPUs de 8-12 GB para la rama 1,70 bpw). Las ramas de 6,70-6,90 bpw requieren GPUs de 24 GB o superiores, como A100 o H100, para dejar espacio a contexto y KV cache.
- Opciones de despliegue: ExLlamaV3 con el fork personalizado `exl3-custom` (obligatorio), TabbyAPI (commit 5a9afb1 probado). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. La comparación más directa es con el propio modelo base rwb-ai/BerryLM-OS en precisión completa o BF16, del que esta publicación es una cuantización EXL3; las diferencias se limitan al tamaño en disco, el consumo de VRAM y la fidelidad numérica de cada rama.

## Limitaciones y advertencias

- Requiere un fork personalizado de ExLlamaV3 (`exl3-custom`, rama `master`/`berrylm` basada en v1.7.2); la versión upstream v1.7.2 no soporta `BerryLMForCausalLM`. Sin este fork el modelo no carga.
- Solo soporta ruso e inglés; no hay evidencia de capacidades en castellano.
- La longitud de contexto no está documentada en la información disponible.
- Al ser una cuantización, puede degradar el rendimiento respecto al modelo base, especialmente en las ramas de menor precisión (1,70 bpw y 4,32 bpw).
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base rwb-ai/BerryLM-OS.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; conviene verificar la calidad de las cuantizaciones antes de usarlas en producción.
- El repo ocupa 47,9 GB porque incluye las cuatro ramas; para descargar una sola rama hay que seleccionar la rama correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/AndrewRocky/BerryLM-OS-18B-A3B-exl3-custom
- Modelo base: https://huggingface.co/rwb-ai/BerryLM-OS
- Fork de ExLlamaV3: https://github.com/AndrewRocky/exllamav3 (ramas `master` / `berrylm`, basado en v1.7.2)
- TabbyAPI (commit probado): https://github.com/theroyallab/tabbyAPI/commit/5a9afb1620734c22aeb46af86cdd6642ea7fa970

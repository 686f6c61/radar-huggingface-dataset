# boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt

## Resumen

Qwen3.8-Flash-Next OrcaRouter-Uncensored NVFP4 Basalt es una conversión del checkpoint no censurado de OrcaRouter (derivado a su vez de Qwen3.8-Flash-Next) al formato propietario `.basalt` del motor de inferencia Basalt. Lo publica el usuario boyobob y su propósito es empaquetar en un único fichero autocontenido los pesos, el tokenizer, la plantilla de chat, el drafter MTP, el proyector de visión y el perfil de expertos, de modo que el modelo se pueda ejecutar directamente sin conversión adicional.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (entrada de imagen y texto) y una ventana de contexto de 262.144 tokens. La cuantización de los expertos enrutados es NVFP4 (formato de 4 bits de NVIDIA), mientras que las proyecciones densas se almacenan en Q8_0; el conjunto pesa 122,6 GiB en disco. La peculiaridad principal es que OrcaRouter ha aplicado abliteration (eliminación del comportamiento de rechazo), por lo que el modelo responde a peticiones que el Qwen3.8-Flash-Next original rechazaría.

Es relevante ahora porque demuestra el ecosistema de cuantizaciones alternativas alrededor de modelos frontera: permite ejecutar un MoE multimodal de gran tamaño en una sola GPU Blackwell de 32 GB manteniendo el resto de expertos en RAM, con decodificación especulativa activa y una velocidad de decodificación de alrededor de 288-564 tokens por segundo en una RTX 5090. La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; muchos datos técnicos del modelo base no están disponibles en esa información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención dispersa tipo qwen_sparse_attention, drafter MTP y proyector de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero la model card no indica el número de expertos activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados: NVFP4 (códigos de 4 bits con escalas UE4M3). Proyecciones densas: Q8_0. Router, normas, hyper-connections, indexer, PLE y embeddings: BF16/F32 según el caso. KV cache: int8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | `.basalt` (fichero único autocontenido, 131.656.814.809 bytes / 122,6 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con capacidades multimodales. La model card menciona explícitamente componentes como atención dispersa (`qwen_sparse_attention`), hyper-connections, un indexer, una tabla n-gram (PLE) y un drafter MTP para decodificación especulativa, además de un proyector de visión que habilita la entrada de imágenes. Los expertos enrutados conservan los códigos NVFP4 y las escalas UE4M3 del checkpoint de OrcaRouter sin modificar; las proyecciones de atención, GDN y expertos compartidos provienen de pesos FP8 E4M3 con escala BF16 por fila, recomputadas en f32 y cuantizadas una sola vez a Q8_0. Router, normas, hyper-connections, indexer, PLE, embeddings y cabeza de salida se mantienen en BF16 (normas en F32, cabeza y embeddings en Q8_0).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La única intervención conocida sobre el modelo base es la abliteration aplicada por OrcaRouter, que elimina el comportamiento de rechazo. La conversión a Basalt se realizó con un conversor parcheado localmente (no incluido en el repositorio upstream de Basalt) para leer checkpoints de llm-compressor/compressed-tensors, y se verificó la fidelidad de pesos: 16 expertos (tres proyecciones cada uno), 24 proyecciones FP8 y 25 filas n-gram se decodificaron y compararon con el checkpoint original, con una diferencia relativa máxima de 5,8e-8 en los expertos y coincidencia exacta en las filas n-gram. La model card indica que la puerta de calidad PPL/KLD de Basalt no se midió.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante proyector de visión copiado del pack oficial de Basalt.
- Decodificación especulativa con drafter MTP, con tasas de aceptación de borradores del 67-97 % según el tipo de tarea.
- Generación estructurada: la velocidad de decodificación en modo estructurado (564 t/s) y la aceptación de borradores del 96,8 % sugieren buen rendimiento en salidas con formato (JSON, código).
- Comportamiento sin rechazo (abliterated/uncensored): responde a peticiones que el Qwen3.8-Flash-Next original rechaza.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal grande en una sola GPU Blackwell de 32 GB: gracias a la configuración con expertos residentes en RAM y KV en int8, se puede servir el modelo completo desde una única tarjeta, lo que reduce el coste de infraestructura frente a despliegues multi-GPU.
- Procesamiento de documentos largos con imagen y texto: la ventana de 262.144 tokens y el proyector de visión permiten ingerir informes, contratos o expedientes completos con figuras y tablas en una sola pasada, sin trocear el contexto.
- Generación de salidas estructuradas en pipelines de datos: la alta tasa de aceptación de borradores en modo estructurado (96,8 %) y la velocidad de 564 t/s lo hacen adecuado para extracción de campos, clasificación con formato fijo o generación de JSON a gran escala.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como caso de estudio para medir cómo cambia el comportamiento de rechazo respecto al modelo original y para evaluar la eficacia de capas de moderación externas.
- Asistencia conversacional de alto rendimiento: con 288 t/s en decodificación de conversación en una RTX 5090, es viable para chat interactivo con baja latencia percibida en entornos de un solo usuario o pocos usuarios concurrentes.
- Prototipado de aplicaciones multimodales en local: al ser un fichero autocontenido que se descarga y ejecuta sin conversión, permite a equipos de investigación montar demos de visión-lenguaje en hardware de gama alta de consumo/prosumer.
- Evaluación comparativa de cuantizaciones: la model card ofrece medidas directas entre Q8_0 denso y Q6_K denso del pack oficial, útil para decidir el equilibrio precisión/velocidad en despliegues NVFP4.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de velocidad con `basalt-bench` (`--seed 7`, KV int8, una ejecución) en una RTX 5090 a 600 W, Ryzen Threadripper PRO 7965WX, 62 GB de RAM y build de Basalt `7d516ee073`, comparando este fichero (Q8_0 denso) con el pack NVFP4 oficial de Basalt (Q6_K denso):

| Prueba | NVFP4 oficial (Q6_K denso) | Este fichero (Q8_0 denso) | Borradores aceptados (oficial / este) |
|---|---:|---:|---|
| Lectura de prompt, 16K tokens | 7.250 t/s | 7.130 t/s | |
| Decodificación, conversación | 299 t/s | 288 t/s | 70,5 % / 71,9 % |
| Decodificación, estructurado | 593 t/s | 564 t/s | 97,3 % / 96,8 % |
| Decodificación, prosa | 306 t/s | 288 t/s | 69,5 % / 67,3 % |

El autor atribuye la pérdida de decodificación del 4-6 % al uso de pesos densos de 8 bits frente a los de 6 bits del pack oficial. Se trata de una medición de desarrollo, no de una cifra de referencia.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: el formato NVFP4 y el motor Basalt requieren esta generación.
- VRAM estimada: la configuración de ejemplo de la model card está pensada para una GPU de 32 GB, con el resto de expertos en RAM del sistema (`resident-experts: true`).
- Memoria del sistema: la configuración de referencia usa 62 GB de RAM; el fichero completo ocupa 122,6 GiB en disco.
- GPU recomendadas: RTX 5090 (usada en las mediciones), y por extensión otras Blackwell de 32 GB o más; no se documentan resultados en A100, H100 ni RTX 4090 (estas dos últimas no son Blackwell y no pueden ejecutar NVFP4 nativo).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con expertos en RAM.
- Opciones de despliegue: exclusivamente el motor Basalt (`bin/basalt serve --config basalt_config.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 288 t/s en conversación, 564 t/s en estructurado, 288 t/s en prosa y 7.130 t/s de lectura de prompt de 16K tokens, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (boyobob, Basalt Q8_0 denso) | `.basalt`, expertos NVFP4 + densos Q8_0 | 262.144 | qwen-community-1.0 | Hugging Face, requiere Basalt y GPU Blackwell |
| OrcaRouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 | Checkpoint compressed-tensors (llm-compressor) | no disponible | no disponible | Hugging Face, requiere runtime compatible con compressed-tensors |
| jesdga/Qwen3.8-Flash-Next-Basalt (pack oficial) | `.basalt`, expertos NVFP4 + densos Q6_K | 262.144 | no disponible | Hugging Face, requiere Basalt y GPU Blackwell |
| Qwen3.8-Flash-Next original | no disponible | no disponible | qwen-community-1.0 | no disponible en la información proporcionada |

La comparativa se limita a las variantes derivadas del mismo modelo base que aparecen en la información proporcionada; no se dispone de datos de benchmarks ni de parámetros para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que generará contenido que el modelo original rechazaría. Es imprescindible añadir capas propias de seguridad y moderación antes de cualquier despliegue y cumplir la legislación aplicable.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks académicos en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Dependencia dura de hardware: requiere GPU NVIDIA Blackwell y el motor Basalt; no es portable a otros runtimes ni a GPUs de generaciones anteriores.
- El conversor utilizado para generar el fichero es un parche local no incluido en el repositorio upstream de Basalt, lo que dificulta reproducir la conversión con un checkout estándar.
- La puerta de calidad PPL/KLD de Basalt no se midió según la model card; la verificación se limita a comparación de pesos y comportamiento en prompts fijos.
- El rendimiento reportado proviene de una sola ejecución por prueba en una máquina concreta; no debe tomarse como cifra de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt
- Modelo base (OrcaRouter, uncensored NVFP4): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Pack oficial NVFP4 de Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/features.md

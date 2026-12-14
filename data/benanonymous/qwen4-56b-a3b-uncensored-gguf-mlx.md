# benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX

## Resumen

Este repositorio es una recopilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La particularidad del repositorio es que aplica una "abliteración" (eliminación de las capas de rechazo) sobre los pesos originales, dando lugar a una variante sin filtros de seguridad. El autor del repositorio, benANONYMOUS, agrupa las cuantizaciones producidas por terceros (unsloth, ISTA-DASLab, ukisai-Swift) bajo una etiqueta unificada.

El modelo base Qwen4-35B-A3B es un MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que lo sitúa en la gama de modelos eficientes en inferencia. La variante aquí publicada conserva las capacidades multimodales (pipeline `image-text-to-text`) y está orientada a razonamiento, uso agéntico y ejecución en terminal, según las etiquetas del autor.

Su relevancia radica en la combinación de tres factores: cuantizaciones de precisión mixta (GSQ-RCO) que reducen el coste de despliegue, una ventana de contexto muy amplia (hasta 262.144 tokens según el ejemplo de llama.cpp) y la eliminación de los rechazos del modelo original. El repositorio tiene 880,7 GB de tamaño y, en el momento de la consulta, cero descargas y cero "likes", lo que indica que es una publicación reciente o de baja difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 35B (modelo base); los metadatos del Hub declaran 19.105.054.720 pesos en el repo |
| Parametros activos | ~3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (según el ejemplo de llama.cpp de la model card) |
| Tipos de cuantizacion | GGUF de precisión mixta: UD-IQ1_S hasta BF16 (unsloth), GSQ-RCO (ISTA-DASLab), variantes Swift (ukisai) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también se menciona MLX en el nombre del repo, aunque la model card solo detalla GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parámetros totales con aproximadamente 3B activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. La pipeline declarada es `image-text-to-text`, por lo que el modelo base incorpora capacidades de visión además de texto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal de este repositorio no está en el entrenamiento, sino en el post-procesado. La abliteración se aplicó únicamente a las capas 3 a 31 (indexadas desde 0), eliminando las direcciones de activación asociadas a los rechazos. Las cuantizaciones provienen de tres fuentes: unsloth (UD-IQ_S a BF16), ISTA-DASLab (GSQ-RCO, cuantización de precisión mixta basada en la sensibilidad de cada capa) y ukisai-Swift. Además, se ofrece un parche `patch-unsloth` que permite aplicar la abliteración sobre cualquier variante cuantizada de unsloth sin necesidad de descargar pesos adicionales.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think para modos de pensamiento eficiente en tokens (según las etiquetas `reasoning` y `efficient-thinking`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Capacidades agénticas y ejecución en terminal, orientadas a tareas de tipo Terminal-Bench.
- Soporte de tool calling y function calling (etiqueta `agentic`).
- Generación de código y matemáticas (implícito en el perfil del modelo base, no verificado con benchmarks en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin censura: los rechazos se han eliminado en las capas 3 a 31, por lo que el modelo responderá a peticiones que el modelo original rechazaría.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué tipo de contenido genera un LLM cuando se eliminan las capas de rechazo, comparándolo con el modelo base original en experimentos controlados.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación de contenido frente a un modelo que no aplica rechazos por defecto, midiendo la tasa de falsos negativos de dichos filtros.
- Despliegue en local con llama.cpp: gracias a las cuantizaciones UD-IQ1_S y GSQ-RCO, el modelo puede ejecutarse en hardware de consumo con contexto largo (hasta 262.144 tokens), lo que sirve para prototipos de asistentes con memoria extensa.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando visión y texto en un único pipeline.
- Automatización agéntica de terminal: las etiquetas `terminal-bench` y `agentic` sugieren su uso en tareas de ejecución de comandos y resolución de problemas de sistema, siempre en entornos aislados.
- Generación de código en pipelines internos: con tool calling y contexto largo, puede integrarse en herramientas de CI/CD para revisión o generación de parches, aunque la ausencia de filtros exige revisión humana.
- Fine-tuning sobre la variante abliterada: el parche `patch-unsloth` permite aplicar la modificación a cuantizaciones existentes, facilitando experimentos de ajuste fino sin partir de los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. La variante UD-IQ1_S (la más pequeña del conjunto unsloth) ronda los 10-12 GB para los 35B parámetros totales; las variantes de mayor precisión (Q8, BF16) requieren 35-70 GB.
- GPU recomendadas: para las cuantizaciones pequeñas, una RTX 4090 (24 GB) o RTX 3090 es suficiente; para BF16 se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: sí, con las cuantizaciones UD-IQ1_S y GSQ-RCO de baja precisión, en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (con el comando de ejemplo de la model card), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), y compatibilidad declarada con endpoints. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el throughput por token debería ser notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 262.144 tokens (según este repo) | Apache 2.0 | Hugging Face oficial |
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / ~3B activos | 262.144 tokens | Apache 2.0 | Hugging Face (huihui-ai) |
| Este repo (benANONYMOUS) | 35B totales / ~3B activos | 262.144 tokens | Apache 2.0 | Hugging Face (benANONYMOUS) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes. La diferencia principal entre ellas es el empaquetado de cuantizaciones y el grado de abliteración aplicado, no la arquitectura subyacente.

## Limitaciones y advertencias

- La abliteración solo se aplicó a las capas 3 a 31; las capas restantes conservan su comportamiento original, por lo que el modelo puede seguir mostrando rechazos parciales en algunos casos.
- Riesgo elevado de generar contenido sensible, controvertido o inapropiado; la model card recomienda explícitamente no usarlo en producción ni en aplicaciones públicas.
- No se han publicado evaluaciones de sesgo, alucinación ni calidad multilingüe para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad sobre las consecuencias legales o éticas del contenido generado.
- El repositorio tiene 880,7 GB, lo que implica descargas muy pesadas si se quiere el conjunto completo; conviene descargar solo la cuantización necesaria.
- La información sobre idiomas soportados no está disponible, lo que impide garantizar un rendimiento adecuado en castellano.
- El nombre del repositorio incluye "MLX", pero la model card solo documenta el uso con llama.cpp y Ollama; no hay instrucciones para MLX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Documentación de unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Herramienta de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Ko-fi del autor: https://ko-fi.com/huihuiai

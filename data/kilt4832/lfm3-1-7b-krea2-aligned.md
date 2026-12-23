# Kilt4832/lfm3-1.7b-krea2-aligned

## Resumen

`Kilt4832/lfm3-1.7b-krea2-aligned` es un checkpoint derivado de `LiquidAI/LFM3-1.7B` obtenido mediante destilación con QLoRA y fusión posterior de las capas adaptadas. El objetivo declarado por el autor no es mejorar las capacidades generativas del modelo base, sino alinear sus estados ocultos de texto con los de `Qwen/Qwen3-VL-4B-Instruct` para producir condicionamiento de 2560 dimensiones compatible con Krea-2-Turbo, un modelo de generación de imagen.

El paquete incluye dos piezas: el modelo LFM3-1.7B fusionado (con 153 de 154 capas lineales adaptadas e integradas en los pesos) y un `ConditioningAdapter` independiente (`adapter_qlora.safetensors`) que proyecta los estados ocultos del estudiante al espacio de 2560 dimensiones del profesor mediante 128 queries aprendidas, atención cruzada de 8 cabezas y una cabeza de proyección MLP con LayerNorm.

Es relevante como ejemplo de destilación de representaciones internas (no de logits) ejecutada en hardware muy modesto: el autor indica que el entrenamiento se realizó en una GPU de 8 GB de VRAM (GTX 1070 Ti). El repositorio no presenta descargas ni likes y no documenta benchmarks, por lo que debe tratarse como un experimento reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LFM3 (familia LiquidAI); adaptador de condicionamiento con cross-attention y MLP de proyección |
| Parametros totales | 1.7B (modelo base LFM3-1.7B); adaptador adicional con 128 query tokens y proyección a 2560 dimensiones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona entrenamiento con QLoRA; los pesos publicados son safetensors en el formato del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la licencia del modelo base) |
| Formato de pesos | safetensors (`merged_hf/`, `lfm3_1.7b_merged.safetensors`, `adapter_qlora.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B` como estudiante y utiliza `Qwen/Qwen3-VL-4B-Instruct` (snapshot `ebb281ec70b05090aa6165b016eac8ec08e71b17`) como profesor. La destilación se realiza a nivel de estados ocultos de texto: se entrena con QLoRA un conjunto de adaptadores sobre 153 de las 154 capas lineales del estudiante, que después se fusionan en los pesos del modelo base. La dimensión objetivo de condicionamiento es 2560.

El segundo componente es el `ConditioningAdapter`, entrenado de forma conjunta: parte de 128 query tokens aprendidas (`query_tokens` de forma `[1, 128, student_dim]`), aplica una capa `MultiheadAttention` de 8 cabezas y `LayerNorm` con los estados ocultos del estudiante como claves y valores, y proyecta el resultado con `Linear(student_dim, 2560) -> GELU -> Linear(2560, 2560) -> LayerNorm`. La salida tiene forma `[batch, 128, 2560]`. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO.

## Capacidades

- Generación de texto y procesamiento de lenguaje natural heredados del modelo base LFM3-1.7B.
- Extracción de estados ocultos (`output_hidden_states=True`) para alimentar el adaptador de condicionamiento.
- Producción de condicionamiento de 2560 dimensiones compatible con Krea-2-Turbo a partir de prompts de texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada. El profesor utilizado es un modelo de visión-lenguaje, pero el estudiante LFM3-1.7B no declara capacidades de visión en esta ficha.

## Casos de uso

- Condicionamiento de Krea-2-Turbo desde texto: el flujo documentado carga el modelo fusionado, extrae el último estado oculto y lo pasa por el `ConditioningAdapter` para obtener un tensor `[1, 128, 2560]` que alimenta el modelo de imagen. Es el caso de uso principal y el único documentado por el autor.
- Investigación en destilación de representaciones: sirve como referencia reproducible de destilación de estados ocultos entre modelos de distinto tamaño (1.7B estudiante frente a 4B profesor) con adaptadores de proyección.
- Sustitución de un codificador de texto grande por uno pequeño en pipelines de difusión: al reducir el codificador a 1.7B parámetros, el pipeline completo puede ejecutarse en GPUs de gama media, algo relevante si el codificador original era un modelo de 4B o superior.
- Experimentación en hardware limitado: el autor documenta entrenamiento en una GTX 1070 Ti de 8 GB, lo que permite reproducir el proceso en equipos de consumo.
- Evaluación de adaptadores de condicionamiento: el diseño con queries aprendidas y cross-attention es reutilizable para otros espacios de condicionamiento cambiando la dimensión de salida.
- Prototipado de pipelines texto-a-imagen con control fino del condicionamiento: la salida de 128 tokens de 2560 dimensiones permite inspeccionar y modificar la representación intermedia antes de pasarla al modelo de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.5 GB en fp16 para el modelo de 1.7B, más el adaptador (despreciable frente al modelo). En cuantización de 8 bits o 4 bits bajaría a unos 2 GB o 1 GB respectivamente, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; el autor entrenó en una GTX 1070 Ti de 8 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1070 Ti, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: el autor documenta carga con `transformers` (`AutoModelForCausalLM` con `trust_remote_code=True`) y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilt4832/lfm3-1.7b-krea2-aligned | 1.7B + adaptador | no disponible | sin benchmarks | other | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | no disponible en esta ficha | licencia de LiquidAI | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en esta ficha | no disponible en esta ficha | licencia de Qwen | Hugging Face |

La comparación directa con el modelo base no es significativa en términos de calidad generativa: el checkpoint derivado está optimizado para producir condicionamiento alineado con Krea-2-Turbo, no para mejorar las tareas de texto del modelo original. Frente al profesor Qwen3-VL-4B-Instruct, el estudiante ofrece un codificador de menos de la mitad de tamaño, a costa de una fidelidad de representación que el autor no cuantifica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al heredar el modelo base LFM3-1.7B, arrastra los sesgos de sus datos de entrenamiento, que no se documentan.
- Riesgo de alucinación: no evaluado. El modelo no está pensado para generación de texto fiable, sino para extracción de estados ocultos.
- Limitaciones de contexto o idioma: no disponible. No se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia es `other` y se hereda del modelo base `LiquidAI/LFM3-1.7B`. Es necesario revisar los términos de LiquidAI antes de cualquier uso comercial; el adaptador añadido por el autor no especifica términos propios.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (23 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad.
- El autor no publica métricas de fidelidad entre los estados ocultos del estudiante y los del profesor, ni evaluaciones cualitativas de las imágenes generadas con el condicionamiento resultante.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de usarlo en producción.
- El adaptador se carga con `strict=False`, por lo que posibles discrepancias de claves pasarían desapercibidas sin una comprobación explícita.
- No se documenta el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar la cobertura y la robustez del alineamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kilt4832/lfm3-1.7b-krea2-aligned
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Profesor utilizado: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct

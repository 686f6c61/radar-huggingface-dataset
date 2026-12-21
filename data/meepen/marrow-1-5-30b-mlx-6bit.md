# meepen/Marrow-1.5-30B-MLX-6bit

## Resumen

Marrow-1.5-30B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo base meepen/Marrow-1.5-30B, publicada por el usuario meepen. Se trata de una conversión orientada a la inferencia en Apple Silicon mediante la librería mlx-vlm, con cuantización afín de 6 bits y group_size=64. El modelo está etiquetado para tareas de image-text-to-text, roleplay, escritura creativa y prosa, y declara soporte para seis idiomas: inglés, francés, italiano, japonés, coreano y ruso.

La relevancia de esta ficha radica en que ofrece una versión cuantizada de un modelo de 30B de parámetros con licencia Apache 2.0, lo que facilita su despliegue en entornos con memoria unificada limitada, como equipos Mac con Apple Silicon. El modelo base emplea una arquitectura denominada muse_glimmer con modo de razonamiento nativo, según indica la model card, y se recomienda mantener activado dicho modo durante la inferencia.

No obstante, la información disponible sobre el modelo base es escasa: no se detallan número de tokens de entrenamiento, composición del dataset ni resultados de benchmarks. La propia model card advierte de que la verificación se realizó únicamente mediante carga de pesos y configuración en CPU sobre Linux (x86_64), sin haber medido la velocidad de inferencia en GPU Metal de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer, según etiquetas del modelo; detalles no disponibles) |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX affine, group_size=64 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base se identifica en las etiquetas como muse_glimmer, un tipo de transformer con modo de razonamiento nativo (etiquetas think) que la model card recomienda mantener activado porque el modelo fue entrenado con razonamiento habilitado. Sin embargo, no se proporcionan detalles sobre el número de capas, dimensiones de atención, mecanismos de atención (lineal o completa) ni innovaciones técnicas concretas.

Tampoco se dispone de información sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni fases de ajuste. La model card remite al modelo base meepen/Marrow-1.5-30B para obtener benchmarks, metodología y detalles de evaluación, pero esos datos no están incluidos en la información proporcionada. La cuantización se realizó con mlx-vlm 0.8.5 y se verificó la carga de pesos y configuración en mlx[cpu] sobre Linux x86_64.

## Capacidades

- Generación de texto conversacional y creativo, con especial orientación a roleplay y prosa.
- Razonamiento con modo de pensamiento nativo (etiquetas think), recomendado activado durante la inferencia.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidad multimodal de entrada.
- Soporte multilingüe en inglés, francés, italiano, japonés, coreano y ruso.
- Soporte de tool calling y function calling según las recomendaciones de muestreo de la model card para "General Chat / Code / Tool Calling".
- Generación de código, aunque no se detallan capacidades específicas ni benchmarks.
- Capacidades de agentes y razonamiento multi-paso no confirmadas explícitamente en la información disponible.

## Casos de uso

- Escritura creativa y roleplay: el modelo está etiquetado específicamente para roleplay y creative-writing, con parámetros de muestreo recomendados (temperature=0.8, top_p=0.95, min_p=0.05) que favorecen respuestas variadas y coherentes en sesiones largas.
- Generación de prosa narrativa: con el modo de razonamiento activado, puede producir escenas y textos literarios estructurados, como el ejemplo de la model card ("Write a brief noir scene set on a rainy pier").
- Asistente conversacional multilingüe: al cubrir seis idiomas, puede atender conversaciones en inglés, francés, italiano, japonés, coreano y ruso dentro de una misma aplicación.
- Integración en pipelines de código y tool calling: la model card incluye recomendaciones de muestreo para código y llamada a herramientas, lo que permite su uso en asistentes de programación o automatización de tareas.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite generar descripciones o respuestas a partir de imágenes combinadas con instrucciones de texto.
- Despliegue local en Apple Silicon: al estar cuantizado en MLX 6-bit, es adecuado para ejecutar inferencia en equipos Mac con memoria unificada, sin depender de GPUs dedicadas.
- Prototipado de agentes conversacionales: la combinación de razonamiento nativo y tool calling lo hace apto para experimentar con flujos multi-paso, aunque sin benchmarks que confirmen su rendimiento en agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al modelo base meepen/Marrow-1.5-30B para benchmarks y metodología, pero no se incluyen cifras en los datos proporcionados. Tampoco se ha medido la velocidad de inferencia en GPU Metal de Apple Silicon, según la nota de verificación del autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 26.5 GB en formato MLX 6-bit; se requiere al menos esa cantidad de memoria unificada o VRAM para cargar los pesos, más overhead para el contexto y el estado de inferencia.
- GPU recomendadas: no disponible. El modelo está orientado a Apple Silicon con MLX; no se especifican GPUs NVIDIA compatibles.
- Cabe en consumer GPU: no confirmado. En Apple Silicon, requiere equipos con memoria unificada de al menos 32 GB para margen razonable, aunque el autor no lo especifica.
- Opciones de despliegue: mlx-vlm (librería declarada), con el comando mlx_vlm.generate. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La verificación se hizo en CPU sobre Linux, sin medir rendimiento en GPU Metal.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 30B orientado a creatividad, el riesgo existe pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; los idiomas soportados son solo seis (en, fr, it, ja, ko, ru), sin español declarado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detallados.
- Caveat de producción: la verificación del autor se limitó a carga de pesos y configuración en CPU sobre Linux x86_64; no hay benchmarks de velocidad ni de calidad en GPU Metal, por lo que el rendimiento real en producción no está validado.
- El recuento de parámetros (30B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo base no incluye en la información disponible detalles de entrenamiento, dataset ni evaluación, lo que dificulta evaluar su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B

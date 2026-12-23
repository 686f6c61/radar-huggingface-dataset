# Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit

## Resumen

Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit es una conversion a formato MLX en 4 bits del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, un finetune derivado de la familia Qwen3.5 de 4.000 millones de parametros. El modelo conserva la arquitectura Qwen3.5 original, pero ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) y ajuste fino supervisado (SFT) orientado a razonamiento, matematicas y STEM, segun las etiquetas de la model card.

La relevancia de esta ficha radica en que se trata de una variante cuantizada a 4 bits pensada para ejecutarse en Apple Silicon mediante MLX, lo que permite desplegar un modelo multimodal (image-text-to-text) de 4B en portatiles y equipos de escritorio con memoria unificada. El repositorio ocupa 3,1 GB y declara soporte para seis idiomas (ingles, chino, coreano, japones, espanol y ruso) bajo licencia Apache 2.0.

Es importante senalar que la model card es minima: solo documenta la conversion con mlx-vlm 0.8.5 y remite a la model card del modelo base para detalles. No se proporcionan datos de entrenamiento, benchmarks ni especificaciones detalladas de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; multimodal image-text-to-text) |
| Parametros totales | 4B (segun el nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones segun la model card del base |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, que a su vez es un finetune de la familia Qwen3.5 de 4B. Las etiquetas de la model card mencionan "reasoning", "distillation", "sft", "mtp", "math", "stem" y "abliterated/heretic/uncensored", lo que sugiere un pipeline de destilacion de razonamiento desde un modelo mayor (probablemente de la familia DeepSeek), seguido de SFT y de una intervencion de abliteration para eliminar los mecanismos de rechazo.

La arquitectura concreta (atencion, capas, dimensiones), el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan documentados en la informacion proporcionada. La etiqueta "mtp" sugiere soporte de multi-token prediction, pero no se detalla su implementacion. La conversion a MLX se realizo con mlx-vlm 0.8.5, lo que confirma que el modelo base soporta entrada de imagenes y texto.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (etiquetas "reasoning" en la model card).
- Capacidades matematicas y STEM reforzadas por el finetune.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text; el ejemplo de la model card usa --image).
- Soporte multilingue en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Modo "uncensored/abliterated": el modelo ha sido modificado para reducir rechazos, lo que afecta a su comportamiento en contenido sensible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo puede recibir imagenes y texto y responder en local mediante mlx-vlm, sin depender de la nube, gracias a su cuantizacion 4-bit y a un repo de 3,1 GB.
- Prototipado rapido de aplicaciones de razonamiento en portatiles Mac: la etiqueta "reasoning" y el finetune en matematicas lo hacen adecuado para tareas de resolucion de problemas en entornos de desarrollo con memoria unificada limitada.
- Generacion de codigo y asistencia tecnica en entornos aislados: al ser Apache 2.0 y ejecutarse en local, puede integrarse en flujos de trabajo sin enviar datos a terceros.
- Traduccion y atencion multilingue: el soporte declarado de seis idiomas permite construir interfaces conversacionales para usuarios en ingles, chino, coreano, japones, espanol y ruso.
- Investigacion sobre alineacion y seguridad: el caracter "abliterated/uncensored" lo convierte en un objeto de estudio para comparar comportamientos con y sin mecanismos de rechazo.
- Experimentacion con modelos destilados de razonamiento: util para investigadores que quieran evaluar tecnicas de destilacion (etiqueta "distillation") en modelos de 4B.
- Aplicaciones creativas o de contenido sin filtros: el modelo esta explicitamente orientado a usos donde se desea eliminar rechazos, aunque esto conlleva riesgos legales y eticos que deben evaluarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 3,1 GB en 4-bit, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria unificada en Apple Silicon (estimacion basada en el tamano del repo; no confirmada por el autor).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 8 GB de memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (libreria declarada), MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit | 4B | no disponible | Apache 2.0 | MLX 4-bit | Conversion MLX de un finetune uncensored |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta conversion |
| Qwen3.5-4B (familia original) | 4B | no disponible | Apache 2.0 | safetensors | Modelo original sin abliteration ni finetune de razonamiento |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no documenta datos de entrenamiento, contexto, arquitectura detallada ni benchmarks, lo que dificulta evaluar su calidad en produccion.
- El proceso de abliteration ("uncensored/heretic") elimina mecanismos de rechazo, lo que puede producir contenido inapropiado, danino o ilegal; no es recomendable para aplicaciones publicas sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en modelos de 4B destilados el riesgo es relevante.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara pero no se cuantifica su calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento derivado de la abliteration puede incumplir politicas de plataformas o legislacion segun el pais.
- La cuantizacion 4-bit introduce perdida de precision frente al modelo base en safetensors; no se han publicado comparativas de degradacion.
- El modelo esta orientado a Apple Silicon (MLX); no es directamente desplegable en GPUs NVIDIA sin conversion adicional.
- Los resultados de busqueda web proporcionados no contienen informacion tecnica relevante sobre el modelo (corresponden a un sitio de contenido para adultos), por lo que no se han podido contrastar datos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Efe2626/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-mlx-4Bit
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Libreria mlx-vlm: no se proporciona enlace directo en la informacion disponible (se menciona mlx-vlm 0.8.5)

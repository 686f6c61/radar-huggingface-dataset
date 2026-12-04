# CodeImageGen/CIG-9B-IPR

## Resumen

CIG-9B-IPR, publicado en Hugging Face bajo el nombre de Pictor-9B, es un modelo de generación de imágenes por código desarrollado por CodeImageGen. Se trata de un ajuste fino de Qwen3.5-9B (8.953.803.264 parámetros según los pesos en safetensors) que, en lugar de producir píxeles directamente, escribe un programa JavaScript que, renderizado en un Chrome headless, genera la imagen final. El modelo resuelve el problema de la generación de imágenes textual-a-imagen desde una perspectiva programática: el prompt se traduce a código ejecutable, lo que permite control composicional explícito y trazabilidad del resultado.

El modelo se entrena en dos fases: primero un SFT sobre programas de un profesor y después un GRPO con una recompensa que combina la calidad del programa y la de la imagen renderizada (IPR, image+program reward). Es la variante de 9B de la familia Pictor, que incluye también Pictor-27B y varias ablaciones. La relevancia actual radica en que explora una vía alternativa a los modelos de difusión, con licencia Apache-2.0 y pesos en fp16 fusionados, lo que facilita su integración en pipelines de transformers.

La información pública disponible es limitada: la model card no detalla el dataset de entrenamiento, los idiomas soportados ni el contexto máximo, y solo reporta dos métricas de GenEval2. Por tanto, varias especificaciones de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` opcional para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only etiquetado en Hugging Face con la arquitectura `qwen3_5_text`. Sobre esa base se aplica un ajuste fino supervisado (SFT) con programas JavaScript generados por un modelo profesor, seguido de un entrenamiento con GRPO (Group Relative Policy Optimization) cuya recompensa, denominada IPR, combina la calidad del programa generado con la de la imagen resultante tras renderizarlo en Chrome headless. Los pesos finales se publican en fp16 y fusionados.

Como innovación destacable, el modelo incluye una cabeza MTP (multi-token prediction) en un fichero separado, `model-mtp.safetensors`, pensada para decodificación especulativa y de uso opcional. La model card no especifica el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia al dataset Pictor-SFT-35k) ni detalles sobre el proceso de RLHF/DPO más allá del GRPO con recompensa IPR.

## Capacidades

- Generación de programas JavaScript a partir de un prompt textual, orientados a producir una imagen renderizable.
- Generación de imágenes por código: la imagen final es el resultado de renderizar el programa en Chrome headless.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa opcional mediante la cabeza MTP incluida.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de ilustraciones programáticas: dado un prompt como "a red fox in the snow", el modelo escribe el JavaScript que, renderizado, produce la imagen; útil cuando se necesita un resultado reproducible y versionable como código.
- Prototipado rápido de assets gráficos: equipos de diseño pueden generar programas que dibujen iconos, diagramas o composiciones simples y editarlos después a mano, en lugar de tratar con imágenes opacas.
- Automatización de gráficos para documentación técnica: el modelo puede producir programas que rendericen diagramas y figuras para informes, con control explícito sobre posiciones y colores.
- Investigación en generación de imágenes alternativa a la difusión: sirve como baseline reproducible (con SFT y GRPO documentados) para comparar recompensas programa-imagen en experimentos académicos.
- Integración en pipelines de transformers: al cargarse con la librería `transformers` y pesos safetensors, puede incorporarse a servicios de generación bajo demanda con el comando de evaluación documentado (`grpo.t2i.eval.generate_one`).
- Experimentación con decodificación especulativa: la cabeza MTP permite probar técnicas de aceleración de inferencia sobre un modelo de 9B con licencia permisiva.
- Generación de código JavaScript con fines creativos: el modelo produce programas ejecutables, lo que puede reutilizarse en entornos de renderizado web más allá de la generación de imágenes.

## Benchmarks y rendimiento

La model card solo reporta resultados en GenEval2. No se han publicado otros resultados de benchmarks en la información disponible.

| Benchmark | Metrica | Valor |
|---|---|---|
| GenEval2 | GM | 38.4 |
| GenEval2 | AM | 69.7 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18 GB solo para pesos (8.953.803.264 parámetros × 2 bytes), más overhead de activaciones y del renderizador Chrome; en la práctica se recomienda reservar 24 GB o más.
- GPU recomendadas: A100 (40/80 GB) o H100 para fp16 sin cuantización; RTX 4090 (24 GB) puede ser ajustada para fp16 con contexto corto.
- En GPU de consumo: cabe en RTX 4090 en fp16 con margen limitado; en GPUs de 16 GB o menos requeriría cuantización, cuyos formatos no se documentan en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El coste incluye además el renderizado en Chrome headless, que no es despreciable y no se cuantifica en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-9B-IPR (Pictor-9B) | 8.95B | no disponible | GenEval2 GM 38.4 / AM 69.7 | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | no disponible | Apache-2.0 (presumible, misma familia) | Hugging Face |
| Pictor-9B-SFT | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B (base) | 9B (aproximado) | no disponible | no disponible | no disponible | Hugging Face |

La model card no ofrece comparaciones con modelos de difusión ni con otros modelos de generación de imágenes por código, por lo que no es posible establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La información pública es escasa: no se documentan contexto máximo, idiomas, dataset de entrenamiento ni proceso completo de alineación.
- El modelo depende de un renderizador Chrome headless y de un repositorio de código aún no publicado ("coming soon"), lo que limita la reproducibilidad inmediata del pipeline completo.
- Riesgo de alucinación en el código generado: un programa JavaScript puede ser sintácticamente válido pero no renderizar la imagen esperada o fallar en tiempo de ejecución.
- Solo se reportan dos métricas de GenEval2 (GM 38.4, AM 69.7); no hay evidencia publicada sobre calidad en otros ejes (fidelidad al prompt complejo, texto en imagen, composición multiobjeto).
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-9B, hereda los sesgos de su base y del dataset SFT.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del renderizador y de las dependencias externas del pipeline.
- El nombre del repo (CIG-9B-IPR) y el de la model card (Pictor-9B) difieren, lo que puede generar confusión al referenciar el modelo.
- La cabeza MTP es opcional y su omisión no impide la inferencia, pero su uso requiere gestión adicional de ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-9B-IPR
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Pictor-27B-ablation-IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Pictor-27B-ablation-PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Pictor-27B-ablation-avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Paper: https://arxiv.org/abs/2612.02434
- Project page: https://codeimagegen.github.io

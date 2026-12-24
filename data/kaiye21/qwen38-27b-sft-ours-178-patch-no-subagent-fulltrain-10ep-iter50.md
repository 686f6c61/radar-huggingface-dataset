# kaiye21/qwen38-27b-sft-ours-178-patch-no-subagent-fulltrain-10ep-iter50

## Resumen

Este checkpoint es un fine-tuning supervisado (SFT) de parámetros completos sobre el backbone de texto Qwen3.8-27B, publicado por el usuario kaiye21 bajo licencia Apache 2.0. Se trata de un punto intermedio (paso 50 de 110) de un entrenamiento de 10 épocas, por lo que no es un modelo finalizado sino una instantánea de validación durante la época 5. El objetivo declarado del ajuste es el clustering de cambios de código, usando 178 trayectorias seleccionadas sin subagentes y 41 paquetes por época.

El modelo mantiene la arquitectura de texto de su base, con una ventana de contexto de 262.144 tokens en empaquetado offline, y conserva los 15 tensores MTP (multitoken prediction) sin modificar del modelo original. Su relevancia actual radica en que ejemplifica un flujo de entrenamiento reproducible con paralelismo TP 2/CP 4 en 8 GPU y BF16, orientado a razonamiento sobre edición de código.

Al estar en una fase intermedia, la ficha debe interpretarse como referencia de un experimento en curso; no hay garantía de que el checkpoint haya convergido ni de que su calidad final coincida con la del modelo base. Los metadatos no declaran idiomas soportados ni tamaño verificado de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto Qwen3.8 (tipo `qwen3_5_text`), con predicción multitoken (MTP) |
| Parámetros totales | 27B (según nombre del modelo; no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (entrenamiento offline packing) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.8-27B, un transformer autoregresivo ajustado mediante SFT de parámetros completos en BF16 con paralelismo tensor-parallel 2 y context-parallel 4 sobre 8 GPU (PP 1, DP 1). El entrenamiento emplea AdamW con weight decay 0,01, clipping de gradiente 3,0, y una tasa de aprendizaje con pico 5e-6, mínimo 5e-7, decaimiento coseno y 15 pasos de warmup. El batch global es de 4 con micro-batch 1, y el dataset consiste en 178 trayectorias sin subagentes agrupadas en 41 paquetes por época, con una selección que respeta las cuotas del control aleatorio priorizando clústeres distintos de ediciones y hunks de diff.

El checkpoint corresponde al paso 50/110 de un plan de 10 épocas (11 pasos por época), por lo que se encuentra en la época 5. La pérdida de entrenamiento registrada en el paso 50 es de 0,626983 con una tasa de aprendizaje de 3,65381e-06. La validación está desactivada y la exportación conserva intactos los 15 tensores MTP del modelo base, lo que sugiere que se mantiene el mecanismo de predicción multitoken heredado sin fine-tune en ese módulo.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados (`conversational`, pipeline text-generation).
- Codificación y edición de código: el dataset de entrenamiento son trayectorias de cambios de código con ediciones y hunks de diff, por lo que se orienta a tareas de modificación, agrupamiento y razonamiento sobre parches.
- Predicción multitoken (MTP) heredada del modelo base para acelerar la decodificación.
- Contexto largo de hasta 262.144 tokens para procesar repositorios o conversaciones extensas.
- Sin datos disponibles sobre tool calling, function calling, uso de agentes, modo thinking, visión ni audio.

## Casos de uso

- Revisión de parches en CI/CD: procesar un diff y un contexto de repositorio de hasta 262.144 tokens para describir el cambio, señalar posibles conflictos y agrupar ediciones similares, aprovechando el entrenamiento sobre hunks de diff.
- Clustering de cambios de código: agrupar ediciones procedentes de distintos commits o autores por similitud semántica, alineado con la selección de clústeres usada en el entrenamiento.
- Asistente conversacional sobre bases de código: mantener conversaciones multi-turno con contexto largo para explicar módulos, funciones o refactorizaciones.
- Generación de resúmenes de commits y pull requests a partir de trayectorias de edición.
- Análisis de regresiones: comparar dos versiones de un archivo a partir del diff y proponer hipótesis sobre la causa del fallo.
- Experimentación en investigación: como checkpoint reproducible para estudiar el efecto del SFT con 178 trayectorias y contexto de 262k en tareas de edición de código, dado que la configuración de entrenamiento está documentada.
- Punto de partida para continuar el entrenamiento: al ser un paso intermedio (50/110), puede retomarse para completar la época 5 y las restantes hasta la época 10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 54,7 GB de repo en BF16, la inferencia completa requiere del orden de 55 GB o más, más memoria de activaciones para el contexto. Con cuantización de 8 bits o 4 bits cabría en menos, pero no se han publicado datos de cuantización del autor.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en 8 GPU con TP 2 y CP 4, lo que indica que un único dispositivo no fue suficiente para el fine-tuning.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de los pesos en BF16 supera la VRAM de las GPU de consumo más comunes, por lo que se requeriría cuantización (no documentada).
- Opciones de despliegue: la model card declara `endpoints_compatible` y `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-ours-178-patch-no-subagent-fulltrain-10ep-iter50 | 27B (no verificado) | 262.144 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B base (referencia en la model card) | 27B | no disponible | no disponible | no disponible |

No hay datos de rendimiento publicados que permitan comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 de 110) durante la época 5; no representa el modelo final ni hay validación activada durante el entrenamiento.
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que se desconoce el comportamiento frente al modelo base.
- Los idiomas soportados no están declarados; el entrenamiento se realizó sobre 178 trayectorias, un volumen pequeño, lo que puede causar sobreajuste al estilo de esas trayectorias.
- Riesgo de alucinación inherente a modelos generativos de texto; no hay evaluaciones de fidelidad sobre código.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta términos adicionales del modelo base ni posibles restricciones heredadas.
- El aviso de Hugging Face indica que el recuento de parámetros es no verificado y no debe inferirse tamaño de pesos ni VRAM a partir del nombre del modelo.
- No hay información sobre cuantizaciones, tool calling ni comportamiento multilingüe, lo que limita su uso en producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-patch-no-subagent-fulltrain-10ep-iter50
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

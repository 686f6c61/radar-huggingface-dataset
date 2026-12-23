# aikexue170/jev-novel-3-0.8b-bf16

## Resumen

JEVnovel 3 (0.8B, BF16) es un modelo de clasificación de texto en chino desarrollado por el usuario aikexue170 (con enlaces a repositorios bajo el usuario beileng) y afinado a partir del modelo base Qwen/Qwen3.5-0.8B. Su propósito es evaluar la calidad de frases en novelas web chinas para detectar el "sabor a IA" (去 AI 味) y sugerir acciones de edición concretas. No es un modelo generativo: en una sola pasada hacia delante produce dos señales, una curva de percepción por fragmentos y una puntuación de densidad informativa, a partir de las cuales decide si un fragmento debe eliminarse, reescribirse o mantenerse.

El modelo segmenta la frase según signos de puntuación en fragmentos a nivel de coma. La cabeza de curva de percepción localiza desde qué fragmento empieza a degradarse la calidad, mientras que la cabeza de densidad evalúa si ese fragmento aporta contenido argumental sustantivo. La combinación de ambas señales permite emitir una acción de edición accionable: eliminar si se juzga malo y con baja densidad, reescribir si se juzga malo y con densidad alta, o mantener sin cambios si no se penaliza.

Con 752 millones de parámetros y un formato de pesos BF16 de aproximadamente 1,4 GB, el modelo está pensado para desplegarse en GPU de consumo y ejecutarse en pipelines de revisión editorial a escala. Su relevancia actual radica en que ofrece una alternativa especializada y ligera a modelos generativos grandes para tareas de control de calidad textual en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con doble cabeza personalizada sobre backbone `qwen3_5_text` (hidden 1024, 24 capas) |
| Parametros totales | 752.395.074 (0,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluyendo prompt fijo) |
| Tipos de cuantizacion | BF16 (versión principal); FP8 (versión separada del mismo autor) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, BF16, archivo único de ~1,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone textual `qwen3_5_text` de Qwen/Qwen3.5-0.8B, con dimensión oculta de 1024 y 24 capas. Sobre ese backbone se añaden dos cabezas lineales independientes de tipo `Linear(1024 -> 1)`: una cabeza de curva de percepción (观感曲线) que lee el token final de cada fragmento, y una cabeza de densidad informativa (信息密度) que promedia dentro del fragmento. La salida combina `p_bad` (probabilidad de que la frase requiera modificación), el juicio `bad` según un umbral congelado de 0,080, y un array de fragmentos con `text`, `w`, `lam`, `delta_lam`, `density`, `flag` y la acción recomendada (`删`/`改`/空).

El entrenamiento se basa en destilación: la curva de percepción del modelo estudiante proviene de un modelo profesor de 27B de la misma familia que puntúa cada prefijo, mientras que la densidad informativa se anota con un modelo juez. Los umbrales de decisión se congelaron en el conjunto de validación: sentencia completa >= 0,080; fragmento malo si Δλ >= 0,08 y λ >= 0,15, o bien λ >= 0,9; frontera eliminar/reescribir en densidad 0,5. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Clasificación de calidad de frases en chino: emite `p_bad` y un juicio binario `bad` por frase.
- Segmentación automática por puntuación en fragmentos a nivel de coma.
- Localización del punto de degradación dentro de la frase mediante la curva de percepción por fragmento.
- Evaluación de densidad informativa por fragmento (si aporta contenido argumental sustantivo).
- Generación de acciones de edición accionables por fragmento: eliminar, reescribir o mantener.
- Procesamiento por lotes mediante entrada JSONL y salida JSONL.
- No realiza generación de texto autoregresiva ni soporta tool calling, agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Revisión editorial automatizada de novelas web: el modelo puntúa cada frase y sugiere eliminar o reescribir fragmentos concretos, integrándose en un pipeline de corrección previa a publicación para reducir el "sabor a IA" en textos generados o asistidos.
- Control de calidad en plataformas de contenido: permite filtrar o marcar automáticamente capítulos con alta proporción de frases problemáticas antes de que lleguen a los lectores, usando el umbral congelado de 0,080 para decisiones reproducibles.
- Herramientas de asistencia al autor: un editor puede mostrar al escritor la curva de percepción por fragmento y resaltar exactamente desde quécoma empieza a degradarse la calidad, ofreciendo una guía de reescritura concreta en lugar de una valoración global.
- Detección de relleno y texto de baja densidad: la cabeza de densidad permite identificar fragmentos que no aportan contenido argumental y proponer su eliminación, útil para reducir longitud sin perder trama.
- Evaluación comparativa de versiones de manuscrito: al ser determinista y no generativo, el modelo permite comparar dos revisiones de una misma frase o capítulo con una métrica objetiva y reproducible (Macro-F1 por frase y por fragmento).
- Despliegue en GPU de consumo para procesamiento masivo: con 0,75B parámetros en BF16 y un máximo de 512 tokens de entrada, puede ejecutarse en una única GPU de gama media para procesar lotes grandes de capítulos con latencia baja.
- Filtrado previo en pipelines de datos de entrenamiento: puede usarse para marcar o descartar frases de baja calidad en corpus de novelas chinas antes de alimentar modelos generativos, reduciendo el ruido en los datos.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan tres versiones de la familia de 0,8B:

| Modelo | Macro-F1 principal | Recuperación bad | Precisión bad | Falsos positivos en frases normales | Macro-F1 completo |
|---|---|---|---|---|---|
| `jev-novel-2-0.8b-bf16` (2.ª gen.) | 0,7426 | 0,6790 | 0,7830 | 0,1910 | 0,6057 |
| `jev-novel-2.5-0.8b-bf16` (2.5.ª gen.) | 0,730 | 0,734 | 0,732 | 0,273 | 0,607 |
| `jev-novel-3-0.8b-bf16` (este modelo) | 0,780 | 0,668 | 0,870 | 0,101 | 0,580 |

La versión FP8 del mismo modelo, con el mismo umbral congelado de 0,080, obtiene un Macro-F1 completo de 0,576 frente a 0,580 en BF16, con una desviación media por frase de 0,006 y 6 de 538 sentencias con juicio invertido en el conjunto principal. En validación, la correlación por fragmento con el profesor y el juez alcanza 0,76 para la curva de percepción y 0,90 para la densidad informativa.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5-2 GB (pesos de ~1,4 GB más activaciones para 512 tokens).
- VRAM estimada en FP8: aproximadamente 1,0-1,5 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16; cabe con holgura en RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier NVIDIA con al menos 2 GB de VRAM libre y soporte BF16.
- Requisitos de software: Linux, Python 3.10+ y torch 2.13.0 con CUDA 13.0 (según la model card).
- Opciones de despliegue: el modelo usa una arquitectura personalizada de doble cabeza y no se carga con `AutoModel`; debe usarse el script `infer.py` incluido en el repositorio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jev-novel-3-0.8b-bf16` (este modelo) | 0,75B | 512 tokens | 0,780 | Apache-2.0 | Hugging Face |
| `jev-novel-2.5-0.8b-bf16` | ~0,75B | no disponible | 0,730 | Apache-2.0 | Hugging Face |
| `jev-novel-2-0.8b-bf16` | ~0,75B | no disponible | 0,7426 | Apache-2.0 | Hugging Face |
| `jev-novel-3-0.8b-fp8` | ~0,75B | 512 tokens | 0,576 (completo) | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores para esta tarea específica de evaluación de calidad de frases en novelas web chinas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo con novelas web chinas, su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones y acciones recomendadas pueden ser incorrectas en frases atípicas o fuera de distribución; el modelo reporta falsos positivos del 10,1 % en frases normales.
- Limitaciones de contexto: máximo de 512 tokens incluyendo el prompt fijo, lo que restringe el análisis a frases o fragmentos cortos, no a capítulos completos.
- Limitaciones de idioma: solo chino; no se ha validado su uso en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribución y aviso de licencia; hereda las cláusulas del modelo base Qwen/Qwen3.5-0.8B, por lo que conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Caveat de producción: la arquitectura es personalizada y no se carga con `AutoModel`; el despliegue depende del script `infer.py` del repositorio. Los umbrales de decisión están congelados en validación y modificarlos altera el equilibrio entre recuperación y precisión. La versión FP8 introduce una pequeña degradación (Macro-F1 completo 0,576 frente a 0,580).
- El modelo no genera texto ni corrige por sí mismo; solo emite puntuaciones y acciones recomendadas que deben aplicarse en un sistema externo.

## Enlaces

- Hugging Face: https://huggingface.co/aikexue170/jev-novel-3-0.8b-bf16
- Informe técnico (JEVnovel3技术报告.md): https://huggingface.co/beileng/jev-novel-3-0.8b-bf16/blob/main/JEVnovel3%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.md
- Versión FP8: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Colección JEVnovel 3: https://huggingface.co/collections/beileng/jevnovel-3-6acb1ba8e431a8f2d595b4a3
- Modelo profesor de 27B: https://huggingface.co/beileng/jev-novel-3-27b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
